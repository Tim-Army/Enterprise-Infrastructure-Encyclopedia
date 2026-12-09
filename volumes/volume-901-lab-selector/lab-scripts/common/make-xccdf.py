#!/usr/bin/env python3
"""Write XCCDF benchmarks for the lab products from the SRG requirement labs.

    python make-xccdf.py [--disa <folder, zip, or xccdf file>] [--out benchmarks]

DISA publishes no STIG for FortiSwitch, FortiAnalyzer, or FortiManager, so a checklist for one of
them holds the general check and fix texts of an SRG. This script writes a benchmark for each lab
chapter that has requirement rows: one rule for each requirement, with the steps of its lab as
the check text and the fix text. STIG Viewer can open such a benchmark, and make-ckl.py can
write checklists from it in place of the SRG.

These benchmarks are the work of the Enterprise Infrastructure Encyclopedia. They are not STIGs,
and DISA has not reviewed them. Each one says so in its title and its description.

What a rule takes from the lab chapter:

    title            the Requirement cell of the row
    severity         the CAT cell: I is high, II is medium, III is low
    discussion       the goal of the lab, and what the chapters say about the requirement
    check text       Uses, Positive test, Negative test, and Evidence of the lab
    fix text         Configure of the lab

With --disa, a rule also takes the CCI numbers and the discussion of the SRG rule that it comes
from, and the Rule ID and Vuln ID of that rule as its legacy identifiers. A requirement that no SRG
given holds (an SRG can drop one that a STIG still has) takes them from a STIG given with --disa.
This script does not download the files of DISA.

The fields of a rule are those of a rule of a DISA STIG. Its group title is its SRG ID, and its
version is a STIG ID: the product, the SRG, and a number by tens in the order of the SRG IDs
(FSW-L2-000010). make-ckl.py matches results by the SRG ID, so the results file of the Lab
Selector fits these benchmarks as it fits the SRGs.

It reads the readers of make-ckl.py, which has to be beside this script.

Python 3.8 or later, with no other package.
"""
import argparse
import datetime
import importlib.util
import io
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
SEVERITY = {"I": "high", "II": "medium", "III": "low"}
PUBLISHER = "Enterprise Infrastructure Encyclopedia"
HOME = "https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia"
# A part of a lab starts with its name in bold: **Goal.** Show that ...
PART = re.compile(r"^\*\*([^*]+?)\.\*\*\s*(.*)$")
# The nine profiles that every benchmark of DISA has. Each one selects every rule.
PROFILES = [("MAC-%d_%s" % (n, level), "%s %s" % (name, level))
            for n, name in ((1, "I - Mission Critical"), (2, "II - Mission Support"), (3, "III - Administrative"))
            for level in ("Classified", "Public", "Sensitive")]
# The parts of a rule's description, in the order in which DISA writes them.
DESCRIPTION_ORDER = ["VulnDiscussion", "FalsePositives", "FalseNegatives", "Documentable", "Mitigations", "SeverityOverrideGuidance",
                     "PotentialImpacts", "ThirdPartyTools", "MitigationControl", "Responsibility", "IAControls"]
# The elements of a group and of its rule, in the order in which DISA writes them.
GROUP_ORDER = ["title", "description", "Rule"]
RULE_ORDER = ["version", "title", "description", "reference", "ident", "fixtext", "fix", "check"]


def load_reader():
    """make-ckl.py, which reads the lab chapters and the benchmarks of DISA."""
    path = os.path.join(HERE, "make-ckl.py")
    if not os.path.isfile(path):
        raise SystemExit("make-xccdf.py: make-ckl.py has to be beside this script (%s)" % path)
    spec = importlib.util.spec_from_file_location("make_ckl", path)
    module = importlib.util.module_from_spec(spec)
    was = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = was
    return module


mk = load_reader()
Problem = mk.Problem


# ------------------------------------------------------------------ the lab chapters

def plain(text):
    """The text of a lab part without the marks of Markdown. A code block keeps its lines, set in by four spaces."""
    out, fenced = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            out.append("    " + line.strip("\n").rstrip() if line.strip() else "")
            continue
        line = re.sub(r"\*\*([^*]+)\*\*", r"\1", line)
        line = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", line)
        out.append(line.replace("`", "").rstrip())
    text = "\n".join(out).strip("\n")
    return re.sub(r"\n{3,}", "\n\n", text)


def read_labs(prefix, path):
    """The labs of one chapter: the title of the chapter, and each lab with its parts and its requirement rows."""
    with io.open(path, "r", encoding="utf-8") as fh:
        lines = fh.read().replace("\r\n", "\n").split("\n")
    heading = next((line[2:].strip() for line in lines if line.startswith("# ")), "")
    labs, lab, part = [], None, None
    for line in lines:
        head = mk.LAB_HEADING.match(line)
        if head:
            lab = {"number": head.group(1), "id": (prefix + "-" if prefix else "") + head.group(1), "title": head.group(2), "parts": {}, "rows": []}
            labs.append(lab)
            part = None
            continue
        if line.startswith("## ") or line.startswith("# "):
            lab = part = None
            continue
        if lab is None:
            continue
        row = mk.SRG_ROW.match(line)
        if row:
            lab["rows"].append({"srg": row.group(1), "cat": row.group(2), "requirement": row.group(3).strip()})
            continue
        if line.startswith("|"):
            continue
        named = PART.match(line)
        if named:
            part = named.group(1).strip()
            lab["parts"][part] = named.group(2)
        elif part:
            lab["parts"][part] += "\n" + line
    for lab in labs:
        lab["parts"] = dict((name, plain(text)) for name, text in lab["parts"].items())
    return heading, labs


def srg_name(heading):
    """The name of the SRG from the title of a lab chapter: Chapter 04: Layer 2 Switch SRG Requirement Labs."""
    name = re.sub(r"^Chapter \d+:\s*", "", heading)
    return re.sub(r"\s+Requirement Labs$", "", name).strip() or "SRG"


def verdict(kind, product, lab):
    """The last paragraph of a check text: what the result of the lab means for the requirement."""
    name = "Lab %s" % lab["id"]
    if kind == mk.NOT_APPLICABLE:
        return ("%s is a gap lab. It shows that %s does not have what this requirement is about. If the tests give the results "
                "that are described, the requirement is not applicable. If they do not, this is a finding." % (name, product))
    if kind == mk.GAP:
        return ("%s is a gap lab. It shows that %s cannot meet this requirement, and it tests a compensating control. "
                "This is a finding also when the lab passes. Record the compensating control as the mitigation." % (name, product))
    if kind == mk.PARTIAL:
        return ("The crosswalk says that %s meets only part of this requirement. This is a finding also when the lab passes. "
                "If the positive test or the negative test does not give the result that is described, record that too." % product)
    return "If the positive test or the negative test does not give the result that is described, this is a finding."


def rule_texts(lab, row, info, product, volume, chapter, srg_rule, srg_label):
    """The discussion, the check text, and the fix text of one rule."""
    parts, where = lab["parts"], "Lab %s of Volume %s, Chapter %s: %s." % (lab["id"], volume, chapter, lab["title"])
    discussion = [where]
    if parts.get("Goal"):
        discussion.append("Goal of the lab: %s" % parts["Goal"])
    if info["align"]:
        discussion.append("Alignment in the crosswalk: %s." % info["align"])
    elif info["gap_lab"]:
        discussion.append("The lab is a gap lab: %s cannot meet this requirement." % product)
    if srg_rule and srg_rule["fields"].get("Vuln_Discuss"):
        discussion.append("Discussion of the requirement in the %s:\n%s" % (srg_label, srg_rule["fields"]["Vuln_Discuss"]))
    check = [where]
    for name in ("Uses", "Positive test", "Negative test", "Evidence"):
        if parts.get(name):
            check.append("%s: %s" % (name, parts[name]))
    check.append(verdict(info["kind"], product, lab))
    fix = [where]
    if parts.get("Configure"):
        fix.append("Configure:\n%s" % parts["Configure"])
    if info["kind"] in (mk.GAP, mk.NOT_APPLICABLE):
        fix.append("%s has no setting that meets this requirement. The steps above set up what the lab tests." % product)
    return "\n\n".join(discussion), "\n\n".join(check), "\n\n".join(fix)


# ------------------------------------------------------------------ the benchmark file

def stig_area(srg):
    """The short name of an SRG in a STIG ID, as DISA writes it (CISC-L2, CISC-ND, CISC-RT): L2S is L2, NDM is ND."""
    area = srg.split("-")[3]
    return {"L2S": "L2"}.get(area, area[:2])


def legacy_ids(srg_rule):
    """The legacy identifiers of a rule: the Vuln ID and Rule ID of the rule of DISA that it comes from, without the
    revision, in the form that DISA gives legacy identifiers (SV-110269, V-101165)."""
    if not srg_rule:
        return []
    rule_id = re.sub(r"r\d+_rule$", "", srg_rule["fields"]["Rule_ID"])
    return [x for x in (rule_id, srg_rule["fields"]["Vuln_Num"]) if x]


def tag(name, value="", **attributes):
    text = "".join(' %s="%s"' % (key.replace("__", ":").replace("_", "-"), mk.xml_text(str(val)).replace('"', "&quot;")) for key, val in attributes.items())
    return "<%s%s>%s</%s>" % (name, text, mk.xml_text(value), name)


def benchmark_text(bench):
    """The text of one benchmark, in the layout of a benchmark of DISA (XCCDF 1.1.4)."""
    out = ['<?xml version="1.0" encoding="utf-8"?><?xml-stylesheet type=\'text/xsl\' href=\'STIG_unclass.xsl\'?>',
           "<!--Made by make-xccdf.py, a lab script of the Enterprise Infrastructure Encyclopedia. Not a STIG, and not reviewed by DISA.-->",
           '<Benchmark xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
           'xmlns:cpe="http://cpe.mitre.org/language/2.0" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:dsig="http://www.w3.org/2000/09/xmldsig#" '
           'xsi:schemaLocation="http://checklists.nist.gov/xccdf/1.1 http://nvd.nist.gov/schema/xccdf-1.1.4.xsd http://cpe.mitre.org/dictionary/2.0 '
           'http://cpe.mitre.org/files/cpe-dictionary_2.1.xsd" id="%s" xml:lang="en" xmlns="%s">' % (mk.xml_text(bench["id"]), mk.XCCDF),
           tag("status", "draft", date=bench["date"].isoformat()), tag("title", bench["title"]), tag("description", bench["description"]),
           '<notice id="terms-of-use" xml:lang="en"></notice><front-matter xml:lang="en"></front-matter><rear-matter xml:lang="en"></rear-matter>',
           "<reference href=\"%s\">%s%s</reference>" % (HOME, tag("dc:publisher", PUBLISHER), tag("dc:source", bench["source"])),
           tag("plain-text", "Release: %d Benchmark Date: %02d %s %d" % (bench["release"], bench["date"].day, MONTHS[bench["date"].month - 1], bench["date"].year), id="release-info"),
           tag("plain-text", "make-xccdf.py", id="generator"), tag("plain-text", "1.10.0", id="conventionsVersion"), tag("version", "1")]
    for ident, title in PROFILES:
        out.append('<Profile id="%s">%s%s%s</Profile>' % (ident, tag("title", title), tag("description", "<ProfileDescription></ProfileDescription>"),
                                                          "".join('<select idref="%s" selected="true" />' % rule["group"] for rule in bench["rules"])))
    for rule in bench["rules"]:
        parts = dict((name, "") for name in DESCRIPTION_ORDER)
        parts.update(VulnDiscussion=rule["discussion"], Documentable="false")
        description = "".join("<%s>%s</%s>" % (name, mk.xml_text(parts[name]), name) for name in DESCRIPTION_ORDER)
        key = rule["group"][2:]
        out.append('<Group id="%s">%s%s<Rule id="S%sr%d_rule" weight="10.0" severity="%s">%s%s%s<reference>%s%s%s%s%s</reference>%s%s<fix id="F-%s_fix" />'
                   '<check system="C-%s_chk"><check-content-ref href="%s" name="M" />%s</check></Rule></Group>' % (
                       rule["group"], tag("title", rule["srg"]), tag("description", "<GroupDescription></GroupDescription>"),
                       rule["group"], bench["release"], rule["severity"], tag("version", rule["stig_id"]), tag("title", rule["title"]),
                       tag("description", description), tag("dc:title", "Lab target %s" % bench["product"]), tag("dc:publisher", PUBLISHER),
                       tag("dc:type", "Lab target"), tag("dc:subject", bench["product"]), tag("dc:identifier", "0"),
                       "".join(tag("ident", x, system="http://cyber.mil/legacy") for x in rule["legacy"])
                       + "".join(tag("ident", cci, system="http://cyber.mil/cci") for cci in rule["cci"]),
                       tag("fixtext", rule["fix"], fixref="F-%s_fix" % key), key, key, mk.xml_text(bench["id"] + ".xml"), tag("check-content", rule["check"])))
    out.append("</Benchmark>")
    return "".join(out[:3]) + "".join(out[3:]) + "\n"


def benchmark_problems(text, count):
    """What in a benchmark differs from the layout of a benchmark of DISA. An empty list means nothing."""
    try:
        root = ET.fromstring(text.encode("utf-8"))
    except ET.ParseError as err:
        return ["it is not well-formed XML: %s" % err]
    local = lambda node: node.tag.split("}")[-1]
    if root.tag != "{%s}Benchmark" % mk.XCCDF:
        return ["the root is not a Benchmark of XCCDF 1.1"]
    problems, names = [], [local(c) for c in root]
    head = ["status", "title", "description", "notice", "front-matter", "rear-matter", "reference", "plain-text", "plain-text", "plain-text", "version"]
    if names != head + ["Profile"] * len(PROFILES) + ["Group"] * count:
        problems.append("the parts of the benchmark are missing or out of order")
    groups = [g.get("id") for g in root if local(g) == "Group"]
    if len(set(groups)) != len(groups):
        problems.append("two groups share an identifier")
    for profile in (p for p in root if local(p) == "Profile"):
        if [s.get("idref") for s in profile if local(s) == "select"] != groups:
            problems.append("profile %s does not select every group" % profile.get("id"))
    seen = set()
    for group in (g for g in root if local(g) == "Group"):
        rule = group.find("{%s}Rule" % mk.XCCDF)
        if [local(c) for c in group] != GROUP_ORDER:
            problems.append("group %s: its parts are missing or out of order" % group.get("id"))
            continue
        order = [n for n in [local(c) for c in rule] if n != "ident"]
        if order != [n for n in RULE_ORDER if n != "ident"] or rule.get("severity") not in SEVERITY.values() or rule.get("id") in seen:
            problems.append("group %s: the parts of its rule are missing or out of order, or its severity or identifier is wrong" % group.get("id"))
        seen.add(rule.get("id"))
        for name in ("version", "title", "fixtext", "check/{%s}check-content" % mk.XCCDF):
            if not (rule.findtext("{%s}%s" % (mk.XCCDF, name)) or "").strip():
                problems.append("group %s: its rule has no %s" % (group.get("id"), name.split("}")[-1]))
    return problems


# ------------------------------------------------------------------ the run

def build(catalog_path, walkthroughs, disa, release, date):
    """One benchmark for each lab chapter that has requirement rows. Returns the benchmarks and the notes of the run."""
    with io.open(catalog_path, "r", encoding="utf-8") as fh:
        catalog = json.load(fh)
    chapters, missing = mk.chapter_files(catalog_path, walkthroughs)
    paths = iter(chapters)
    names = mk.lab_benchmarks(catalog_path)
    found, notes = [], []
    for entry in catalog.get("sets", []):
        for chapter in entry.get("chapters", []):
            if (chapter.get("short") or chapter.get("file")) in missing:
                continue
            prefix, path = next(paths)
            heading, labs = read_labs(prefix, path)
            if not any(lab["rows"] for lab in labs):
                continue
            known = mk.read_requirements([(prefix, path)])
            ident = next(k for k, v in names.items() if v == mk.lab_scope(entry, chapter))
            number = re.match(r"\d+", chapter.get("file", "0")).group(0)
            found.append({"id": ident, "product": entry["name"], "srg": srg_name(heading), "volume": entry.get("roman", ""), "chapter": number,
                          "code": (prefix or ("fsw" if entry.get("switches") else entry["id"][:3])).upper(), "labs": labs, "known": known, "release": release, "date": date})
    if missing:
        notes.append("These lab chapters were not found: %s. Name their folder with --walkthroughs." % ", ".join(missing))
    wanted = set(row["srg"] for bench in found for lab in bench["labs"] for row in lab["rows"])
    srg_rules = {}
    for srg in (mk.find_benchmarks(disa, wanted) if disa else []):
        for rule in srg["rules"]:
            if rule["fields"]["Rule_Ver"] == rule["srg"]:  # an SRG rule, not a STIG rule
                srg_rules.setdefault(rule["srg"], (rule, "%s, Version %s, %s" % (srg["title"], srg["version"], srg["release"])))
    # A requirement that no SRG given holds, such as one that an SRG has dropped, takes its CCI numbers from a STIG
    # of DISA that still has it (given with --disa), as STIG Viewer would show them.
    rest = wanted - set(srg_rules)
    for stig in (mk.find_benchmarks(disa, rest) if disa and rest else []):
        for rule in stig["rules"]:
            if rule["srg"] in rest:
                srg_rules.setdefault(rule["srg"], (rule, "%s, Version %s, %s" % (stig["title"], stig["version"], stig["release"])))
    for bench in found:
        bench["title"] = "%s %s Lab Benchmark (not a DISA STIG)" % (bench["product"], bench["srg"])
        bench["source"] = "Volume %s, Chapter %s" % (bench["volume"], bench["chapter"])
        used = sorted(set(srg_rules[row["srg"]][1] for lab in bench["labs"] for row in lab["rows"] if row["srg"] in srg_rules))
        bench["description"] = ("This benchmark is the work of the Enterprise Infrastructure Encyclopedia. It is not a Security Technical Implementation Guide, "
                                "and DISA has not reviewed it. DISA publishes no STIG for %s. Each rule is a requirement of the %s, with the steps of the lab of "
                                "%s that tests it on %s as its check text and its fix text.%s" % (
                                    bench["product"], bench["srg"], bench["source"], bench["product"],
                                    " The CCI numbers and the discussion of each requirement come from: %s." % "; ".join(used) if used else ""))
        bench["rules"], outside = [], []
        for lab in bench["labs"]:
            for row in lab["rows"]:
                info = bench["known"][(lab["id"], row["srg"])]
                srg_rule, label = srg_rules.get(row["srg"], (None, ""))
                if disa and not srg_rule:
                    outside.append(row["srg"])
                discussion, check, fix = rule_texts(lab, row, info, bench["product"], bench["volume"], bench["chapter"], srg_rule, label)
                bench["rules"].append({"srg": row["srg"], "group": "V-%s-%s" % (bench["code"], row["srg"][4:]), "severity": SEVERITY[row["cat"]],
                                       "title": row["requirement"], "discussion": discussion, "check": check, "fix": fix,
                                       "cci": list(srg_rule["cci"]) if srg_rule else [],
                                       "legacy": legacy_ids(srg_rule), "kind": info["kind"], "lab": lab["id"]})
        # The STIG ID of each rule, as DISA numbers them: product, SRG, and a number by tens in the order of the SRG IDs.
        order = sorted(set(r["srg"] for r in bench["rules"]), key=lambda s: [int(n) if n.isdigit() else n for n in re.split(r"(\d+)", s)])
        for rule in bench["rules"]:
            rule["stig_id"] = "%s-%s-%06d" % (bench["code"], stig_area(rule["srg"]), 10 * (order.index(rule["srg"]) + 1))
        if outside:
            notes.append("%s: %d requirement(s) are in no benchmark of DISA that was given, so their rules have no CCI number: %s" % (bench["id"], len(outside), ", ".join(outside)))
    return found, notes


def write_benchmarks(benchmarks, out):
    os.makedirs(out, exist_ok=True)
    lines = []
    for bench in benchmarks:
        text = benchmark_text(bench)
        problems = benchmark_problems(text, len(bench["rules"]))
        if problems:
            raise Problem("The benchmark %s does not follow its layout: %s" % (bench["id"], "; ".join(problems[:3])))
        name = "%s_V1R%d_Manual-xccdf.xml" % (bench["id"], bench["release"])
        with io.open(os.path.join(out, name), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        count = dict((s, sum(1 for r in bench["rules"] if r["severity"] == s)) for s in ("high", "medium", "low"))
        lines.append("%s: %d rules (CAT I %d, CAT II %d, CAT III %d), %d with CCI numbers, %d from gap labs" % (
            name, len(bench["rules"]), count["high"], count["medium"], count["low"], sum(1 for r in bench["rules"] if r["cci"]),
            sum(1 for r in bench["rules"] if r["kind"] in (mk.GAP, mk.NOT_APPLICABLE))))
    return lines


def selftest():
    """Build a benchmark from a small chapter, read it back, and write a checklist from it."""
    import tempfile
    checks, failed = [0], []

    def ok(cond, text):
        checks[0] += 1
        if not cond:
            failed.append(text)

    table = ["| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |", "| --- | --- | --- | --- | --- |"]
    lab = lambda number, title, rows: ["### Lab %s — %s" % (number, title), "", "**Goal.** Show that `x < 5` & more.", ""] + table + rows + [
        "", "**Uses.** `sw-1`.", "", "**Configure.**", "", "1. Set **it**.", "", "   ```text", "   config a", "       set b <PORT>", "   end", "   ```", "",
        "**Positive test.** It works.", "", "**Negative test.** It refuses.", "", "**Evidence.** `show a`.", "", "**Return to baseline.** Restore.", ""]
    chapter = "\n".join(["# Chapter 04: Test Device SRG Requirement Labs", "", "## Hands-On Lab", ""]
                        + lab("4.1", "A requirement lab", ["| `SRG-NET-000001-TST-000001` | I | Meet it | Same requirement | p1 |", "| `SRG-NET-000002-TST-000002` | III | Meet part | Partial | p2 |"])
                        + lab("4.2", "Gaps: two things", ["| `SRG-NET-000003-TST-000003` | II | Cannot meet it | Not supported | p3 |", "| `SRG-NET-000004-TST-000004` | II | Nothing there | Not applicable | p4 |"])
                        + ["## Summary", "", "**Goal.** Not a part of a lab."])
    other = chapter.replace("Chapter 04", "Chapter 03").replace("### Lab 4.", "### Lab 3.")
    empty = "# Chapter 08: Console\n\n### Lab 8.1 — No rows\n\n**Goal.** None.\n"
    catalog = {"sets": [{"id": "testswitch", "name": "TestSwitch", "roman": "I", "prefix": "", "volume": "v1", "chapters": [
                   {"file": "04-test-labs.md", "short": "04-test.md", "name": "Test device labs"}, {"file": "08-console.md", "short": "08-console.md", "name": "Console labs"}]},
               {"id": "testlog", "name": "TestLog", "roman": "II", "prefix": "tlg", "volume": "v2", "chapters": [{"file": "03-test-labs.md", "short": "tlg-03-test.md", "name": "Test device labs"}]}]}
    mk.QUIET[0] = True
    with tempfile.TemporaryDirectory() as folder:
        os.makedirs(os.path.join(folder, "common"))
        os.makedirs(os.path.join(folder, "walkthroughs"))
        path = os.path.join(folder, "common", "lab-catalog.json")
        with io.open(path, "w", encoding="utf-8") as fh:
            json.dump(catalog, fh)
        for name, text in (("04-test.md", chapter), ("08-console.md", empty), ("tlg-03-test.md", other)):
            with io.open(os.path.join(folder, "walkthroughs", name), "w", encoding="utf-8") as fh:
                fh.write(text)
        srg = ('<?xml version="1.0"?><Benchmark xmlns="%s" id="Test_SRG"><title>Test Security Requirements Guide</title><plain-text id="release-info">Release: 2 Benchmark Date: 01 Jan 2026</plain-text>'
               '<version>1</version><Group id="V-1"><title>SRG-NET-000001</title><Rule id="SV-1r1_rule" severity="medium"><version>SRG-NET-000001-TST-000001</version><title>t</title>'
               '<description>&lt;VulnDiscussion&gt;Why it matters.&lt;/VulnDiscussion&gt;</description><ident system="http://cyber.mil/cci">CCI-000015</ident></Rule></Group></Benchmark>' % mk.XCCDF)
        disa = os.path.join(folder, "disa")
        os.makedirs(disa)
        with io.open(os.path.join(disa, "U_Test_SRG_V1R2_Manual-xccdf.xml"), "w", encoding="utf-8") as fh:
            fh.write(srg)
        # A STIG that still holds a requirement the SRG does not: its group title is the SRG ID.
        stig = ('<?xml version="1.0"?><Benchmark xmlns="%s" id="Test_Switch_STIG"><title>Test Switch STIG</title><plain-text id="release-info">Release: 1 Benchmark Date: 01 Jan 2026</plain-text>'
                '<version>1</version><Group id="V-2"><title>SRG-NET-000002-TST-000002</title><Rule id="SV-2r4_rule" severity="medium"><version>TEST-SW-000010</version><title>t</title>'
                '<description>&lt;VulnDiscussion&gt;Why the STIG cares.&lt;/VulnDiscussion&gt;</description><ident system="http://cyber.mil/cci">CCI-000002</ident></Rule></Group></Benchmark>' % mk.XCCDF)
        with io.open(os.path.join(disa, "U_Test_Switch_STIG_V1R1_Manual-xccdf.xml"), "w", encoding="utf-8") as fh:
            fh.write(stig)
        date = datetime.date(2026, 1, 2)
        benchmarks, notes = build(path, None, [disa], 3, date)
        ok([b["id"] for b in benchmarks] == ["EIE_TestSwitch_Test_device_labs", "EIE_TestLog_Test_device_labs"], "one benchmark for each chapter with requirement rows, and none for a chapter without: %s" % [b["id"] for b in benchmarks])
        out = os.path.join(folder, "out")
        lines = write_benchmarks(benchmarks, out)
        names = sorted(os.listdir(out))
        ok(names == ["EIE_TestLog_Test_device_labs_V1R3_Manual-xccdf.xml", "EIE_TestSwitch_Test_device_labs_V1R3_Manual-xccdf.xml"], "a benchmark file is named after its lab set, its chapter, and its release: %s" % names)
        with io.open(os.path.join(out, names[1]), encoding="utf-8") as fh:
            text = fh.read()
        ok(benchmark_problems(text, 4) == [], "the benchmark has the layout of a benchmark of DISA: %s" % benchmark_problems(text, 4)[:2])
        back = mk.parse_benchmark(text.encode("utf-8"), names[1])
        ok(back is not None and back["id"] == "EIE_TestSwitch_Test_device_labs" and back["version"] == "1" and back["release"] == "Release: 3 Benchmark Date: 02 Jan 2026"
           and back["title"] == "TestSwitch Test Device SRG Lab Benchmark (not a DISA STIG)" and "not a Security Technical Implementation Guide" in back["description"],
           "make-ckl.py reads the benchmark, and its title and description say that it is no STIG")
        rules = dict((r["srg"], r) for r in back["rules"]) if back else {}
        one, part, gap, na = (rules.get("SRG-NET-00000%d-TST-00000%d" % (i, i)) for i in (1, 2, 3, 4))
        ok(len(rules) == 4 and one["fields"]["Severity"] == "high" and part["fields"]["Severity"] == "low" and gap["fields"]["Severity"] == "medium", "a rule for each requirement row, with the severity of its CAT")
        ok(one["fields"]["Vuln_Num"] == "V-TES-NET-000001-TST-000001" and one["fields"]["Rule_ID"] == "SV-TES-NET-000001-TST-000001r3_rule" and one["fields"]["Group_Title"] == "SRG-NET-000001-TST-000001"
           and one["fields"]["Rule_Title"] == "Meet it", "the identifiers of a rule come from its SRG ID, and its title from the requirement cell")
        ok([r["fields"]["Rule_Ver"] for r in (one, part, gap, na)] == ["TES-TS-000010", "TES-TS-000020", "TES-TS-000030", "TES-TS-000040"],
           "each rule has a STIG ID, numbered by tens in the order of the SRG IDs: %s" % [r["fields"]["Rule_Ver"] for r in (one, part, gap, na)])
        ok(one["legacy"] == ["SV-1", "V-1"] and part["legacy"] == ["SV-2", "V-2"] and gap["legacy"] == [] and '<reference href="%s">' % HOME in text,
           "a rule's legacy identifiers are the Rule ID and Vuln ID of its SRG rule, and the benchmark links to its publisher: %s" % one["legacy"])
        ok("Show that x < 5 & more." in one["fields"]["Vuln_Discuss"] and "Lab 4.1 of Volume I, Chapter 04: A requirement lab." in one["fields"]["Vuln_Discuss"]
           and "Alignment in the crosswalk: Partial." in part["fields"]["Vuln_Discuss"], "the discussion holds the goal of the lab without its marks, and the alignment")
        ok(one["cci"] == ["CCI-000015"] and "Why it matters." in one["fields"]["Vuln_Discuss"] and part["cci"] == ["CCI-000002"] and gap["cci"] == []
           and any("no CCI number" in n and "000003" in n and "000002" not in n for n in notes),
           "a rule takes the CCI numbers and the discussion of its SRG rule, or of a STIG rule when no SRG has it, and a rule without one is named")
        ok("Positive test: It works." in one["fields"]["Check_Content"] and "Negative test: It refuses." in one["fields"]["Check_Content"] and "Evidence: show a." in one["fields"]["Check_Content"]
           and "Uses: sw-1." in one["fields"]["Check_Content"] and "Return to baseline" not in one["fields"]["Check_Content"], "the check text holds the tests and the evidence of the lab")
        ok("1. Set it.\n\n       config a\n           set b <PORT>\n       end" in one["fields"]["Fix_Text"], "the fix text holds the steps of the lab, and a code block keeps its lines: %r" % one["fields"]["Fix_Text"][-80:])
        ok(one["fields"]["Check_Content"].endswith("this is a finding.") and "meets only part" in part["fields"]["Check_Content"] and "cannot meet this requirement" in gap["fields"]["Check_Content"]
           and "the requirement is not applicable" in na["fields"]["Check_Content"] and "has no setting that meets" in gap["fields"]["Fix_Text"], "the check text says what a pass means for each kind of requirement")
        ok("Not a part of a lab" not in text, "text after the last lab of a chapter is not taken")
        ok(benchmark_problems(text.replace("<version>1</version>", "", 1), 4) != [] and benchmark_problems(text.replace('severity="high"', 'severity="top"', 1), 4) != [] and benchmark_problems("<a", 4) != [],
           "the check of the layout finds a missing part and a wrong severity")
        write_benchmarks(build(path, None, [disa], 3, date)[0], os.path.join(folder, "again"))
        with io.open(os.path.join(folder, "again", names[1]), encoding="utf-8") as fh:
            ok(fh.read() == text, "the same input gives the same file")
        plain_run, plain_notes = build(path, None, None, 1, date)
        ok(all(not r["cci"] for b in plain_run for r in b["rules"]) and not plain_notes, "without the files of DISA the rules have no CCI number, and the run says nothing about it")
        # A checklist from these benchmarks: a lab set gets the benchmark of its own chapter, and no other.
        head = "SRG ID,CAT,Requirement,Lab,Lab title,Tested on,Switch model,FortiSwitchOS,Planned,Result,Result comes from,Date,Evidence,Note"
        body = ["SRG-NET-000001-TST-000001,I,Meet it,4.1,A requirement lab,Access switch,FS-A,7.6.7,yes,pass,lab steps,2026-01-02,,",
                "SRG-NET-000003-TST-000003,II,Cannot meet it,4.2,Gaps: two things,Access switch,FS-A,7.6.7,yes,pass,lab steps,2026-01-02,,",
                "SRG-NET-000001-TST-000001,I,Meet it,tlg-3.1,A requirement lab,tlg-1,,,yes,fail,lab steps,2026-01-02,,"]
        results = os.path.join(folder, "results.csv")
        with io.open(results, "w", encoding="utf-8-sig", newline="") as fh:
            fh.write("\r\n".join([head] + body) + "\r\n")
        rows = mk.read_results(results)
        chapters, _ = mk.chapter_files(path, None)
        found = mk.find_benchmarks([out], set(row["SRG ID"] for row in rows))
        lists = os.path.join(folder, "lists")
        files, _, written = mk.write_checklists(rows, mk.read_requirements(chapters), found, mk.find_devices(rows, None, None), lists, "", mk.FORMATS["both"], mk.lab_benchmarks(path))
        made = sorted(os.listdir(lists))
        ok(written == 4 and made == ["access-switch_EIE_TestSwitch_Test_device_labs_V1R3.ckl", "access-switch_EIE_TestSwitch_Test_device_labs_V1R3.cklb",
                                     "tlg-1_EIE_TestLog_Test_device_labs_V1R3.ckl", "tlg-1_EIE_TestLog_Test_device_labs_V1R3.cklb"],
           "a device gets a checklist from the benchmark of its own lab set only: %s" % made)
        if written == 4:
            with io.open(os.path.join(lists, made[1]), encoding="utf-8") as fh:
                doc = json.loads(fh.read())
            status = dict((r["group_tree"][0]["title"], r["status"]) for r in doc["stigs"][0]["rules"])
            ok(status == {"SRG-NET-000001-TST-000001": "not_a_finding", "SRG-NET-000002-TST-000002": "not_reviewed", "SRG-NET-000003-TST-000003": "open", "SRG-NET-000004-TST-000004": "not_reviewed"},
               "the statuses of a checklist from a lab benchmark are those of the lab results: %s" % status)
            with io.open(os.path.join(lists, made[3]), encoding="utf-8") as fh:
                ok(json.loads(fh.read())["stigs"][0]["rules"][0]["status"] == "open", "the other lab set has its own result for the same SRG ID")
    mk.QUIET[0] = False
    if failed:
        for text in failed:
            print("make-xccdf.py selftest: FAILED: %s" % text, file=sys.stderr)
        return 1
    print("make-xccdf.py selftest: OK (%d checks)" % checks[0])
    return 0


def main(argv):
    parser = argparse.ArgumentParser(description="Write XCCDF benchmarks for the lab products from the SRG requirement labs. They are not STIGs.")
    parser.add_argument("--disa", nargs="+", help="where the SRG files of DISA are, for the CCI numbers and the discussions: a folder, an SRG zip, the library zip, or an xccdf file")
    parser.add_argument("--walkthroughs", help="the folder with the lab chapters under their short names (default: beside this script, or the volumes of the repository)")
    parser.add_argument("--catalog", default=os.path.join(HERE, "lab-catalog.json"), help="the lab catalog (default: lab-catalog.json beside this script)")
    parser.add_argument("--release", type=int, default=1, help="the release number of the benchmarks (default: 1)")
    parser.add_argument("--date", help="the benchmark date as YYYY-MM-DD (default: today)")
    parser.add_argument("--out", default="benchmarks", help="the folder for the benchmarks (default: benchmarks)")
    parser.add_argument("--selftest", action="store_true", help="check the script with a small chapter that it carries, and stop")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()
    try:
        date = datetime.datetime.strptime(args.date, "%Y-%m-%d").date() if args.date else datetime.date.today()
        if args.release < 1:
            raise Problem("--release has to be 1 or more")
        benchmarks, notes = build(args.catalog, args.walkthroughs, args.disa, args.release, date)
        if not benchmarks:
            raise Problem("No lab chapter with requirement rows was found. Name the folder of the chapters with --walkthroughs")
        lines = write_benchmarks(benchmarks, args.out)
    except (Problem, OSError, ValueError) as err:
        print("make-xccdf.py: %s" % err, file=sys.stderr)
        return 1
    print("%d benchmark(s) written to %s:" % (len(lines), os.path.abspath(args.out)))
    for line in lines:
        print("  " + line)
    for note in notes:
        print("\n" + note)
    if not args.disa:
        print("\nThe rules have no CCI numbers. Give the SRG files of DISA with --disa to add them.")
    print("\nThese benchmarks are not STIGs, and DISA has not reviewed them.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

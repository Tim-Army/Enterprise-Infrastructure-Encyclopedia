#!/usr/bin/env python3
"""Lay out the rules of a lab benchmark as STIG checklist items, the way STIG Viewer shows a STIG.

    python make-stig-doc.py --benchmarks benchmarks --cci U_CCI_List.zip [--out benchmarks] [--chapters <volumes folder>]

For each benchmark (an *-xccdf.xml file that make-xccdf.py wrote) this script writes two files
beside it, a Markdown file and an HTML file with the same name. Each one opens with the title of
the benchmark and its version, release, and date, and then lays out every rule as an item:

    Group ID, Rule ID, STIG ID, SRG ID, Severity, Legacy IDs, Classification,
    Rule Title, Discussion, Check Text, Fix Text, and each CCI with its definition
    and the NIST SP 800-53 controls it maps to.

The CCI definitions and their NIST references are not in a benchmark. STIG Viewer reads them
from the CCI list of DISA, and so does this script: give U_CCI_List.zip, or the U_CCI_List.xml in
it, with --cci. This script does not download it. Without --cci an item lists its CCI numbers only.

With --chapters, the script also writes a "Checklist Items" section into each lab chapter that a
benchmark comes from, after the "Lab Verification" section. There an item gives the fields, the
discussion of DISA, the CCIs, and links to the parts of its lab for the check text and the fix text,
because the lab is in the same chapter. The section sits between two comment lines, and a new run
replaces it. Run make-xccdf.py again first, so the items match the labs.

These items come from benchmarks of the Enterprise Infrastructure Encyclopedia. They are not
STIGs, and DISA has not reviewed them. Each file says so.

It reads the readers of make-ckl.py, which has to be beside this script.

Python 3.8 or later, with no other package.
"""
import argparse
import glob
import html
import importlib.util
import io
import os
import re
import sys
import xml.etree.ElementTree as ET
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
CCI_NS = "{http://iase.disa.mil/cci}"
SEVERITY = {"high": "CAT I", "medium": "CAT II", "low": "CAT III"}
BEGIN = "<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->"
END = "<!-- end of checklist-items -->"
NOTICE = ("These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, "
          "and DISA has not reviewed them.")


class Problem(Exception):
    pass


def load_reader():
    path = os.path.join(HERE, "make-ckl.py")
    if not os.path.isfile(path):
        raise SystemExit("make-stig-doc.py: make-ckl.py has to be beside this script")
    spec = importlib.util.spec_from_file_location("make_ckl", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


mk = load_reader()


# ------------------------------------------------------------------ the CCI list of DISA

def read_cci(path):
    """The CCI list of DISA: for each CCI, its definition and its references ("NIST SP 800-53 :: IA-3")."""
    if not path:
        return {}
    if os.path.isdir(path):
        found = glob.glob(os.path.join(path, "**", "U_CCI_List.*"), recursive=True)
        found = [p for p in found if p.lower().endswith((".xml", ".zip"))]
        if not found:
            raise Problem("no U_CCI_List.xml or U_CCI_List.zip in %s" % path)
        path = sorted(found, key=lambda p: not p.lower().endswith(".xml"))[0]
    if path.lower().endswith(".zip"):
        with zipfile.ZipFile(path) as z:
            name = next((n for n in z.namelist() if n.lower().endswith(".xml") and "cci" in n.lower()), None)
            if not name:
                raise Problem("%s holds no CCI list" % path)
            data = z.read(name)
    else:
        with open(path, "rb") as fh:
            data = fh.read()
    root = ET.fromstring(data)
    out = {}
    for item in root.iter(CCI_NS + "cci_item"):
        refs = ["%s :: %s" % (r.get("title", ""), r.get("index", "")) for r in item.iter(CCI_NS + "reference")]
        out[item.get("id")] = ((item.findtext(CCI_NS + "definition") or "").strip(), refs)
    if not out:
        raise Problem("%s holds no CCI items" % path)
    return out


# ------------------------------------------------------------------ the items of a benchmark

def read_items(path):
    with open(path, "rb") as fh:
        bench = mk.parse_benchmark(fh.read(), path)
    if not bench:
        raise Problem("%s is not a benchmark" % path)
    m = re.search(r"Release:\s*(\d+)\s+Benchmark Date:\s*(.+)$", bench["release"])
    bench["header"] = "Version: %s Release: %s Benchmark Date: %s" % (bench["version"], m.group(1), m.group(2).strip()) if m else bench["release"]
    for rule in bench["rules"]:
        f = rule["fields"]
        discussion = f.get("Vuln_Discuss", "")
        # A lab set with a prefix numbers its labs fmg-2.1; the chapter heading says Lab 2.1.
        lab = re.match(r"Lab (?:[a-z]+-)?(\S+) of Volume (\S+), Chapter (\d+): (.+?)\.\n", discussion + "\n")
        rule["lab"] = {"number": lab.group(1), "title": lab.group(4)} if lab else None
        own = re.search(r"Discussion of the requirement in the [^\n]*:\n(.*)$", discussion, re.S)
        rule["disa_discussion"] = own.group(1).strip() if own else ""
    return bench


def lab_anchor(number, title):
    """The anchor that the book's Markdown gives the heading "### Lab 4.2 — Title"."""
    text = ("lab %s — %s" % (number, title)).lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def rule_id(rule):
    return re.sub(r"_rule$", "", rule["fields"]["Rule_ID"])


def field_rows(rule):
    f = rule["fields"]
    return [("Group ID", f["Vuln_Num"]), ("Rule ID", rule_id(rule)), ("STIG ID", f["Rule_Ver"]), ("SRG ID", rule["srg"]),
            ("Severity", SEVERITY.get(f["Severity"], f["Severity"])), ("Legacy IDs", ", ".join(rule["legacy"]) or "None"),
            ("Classification", "Unclassified")]


# ------------------------------------------------------------------ Markdown

def md_cci(rule, cci):
    out = []
    for number in rule["cci"]:
        definition, refs = cci.get(number, ("", []))
        out.append("**%s**%s" % (number, ": " + definition if definition else ""))
        out.append("")
        out += ["- %s" % r for r in refs] + ([""] if refs else [])
    return out or ["No CCI number.", ""]


def md_text(text):
    """Text of DISA as Markdown lines: no trailing spaces, and a blank line around each list."""
    out, was_item = [], False
    for line in text.split("\n"):
        line = line.rstrip()
        if not line and (not out or not out[-1]):
            continue
        item = bool(re.match(r"\s*([-*]|\d+[.)]) ", line))
        if out and out[-1] and line and item != was_item:
            out.append("")
        out.append(line)
        if line:
            was_item = item
    while out and not out[-1]:
        out.pop()
    return out


def fence(text):
    return ["```text"] + text.replace("```", "'''").split("\n") + ["```", ""]


def md_item(rule, cci, level, chapter=False):
    f = rule["fields"]
    out = ["%s %s — %s" % ("#" * level, f["Rule_Ver"], rule["srg"]), "", "| Field | Value |", "| --- | --- |"]
    out += ["| %s | %s |" % (k, v.replace("|", "\\|")) for k, v in field_rows(rule)] + [""]
    out += ["**Rule Title:** %s" % f["Rule_Title"], ""]
    if chapter:
        lab = rule["lab"]
        link = "[Lab %s](#%s)" % (lab["number"], lab_anchor(lab["number"], lab["title"])) if lab else "its lab"
        out += ["**Discussion:**", ""] + (md_text(rule["disa_discussion"]) or ["None."]) + [""]
        out += ["**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of %s. If the positive test or the "
                "negative test does not give the result that is described, this is a finding." % link, ""]
        out += ["**Fix Text:** *Configure* of %s." % link, ""]
    else:
        out += ["**Discussion:**", ""] + md_text(f.get("Vuln_Discuss", "")) + [""]
        out += ["**Check Text:**", ""] + fence(f["Check_Content"])
        out += ["**Fix Text:**", ""] + fence(f["Fix_Text"])
    out += ["**CCIs:**", ""] + md_cci(rule, cci)
    return out


def markdown(bench, cci):
    out = ["# %s" % bench["title"], "", bench["header"], "", NOTICE, ""]
    for rule in bench["rules"]:
        out += md_item(rule, cci, 2)
    return "\n".join(out).rstrip("\n") + "\n"


# ------------------------------------------------------------------ HTML

def page(bench, cci):
    e = html.escape
    out = ["<!DOCTYPE html>", '<html lang="en"><head><meta charset="utf-8"><title>%s</title>' % e(bench["title"]),
           "<style>body{font-family:Arial,sans-serif;max-width:960px;margin:2em auto;padding:0 1em;color:#222}"
           "h1{font-size:1.5em}h2{font-size:1.15em;border-top:2px solid #555;padding-top:1em;margin-top:2.5em}"
           "dl{display:grid;grid-template-columns:11em 1fr;gap:.25em 1em}dt{font-weight:bold}dd{margin:0}"
           "pre{background:#f4f4f4;padding:.8em;white-space:pre-wrap;border:1px solid #ddd}"
           ".label{font-weight:bold;margin-top:1em}.cci{margin-top:.8em}.notice{font-style:italic}</style></head><body>",
           "<h1>%s</h1>" % e(bench["title"]), "<p>%s</p>" % e(bench["header"]), '<p class="notice">%s</p>' % e(NOTICE)]
    for rule in bench["rules"]:
        f = rule["fields"]
        out.append('<h2 id="%s">%s — %s</h2><dl>' % (e(f["Vuln_Num"]), e(f["Rule_Ver"]), e(rule["srg"])))
        out += ["<dt>%s:</dt><dd>%s</dd>" % (e(k), e(v)) for k, v in field_rows(rule)]
        out.append("</dl>")
        out.append('<p class="label">Rule Title:</p><p>%s</p>' % e(f["Rule_Title"]))
        out.append('<p class="label">Discussion:</p>' + "".join("<p>%s</p>" % e(p) for p in f.get("Vuln_Discuss", "").split("\n\n") if p.strip()))
        out.append('<p class="label">Check Text:</p><pre>%s</pre>' % e(f["Check_Content"]))
        out.append('<p class="label">Fix Text:</p><pre>%s</pre>' % e(f["Fix_Text"]))
        for number in rule["cci"] or []:
            definition, refs = cci.get(number, ("", []))
            out.append('<div class="cci"><b>%s</b>%s<ul>%s</ul></div>' % (
                e(number), "<br>" + e(definition) if definition else "", "".join("<li>%s</li>" % e(r) for r in refs)))
        if not rule["cci"]:
            out.append("<p>No CCI number.</p>")
    out.append("</body></html>")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------ the lab chapters

def chapter_of(bench, volumes):
    """The lab chapter that a benchmark comes from, by the source line of the benchmark (Volume CCI, Chapter 04)."""
    m = re.match(r"Volume (\S+), Chapter (\d+)$", bench["source"])
    lab = next((r["lab"] for r in bench["rules"] if r["lab"]), None)
    if not m or not lab:
        return None
    for path in glob.glob(os.path.join(volumes, "*", "chapters", "%s-*.md" % m.group(2))):
        with io.open(path, encoding="utf-8") as fh:
            text = fh.read()
        if "### Lab %s — %s" % (lab["number"], lab["title"]) in text:
            return path
    return None


def chapter_section(bench, cci):
    out = [BEGIN, "", "## Checklist Items", "",
           "Each requirement of this chapter as an item of the benchmark *%s* (%s), laid out as STIG Viewer shows a STIG. "
           "%s The check text and the fix text of an item are the parts of its lab named below; the benchmark and the "
           "files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 "
           "references are those of the CCI list of DISA." % (bench["title"], bench["header"], NOTICE), ""]
    for rule in bench["rules"]:
        out += md_item(rule, cci, 3, chapter=True)
    out += [END, ""]
    return "\n".join(out)


def write_chapter(path, section):
    with io.open(path, encoding="utf-8") as fh:
        text = fh.read()
    if BEGIN in text:
        start, end = text.index(BEGIN), text.index(END) + len(END)
        text = text[:start] + section.rstrip("\n") + text[end:]
    else:
        at = text.find("\n## Summary and Completion Checklist")
        if at < 0:
            raise Problem("%s has no Summary and Completion Checklist section to put the items before" % path)
        text = text[:at + 1] + section + "\n" + text[at + 1:]
    with io.open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


# ------------------------------------------------------------------ the run

def main(argv):
    parser = argparse.ArgumentParser(description="Lay out the rules of the lab benchmarks as STIG checklist items. They are not STIGs.")
    parser.add_argument("--benchmarks", default="benchmarks", help="the folder with the benchmarks of make-xccdf.py, or one benchmark file")
    parser.add_argument("--cci", help="the CCI list of DISA: U_CCI_List.zip, U_CCI_List.xml, or a folder with one")
    parser.add_argument("--out", help="the folder for the Markdown and HTML files (default: beside the benchmarks)")
    parser.add_argument("--chapters", help="the volumes folder of the repository: write the Checklist Items section into each lab chapter")
    parser.add_argument("--only", help="only the benchmarks whose file name contains this text, such as FortiSwitch")
    parser.add_argument("--include-archived", action="store_true", help="also the archived benchmarks (in an EIE_<product>_archive folder), which are left out by default, so that their chapters keep their Checklist Items")
    args = parser.parse_args(argv)
    try:
        cci = read_cci(args.cci)
        files = [args.benchmarks] if os.path.isfile(args.benchmarks) else sorted(glob.glob(os.path.join(args.benchmarks, "**", "*-xccdf.xml"), recursive=True))
        files = [f for f in files if not args.only or args.only in os.path.basename(f)]
        files = [f for f in files if args.include_archived or not any(part.endswith("_archive") for part in os.path.normpath(f).split(os.sep))]
        if not files:
            raise Problem("no benchmark (*-xccdf.xml) in %s" % args.benchmarks)
        if args.out:
            os.makedirs(args.out, exist_ok=True)
        missing = set()
        for path in files:
            bench = read_items(path)
            missing |= set(n for r in bench["rules"] for n in r["cci"] if cci and n not in cci)
            # Beside each benchmark, in its package folder, unless --out names a folder.
            base = os.path.join(args.out or os.path.dirname(path), os.path.basename(path)[:-len("-xccdf.xml")])
            for suffix, text in ((".md", markdown(bench, cci)), (".html", page(bench, cci))):
                with io.open(base + suffix, "w", encoding="utf-8", newline="\n") as fh:
                    fh.write(text)
            line = "%s: %d items, .md and .html" % (os.path.basename(base), len(bench["rules"]))
            if args.chapters:
                chapter = chapter_of(bench, args.chapters)
                if not chapter:
                    raise Problem("the lab chapter of %s was not found under %s" % (os.path.basename(path), args.chapters))
                write_chapter(chapter, chapter_section(bench, cci))
                line += ", and the Checklist Items section of %s" % os.path.relpath(chapter, args.chapters)
            print(line)
        if missing:
            print("These CCI numbers are not in the CCI list given: %s" % ", ".join(sorted(missing)))
        if not cci:
            print("No CCI list was given, so the items show CCI numbers without their definitions. Give U_CCI_List.zip with --cci.")
    except (Problem, OSError, ET.ParseError, zipfile.BadZipFile) as err:
        print("make-stig-doc.py: %s" % err, file=sys.stderr)
        return 1
    print("These items are not STIGs, and DISA has not reviewed them.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

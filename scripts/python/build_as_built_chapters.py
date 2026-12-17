#!/usr/bin/env python3
"""Write Chapter 90, the as-built chapter, for each volume that has none.

Usage: build_as_built_chapters.py [--date YYYY-MM-DD] [--register] VOLUME_SLUG ... | --all

Chapter 90 records how a volume was built: when each part was written, in which
commit, and what changed later. This script writes it from the commit history of
the repository (git log, following the renames of 2026-07-29) and from the files
of the volume as they are now. It states what the record shows and nothing more.

A volume that already has a 90-as-built-*.md file is skipped: such a chapter is
kept by hand from then on. With --register, the script also adds the chapter to
book.yml (and raises chapter_count), to the chapter list of the volume README,
and to the volume INDEX.md.
"""
import argparse
import collections
import datetime
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
NAME = "90-as-built-how-this-volume-was-built.md"
TITLE = "Chapter 90: As-Built — How This Volume Was Built"

# Commits that changed ten or more volumes, in our own words. The commit message
# has the full account: `git show <hash>`.
WIDE = {
    "3df0c7e0": "First pass of chapter content for the first 24 volumes, written by parallel authoring agents; the run stopped at a usage limit, so most volumes were left incomplete",
    "f2548dd8": "Completed the chapters of Volumes III, IV, VII, IX, XII, XVII, XX, XXI, and XXII with their README, INDEX, and GLOSSARY, and continued the others",
    "071121e7": "Completed Volumes II, XVI, XVIII, and XIX, and added the remaining GLOSSARY files",
    "7ea645fa": "Turned prose mentions of chapters and volumes into links, resolved against book.yml",
    "80116c6b": "Linked the external citations of the References sections to their sources",
    "e0899d67": "Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending",
    "c8c05633": "Moved the three reference volumes to the numbers 997, 998, and 999",
    "3a8e0820": "Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml",
    "7a2566ad": "Quoted the echo messages of lab walkthrough commands, so that `->` and parentheses no longer act as shell syntax",
    "6db04b53": "Fixed relative links that a lychee run found broken, and made the validation enforce internal links",
    "6ccbba0f": "Added a Rollback procedure at the end of every lab",
    "7bd82314": "Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it",
    "78bb8e87": "Pointed the labs that build VMs from an ISO or a cloud image to the hypervisor appendix",
    "908c4967": "Replaced British spellings and words with American ones",
    "ebee8c54": "Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom",
}


def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True,
                          encoding="utf-8", check=True).stdout


def load_history():
    """All commits that touched volumes/, newest first, with their file changes."""
    out = git("log", "-M", "--name-status", "--date=short", "--format=@@%H|%ad|%s", "--", "volumes/")
    commits, cur = [], None
    for line in out.splitlines():
        if line.startswith("@@"):
            h, d, s = line[2:].split("|", 2)
            cur = {"hash": h, "date": d, "subject": s, "files": []}
            commits.append(cur)
        elif line.strip() and cur is not None:
            parts = line.split("\t")
            if parts[0][0] in "RC":
                cur["files"].append((parts[0][0], parts[1], parts[2]))
            else:
                cur["files"].append((parts[0][0], None, parts[1]))
    return commits


def vol_of(path):
    m = re.match(r"volumes/(volume-[^/]+)/", path or "")
    return m.group(1) if m else None


def index_history(commits):
    """Map each current volume and each current file to the commits that touched it, following renames."""
    falias = {}  # path at that point in history -> current path
    by_vol = collections.defaultdict(list)
    by_file = collections.defaultdict(list)
    for c in commits:  # newest first
        vols = collections.Counter()
        c["mapped"] = []
        for st, old, new in c["files"]:
            cur = falias.get(new, new)
            c["mapped"].append((st, old, new, cur))
            by_file[cur].append((c, st))
            v = vol_of(cur)
            if v:
                vols[v] += 1
            if st == "R" and old != new:
                falias[old] = cur
        c["vols"] = vols
        for v in vols:
            by_vol[v].append(c)
    return by_vol, by_file


def body(h):
    return git("show", "-s", "--format=%B", h)


def release(subject):
    m = re.search(r"\((v\d+\.\d+\.\d+)\)\s*$", subject)
    return (m.group(1), subject[:m.start()].rstrip()) if m else ("", subject)


def cell(text):
    return text.replace("|", "\\|")


def read_book():
    """Volume entries of book.yml: slug -> {number, title, chapters: [(id, title, path)]}."""
    vols, cur, ch = {}, None, None
    for line in open(os.path.join(ROOT, "book.yml"), encoding="utf-8"):
        m = re.match(r"  - id: (volume-\S+)", line)
        if m:
            cur = {"number": "", "title": "", "slug": "", "chapters": []}
            continue
        if cur is None:
            continue
        for key in ("number", "title", "slug"):
            m = re.match(r"    %s: \"?(.*?)\"?\s*$" % key, line)
            if m:
                cur[key] = m.group(1)
                if key == "slug":
                    vols[cur["slug"]] = cur
        m = re.match(r"      - id: (\S+)", line)
        if m:
            ch = [m.group(1), "", ""]
            cur["chapters"].append(ch)
        m = re.match(r"        title: \"(.*)\"\s*$", line)
        if m and ch:
            ch[1] = m.group(1)
        m = re.match(r"        path: (\S+)", line)
        if m and ch:
            ch[2] = m.group(1)
    return vols


def count_labs(path):
    text = open(path, encoding="utf-8").read()
    # A lab runs from its `### Lab` heading to the next heading of level 2 or 3.
    sections = re.split(r"^(?=### Lab \S|## |### )", text, flags=re.M)
    lab_sections = [s for s in sections if s.startswith("### Lab ")]
    labs = len(lab_sections)
    rollbacks = sum(1 for s in lab_sections if "**Rollback" in s)
    verif = "## Lab Verification" in text
    pending = bool(re.search(r"\*\*Lab verified by:\*\* \*pending\*", text))
    return labs, rollbacks, verif, pending


def plural(n, word, many=None):
    return "%d %s" % (n, word if n == 1 else (many or word + "s"))


def build(slug, book, by_vol, by_file, today):
    vdir = os.path.join(ROOT, "volumes", slug)
    entry = book[slug]
    num, vtitle = entry["number"], entry["title"]
    hist = by_vol[slug]  # newest first
    if not hist:
        raise SystemExit("%s: no history" % slug)
    first_date = hist[-1]["date"]

    # The parts of the volume, as they are now.
    parts = []
    for cid, ctitle, cpath in entry["chapters"]:
        if os.path.basename(cpath) == NAME:
            continue  # this chapter has its own row at the end
        parts.append((ctitle, cpath, os.path.basename(cpath)))
    for extra in ("README.md", "INDEX.md", "GLOSSARY.md"):
        p = "volumes/%s/%s" % (slug, extra)
        if os.path.exists(os.path.join(ROOT, p)):
            parts.append((extra, p, "../" + extra))

    rows = []
    for label, path, link in parts:
        fh = by_file.get(path, [])
        if not fh:
            rows.append("| [%s](%s) | — | — | — | — |" % (cell(label), link))
            continue
        added = fh[-1][0]
        later = [c for c, st in fh[:-1]]
        rel, _ = release(added["subject"])
        rows.append("| [%s](%s) | %s | `%s`%s | %d | %s |" % (
            cell(label), link, added["date"], added["hash"][:8], " (%s)" % rel if rel else "",
            len(later), later[0]["date"] if later else "—"))

    # Labs today.
    labs = rollbacks = verif = pending = 0
    nchap = 0
    for cid, ctitle, cpath in entry["chapters"]:
        if not os.path.exists(os.path.join(ROOT, cpath)):
            continue
        nchap += 1
        a, b, c, d = count_labs(os.path.join(ROOT, cpath))
        labs += a
        rollbacks += b
        verif += 1 if c else 0
        pending += 1 if d else 0

    creation = hist[-1]
    cb = body(creation["hash"])
    models = sorted(set(m.strip() for m in re.findall(r"Co-Authored-By: ([^<]+)<", cb)))
    rel, subj = release(creation["subject"])
    other_vols = sorted(v for v in creation["vols"] if v != slug)
    readme = os.path.join(vdir, "README.md")
    readme_text = open(readme, encoding="utf-8").read() if os.path.exists(readme) else ""
    readme_sources = bool(re.search(r"\bverified\b", readme_text, re.I))
    renames = sorted({c["date"] for c in hist for st, o, n, cur in c["mapped"]
                      if st == "R" and vol_of(cur) == slug and vol_of(o) != vol_of(n)})

    L = []
    w = L.append
    w("# %s" % TITLE)
    w("")
    w("## Learning Objectives")
    w("")
    w("- Say when each part of Volume %s was written, and in which commit." % num)
    w("- List the changes made to the volume after it was written, and tell the changes made to")
    w("  this volume alone from those made to many volumes at once.")
    w("- Find the full record of any change in the commit history of the repository.")
    w("- Know what this chapter does not record, and where to look for it.")
    w("")
    w("## Theory and Architecture")
    w("")
    w("Volume %s, *%s*, has %s besides this one, %s." % (num, vtitle, plural(nchap, "chapter"),
      "a README, an INDEX, and a GLOSSARY" if all(os.path.exists(os.path.join(vdir, x)) for x in ("README.md", "INDEX.md", "GLOSSARY.md"))
      else "and " + ", ".join(x[:-3] for x in ("README.md", "INDEX.md", "GLOSSARY.md") if os.path.exists(os.path.join(vdir, x)))))
    w("This chapter, the as-built record, says how the volume was built: when each part was")
    w("written, in which commit, and what changed later. It was written on %s from the commit" % today)
    w("history of the repository and from the files as they are on that date. It states what")
    w("that record shows and nothing more: it does not say how the content was researched")
    w("beyond what the commit messages and the README say.")
    w("")
    w("### How each part of the volume was built")
    w("")
    w("A part is a chapter or one of the files of the volume folder. *Written* is the date of")
    w("the commit that added the file, *Commit* is that commit, and *Changes after* counts the")
    w("later commits that changed the file, up to %s." % today)
    w("")
    w("| Part | Written | Commit | Changes after | Last change |")
    w("| --- | --- | --- | --- | --- |")
    L.extend(rows)
    w("| %s (this chapter) | %s | — | — | — |" % (TITLE, today))
    w("")
    w("### The volume today")
    w("")
    if labs:
        w("- The chapters hold %s, each under a `### Lab` heading in a Hands-On Lab section." % plural(labs, "lab"))
        w("- %s %s a **Rollback** step, which reverts what the lab changed." % (
            ("All %d labs" % labs if labs > 1 else "The lab") if rollbacks == labs else "%d of the %d labs" % (rollbacks, labs),
            "has" if rollbacks == 1 else "have")
          if rollbacks else "- No lab has a **Rollback** step.")
        if not verif:
            w("- No chapter has a Lab Verification section.")
        else:
            w("- %s of %s %s a Lab Verification section%s." % (
                verif, plural(nchap, "chapter"), "has" if verif == 1 else "have",
                ", and its sign-off is pending" if verif == 1 and pending == 1 else
                (", and every sign-off is pending" if pending == verif else
                 "; %d of them show the sign-off as pending" % pending)))
    else:
        w("- The chapters hold no lab under a `### Lab` heading.")
    w("- The volume was first written on %s, and its last change before this chapter was on %s." % (
        first_date, hist[0]["date"]))
    w("")
    w("## Design Considerations")
    w("")
    w("- **The structure of a chapter.** Each chapter follows")
    w("  [templates/chapter.md](../../../templates/chapter.md), and")
    w("  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter")
    w("  has no Hands-On Lab: it is a record, not a lesson.")
    if verif:
        w("- **A pending sign-off is deliberate.** A Lab Verification section says who ran a lab")
        w("  end to end, and when. A name and a date there would claim a run, so the fields stay")
        w("  *pending* until someone runs the lab.")
    w("- **What this record cannot show.** The commit history keeps what changed and the")
    w("  message of each commit. It does not keep the prompts, the notes, or the sources that")
    w("  were read but not cited. The sources of the content are in the References section of")
    w("  each chapter%s." % (" and in the [README](../README.md), which records what was checked and when" if readme_sources else ""))
    w("- **Keep this chapter current.** A change to the volume adds a line to *Changes after the")
    w("  volume was written* and updates the table above, in the same commit.")
    w("")
    w("## Implementation and Automation")
    w("")
    w("### How the volume was written")
    w("")
    # A pass is a commit that added files to the volume on the day it was first written.
    passes = [c for c in reversed(hist) if c["date"] == creation["date"] and any(
        st == "A" and vol_of(cur) == slug for st, o, n, cur in c["mapped"])]
    if len(passes) > 1:
        w("The first files of the volume were added on %s, in %d commits:" % (
            creation["date"], len(passes)))
        w("")
        for c in passes:
            r, s = release(c["subject"])
            desc = WIDE.get(c["hash"][:8], s)
            w("- `%s`: %s." % (c["hash"][:8], desc.rstrip(".")))
        w("")
        w("Read a message in full with `git show <commit>`.")
    else:
        w("The volume was added on %s in commit `%s`, *%s*%s." % (
            creation["date"], creation["hash"][:8], subj.replace("*", ""), ", release %s" % rel if rel else ""))
        n_added = sum(1 for st, o, n, cur in creation["mapped"] if st == "A" and vol_of(cur) == slug)
        line = "The commit added %s of this volume" % plural(n_added, "file")
        if other_vols:
            line += ", and changed files of %s at the same time: %s" % (
                plural(len(other_vols), "other volume"), ", ".join("`%s`" % v for v in other_vols))
        w(line + ".")
        if models:
            w("Its message names %s as co-author." % " and ".join(models))
        else:
            w("Its message names no co-author.")
        if re.search(r"\bverif", cb, re.I):
            w("The message also says what the content was checked against, and when.")
        w("Read it in full with `git show %s`." % creation["hash"][:8])
    w("")
    w("### Changes after the volume was written")
    w("")
    later = [c for c in reversed(hist) if c is not creation and c not in passes]
    if not later:
        w("No commit changed the volume after it was written.")
    else:
        w("Oldest first. *Files* counts the files of this volume that the commit changed. A")
        w("change marked *many volumes* changed ten or more volumes at once.")
        w("")
        w("| Date | Commit | Release | Change | Files |")
        w("| --- | --- | --- | --- | --- |")
        for c in later:
            r, s = release(c["subject"])
            k = c["hash"][:8]
            desc = (WIDE[k] + " (many volumes)") if k in WIDE else s
            w("| %s | `%s` | %s | %s | %d |" % (c["date"], k, r or "—", cell(desc), c["vols"][slug]))
    w("")
    w("### How this chapter was built")
    w("")
    w("`scripts/python/build_as_built_chapters.py` wrote this chapter on %s. It reads the" % today)
    w("history with `git log -M --name-status -- volumes/`, follows each file through its")
    w("renames, and counts the labs in the chapter files. The descriptions of the changes that")
    w("reached many volumes are written in the script; every other change is described by the")
    w("subject of its commit. The script skips a volume that already has a Chapter 90, so from")
    w("now on this chapter is kept by hand.")
    w("")
    w("## Validation and Troubleshooting")
    w("")
    w("- **Check a date or a count.** `git log --follow --format='%h %ad %s' --date=short --")
    w("  <file>` lists the commits of one file. The oldest is the commit that wrote it.")
    w("- **Check the volume.** `bash scripts/bash/validate.sh` checks that book.yml matches the")
    w("  chapter files, that every internal link resolves, and the spelling.")
    w("")
    w("| Symptom | Cause | Fix |")
    w("| --- | --- | --- |")
    if renames:
        w("| `git log` of a file shows only recent commits | The folder of the volume was renamed on %s, and `git log` stops at a rename | Add `--follow` |" % " and ".join(renames))
    w("| A count in the table differs from `git log` | A commit after %s changed the file, and this chapter was not updated | Add the commit to *Changes after the volume was written*, and update the table |" % today)
    w("")
    w("## Security and Best Practices")
    w("")
    w("- **The record is public.** Commit messages and this chapter are published with the")
    w("  repository. Never write a secret, a key, or a private address into either.")
    w("- **Record facts, not intentions.** A change that is planned but not made does not belong")
    w("  here. Write it down when its commit exists.")
    w("")
    w("## References and Knowledge Checks")
    w("")
    w("**References:**")
    w("")
    w("- The [README](../README.md) of this volume.")
    w("- [templates/chapter.md](../../../templates/chapter.md) and")
    w("  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md).")
    w("- The commit history of the repository: `git log --follow` on each chapter file.")
    w("")
    w("**Knowledge checks:**")
    w("")
    w("1. In which commit was Chapter 01 of this volume written, and on what date?")
    w("2. Which changes in the table reached many volumes at once, and which reached this volume")
    w("   alone?")
    if renames:
        w("3. Why does `git log` without `--follow` miss the oldest commits of a chapter?")
        w("4. What does this chapter not record, and where are the sources of the content?")
    else:
        w("3. What does this chapter not record, and where are the sources of the content?")
    w("")
    w("## Summary and Completion Checklist")
    w("")
    w("Volume %s was first written on %s and last changed on %s, before this chapter. Its" % (num, first_date, hist[0]["date"]))
    w("%s hold %s. This chapter records each part, the commit that wrote it, and every later" % (
        plural(nchap, "chapter"), plural(labs, "lab")))
    w("change, from the commit history.")
    w("")
    w("- [ ] Can find the commit that wrote each chapter.")
    w("- [ ] Can tell a change to many volumes from a change to this volume alone.")
    w("- [ ] Can read the full message of a commit with `git show`.")
    w("- [ ] Knows where the sources of the content are recorded.")
    w("- [ ] Knows to update this chapter in the same commit as a change to the volume.")
    return "\n".join(L) + "\n"


def register(slug, book):
    """Add Chapter 90 to book.yml, the README chapter list, and INDEX.md."""
    path = "volumes/%s/chapters/%s" % (slug, NAME)
    # book.yml
    p = os.path.join(ROOT, "book.yml")
    lines = open(p, encoding="utf-8").read().split("\n")
    i = next(k for k, l in enumerate(lines) if l.strip() == "slug: %s" % slug)
    j = i + 1
    while j < len(lines) and not lines[j].startswith("  - id: "):
        j += 1
    k = j
    while lines[k - 1].strip() == "":
        k -= 1
    # Chapter 90 goes before a chapter numbered above 90, such as Chapter 999.
    for m in range(i, k):
        mm = re.match(r"      - id: (\d+)$", lines[m])
        if mm and int(mm.group(1)) > 90:
            k = m
            break
    lines[k:k] = ["      - id: 90", '        title: "%s"' % TITLE, "        path: %s" % path]
    for m in range(i, k):
        mm = re.match(r"(    chapter_count: )(\d+)", lines[m])
        if mm:
            lines[m] = mm.group(1) + str(int(mm.group(2)) + 1)
            break
    open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
    # README chapter list: after the last numbered link to a chapter.
    p = os.path.join(ROOT, "volumes", slug, "README.md")
    if os.path.exists(p):
        lines = open(p, encoding="utf-8").read().split("\n")
        last = None
        for n, l in enumerate(lines):
            mm = re.match(r"(\d+)\. \[.*\]\(chapters/", l)
            if mm and int(mm.group(1)) > 90:
                break  # Chapter 90 goes before Chapter 999
            if mm:
                last = n
        if last is None:
            # A chapter table: | NN | [Title](chapters/...) | ... |
            for n, l in enumerate(lines):
                mm = re.match(r"\|\s*(\d+)\s*\|\s*\[.*\]\(chapters/", l)
                if mm and int(mm.group(1)) > 90:
                    break
                if mm:
                    last = n
            if last is not None:
                cells = lines[last].strip().strip("|").count("|") + 1
                row = "| 90 | [As-Built — How This Volume Was Built](chapters/%s) |" % NAME + " — |" * (cells - 2)
                lines.insert(last + 1, row)
                open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
                last = "done"
        if last is None:
            # Bold bullets: - **[Chapter NN — Title](chapters/...)**, each with indented lines below.
            for n, l in enumerate(lines):
                mm = re.match(r"- \*\*\[Chapter (\d+)\b.*\]\(chapters/", l)
                if mm and int(mm.group(1)) > 90:
                    break
                if mm:
                    last = n
            if last is not None:
                end = last + 1
                while end < len(lines) and lines[end].startswith("  "):
                    end += 1
                lines[end:end] = ["- **[Chapter 90 — As-Built — How This Volume Was Built](chapters/%s)**" % NAME,
                                  "  — when and how each part of the volume was written, and what changed later."]
                open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
                last = "done"
        if last == "done":
            pass
        elif last is not None:
            lines.insert(last + 1, "90. [As-Built — How This Volume Was Built](chapters/%s) — when and how each part of the volume was written, and what changed later." % NAME)
            open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        else:
            print("%s: README has no numbered chapter list; add Chapter 90 by hand" % slug, file=sys.stderr)
    # INDEX.md: one entry, in alphabetical order among the bullets.
    p = os.path.join(ROOT, "volumes", slug, "INDEX.md")
    if os.path.exists(p):
        lines = open(p, encoding="utf-8").read().split("\n")
        new = "- **As-built record (how this volume was built)** — [Chapter 90](chapters/%s)" % NAME
        bullets = [n for n, l in enumerate(lines) if l.startswith("- **")]
        if bullets:
            pos = next((n for n in bullets if lines[n][4:].lower() > new[4:].lower()), bullets[-1] + 1)
            lines.insert(pos, new)
            open(p, "w", encoding="utf-8", newline="\n").write("\n".join(lines))
        else:
            print("%s: INDEX has no bullet list; add Chapter 90 by hand" % slug, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("volumes", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--register", action="store_true")
    ap.add_argument("--date", default=datetime.date.today().isoformat())
    a = ap.parse_args()
    book = read_book()
    by_vol, by_file = index_history(load_history())
    slugs = sorted(book) if a.all else a.volumes
    done = 0
    for slug in slugs:
        cdir = os.path.join(ROOT, "volumes", slug, "chapters")
        if any(f.startswith("90-as-built") for f in os.listdir(cdir)):
            continue
        text = build(slug, book, by_vol, by_file, a.date)
        open(os.path.join(cdir, NAME), "w", encoding="utf-8", newline="\n").write(text)
        if a.register:
            register(slug, book)
        done += 1
    print("build_as_built_chapters.py: wrote %d chapter(s)" % done)


if __name__ == "__main__":
    main()

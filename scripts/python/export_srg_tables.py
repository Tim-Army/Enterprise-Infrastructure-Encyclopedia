#!/usr/bin/env python3
"""Export the SRG tables of the map and crosswalk chapters to CSV.

For every chapter in the VOLUMES below (Volume CLXXII, DISA SRGs and STIGs,
and the Fortinet STIG volumes that took chapters from it; the
/stig-volume-for workflow adds a volume to the list when it moves a product)
that matches one of the KINDS below (product maps: NN-*-feature-version-and-s*-map.md;
crosswalks: NN-*-crosswalk.md), this script:

- writes each table it recognizes, by the heading above it, to
  data/<chapter>-<suffix>.csv (UTF-8 with a byte-order mark, so spreadsheet
  programs show dashes and quotes correctly), for example the feature map to
  data/<chapter>-feature-map.csv;
- inserts, or refreshes, a download link on the line before each table.

The links point at the published Pages portal, because the HTML and EPUB
builds do not rewrite relative links to non-Markdown files.
scripts/bash/build-download-site.sh copies volumes/*/data/*.csv into the
portal at data/<volume>/.

Run it from the repository root after changing any of these tables:

    python scripts/python/export_srg_tables.py
"""
import csv
import glob
import os
import re

VOLUMES = [
    "volume-172-disa-srgs-and-stigs",
    "volume-201-fortiswitch-stig-and-srg-mapping",
    "volume-202-fortianalyzer-stig-and-srg-mapping",
    "volume-203-fortimanager-stig-and-srg-mapping",
    "volume-204-forticlient-and-ems-stig-and-srg-mapping",
]
PORTAL = "https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia"
# Per chapter kind: (file glob, [(heading prefix, csv suffix, link text), ...]).
KINDS = [
    ("*-feature-version-and-s*-map.md", [
        (re.compile(r"### .+ prerequisites$"), "prerequisites", "Download the prerequisites as CSV"),
        ("### The ", "feature-map", "Download the feature map as CSV"),
        ("### Requirement reference", "requirements", "Download the requirement reference as CSV"),
    ]),
    ("*-crosswalk.md", [
        ("### The crosswalk table", "crosswalk", "Download the crosswalk as CSV"),
        (re.compile(r"### .+ prerequisites$"), "prerequisites", "Download the prerequisites as CSV"),
        (re.compile(r"### .+ requirements with no "), "unmatched", "Download the unmatched requirements as CSV"),
    ]),
]
LINK_RE = re.compile(r"^\[Download the [a-z ]+ as CSV\]\(")


def split_row(line):
    body = line.strip().removeprefix("|").removesuffix("|")
    cells = re.split(r"(?<!\\)\|", body)
    return [plain(c.strip().replace("\\|", "|")) for c in cells]


def plain(cell):
    cell = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", cell)   # links -> text
    cell = cell.replace("**", "")
    return cell.replace("`", "")


def process(volume, path, tables):
    stem = os.path.basename(path)[:-3]
    lines = open(path, encoding="utf-8").read().split("\n")
    out, i, written = [], 0, []
    heading = None
    while i < len(lines):
        line = lines[i]
        if line.startswith("### "):
            heading = next((t for t in tables if (t[0].match(line) if hasattr(t[0], "match")
                                                  else line.startswith(t[0]))), None)
        if LINK_RE.match(line):
            # drop an old link (and the blank line after it); it is re-added below
            i += 1
            if i < len(lines) and lines[i] == "":
                i += 1
            continue
        if heading and line.startswith("| ") and i + 1 < len(lines) and lines[i + 1].startswith("| ---"):
            _, suffix, text = heading
            rows, j = [], i
            while j < len(lines) and lines[j].startswith("|"):
                if not lines[j].startswith("| ---"):
                    rows.append(split_row(lines[j]))
                j += 1
            name = f"{stem}-{suffix}.csv"
            os.makedirs(f"volumes/{volume}/data", exist_ok=True)
            with open(f"volumes/{volume}/data/{name}", "w", encoding="utf-8-sig", newline="") as fh:
                csv.writer(fh).writerows(rows)
            written.append((name, len(rows) - 1))
            out.append(f"[{text}]({PORTAL}/data/{volume}/{name}) ({len(rows) - 1} rows).")
            out.append("")
            out.extend(lines[i:j])
            i = j
            heading = None
            continue
        out.append(line)
        i += 1
    new = "\n".join(out)
    if new != "\n".join(lines):
        open(path, "w", encoding="utf-8", newline="\n").write(new)
    return written


def main():
    for volume in VOLUMES:
        for pattern, tables in KINDS:
            for path in sorted(glob.glob(f"volumes/{volume}/chapters/{pattern}")):
                for name, n in process(volume, path, tables):
                    print(f"{name}: {n} rows")


if __name__ == "__main__":
    main()

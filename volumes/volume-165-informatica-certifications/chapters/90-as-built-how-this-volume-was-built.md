# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CLXV was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CLXV, *Informatica Certification Tracks*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
This chapter, the as-built record, says how the volume was built: when each part was
written, in which commit, and what changed later. It was written on 2026-12-17 from the commit
history of the repository and from the files as they are on that date. It states what
that record shows and nothing more: it does not say how the content was researched
beyond what the commit messages and the README say.

### How each part of the volume was built

A part is a chapter or one of the files of the volume folder. *Written* is the date of
the commit that added the file, *Commit* is that commit, and *Changes after* counts the
later commits that changed the file, up to 2026-12-17.

| Part | Written | Commit | Changes after | Last change |
| --- | --- | --- | --- | --- |
| [Chapter 01: The Informatica Certification Program](01-the-informatica-program.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 02: IDMC — The Intelligent Data Management Cloud](02-idmc-platform.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 03: Cloud Data Integration — The Core](03-cloud-data-integration.md) | 2026-08-06 | `bcde8cb5` | 3 | 2026-12-07 |
| [Chapter 04: From PowerCenter to the Cloud](04-powercenter-to-cloud.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 05: Cloud Application Integration — Real Time](05-cloud-application-integration.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 06: Cloud Data Quality — Trustworthy Data](06-data-quality.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 07: Master Data Management — The Golden Record](07-master-data-management.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-08-12 |
| [Chapter 08: Data Governance and Catalog](08-governance-and-catalog.md) | 2026-08-06 | `bcde8cb5` | 2 | 2026-12-07 |
| [Chapter 09: Choosing Your Informatica Path](09-choosing-your-informatica-path.md) | 2026-08-06 | `bcde8cb5` | 2 | 2026-12-07 |
| [README.md](../README.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-12-07 |
| [INDEX.md](../INDEX.md) | 2026-08-06 | `bcde8cb5` | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-08-06 | `bcde8cb5` | 1 | 2026-12-07 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 12 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 12 labs have a **Rollback** step, which reverts what the lab changed.
- No chapter has a Lab Verification section.
- The volume was first written on 2026-08-06, and its last change before this chapter was on 2026-12-07.

## Design Considerations

- **The structure of a chapter.** Each chapter follows
  [templates/chapter.md](../../../templates/chapter.md), and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter
  has no Hands-On Lab: it is a record, not a lesson.
- **What this record cannot show.** The commit history keeps what changed and the
  message of each commit. It does not keep the prompts, the notes, or the sources that
  were read but not cited. The sources of the content are in the References section of
  each chapter and in the [README](../README.md), which records what was checked and when.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The volume was added on 2026-08-06 in commit `bcde8cb5`, *Ship v1.2.183 — Volumes CLXV–CLXX, Vol 999 Ch 10, Proxmox + FortiGate labs*.
The commit added 12 files of this volume, and changed files of 8 other volumes at the same time: `volume-019-fortinet-network-security`, `volume-026-proxmox-lab-poweredge-r640`, `volume-166-boomi-certifications`, `volume-167-automation-anywhere-certifications`, `volume-168-sas-certifications`, `volume-169-hitachi-vantara-certifications`, `volume-170-teradata-certifications`, `volume-999-reference-library`.
Its message names Claude Fable 5 as co-author.
Read it in full with `git show bcde8cb5`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 1 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 5 |

### How this chapter was built

`scripts/python/build_as_built_chapters.py` wrote this chapter on 2026-12-17. It reads the
history with `git log -M --name-status -- volumes/`, follows each file through its
renames, and counts the labs in the chapter files. The descriptions of the changes that
reached many volumes are written in the script; every other change is described by the
subject of its commit. The script skips a volume that already has a Chapter 90, so from
now on this chapter is kept by hand.

## Validation and Troubleshooting

- **Check a date or a count.** `git log --follow --format='%h %ad %s' --date=short --
  <file>` lists the commits of one file. The oldest is the commit that wrote it.
- **Check the volume.** `bash scripts/bash/validate.sh` checks that book.yml matches the
  chapter files, that every internal link resolves, and the spelling.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A count in the table differs from `git log` | A commit after 2026-12-17 changed the file, and this chapter was not updated | Add the commit to *Changes after the volume was written*, and update the table |

## Security and Best Practices

- **The record is public.** Commit messages and this chapter are published with the
  repository. Never write a secret, a key, or a private address into either.
- **Record facts, not intentions.** A change that is planned but not made does not belong
  here. Write it down when its commit exists.

## References and Knowledge Checks

**References:**

- The [README](../README.md) of this volume.
- [templates/chapter.md](../../../templates/chapter.md) and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md).
- The commit history of the repository: `git log --follow` on each chapter file.

**Knowledge checks:**

1. In which commit was Chapter 01 of this volume written, and on what date?
2. Which changes in the table reached many volumes at once, and which reached this volume
   alone?
3. What does this chapter not record, and where are the sources of the content?

## Summary and Completion Checklist

Volume CLXV was first written on 2026-08-06 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 12 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

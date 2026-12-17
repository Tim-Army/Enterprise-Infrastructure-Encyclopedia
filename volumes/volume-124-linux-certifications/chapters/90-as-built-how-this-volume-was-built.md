# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CXXIV was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CXXIV, *Linux Foundation and LPI Certification Tracks*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: The Two Vendor-Neutral Linux Programs](01-the-two-programs.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 02: The Entry Tier — LPI Essentials and LFCA](02-entry-tier-essentials-and-lfca.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 03: LPIC-1 — Exam 101 (101-500)](03-lpic1-exam-101.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 04: LPIC-1 — Exam 102 (102-500)](04-lpic1-exam-102.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 05: LPIC-2 — Exam 201 (201-450)](05-lpic2-exam-201.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 06: LPIC-2 — Exam 202 (202-450)](06-lpic2-exam-202.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [Chapter 07: LPIC-3 — The Four Specialties](07-lpic3-specialties.md) | 2026-08-03 | `e1070947` (v1.2.141) | 3 | 2026-12-07 |
| [Chapter 08: LFCS — The Performance-Based Exam](08-lfcs-performance-based.md) | 2026-08-03 | `e1070947` (v1.2.141) | 2 | 2026-12-05 |
| [Chapter 09: Open Technology Track, Choosing a Path, and Currency](09-open-technology-choosing-currency.md) | 2026-08-03 | `e1070947` (v1.2.141) | 1 | 2026-08-12 |
| [README.md](../README.md) | 2026-08-03 | `e1070947` (v1.2.141) | 0 | — |
| [INDEX.md](../INDEX.md) | 2026-08-03 | `e1070947` (v1.2.141) | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-08-03 | `e1070947` (v1.2.141) | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 42 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 42 labs have a **Rollback** step, which reverts what the lab changed.
- No chapter has a Lab Verification section.
- The volume was first written on 2026-08-03, and its last change before this chapter was on 2026-12-07.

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

The volume was added on 2026-08-03 in commit `e1070947`, *Add Volume CXXIV — Linux Foundation and LPI Certification Tracks*, release v1.2.141.
The commit added 12 files of this volume, and changed files of 1 other volume at the same time: `volume-997-master-appendices`.
Its message names Claude Opus 4.8 as co-author.
The message also says what the content was checked against, and when.
Read it in full with `git show e1070947`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 1 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 1 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 1 |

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

Volume CXXIV was first written on 2026-08-03 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 42 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

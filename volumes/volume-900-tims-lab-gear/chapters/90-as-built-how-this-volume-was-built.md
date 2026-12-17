# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CM was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CM, *Tim's Lab Gear*, has 4 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Equipment Considerations](01-equipment-considerations.md) | 2026-08-07 | `b1048100` (v1.2.188) | 1 | 2026-08-09 |
| [Chapter 02: Current Equipment](02-current-equipment.md) | 2026-08-07 | `b1048100` (v1.2.188) | 2 | 2026-08-09 |
| [Chapter 03: Current Diagrams](03-current-diagrams.md) | 2026-08-07 | `b1048100` (v1.2.188) | 2 | 2026-08-09 |
| [Chapter 04: Current Device Configurations](04-current-device-configurations.md) | 2026-08-09 | `c7c6af51` | 3 | 2026-08-09 |
| [README.md](../README.md) | 2026-08-07 | `b1048100` (v1.2.188) | 1 | 2026-08-09 |
| [INDEX.md](../INDEX.md) | 2026-08-07 | `b1048100` (v1.2.188) | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-08-07 | `b1048100` (v1.2.188) | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold no lab under a `### Lab` heading.
- The volume was first written on 2026-08-07, and its last change before this chapter was on 2026-08-09.

## Design Considerations

- **The structure of a chapter.** Each chapter follows
  [templates/chapter.md](../../../templates/chapter.md), and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter
  has no Hands-On Lab: it is a record, not a lesson.
- **What this record cannot show.** The commit history keeps what changed and the
  message of each commit. It does not keep the prompts, the notes, or the sources that
  were read but not cited. The sources of the content are in the References section of
  each chapter.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The volume was added on 2026-08-07 in commit `b1048100`, *Add Volume CM — Tim's Lab Gear*, release v1.2.188.
The commit added 6 files of this volume.
Its message names Claude Fable 5 as co-author.
Read it in full with `git show b1048100`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-09 | `c7c6af51` | — | Vol CM (900): refresh lab gear to current state + add Chapter 04 device configs | 5 |
| 2026-08-09 | `98224f4b` | — | Vol CM (900): Addressing host table + gateway, ch04 port descriptions, spelling | 3 |
| 2026-08-09 | `3d0a7291` | v1.2.205 | Vol 900 ch04: add Nexus running-config as a verbatim section | 1 |
| 2026-08-09 | `1defa6f3` | v1.2.206 | Vol 900 ch04: fix subject-verb agreement in the raw-config preamble | 1 |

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

Volume CM was first written on 2026-08-07 and last changed on 2026-08-09, before this chapter. Its
4 chapters hold 0 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

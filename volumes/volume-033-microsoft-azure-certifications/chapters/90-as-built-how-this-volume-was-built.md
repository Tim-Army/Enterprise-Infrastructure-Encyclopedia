# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XXXIII was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XXXIII, *Microsoft Azure Certification Tracks*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: The Azure Certification Program — Levels, Codes, and Renewal](01-the-azure-certification-program-levels-codes-and-renewal.md) | 2026-07-23 | `1e86131a` | 6 | 2026-12-07 |
| [Chapter 02: Fundamentals — AZ-900, AI-901, and DP-900](02-fundamentals-az-900-ai-901-and-dp-900.md) | 2026-07-23 | `1e86131a` | 7 | 2026-12-07 |
| [Chapter 03: Azure Administrator — AZ-104](03-azure-administrator-az-104.md) | 2026-07-23 | `1e86131a` | 6 | 2026-12-07 |
| [Chapter 04: Azure Network Engineer — AZ-700](04-azure-network-engineer-az-700.md) | 2026-07-23 | `1e86131a` | 7 | 2026-12-07 |
| [Chapter 05: The Retiring Associate Tier — AZ-204 and AZ-500](05-the-retiring-associate-tier-az-204-and-az-500.md) | 2026-07-23 | `1e86131a` | 8 | 2026-12-07 |
| [Chapter 06: The AI-Centric Associate Tier — AI-103, AI-200, and AB-620](06-the-ai-centric-associate-tier-ai-103-ai-200-and-ab-620.md) | 2026-07-23 | `1e86131a` | 6 | 2026-12-07 |
| [Chapter 07: Data on Azure — DP-300, DP-420, and DP-750](07-data-on-azure-dp-300-dp-420-and-dp-750.md) | 2026-07-23 | `1e86131a` | 6 | 2026-12-05 |
| [Chapter 08: The Expert Tier — AZ-305 and AZ-400](08-the-expert-tier-az-305-and-az-400.md) | 2026-07-23 | `1e86131a` | 7 | 2026-12-07 |
| [Chapter 09: Specialty Certifications and Certification Operations](09-specialty-certifications-and-certification-operations.md) | 2026-07-23 | `1e86131a` | 6 | 2026-12-07 |
| [README.md](../README.md) | 2026-07-23 | `1e86131a` | 3 | 2026-07-29 |
| [INDEX.md](../INDEX.md) | 2026-07-23 | `1e86131a` | 1 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-23 | `1e86131a` | 2 | 2026-12-07 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 118 labs, each under a `### Lab` heading in a Hands-On Lab section.
- 94 of the 118 labs have a **Rollback** step, which reverts what the lab changed.
- 9 of 9 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-07-23, and its last change before this chapter was on 2026-12-07.

## Design Considerations

- **The structure of a chapter.** Each chapter follows
  [templates/chapter.md](../../../templates/chapter.md), and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter
  has no Hands-On Lab: it is a record, not a lesson.
- **A pending sign-off is deliberate.** A Lab Verification section says who ran a lab
  end to end, and when. A name and a date there would claim a run, so the fields stay
  *pending* until someone runs the lab.
- **What this record cannot show.** The commit history keeps what changed and the
  message of each commit. It does not keep the prompts, the notes, or the sources that
  were read but not cited. The sources of the content are in the References section of
  each chapter and in the [README](../README.md), which records what was checked and when.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The volume was added on 2026-07-23 in commit `1e86131a`, *Add Volume XXXIII — Microsoft Azure Certification Tracks*.
The commit added 12 files of this volume, and changed files of 1 other volume at the same time: `volume-997-master-appendices`.
Its message names Claude Opus 4.8 as co-author.
Read it in full with `git show 1e86131a`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-24 | `1efbe603` | — | Backfill Volume XXXIII (Azure) with topic-level walkthrough labs | 8 |
| 2026-07-26 | `52f8080c` | v1.2.45 | Add 11 missing current Microsoft certs + Azure specialty labs | 1 |
| 2026-07-29 | `c8c05633` | v1.2.99 | Moved the three reference volumes to the numbers 997, 998, and 999 (many volumes) | 10 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 12 |
| 2026-08-03 | `6db04b53` | v1.2.138 | Fixed relative links that a lychee run found broken, and made the validation enforce internal links (many volumes) | 3 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-08-13 | `ebfaf246` | — | Migrate the site to one page per volume — drop the ~1,661 per-chapter HTML pages | 7 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 6 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 9 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 3 placeholders in 3 files, and changes no
command.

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
| `git log` of a file shows only recent commits | The folder of the volume was renamed on 2026-07-29, and `git log` stops at a rename | Add `--follow` |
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
3. Why does `git log` without `--follow` miss the oldest commits of a chapter?
4. What does this chapter not record, and where are the sources of the content?

## Summary and Completion Checklist

Volume XXXIII was first written on 2026-07-23 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 118 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

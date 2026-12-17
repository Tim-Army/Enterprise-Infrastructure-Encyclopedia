# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CXL was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CXL, *Dynatrace Certification Tracks*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: The Dynatrace Certification Program](01-the-dynatrace-certification-program.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [Chapter 02: OneAgent, ActiveGate, and Deployment](02-oneagent-activegate-and-deployment.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [Chapter 03: Grail, DQL, and DPL](03-grail-dql-and-dpl.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [Chapter 04: Entities, Topology, and Management Zones](04-entities-topology-and-management-zones.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 2 | 2026-12-07 |
| [Chapter 05: Digital Experience Monitoring](05-digital-experience-monitoring.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [Chapter 06: Davis AI, Problems, and Root Cause](06-davis-ai-problems-and-root-cause.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 2 | 2026-12-05 |
| [Chapter 07: Application Security](07-application-security.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 2 | 2026-12-07 |
| [Chapter 08: SLOs, Workflows, and Site Reliability Guardian](08-slos-workflows-and-site-reliability-guardian.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [Chapter 09: Choosing a Certification, Currency, and Career](09-choosing-a-certification-currency-career.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 1 | 2026-08-12 |
| [README.md](../README.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 0 | — |
| [INDEX.md](../INDEX.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-08-04 | `1531a71c` (v1.2.159) | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 25 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 25 labs have a **Rollback** step, which reverts what the lab changed.
- No chapter has a Lab Verification section.
- The volume was first written on 2026-08-04, and its last change before this chapter was on 2026-12-07.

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

The volume was added on 2026-08-04 in commit `1531a71c`, *Add Volume CXL — Dynatrace Certification Tracks*, release v1.2.159.
The commit added 12 files of this volume.
Its message names Claude Fable 5 as co-author.
The message also says what the content was checked against, and when.
Read it in full with `git show 1531a71c`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 1 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 2 |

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

Volume CXL was first written on 2026-08-04 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 25 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

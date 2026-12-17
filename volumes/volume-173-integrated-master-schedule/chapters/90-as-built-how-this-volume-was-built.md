# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CLXXIII was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CLXXIII, *Integrated Master Schedule (IMS)*, has 10 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: IMS Fundamentals — What an Integrated Master Schedule Is](01-ims-fundamentals-what-an-integrated-master-schedule-is.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 02: The Integrated Master Plan and the Work Breakdown Structure](02-the-integrated-master-plan-and-the-work-breakdown-structure.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 03: Building the Network — Activities, Logic, and Relationships](03-building-the-network-activities-logic-and-relationships.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 04: Durations, Calendars, and Resource Loading](04-durations-calendars-and-resource-loading.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 05: The Critical Path, Float, and Schedule Margin](05-the-critical-path-float-and-schedule-margin.md) | 2026-10-07 | `3d766c14` | 1 | 2026-12-05 |
| [Chapter 06: Schedule Quality — The DCMA 14-Point Assessment and GAO Best Practices](06-schedule-quality-the-dcma-14-point-assessment-and-gao-best-practices.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 07: Baselining and Integrating with Earned Value](07-baselining-and-integrating-with-earned-value.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 08: Statusing and Maintaining the IMS](08-statusing-and-maintaining-the-ims.md) | 2026-10-07 | `3d766c14` | 1 | 2026-12-05 |
| [Chapter 09: Schedule Risk Analysis](09-schedule-risk-analysis.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [Chapter 10: Reporting and Contract Deliverables](10-reporting-and-contract-deliverables.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [README.md](../README.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [INDEX.md](../INDEX.md) | 2026-10-07 | `3d766c14` | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-10-07 | `3d766c14` | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 30 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 30 labs have a **Rollback** step, which reverts what the lab changed.
- 10 of 10 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-10-07, and its last change before this chapter was on 2026-12-05.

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

The volume was added on 2026-10-07 in commit `3d766c14`, *Add Volume CLXXIII: Integrated Master Schedule (IMS)*.
The commit added 13 files of this volume.
Its message names Claude Opus 5.5 as co-author.
Read it in full with `git show 3d766c14`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |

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

Volume CLXXIII was first written on 2026-10-07 and last changed on 2026-12-05, before this chapter. Its
10 chapters hold 30 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

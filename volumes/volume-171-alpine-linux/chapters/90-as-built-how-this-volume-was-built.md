# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CLXXI was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CLXXI, *Alpine Linux*, has 7 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Alpine Linux Architecture, Philosophy, and Where It Fits](01-alpine-linux-architecture-philosophy-and-where-it-fits.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [Chapter 02: Installing and Provisioning Alpine Linux](02-installing-and-provisioning-alpine-linux.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 3 | 2026-12-05 |
| [Chapter 03: Package Management with apk and Repositories](03-package-management-with-apk-and-repositories.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [Chapter 04: Networking and Service Management with OpenRC](04-networking-and-service-management-with-openrc.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [Chapter 05: Building a Linux TFTP Server on Alpine](05-building-a-linux-tftp-server-on-alpine.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [Chapter 06: Alpine as a Container and Appliance Base](06-alpine-as-a-container-and-appliance-base.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [Chapter 07: Operating Alpine — Updates, Storage Growth, Hardening, and Keeping Current](07-operating-alpine-updates-storage-growth-hardening-and-keeping-current.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 1 | 2026-08-12 |
| [README.md](../README.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 0 | — |
| [INDEX.md](../INDEX.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 0 | — |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-08-12 | `0342aacf` (v1.2.218) | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 20 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 20 labs have a **Rollback** step, which reverts what the lab changed.
- 7 of 7 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-08-12, and its last change before this chapter was on 2026-12-05.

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

The volume was added on 2026-08-12 in commit `0342aacf`, *Vol CLXXI Alpine Linux; Vol 19 Lab 4.8 CLI-over-TFTP firmware upgrade + eval-8.0 GUI note*, release v1.2.218.
The commit added 10 files of this volume, and changed files of 1 other volume at the same time: `volume-019-fortinet-network-security`.
Its message names Claude Opus 4.8 as co-author.
Read it in full with `git show 0342aacf`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 7 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 1 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 1 |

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

Volume CLXXI was first written on 2026-08-12 and last changed on 2026-12-05, before this chapter. Its
7 chapters hold 20 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

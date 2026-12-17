# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CIX was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CIX, *Fortinet ISFW and VDOM Lab (Eval and Licensed)*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Lab Overview and Topology](01-lab-overview-and-topology.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 4 | 2026-12-07 |
| [Chapter 02: Lab Preparation](02-lab-preparation.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 7 | 2026-12-07 |
| [Chapter 03: Zones and Address Objects](03-zones-and-address-objects.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 4 | 2026-08-12 |
| [Chapter 04: The Flat Policy and Lateral Movement](04-flat-policy-and-lateral-movement.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 2 | 2026-08-12 |
| [Chapter 05: Firewall Policies](05-firewall-policies.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 5 | 2026-08-12 |
| [Chapter 06: Enforcement and Verification](06-enforcement-and-verification.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 5 | 2026-08-12 |
| [Chapter 07: VDOMs for Hard Separation](07-vdoms-for-hard-separation.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 6 | 2026-08-12 |
| [Chapter 08: Security Fabric, Automation, and the Boundary](08-security-fabric-and-boundary.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 4 | 2026-12-07 |
| [Chapter 09: Operations, Troubleshooting, and Teardown](09-operations-troubleshooting-teardown.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 3 | 2026-08-12 |
| [README.md](../README.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 4 | 2026-12-07 |
| [INDEX.md](../INDEX.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 1 | 2026-08-11 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-31 | `714c4ffa` (v1.2.123) | 1 | 2026-12-07 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold no lab under a `### Lab` heading.
- The volume was first written on 2026-07-31, and its last change before this chapter was on 2026-12-07.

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

The volume was added on 2026-07-31 in commit `714c4ffa`, *Add Volume CIX — Fortinet ISFW and VDOM Build-It-Yourself Lab*, release v1.2.123.
The commit added 12 files of this volume.
Its message names Claude Opus 4.8 as co-author.
Read it in full with `git show 714c4ffa`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-08-03 | `7a2566ad` | v1.2.136 | Quoted the echo messages of lab walkthrough commands, so that `->` and parentheses no longer act as shell syntax (many volumes) | 3 |
| 2026-08-03 | `6db04b53` | v1.2.138 | Fixed relative links that a lychee run found broken, and made the validation enforce internal links (many volumes) | 1 |
| 2026-08-09 | `eecdebba` | v1.2.207 | Vol 109 ch02: note the eval FortiGate's DES-only crypto ceiling | 1 |
| 2026-08-09 | `254e8a51` | v1.2.208 | Vol 109: real-world FortiGate-VM licensing/interface notes + mgmt-route labs | 2 |
| 2026-08-10 | `465dadc9` | v1.2.209 | Vol 109 ch05: zone-based least-privilege policies + the mandatory schedule | 1 |
| 2026-08-10 | `3f9792dc` | v1.2.210 | Fortinet ISFW/VDOM lab: split into eval + licensed volumes, keep 109 consolidated | 2 |
| 2026-08-10 | `7e5f8020` | v1.2.211 | Vol 109 consolidation: surface the eval subinterfaces throughout | 5 |
| 2026-08-10 | `53f27c63` | v1.2.212 | Vol 109 eval-subinterface review pass + Vol 171 sync | 2 |
| 2026-08-11 | `cc43f944` | v1.2.213 | Prune the Fortinet split volumes; keep the consolidated Vol 109 | 1 |
| 2026-08-11 | `8a96deec` | v1.2.214 | Vol 109: correct FortiOS commands from live hardware walkthrough | 4 |
| 2026-08-11 | `06a17404` | v1.2.215 | Vol 109: swap Ch06/Ch07 so enforcement precedes VDOMs | 7 |
| 2026-08-11 | `c88e8586` | v1.2.216 | Vol 109 Ch08/Ch09: eval lessons from the live containment + ops run | 2 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-08-13 | `78bb8e87` | v1.2.228 | Pointed the labs that build VMs from an ISO or a cloud image to the hypervisor appendix (many volumes) | 1 |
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

Volume CIX was first written on 2026-07-31 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 0 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

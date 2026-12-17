# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XXVI was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XXVI, *Proxmox Virtualization Lab on Dell PowerEdge R640*, has 10 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: iDRAC Out-of-Band Access and First Configuration](01-idrac-out-of-band-access-and-first-configuration.md) | 2026-07-21 | `453502c8` | 4 | 2026-08-12 |
| [Chapter 02: Storage — The BOSS Boot Mirror and the `river` RAID 5 Array](02-storage-boss-boot-mirror-and-the-river-raid-5-array.md) | 2026-07-21 | `453502c8` | 4 | 2026-08-12 |
| [Chapter 03: Installing Proxmox VE](03-installing-proxmox-ve.md) | 2026-07-21 | `453502c8` | 5 | 2026-08-12 |
| [Chapter 04: The No-Subscription Repository, Updates, and Core Services](04-no-subscription-repository-updates-and-core-services.md) | 2026-07-21 | `453502c8` | 4 | 2026-08-12 |
| [Chapter 05: Network Architecture — Management NIC, VLAN Trunk, and Bridges](05-network-architecture-management-nic-vlan-trunk-and-bridges.md) | 2026-07-21 | `453502c8` | 7 | 2026-12-05 |
| [Chapter 06: Proxmox Storage — The `river` Datastore and ISO Repository](06-proxmox-storage-the-river-datastore-and-iso-repository.md) | 2026-07-21 | `453502c8` | 4 | 2026-08-12 |
| [Chapter 07: Building the ISO Library](07-building-the-iso-library.md) | 2026-07-21 | `453502c8` | 6 | 2026-12-07 |
| [Chapter 08: Deploying the Virtual Machines](08-deploying-the-virtual-machines.md) | 2026-07-21 | `453502c8` | 26 | 2026-08-15 |
| [Chapter 09: Validation, Troubleshooting, and Operations](09-validation-troubleshooting-and-operations.md) | 2026-07-21 | `453502c8` | 6 | 2026-12-05 |
| [Chapter 10: Appendix — Virtual Machine Inventory and Access Reference](10-appendix-virtual-machine-inventory-and-access-reference.md) | 2026-08-15 | `0b4c5f7f` | 3 | 2026-08-20 |
| [README.md](../README.md) | 2026-07-21 | `453502c8` | 8 | 2026-08-15 |
| [INDEX.md](../INDEX.md) | 2026-07-21 | `453502c8` | 7 | 2026-08-15 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-21 | `453502c8` | 2 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 40 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 40 labs have a **Rollback** step, which reverts what the lab changed.
- 9 of 10 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-07-21, and its last change before this chapter was on 2026-12-07.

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
  each chapter.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The volume was added on 2026-07-21 in commit `453502c8`, *Add Volume XXVI — Proxmox Virtualization Lab on Dell PowerEdge R640*.
The commit added 12 files of this volume, and changed files of 2 other volumes at the same time: `volume-001-enterprise-engineering-foundations`, `volume-999-reference-library`.
Its message names Claude Opus 4.8 as co-author.
The message also says what the content was checked against, and when.
Read it in full with `git show 453502c8`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-21 | `785fc037` | — | Add NetBox as a tenth VM to Volume XXVI | 10 |
| 2026-07-21 | `b5fe239f` | — | Add IPv4 and IPv6 appendix tables to Volume XXVI | 2 |
| 2026-07-21 | `7f87aaf8` | — | Rename the IPv6 appendix column to Prefix Length | 1 |
| 2026-07-22 | `adfe9487` | — | Drop the spec-corrections note and make the volume float collapsible | 2 |
| 2026-07-22 | `cf5f33ed` | — | Create Volume XCVII — Master Appendices, the single home for appendices | 2 |
| 2026-07-25 | `2e1a9902` | — | Backfill Volumes I, II, and XXVI with 104 hands-on labs (outage batch) | 9 |
| 2026-07-29 | `c8c05633` | v1.2.99 | Moved the three reference volumes to the numbers 997, 998, and 999 (many volumes) | 2 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 12 |
| 2026-08-06 | `bcde8cb5` | — | Ship v1.2.183 — Volumes CLXV–CLXX, Vol 999 Ch 10, Proxmox + FortiGate labs | 5 |
| 2026-08-07 | `705dcec8` | — | Add v1.2.187 — Vol XXVI Ch 05 Linux bond (LACP) web-UI walkthrough | 1 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 2 |
| 2026-08-13 | `512f0687` | v1.2.230 | Vol 26 Ch08: document the live R640 Fortinet security-lab VM inventory | 1 |
| 2026-08-13 | `c88aa3c2` | v1.2.234 | Vol 26 Ch08: add Lab 8.6 — copy an image to the Proxmox node, place it on river, import, and boot end to end | 1 |
| 2026-08-13 | `9408a361` | v1.2.235 | Vol 26 Ch08: reorder image-deploy labs into logical order — 8.5 copy-to-server first, 8.6 import-and-boot | 1 |
| 2026-08-13 | `f7a45f08` | v1.2.236 | Vol 26 Ch08 Lab 8.5: clarify scp-push vs wget-pull — wget fetches from a URL/server, not the workstation filesystem | 1 |
| 2026-08-13 | `10615867` | v1.2.238 | Vol 26 Ch08 Lab 8.5: document the web-UI Import upload with server-side checksum (Hash algorithm field); correct the ISO-only claim | 1 |
| 2026-08-13 | `e6bf30fd` | v1.2.239 | Vol 26 Ch08 Lab 8.6: add the GUI import route — Create-VM won't attach a qcow2; Import Hard Disk targets an existing VM and lands an Unused Disk to attach + boot | 1 |
| 2026-08-13 | `73aa76e1` | v1.2.240 | Vol 26 Ch08 Lab 8.6: remove the GUI import-into-VM route for qcow2 — keep the CLI qm importdisk path | 1 |
| 2026-08-13 | `dc3608e7` | v1.2.241 | Vol 26 Ch08 Lab 8.5: add two house-style SVG figures of the web-UI upload — the Upload dialog with the MD5 checksum field, and the 'checksum verified / TASK OK' task output | 1 |
| 2026-08-14 | `c77d2a6b` | — | Fix code-fence id leaks; match Vol 26 Lab 8.6 FortiGate build to FGT-3 | 1 |
| 2026-08-14 | `4c26f00a` | — | Vol 26 Lab 8.6: verification steps, FortiGate bring-up, nested import path | 1 |
| 2026-08-14 | `65930935` | — | Vol 26 Lab 8.6 full FortiGate bring-up + Vol 19 CLI licensing step | 1 |
| 2026-08-14 | `4312c673` | — | Vol 19 eval-license console transcripts + Vol 26 hostname-prompt fix | 1 |
| 2026-08-14 | `d5e787a9` | — | Vol 26 Ch08: add Lab 8.7 (FortiGate ISFW cells + FGCP HA build) + hostname fix | 1 |
| 2026-08-14 | `0ab0cfec` | — | v1.2.251: fold live A-A HA lessons into Vol 19 Ch05 + Vol 26 Lab 8.7 | 1 |
| 2026-08-15 | `96119342` | — | Ship v1.2.252: live active-active HA lessons folded into the Fortinet HA labs | 1 |
| 2026-08-15 | `dd44a011` | — | Ship v1.2.253: reconcile Vol 26 Ch08 live VM inventory | 1 |
| 2026-08-15 | `d3bcff6d` | — | Ship v1.2.254: correct ems-win OS in Vol 26 Ch08 inventory | 1 |
| 2026-08-15 | `0b4c5f7f` | — | Ship v1.2.255: add Vol 26 Ch10 appendix — VM inventory and access reference | 3 |
| 2026-08-15 | `2f1d59e6` | — | Ship v1.2.256: add third (vmbr1) mgmt NIC to the c109 Alpine cells | 2 |
| 2026-08-15 | `3ea32893` | — | Ship v1.2.257: full-move c109 cells to vmbr1-only management | 2 |
| 2026-08-15 | `7b8d9fb7` | — | Ship v1.2.258: Lab 6.4 site-to-site IPsec run live on the A-A cluster | 1 |
| 2026-08-20 | `bf774eb6` | v1.2.274 | Vol 26 Ch09/Ch10: document the serial-console (qm terminal) VM access path | 2 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |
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

Volume XXVI was first written on 2026-07-21 and last changed on 2026-12-07, before this chapter. Its
10 chapters hold 40 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

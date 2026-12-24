# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XXI was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XXI, *Ubuntu Server and Cloud 26.04 LTS*, has 9 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Installation, Autoinstall, Ubuntu Pro, Repositories, and Landscape](01-installation-autoinstall-ubuntu-pro-repositories-and-landscape.md) | 2026-07-18 | `f2548dd8` | 9 | 2026-12-05 |
| [Chapter 02: Essential Tools, Shell Scripting, APT, and Snap Management](02-essential-tools-shell-scripting-apt-and-snap-management.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 03: Boot, systemd, Processes, Logging, and Scheduled Work](03-boot-systemd-processes-logging-and-scheduled-work.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 04: Identity, Privilege, SSH, Netplan, and Firewalling](04-identity-privilege-ssh-netplan-and-firewalling.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 05: Storage, LVM, Filesystems, Swap, and Shared-Storage Services](05-storage-lvm-filesystems-swap-and-shared-storage-services.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 06: AppArmor, Permissions, Cryptography, and System Hardening](06-apparmor-permissions-cryptography-and-system-hardening.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 07: DNS, NTP, DHCP, Web, Database, and Common Server Services](07-dns-ntp-dhcp-web-database-and-common-server-services.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 08: Docker, LXD, Canonical Kubernetes, and OpenShift Interoperability](08-docker-lxd-canonical-kubernetes-and-openshift-interoperability.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 09: Cloud-init, MAAS, Juju, Ansible, Landscape, Operations, and Capstone](09-cloud-init-maas-juju-ansible-landscape-operations-and-capstone.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [README.md](../README.md) | 2026-07-18 | `f2548dd8` | 6 | 2026-12-07 |
| [INDEX.md](../INDEX.md) | 2026-07-18 | `f2548dd8` | 1 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-18 | `f2548dd8` | 1 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 39 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 39 labs have a **Rollback** step, which reverts what the lab changed.
- 9 of 9 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-07-18, and its last change before this chapter was on 2026-12-07.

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

The volume was added on 2026-07-18 in commit `f2548dd8`, *Complete chapters for volumes III, IV, VII, IX, XII, XVII, XX, XXI, XXII; add partial progress for remaining volumes*.
The commit added 12 files of this volume, and changed files of 22 other volumes at the same time: `volume-002-network-engineering-foundations`, `volume-003-cisco-enterprise-networking`, `volume-004-enterprise-systems-administration`, `volume-005-vmware-virtualization`, `volume-006-enterprise-storage-data-protection`, `volume-007-cloud-infrastructure`, `volume-008-containers-platform-engineering`, `volume-009-infrastructure-automation`, `volume-010-enterprise-cybersecurity`, `volume-011-observability-enterprise-operations`, `volume-012-resilience-lifecycle-management`, `volume-013-integrated-enterprise-labs`, `volume-014-red-hat-enterprise-linux-10`, `volume-015-forescout-platform-certifications`, `volume-016-palo-alto-networks-security`, `volume-017-aws-architecture-security`, `volume-018-gigamon-network-visibility`, `volume-019-fortinet-network-security`, `volume-020-wireshark-packet-analysis`, `volume-022-dell-openmanage-enterprise`, `volume-023-dell-idrac-9-10-administration`, `volume-999-reference-library`.
Its message names no co-author.
Read it in full with `git show f2548dd8`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-18 | `7ea645fa` | — | Turned prose mentions of chapters and volumes into links, resolved against book.yml (many volumes) | 6 |
| 2026-07-19 | `80116c6b` | — | Linked the external citations of the References sections to their sources (many volumes) | 9 |
| 2026-07-19 | `196ff575` | — | Add lab topology and flow diagrams to Volume XXI (Ubuntu Server and Cloud 26.04 LTS) | 9 |
| 2026-07-19 | `9c521ba8` | — | Fix broken diagram image paths in Volumes XXI, XXII, XXIII, and XCIX | 9 |
| 2026-07-20 | `98e7714e` | — | Replace the speculative Ubuntu certification row with Canonical Academy | 1 |
| 2026-07-20 | `926693ee` | — | Add a fourteen-week plan covering all four Canonical Academy exams | 1 |
| 2026-07-21 | `d1878367` | — | Add walkthroughs for Ubuntu, Palo Alto, and AWS Security | 1 |
| 2026-07-21 | `e0899d67` | — | Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending (many volumes) | 9 |
| 2026-07-25 | `27812e2b` | — | Backfill Volume XXI (Ubuntu Server 26.04) with 39 runnable labs | 9 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 12 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 2 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 5 placeholders in 1 file, and changes no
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

Volume XXI was first written on 2026-07-18 and last changed on 2026-12-07, before this chapter. Its
9 chapters hold 39 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

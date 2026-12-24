# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CLXXIV was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CLXXIV, *NSE 5 FortiSwitch Lab (Real Switch and FortiGate-Only)*, has 12 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Lab Overview, Topology, and Exam Map](01-lab-overview-topology-and-exam-map.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-11-04 |
| [Chapter 02: Lab Preparation](02-lab-preparation.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-12-05 |
| [Chapter 03: FortiLink Provisioning and the Managed-Switch Lifecycle](03-fortilink-provisioning-and-the-managed-switch-lifecycle.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-12-05 |
| [Chapter 04: VLANs, Switch Ports, Transceivers, and Routing](04-vlans-switch-ports-transceivers-and-routing.md) | 2026-10-17 | `7d06cd5c` | 0 | — |
| [Chapter 05: Spanning Tree and Loop Protection](05-spanning-tree-and-loop-protection.md) | 2026-10-17 | `7d06cd5c` | 0 | — |
| [Chapter 06: Layer 2 Design: FortiLink Redundancy, Stacking, and MCLAG](06-layer-2-design-fortilink-redundancy-stacking-and-mclag.md) | 2026-10-17 | `7d06cd5c` | 0 | — |
| [Chapter 07: Port Security: 802.1X, MAB, Dynamic VLANs, and MAC Limits](07-port-security-8021x-mab-dynamic-vlans-and-mac-limits.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-12-05 |
| [Chapter 08: Filtering, Antispoofing, ACLs, and VLAN Security](08-filtering-antispoofing-acls-and-vlan-security.md) | 2026-10-17 | `7d06cd5c` | 2 | 2026-12-12 |
| [Chapter 09: NAC, Dynamic Port Policies, Quarantine, and Multicast](09-nac-dynamic-port-policies-quarantine-and-multicast.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-12-05 |
| [Chapter 10: QoS, LLDP-MED, and Multi-Tenancy](10-qos-lldp-med-and-multi-tenancy.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-12-05 |
| [Chapter 11: Standalone FortiSwitch: Layer 2, Layer 3, and FortiEdge Cloud](11-standalone-fortiswitch-layer-2-layer-3-and-fortiedge-cloud.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-11-04 |
| [Chapter 12: Monitoring, Troubleshooting, Hardening, and Teardown](12-monitoring-troubleshooting-hardening-and-teardown.md) | 2026-10-17 | `7d06cd5c` | 3 | 2026-12-12 |
| [README.md](../README.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-11-04 |
| [INDEX.md](../INDEX.md) | 2026-10-17 | `7d06cd5c` | 1 | 2026-11-04 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-10-17 | `7d06cd5c` | 0 | — |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 54 labs, each under a `### Lab` heading in a Hands-On Lab section.
- 50 of the 54 labs have a **Rollback** step, which reverts what the lab changed.
- 11 of 12 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-10-17, and its last change before this chapter was on 2026-12-12.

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

The volume was added on 2026-10-17 in commit `7d06cd5c`, *Add Volume CLXXIV: NSE 5 FortiSwitch Lab*.
The commit added 15 files of this volume, and changed files of 2 other volumes at the same time: `volume-019-fortinet-network-security`, `volume-997-master-appendices`.
Its message names Claude Opus 5.5 as co-author.
Read it in full with `git show 7d06cd5c`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-11-04 | `1f52d4f2` | — | Vol CCI: new FortiSwitch STIG and SRG Mapping volume; move FortiSwitch chapters from Vol CLXXII | 6 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 6 |
| 2026-12-12 | `27e38be3` | — | Vol CCI: corrections from the fourth review of the lab renumbering | 2 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 784 placeholders in 13 files, and changes no
command. Placeholders that quote the syntax of a Fortinet document stay as that document
writes them.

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

Volume CLXXIV was first written on 2026-10-17 and last changed on 2026-12-12, before this chapter. Its
12 chapters hold 54 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

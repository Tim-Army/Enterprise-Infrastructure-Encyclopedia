# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume V was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume V, *VMware Virtualization*, has 20 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 1: VMware Virtualization Architecture and Design](01-vmware-virtualization-architecture-and-design.md) | 2026-07-18 | `3df0c7e0` | 8 | 2026-12-07 |
| [Chapter 2: ESXi Installation, Configuration, and Host Operations](02-esxi-installation-configuration-and-host-operations.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-13 |
| [Chapter 3: vCenter Server Deployment, Identity, and Recovery](03-vcenter-server-deployment-identity-and-recovery.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-12-07 |
| [Chapter 4: vSphere Virtual Networking](04-vsphere-virtual-networking.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 5: Virtual Machine Lifecycle and Resource Management](05-virtual-machine-lifecycle-and-resource-management.md) | 2026-07-18 | `3df0c7e0` | 9 | 2026-12-07 |
| [Chapter 6: vSphere Storage and vSAN](06-vsphere-storage-and-vsan.md) | 2026-07-18 | `3df0c7e0` | 8 | 2026-08-13 |
| [Chapter 7: vSphere Availability, Mobility, and Cluster Services](07-vsphere-availability-mobility-and-cluster-services.md) | 2026-07-18 | `3df0c7e0` | 7 | 2026-08-12 |
| [Chapter 8: vSphere and NSX Security Architecture](08-vsphere-and-nsx-security-architecture.md) | 2026-07-18 | `3df0c7e0` | 9 | 2026-12-07 |
| [Chapter 9: vSphere Lifecycle, Automation, Observability, and Troubleshooting](09-vsphere-lifecycle-automation-observability-and-troubleshooting.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 10: Installing VMware NSX](10-installing-vmware-nsx.md) | 2026-07-18 | `f2548dd8` | 10 | 2026-08-13 |
| [Chapter 11: Configuring VMware NSX](11-configuring-vmware-nsx.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-08-12 |
| [Chapter 12: VCP Network Virtualization 2V0-41.24 Exam Preparation](12-vcp-network-virtualization-2v0-41-24-exam-preparation.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 13: VCP VMware Cloud Foundation Support 2V0-15.25 Exam Preparation](13-vcp-vmware-cloud-foundation-support-2v0-15-25-exam-preparation.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 14: VCP VMware Cloud Foundation Administrator 2V0-17.25 Exam Preparation](14-vcp-vmware-cloud-foundation-administrator-2v0-17-25-exam-preparation.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 15: VCP VMware vSphere Foundation Administrator 2V0-16.25 Exam Preparation](15-vcp-vmware-vsphere-foundation-administrator-2v0-16-25-exam-preparation.md) | 2026-07-18 | `f2548dd8` | 9 | 2026-08-13 |
| [Chapter 16: VCP VMware vSphere Foundation Support 2V0-18.25 Exam Preparation](16-vcp-vmware-vsphere-foundation-support-2v0-18-25-exam-preparation.md) | 2026-07-18 | `071121e7` | 7 | 2026-08-12 |
| [Chapter 17: Completing the VCP Tier — Data Center Virtualization, VCF Architect, Avi, Private Cloud Security, and Cloud Operations](17-completing-the-vcp-tier-dcv-vcf-architect-avi-and-private-cloud-security.md) | 2026-07-23 | `e49c1372` | 7 | 2026-12-07 |
| [Chapter 18: The VCAP Advanced Professional Tier — VCF 9.0 Role Exams, DCV Design, and NV Deploy](18-the-vcap-advanced-professional-tier-vcf-9-0-role-exams-dcv-design-and-nv-deploy.md) | 2026-07-23 | `e49c1372` | 7 | 2026-12-07 |
| [Chapter 19: VCDX — The Distinguished Expert Design-Defense Discipline](19-vcdx-the-distinguished-expert-design-defense-discipline.md) | 2026-07-23 | `e49c1372` | 7 | 2026-12-07 |
| [Chapter 20: VMware Telco Cloud, and Keeping the Certification Program Current](20-vmware-telco-cloud-and-keeping-the-certification-program-current.md) | 2026-07-23 | `e49c1372` | 4 | 2026-08-12 |
| [README.md](../README.md) | 2026-07-18 | `071121e7` | 17 | 2026-12-07 |
| [INDEX.md](../INDEX.md) | 2026-07-18 | `82b23fb4` | 2 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-18 | `90d7e774` | 2 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 340 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 340 labs have a **Rollback** step, which reverts what the lab changed.
- 20 of 20 chapters have a Lab Verification section, and every sign-off is pending.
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
  each chapter and in the [README](../README.md), which records what was checked and when.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The first files of the volume were added on 2026-07-18, in 5 commits:

- `3df0c7e0`: First pass of chapter content for the first 24 volumes, written by parallel authoring agents; the run stopped at a usage limit, so most volumes were left incomplete.
- `f2548dd8`: Completed the chapters of Volumes III, IV, VII, IX, XII, XVII, XX, XXI, and XXII with their README, INDEX, and GLOSSARY, and continued the others.
- `071121e7`: Completed Volumes II, XVI, XVIII, and XIX, and added the remaining GLOSSARY files.
- `82b23fb4`: Add Volume VIII glossary.
- `90d7e774`: Complete Volume V — VMware Virtualization (16 chapters).

Read a message in full with `git show <commit>`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-18 | `7ca6ce85` | — | Generate pnpm-lock.yaml and get CI validation passing | 4 |
| 2026-07-18 | `7ea645fa` | — | Turned prose mentions of chapters and volumes into links, resolved against book.yml (many volumes) | 15 |
| 2026-07-19 | `80116c6b` | — | Linked the external citations of the References sections to their sources (many volumes) | 16 |
| 2026-07-19 | `30db501e` | — | Add lab topology diagram to Volume V, Chapter 10 | 1 |
| 2026-07-19 | `e12d232f` | — | Add IP addresses to the Chapter 10 lab topology diagram | 1 |
| 2026-07-19 | `a2f0e986` | — | Add lab diagrams to the remaining 15 Volume V chapters (VMware Virtualization) | 15 |
| 2026-07-19 | `54079f3d` | — | Fix seven more references wrapped onto an ordered-list marker | 1 |
| 2026-07-20 | `e86f52b9` | — | Add VMware exam mechanics and materials to Volume V | 1 |
| 2026-07-20 | `6399664d` | — | Correct the VMware lab licensing advice | 1 |
| 2026-07-20 | `e6b2fe94` | — | Map Volume V to VMware Hands-on Labs | 1 |
| 2026-07-20 | `729183f1` | — | Point the NSX lab gap at Learning@Broadcom | 1 |
| 2026-07-20 | `0d5a734c` | — | Map each VMware exam to its official course | 1 |
| 2026-07-20 | `477f98dc` | — | Correct and extend the Hands-on Labs mapping from the full catalog | 1 |
| 2026-07-20 | `e0a4923d` | — | Warn that HOL product filters miss labs, and that 9.1 labs outrun the exams | 1 |
| 2026-07-21 | `d6d4e894` | — | Add certification walkthroughs for VMware VCP and Red Hat RHCSA | 1 |
| 2026-07-21 | `5ae8db8f` | — | Currency-check every exam code against vendor primary sources | 1 |
| 2026-07-21 | `e0899d67` | — | Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending (many volumes) | 16 |
| 2026-07-23 | `e49c1372` | — | Give VMware the full Broadcom certification treatment (Volume V ch17-20 + appendix 07) | 7 |
| 2026-07-23 | `66ecc1e0` | — | Give AWS the full certification treatment (Volume XVII ch10-13 + appendix 08) | 1 |
| 2026-07-24 | `19b66747` | — | Backfill Volume V (VMware) with topic-level walkthrough labs | 10 |
| 2026-07-25 | `1194a6ff` | — | Backfill Volume V (VMware) remaining 12 chapters with hands-on labs | 12 |
| 2026-07-29 | `c8c05633` | v1.2.99 | Moved the three reference volumes to the numbers 997, 998, and 999 (many volumes) | 5 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 23 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 19 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 6 |
| 2026-08-13 | `a4fb5c6a` | v1.2.232 | VMware currency + VCP-CO: retire VCAP-DCV Design/NV Deploy (confirmed via Pearson VUE); add VCP-CO (2V0-32.24) to Volume V ch17 with 55 per-objective Aria labs | 4 |
| 2026-08-13 | `493c7e7c` | v1.2.233 | Add VCP-CO (2V0-32.24) study plan to Volume V — six-week Aria-stack plan weighted to the S4/S7 heavy sections | 1 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 10 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 62 placeholders in 10 files, and changes no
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

Volume V was first written on 2026-07-18 and last changed on 2026-12-07, before this chapter. Its
20 chapters hold 340 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

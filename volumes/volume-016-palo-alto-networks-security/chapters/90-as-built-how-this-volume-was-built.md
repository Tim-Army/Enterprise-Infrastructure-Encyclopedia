# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XVI was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XVI, *Palo Alto Networks Security*, has 12 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Cybersecurity Apprentice Foundations](01-cybersecurity-apprentice-foundations.md) | 2026-07-18 | `3df0c7e0` | 8 | 2026-08-12 |
| [Chapter 02: Cybersecurity Practitioner and Platform Portfolio](02-cybersecurity-practitioner-and-platform-portfolio.md) | 2026-07-18 | `3df0c7e0` | 7 | 2026-08-12 |
| [Chapter 03: VM-Series Deployment, Licensing, and Bootstrap](03-vm-series-deployment-licensing-and-bootstrap.md) | 2026-07-18 | `f2548dd8` | 10 | 2026-12-07 |
| [Chapter 04: PAN-OS Networking, NAT, Routing, and High Availability](04-pan-os-networking-nat-routing-and-high-availability.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 05: Application, Identity, Threat, and Data Security Policy](05-application-identity-threat-and-data-security-policy.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 06: Panorama Installation, Central Management, and Logging](06-panorama-installation-central-management-and-logging.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 07: Firewall Operations, Troubleshooting, Upgrades, and Automation](07-firewall-operations-troubleshooting-upgrades-and-automation.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 08: Role-Based Certification Portfolio and Enterprise Capstone](08-role-based-certification-portfolio-and-enterprise-capstone.md) | 2026-07-18 | `f2548dd8` | 11 | 2026-12-05 |
| [Chapter 09: Cloud Security Professional and the Cortex Cloud Platform](09-cortex-cloud-security-professional.md) | 2026-07-18 | `f2548dd8` | 9 | 2026-12-07 |
| [Chapter 10: The Cortex Platform and the Security Operations Track](10-cortex-platform-and-the-security-operations-track.md) | 2026-07-22 | `27019ac6` | 4 | 2026-12-07 |
| [Chapter 11: Cortex XSIAM and XDR — Analyst and Engineer](11-cortex-xsiam-and-xdr-analyst-and-engineer.md) | 2026-07-22 | `27019ac6` | 3 | 2026-08-12 |
| [Chapter 12: XSOAR Automation and the Cloud Security Engineer](12-xsoar-automation-and-cloud-security-engineer.md) | 2026-07-22 | `27019ac6` | 4 | 2026-12-07 |
| [README.md](../README.md) | 2026-07-18 | `f2548dd8` | 5 | 2026-07-29 |
| [INDEX.md](../INDEX.md) | 2026-07-18 | `f2548dd8` | 3 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-18 | `071121e7` | 2 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 84 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 84 labs have a **Rollback** step, which reverts what the lab changed.
- 12 of 12 chapters have a Lab Verification section, and every sign-off is pending.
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

The first files of the volume were added on 2026-07-18, in 3 commits:

- `3df0c7e0`: First pass of chapter content for the first 24 volumes, written by parallel authoring agents; the run stopped at a usage limit, so most volumes were left incomplete.
- `f2548dd8`: Completed the chapters of Volumes III, IV, VII, IX, XII, XVII, XX, XXI, and XXII with their README, INDEX, and GLOSSARY, and continued the others.
- `071121e7`: Completed Volumes II, XVI, XVIII, and XIX, and added the remaining GLOSSARY files.

Read a message in full with `git show <commit>`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-18 | `7ea645fa` | — | Turned prose mentions of chapters and volumes into links, resolved against book.yml (many volumes) | 9 |
| 2026-07-19 | `80116c6b` | — | Linked the external citations of the References sections to their sources (many volumes) | 9 |
| 2026-07-19 | `22608304` | — | Add lab flow/topology diagrams to Volume XVI (Palo Alto Networks Security) | 9 |
| 2026-07-19 | `a0b712fb` | — | Stop wrapped chapter references from splitting their bullet | 1 |
| 2026-07-20 | `1ae462cf` | — | Replace retired PCNSA/PCNSE coverage with the current Palo Alto portfolio | 5 |
| 2026-07-21 | `d1878367` | — | Add walkthroughs for Ubuntu, Palo Alto, and AWS Security | 1 |
| 2026-07-21 | `5ade5130` | — | Currency-check Palo Alto and Canonical; fix one Palo Alto cert name | 2 |
| 2026-07-21 | `e0899d67` | — | Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending (many volumes) | 9 |
| 2026-07-22 | `27019ac6` | — | Extend Volume XVI with the Cortex SecOps and Cloud Security tracks | 5 |
| 2026-07-24 | `e8096d3d` | — | Backfill Volume XVI (Palo Alto Networks) with topic-level walkthrough labs | 13 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 15 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 12 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 1 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 5 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 16 placeholders in 5 files, and changes no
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

Volume XVI was first written on 2026-07-18 and last changed on 2026-12-07, before this chapter. Its
12 chapters hold 84 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

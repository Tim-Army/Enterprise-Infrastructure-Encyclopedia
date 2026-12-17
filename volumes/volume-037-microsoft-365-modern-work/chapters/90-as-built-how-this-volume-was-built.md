# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XXXVII was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XXXVII, *Microsoft 365 and Modern Work*, has 11 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Microsoft 365 and the Modern Work Platform](01-microsoft-365-and-the-modern-work-platform.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 02: Microsoft Entra ID — Identities, Groups, Devices, and Roles](02-microsoft-entra-id-identities-groups-devices-and-roles.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 03: Authentication and Access — MFA, Passwordless, and Conditional Access](03-authentication-and-access-mfa-passwordless-and-conditional-access.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 04: Identity Governance and Hybrid Identity](04-identity-governance-and-hybrid-identity.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 05: Microsoft Intune — Enrollment and Device Management](05-microsoft-intune-enrollment-and-device-management.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 06: Compliance Policies, Configuration Profiles, and Endpoint Security](06-compliance-policies-configuration-profiles-and-endpoint-security.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 07: Application Management and Windows Autopilot](07-application-management-and-windows-autopilot.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 08: Exchange Online — Recipients, Mail Flow, and Protection](08-exchange-online-recipients-mail-flow-and-protection.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 09: SharePoint Online, OneDrive, and Microsoft Teams](09-sharepoint-online-onedrive-and-microsoft-teams.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 10: Microsoft Purview — Information Protection, DLP, Retention, and Compliance](10-microsoft-purview-information-protection-dlp-retention-and-compliance.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-08-12 |
| [Chapter 11: Microsoft Defender XDR, Secure Score, Copilot Governance, and Capstone](11-microsoft-defender-xdr-secure-score-copilot-governance-and-capstone.md) | 2026-07-26 | `c6bb125e` | 3 | 2026-12-07 |
| [README.md](../README.md) | 2026-07-26 | `c6bb125e` | 2 | 2026-12-05 |
| [INDEX.md](../INDEX.md) | 2026-07-26 | `c6bb125e` | 1 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-26 | `c6bb125e` | 1 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 44 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 44 labs have a **Rollback** step, which reverts what the lab changed.
- 11 of 11 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-07-26, and its last change before this chapter was on 2026-12-07.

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

The volume was added on 2026-07-26 in commit `c6bb125e`, *Add Volume XXXVII — Microsoft 365 and Modern Work, ship v1.2.39*.
The commit added 14 files of this volume.
Its message names Claude Opus 4.8 as co-author.
The message also says what the content was checked against, and when.
Read it in full with `git show c6bb125e`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 14 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 11 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 1 |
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

Volume XXXVII was first written on 2026-07-26 and last changed on 2026-12-07, before this chapter. Its
11 chapters hold 44 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

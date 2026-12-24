# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume XIX was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume XIX, *Fortinet NSE Certification Program*, has 16 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: NSE 1 Cybersecurity Awareness and Digital Safety](01-nse-1-cybersecurity-awareness-and-digital-safety.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 02: NSE 2 Threat Landscape, Security Technologies, and Fortinet Portfolio](02-nse-2-threat-landscape-security-technologies-and-fortinet-portfolio.md) | 2026-07-18 | `f2548dd8` | 9 | 2026-12-07 |
| [Chapter 03: NSE 3 Security Fabric and FortiGate Operator Foundations](03-nse-3-security-fabric-and-fortigate-operator-foundations.md) | 2026-07-18 | `f2548dd8` | 10 | 2026-12-07 |
| [Chapter 04: FortiGate First Deployment, Licensing, Management, and Hardening](04-fortigate-first-deployment-licensing-management-and-hardening.md) | 2026-07-18 | `f2548dd8` | 23 | 2026-12-07 |
| [Chapter 05: Interfaces, Routing, NAT, Virtual Domains, and High Availability](05-interfaces-routing-nat-virtual-domains-and-high-availability.md) | 2026-07-18 | `f2548dd8` | 21 | 2026-08-15 |
| [Chapter 06: Firewall Policy, Authentication, VPN, and Zero-Trust Access](06-firewall-policy-authentication-vpn-and-zero-trust-access.md) | 2026-07-18 | `f2548dd8` | 22 | 2026-12-07 |
| [Chapter 07: FortiGuard Security Profiles, SSL Inspection, and Threat Prevention](07-fortiguard-security-profiles-ssl-inspection-and-threat-prevention.md) | 2026-07-18 | `f2548dd8` | 17 | 2026-12-05 |
| [Chapter 08: SD-WAN, Operations, Central Management, Automation, and Troubleshooting](08-sd-wan-operations-central-management-automation-and-troubleshooting.md) | 2026-07-18 | `f2548dd8` | 14 | 2026-08-19 |
| [Chapter 09: NSE 4 FortiOS Administrator Training and Enterprise Capstone](09-nse-4-fortios-administrator-training-and-enterprise-capstone.md) | 2026-07-18 | `f2548dd8` | 16 | 2026-08-21 |
| [Chapter 10: The Restored NSE Program and the Four Tracks](10-the-restored-nse-program-and-the-four-tracks.md) | 2026-07-22 | `83d8d055` | 6 | 2026-10-17 |
| [Chapter 11: Secure Networking Upper Levels — Switching, Wireless, and Management](11-secure-networking-upper-levels-switching-wireless-and-management.md) | 2026-07-22 | `83d8d055` | 7 | 2026-12-07 |
| [Chapter 12: Security Operations Track — FortiAnalyzer, SIEM, SOAR, and EDR](12-security-operations-track-fortianalyzer-siem-soar-and-edr.md) | 2026-07-22 | `83d8d055` | 6 | 2026-12-07 |
| [Chapter 13: Cloud Security Track — FortiWeb, CNAPP, Mail, and Public Cloud](13-cloud-security-track-fortiweb-cnapp-mail-and-public-cloud.md) | 2026-07-22 | `83d8d055` | 6 | 2026-12-07 |
| [Chapter 14: SASE Track — FortiSASE, SD-WAN, and the Secure Edge](14-sase-track-fortisase-sd-wan-and-the-secure-edge.md) | 2026-07-22 | `83d8d055` | 6 | 2026-12-07 |
| [Chapter 15: NSE 8 Expert Practical and Certification Operations](15-nse-8-expert-practical-and-certification-operations.md) | 2026-07-22 | `83d8d055` | 5 | 2026-12-05 |
| [Chapter 16: FortiGate 7.6 Operator Practice Exam and Self-Check](16-fortigate-7-6-operator-practice-exam-and-self-check.md) | 2026-09-01 | `9502d2ef` | 3 | 2026-12-07 |
| [README.md](../README.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-12-05 |
| [INDEX.md](../INDEX.md) | 2026-07-18 | `f2548dd8` | 2 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-18 | `071121e7` | 2 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 85 labs, each under a `### Lab` heading in a Hands-On Lab section.
- All 85 labs have a **Rollback** step, which reverts what the lab changed.
- 16 of 16 chapters have a Lab Verification section, and every sign-off is pending.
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

The first files of the volume were added on 2026-07-18, in 2 commits:

- `f2548dd8`: Completed the chapters of Volumes III, IV, VII, IX, XII, XVII, XX, XXI, and XXII with their README, INDEX, and GLOSSARY, and continued the others.
- `071121e7`: Completed Volumes II, XVI, XVIII, and XIX, and added the remaining GLOSSARY files.

Read a message in full with `git show <commit>`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-18 | `7ca6ce85` | — | Generate pnpm-lock.yaml and get CI validation passing | 1 |
| 2026-07-18 | `7ea645fa` | — | Turned prose mentions of chapters and volumes into links, resolved against book.yml (many volumes) | 9 |
| 2026-07-19 | `80116c6b` | — | Linked the external citations of the References sections to their sources (many volumes) | 9 |
| 2026-07-19 | `8f7aae6a` | — | Add lab flow/topology diagrams to Volume XIX (Fortinet Network Security) | 9 |
| 2026-07-19 | `54079f3d` | — | Fix seven more references wrapped onto an ordered-list marker | 1 |
| 2026-07-20 | `9d474dc3` | — | Record Fortinet's return to NSE levels, and sync the mirrored blueprint table | 1 |
| 2026-07-21 | `78d555ed` | — | Add certification walkthroughs for Fortinet NSE 4 and Gigamon GCP | 1 |
| 2026-07-21 | `e0899d67` | — | Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending (many volumes) | 9 |
| 2026-07-22 | `83d8d055` | — | Add Volume XXXIII — Fortinet NSE Program (SecOps, Cloud, SASE) — and its appendix | 6 |
| 2026-07-22 | `292a68cf` | — | Consolidate Fortinet into one volume; add exam-end-date column; four-digit zips | 9 |
| 2026-07-24 | `25bc9571` | — | Backfill Volume XIX (Fortinet NSE) with 67 hands-on walkthrough labs | 15 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 18 |
| 2026-08-06 | `bcde8cb5` | — | Ship v1.2.183 — Volumes CLXV–CLXX, Vol 999 Ch 10, Proxmox + FortiGate labs | 1 |
| 2026-08-07 | `3032028b` | — | Fix v1.2.189 — Vol XIX Lab 4.3 hardening lab: real-world gotcha + 7.6 CLI fix | 1 |
| 2026-08-07 | `4e388807` | — | Vol XIX Lab 4.3: stronger-MFA brokers (RSA SecurID via RADIUS, passkeys/FIDO2 via SAML) | 1 |
| 2026-08-07 | `19561135` | — | Vol XIX Lab 6.1: note iprope lookup rejects ICMP on FortiOS 7.6 | 1 |
| 2026-08-07 | `68b5f215` | — | Vol XIX Ch04: gotcha — unlicensed FortiGate-VM forwards no traffic | 1 |
| 2026-08-07 | `8095990d` | — | Vol XIX: LENC-image + eval-license gotchas (Ch04), hypervisor-tagging variant (Ch05 Lab 5.1) | 2 |
| 2026-08-07 | `4789503b` | — | Vol XIX Lab 4.3: email-OTP teardown + strong-crypto is eval-gated (breaks STARTTLS OTP) | 1 |
| 2026-08-07 | `c1d216f2` | — | Vol XIX Lab 4.3: lessons-learned capstone from the live eval-VM deploy | 1 |
| 2026-08-08 | `47648b66` | — | Vol XIX Ch08: FortiOS scripting — auto-script, CLI-script stitch action, and the no-shell boundary | 1 |
| 2026-08-08 | `65589945` | — | Vol XIX Lab 6.3: build the GUI client that completes the captive-portal challenge | 1 |
| 2026-08-08 | `20f60456` | — | Vol XIX Lab 6.3: fold in how the captive-portal challenge works end to end | 1 |
| 2026-08-08 | `80d26af1` | — | Vol XIX Lab 6.3: add viewing failed logins in the event log + the failure-mode table | 1 |
| 2026-08-08 | `804f6d75` | — | Vol XIX Lab 6.4: fold in the two-FortiGate site-to-site IPsec findings | 1 |
| 2026-08-08 | `8a5a348b` | — | Vol XIX Lab 6.5: replace SSL VPN tunnel-mode walkthrough with a 7.6 deprecation note | 1 |
| 2026-08-09 | `98a434a1` | — | Vol XIX Lab 6.6: note EMS ZTNA needs strong crypto beyond eval FortiGate reach | 1 |
| 2026-08-11 | `7eded7c5` | v1.2.217 | Vol 19: consolidated eval-vs-licensed pass — 38 per-lab flags | 8 |
| 2026-08-12 | `0342aacf` | v1.2.218 | Vol CLXXI Alpine Linux; Vol 19 Lab 4.8 CLI-over-TFTP firmware upgrade + eval-8.0 GUI note | 1 |
| 2026-08-12 | `d1952c80` | v1.2.219 | Vol 19 Ch05: live-eval-run lessons on Labs 5.1 and 5.2 | 1 |
| 2026-08-12 | `51fb78e1` | v1.2.220 | Vol 19 Ch05: eval-fit segmentation Labs 5.7-5.9 (physical-port ISFW) | 1 |
| 2026-08-12 | `279d496c` | v1.2.221 | Vol 19 Ch05 Lab 5.3: live-run SNAT diagnostics lessons | 1 |
| 2026-08-12 | `468a5887` | v1.2.222 | Vol 19 Ch05 Lab 5.4: live-run VIP/DNAT diagnostics lessons | 1 |
| 2026-08-12 | `c73970d3` | v1.2.223 | Vol 19 Ch05 Lab 5.6 HA lessons + A-P rollback; new Lab 5.10 active-active HA | 1 |
| 2026-08-12 | `19de4146` | v1.2.224 | Vol 19 Ch05: migrate active-active HA to Lab 5.7 after 5.6; A-P rollback deletes HA config | 1 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 15 |
| 2026-08-12 | `e9f9a13d` | v1.2.226 | Vol 19 Ch05: split HA into three labs (A-P, convert-to-A-A, direct A-A) | 1 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 2 |
| 2026-08-14 | `65930935` | — | Vol 26 Lab 8.6 full FortiGate bring-up + Vol 19 CLI licensing step | 1 |
| 2026-08-14 | `d8723394` | — | Vol 19: fix FortiOS-CLI command idioms + IANA timezone (grep/head/2>/dev/null) | 12 |
| 2026-08-14 | `8e0f896f` | — | Vol 19 Ch04: correct FortiGate-VM CLI eval licensing (execute vm-license) | 1 |
| 2026-08-14 | `4312c673` | — | Vol 19 eval-license console transcripts + Vol 26 hostname-prompt fix | 1 |
| 2026-08-14 | `4d7cfe92` | — | Vol 19 Ch04: correct FortiGuard-update claim for free eval | 1 |
| 2026-08-14 | `0ab0cfec` | — | v1.2.251: fold live A-A HA lessons into Vol 19 Ch05 + Vol 26 Lab 8.7 | 1 |
| 2026-08-15 | `96119342` | — | Ship v1.2.252: live active-active HA lessons folded into the Fortinet HA labs | 2 |
| 2026-08-15 | `7b8d9fb7` | — | Ship v1.2.258: Lab 6.4 site-to-site IPsec run live on the A-A cluster | 2 |
| 2026-08-17 | `a353bdd0` | — | Ship v1.2.259: Lab 6.5 SSL VPN verified live on 7.6.7 (tunnel mode gone) | 1 |
| 2026-08-17 | `2d265684` | v1.2.260 | Vol 19 Ch06 Lab 6.6: verify ZTNA access-proxy schema live on 7.6.7 | 1 |
| 2026-08-17 | `9183d7ee` | v1.2.261 | Vol 19 Ch07 Lab 7.1: live SSL deep-inspection test on the eval | 1 |
| 2026-08-17 | `d357b1be` | v1.2.262 | Vol 19 Ch07 Lab 7.2: correct web-filter config + measured FortiGuard gate | 1 |
| 2026-08-17 | `8e49110c` | v1.2.263 | Vol 19 Ch07 Lab 7.3: DNS-filter live findings + measured FortiGuard gate | 1 |
| 2026-08-17 | `6225c71f` | v1.2.264 | Vol 19 Ch07 Lab 7.4: app control WORKS OFFLINE on the eval — live log proof | 1 |
| 2026-08-17 | `6711abd3` | v1.2.265 | Vol 19 Ch07 Lab 7.5: antivirus WORKS OFFLINE — live EICAR block | 1 |
| 2026-08-17 | `4a945f4f` | v1.2.266 | Vol 19 Ch07 Lab 7.6: IPS WORKS OFFLINE — live Shellshock drop | 1 |
| 2026-08-17 | `2a4e3f1c` | v1.2.267 | Vol 19 Ch07 Lab 7.7: profile-group assembly verified live — Ch07 complete | 1 |
| 2026-08-17 | `6ff85411` | v1.2.268 | Vol 19 Ch08: re-author SD-WAN labs 8.1-8.3 for the 3-interface eval | 1 |
| 2026-08-18 | `5bc2d493` | v1.2.269 | Vol 19 Ch08: fold confirmed-live FGT-4 evidence into Lab 8.1 | 1 |
| 2026-08-19 | `dfb38200` | v1.2.270 | Vol 19 Ch08: fold live SD-WAN 8.2/8.3 + rewrite Lab 8.5 | 1 |
| 2026-08-19 | `3dedaeef` | v1.2.271 | Vol 19 Ch08: fold live Lab 8.4 (central mgmt + automation stitch) | 1 |
| 2026-08-19 | `b98fb1a3` | v1.2.272 | Vol 19 Ch09: fold FortiOS 7.6 corrections (capstone re-evaluation) | 1 |
| 2026-08-19 | `4888bc73` | v1.2.273 | Vol 19 Ch09: rebuild the NSE 4 capstone from bare metal — deploy, dual-mode HA, backup | 1 |
| 2026-08-20 | `c7ab6315` | v1.2.275 | Vol 19 Ch09 Lab 9.4: correct the GUI config-backup path for FortiOS 7.6 | 1 |
| 2026-08-20 | `ab503523` | v1.2.276 | Vol 19 Ch09 Lab 9.4 Method 5: add the working SCP-pull command | 1 |
| 2026-08-21 | `3c2241d1` | v1.2.277 | Vol 19 Ch09: fold live capstone HA + secured-edge build; rewrite Lab 9.5 | 1 |
| 2026-08-21 | `ffbc03fa` | v1.2.278 | Vol 19 Ch09 Labs 9.6 + 9.7: fold live Security Fabric + self-check findings | 1 |
| 2026-08-21 | `c35c6eab` | v1.2.279 | Vol 19 Ch09 Lab 9.2: resolve the HA override reclaim mechanism | 1 |
| 2026-09-01 | `9502d2ef` | — | Add Vol 019 Ch 16: FortiGate 7.6 Operator practice exam and self-check | 2 |
| 2026-10-02 | `ef6363af` | — | Add FortiGate 7.6 Administrator (NSE 4) interactive study quiz | 1 |
| 2026-10-17 | `7d06cd5c` | — | Add Volume CLXXIV: NSE 5 FortiSwitch Lab | 2 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 4 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 9 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 9 placeholders in 5 files, and changes no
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
| `git log` of a file shows only recent commits | The folder of the volume was renamed on 2026-07-22 and 2026-07-29, and `git log` stops at a rename | Add `--follow` |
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

Volume XIX was first written on 2026-07-18 and last changed on 2026-12-07, before this chapter. Its
16 chapters hold 85 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume CMXCVII was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume CMXCVII, *Master Appendices*, has 73 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Appendix — Cisco U. Learning Paths and Continuing Education Credits](01-appendix-cisco-u-learning-paths-and-continuing-education-credits.md) | 2026-07-22 | `e0819633` | 5 | 2026-07-29 |
| [Chapter 02: Appendix — Proxmox Lab IPv4 and IPv6 Address Tables](02-appendix-proxmox-lab-ipv4-and-ipv6-address-tables.md) | 2026-07-22 | `cf5f33ed` | 2 | 2026-07-29 |
| [Chapter 03: Appendix — Juniper Courses and Certification Alignment](03-appendix-juniper-courses-and-certification-alignment.md) | 2026-07-22 | `7a2891ea` | 3 | 2026-07-29 |
| [Chapter 04: Appendix — Dell Technologies Certifications and Course Access](04-appendix-dell-technologies-certifications-and-course-access.md) | 2026-07-22 | `cb2b2451` | 3 | 2026-07-29 |
| [Chapter 05: Appendix — Palo Alto Networks Certifications and Course Access](05-appendix-palo-alto-networks-certifications-and-course-access.md) | 2026-07-22 | `27019ac6` | 3 | 2026-07-29 |
| [Chapter 06: Appendix — Fortinet NSE Certifications and Course Access](06-appendix-fortinet-nse-certifications-and-course-access.md) | 2026-07-22 | `83d8d055` | 4 | 2026-10-17 |
| [Chapter 07: Appendix — VMware and Broadcom Certifications and Course Access](07-appendix-vmware-broadcom-certifications-and-course-access.md) | 2026-07-23 | `e49c1372` | 4 | 2026-08-13 |
| [Chapter 08: Appendix — AWS Certifications and Course Access](08-appendix-aws-certifications-and-course-access.md) | 2026-07-23 | `66ecc1e0` | 2 | 2026-07-29 |
| [Chapter 09: Appendix — Microsoft Azure Certifications and Course Access](09-appendix-microsoft-azure-certifications-and-course-access.md) | 2026-07-23 | `1e86131a` | 3 | 2026-12-07 |
| [Chapter 10: Appendix — Google Cloud Certifications and Course Access](10-appendix-google-cloud-certifications-and-course-access.md) | 2026-07-23 | `87801008` | 3 | 2026-12-05 |
| [Chapter 11: Appendix — Zscaler Certifications and Course Access](11-appendix-zscaler-certifications-and-course-access.md) | 2026-07-25 | `ec207ba2` | 4 | 2026-12-07 |
| [Chapter 12: Appendix — Microsoft Certifications Beyond Azure and Course Access](12-appendix-microsoft-beyond-azure-certifications-and-course-access.md) | 2026-07-26 | `5c9538ae` | 5 | 2026-12-07 |
| [Chapter 13: Appendix — CompTIA Certifications and Course Access](13-appendix-comptia-certifications-and-course-access.md) | 2026-07-26 | `925f3cc9` (v1.2.41) | 3 | 2026-08-03 |
| [Chapter 14: Appendix — ISC2 Certifications and Course Access](14-appendix-isc2-certifications-and-course-access.md) | 2026-07-26 | `65efcef7` (v1.2.46) | 2 | 2026-07-29 |
| [Chapter 15: Appendix — CNCF and Kubernetes Certifications and Course Access](15-appendix-cncf-kubernetes-certifications-and-course-access.md) | 2026-07-26 | `67533009` (v1.2.47) | 2 | 2026-07-29 |
| [Chapter 16: Appendix — HashiCorp Certifications and Course Access](16-appendix-hashicorp-certifications-and-course-access.md) | 2026-07-26 | `8cfcd320` (v1.2.48) | 2 | 2026-07-29 |
| [Chapter 17: Appendix — OffSec Certifications and Course Access](17-appendix-offsec-certifications-and-course-access.md) | 2026-07-26 | `a919929a` (v1.2.49) | 2 | 2026-07-29 |
| [Chapter 18: Appendix — ISACA Certifications and Course Access](18-appendix-isaca-certifications-and-course-access.md) | 2026-07-26 | `c748b71a` (v1.2.50) | 2 | 2026-07-29 |
| [Chapter 19: Appendix — Splunk Certifications and Course Access](19-appendix-splunk-certifications-and-course-access.md) | 2026-07-26 | `fbf4cb7b` (v1.2.51) | 2 | 2026-07-29 |
| [Chapter 20: Appendix — NVIDIA Certifications and Course Access](20-appendix-nvidia-certifications-and-course-access.md) | 2026-07-26 | `fdbadc33` (v1.2.52) | 2 | 2026-07-29 |
| [Chapter 21: Appendix — Oracle Certifications and Course Access](21-appendix-oracle-certifications-and-course-access.md) | 2026-07-26 | `048d9310` (v1.2.53) | 2 | 2026-07-29 |
| [Chapter 22: Appendix — Databricks Certifications and Course Access](22-appendix-databricks-certifications-and-course-access.md) | 2026-07-26 | `cf6bab24` (v1.2.54) | 2 | 2026-07-29 |
| [Chapter 23: Appendix — Snowflake Certifications and Course Access](23-appendix-snowflake-certifications-and-course-access.md) | 2026-07-27 | `e4659d93` (v1.2.55) | 2 | 2026-07-29 |
| [Chapter 24: Appendix — CrowdStrike Certifications and Course Access](24-appendix-crowdstrike-certifications-and-course-access.md) | 2026-07-27 | `29403027` (v1.2.56) | 3 | 2026-12-07 |
| [Chapter 25: Appendix — Nutanix Certifications and Course Access](25-appendix-nutanix-certifications-and-course-access.md) | 2026-07-27 | `314252b1` (v1.2.57) | 2 | 2026-07-29 |
| [Chapter 26: Appendix — Infoblox Certifications and Course Access](26-appendix-infoblox-certifications-and-course-access.md) | 2026-07-27 | `83827e00` (v1.2.62) | 2 | 2026-07-29 |
| [Chapter 27: Appendix — Cribl Certifications and Course Access](27-appendix-cribl-certifications-and-course-access.md) | 2026-07-27 | `b81db8a7` (v1.2.67) | 2 | 2026-07-29 |
| [Chapter 28: Appendix — Arista Certifications and Course Access](28-appendix-arista-certifications-and-course-access.md) | 2026-07-27 | `95b8ec79` (v1.2.68) | 2 | 2026-07-29 |
| [Chapter 29: Appendix — PSDGP Public Sector Data Governance and Course Access](29-appendix-psdgp-public-sector-data-governance-and-course-access.md) | 2026-07-27 | `22a3929a` (v1.2.69) | 3 | 2026-12-05 |
| [Chapter 30: Appendix — HPE Aruba Networking Certifications and Course Access](30-appendix-hpe-aruba-networking-certifications-and-course-access.md) | 2026-07-28 | `f1441339` (v1.2.70) | 2 | 2026-07-29 |
| [Chapter 31: Appendix — Palo Alto Networks Certification Tracks and Course Access](31-appendix-palo-alto-networks-certification-tracks-and-course-access.md) | 2026-07-28 | `68f8f76f` (v1.2.71) | 2 | 2026-07-29 |
| [Chapter 32: Appendix — F5 Certifications and Course Access](32-appendix-f5-certifications-and-course-access.md) | 2026-07-28 | `6511fae3` (v1.2.72) | 2 | 2026-07-29 |
| [Chapter 33: Appendix — Nokia Certifications and Course Access](33-appendix-nokia-certifications-and-course-access.md) | 2026-07-28 | `b0b99ea6` (v1.2.73) | 2 | 2026-07-29 |
| [Chapter 34: Appendix — MikroTik Certifications and Course Access](34-appendix-mikrotik-certifications-and-course-access.md) | 2026-07-28 | `66fd47ce` (v1.2.74) | 2 | 2026-07-29 |
| [Chapter 35: Appendix — CWNP Certifications and Course Access](35-appendix-cwnp-certifications-and-course-access.md) | 2026-07-28 | `5836ff23` (v1.2.75) | 2 | 2026-07-29 |
| [Chapter 36: Appendix — Trellix Certifications and Course Access](36-appendix-trellix-certifications-and-course-access.md) | 2026-07-28 | `dbfbaf3d` (v1.2.76) | 2 | 2026-07-29 |
| [Chapter 37: Appendix — Check Point Certifications and Course Access](37-appendix-check-point-certifications-and-course-access.md) | 2026-07-28 | `3f968ccb` (v1.2.79) | 3 | 2026-12-07 |
| [Chapter 38: Appendix — GIAC Certifications and Course Access](38-appendix-giac-certifications-and-course-access.md) | 2026-07-28 | `62254cbb` (v1.2.80) | 4 | 2026-12-07 |
| [Chapter 39: Appendix — EC-Council Certifications and Course Access](39-appendix-ec-council-certifications-and-course-access.md) | 2026-07-28 | `ac1104f7` (v1.2.81) | 2 | 2026-07-29 |
| [Chapter 40: Appendix — Okta Certifications and Course Access](40-appendix-okta-certifications-and-course-access.md) | 2026-07-28 | `12d7e510` (v1.2.82) | 2 | 2026-07-29 |
| [Chapter 41: Appendix — CyberArk Certifications and Course Access](41-appendix-cyberark-certifications-and-course-access.md) | 2026-07-28 | `78b03e9e` (v1.2.83) | 2 | 2026-07-29 |
| [Chapter 42: Appendix — Tenable Certifications and Course Access](42-appendix-tenable-certifications-and-course-access.md) | 2026-07-29 | `e9bed2eb` (v1.2.84) | 2 | 2026-07-29 |
| [Chapter 43: Appendix — Qualys Certifications and Course Access](43-appendix-qualys-certifications-and-course-access.md) | 2026-07-29 | `99d47199` (v1.2.85) | 2 | 2026-07-29 |
| [Chapter 44: Appendix — ServiceNow Certifications and Course Access](44-appendix-servicenow-certifications-and-course-access.md) | 2026-07-29 | `aadcd0c7` (v1.2.86) | 2 | 2026-07-29 |
| [Chapter 45: Appendix — SUSE Certifications and Course Access](45-appendix-suse-certifications-and-course-access.md) | 2026-07-29 | `1a34cad7` (v1.2.87) | 2 | 2026-07-29 |
| [Chapter 46: Appendix — Alibaba Cloud Certifications and Course Access](46-appendix-alibaba-cloud-certifications-and-course-access.md) | 2026-07-29 | `b690f5e3` (v1.2.88) | 2 | 2026-07-29 |
| [Chapter 47: Appendix — Salesforce Certifications and Course Access](47-appendix-salesforce-certifications-and-course-access.md) | 2026-07-29 | `ac877804` (v1.2.89) | 2 | 2026-07-29 |
| [Chapter 48: Appendix — NetApp Certifications and Course Access](48-appendix-netapp-certifications-and-course-access.md) | 2026-07-29 | `fef2ff2b` (v1.2.90) | 2 | 2026-07-29 |
| [Chapter 49: Appendix — Veeam Certifications and Course Access](49-appendix-veeam-certifications-and-course-access.md) | 2026-07-29 | `30442eb6` (v1.2.91) | 3 | 2026-12-05 |
| [Chapter 50: Appendix — Elastic Certifications and Course Access](50-appendix-elastic-certifications-and-course-access.md) | 2026-07-29 | `ae058df4` (v1.2.92) | 2 | 2026-07-29 |
| [Chapter 51: Appendix — MongoDB Certifications and Course Access](51-appendix-mongodb-certifications-and-course-access.md) | 2026-07-29 | `b3efb325` (v1.2.94) | 2 | 2026-07-29 |
| [Chapter 52: Appendix — GitHub Certifications and Course Access](52-appendix-github-certifications-and-course-access.md) | 2026-07-29 | `befa1c9a` (v1.2.95) | 2 | 2026-07-29 |
| [Chapter 53: Appendix — Datadog Certifications and Course Access](53-appendix-datadog-certifications-and-course-access.md) | 2026-07-29 | `4f9bc584` (v1.2.96) | 2 | 2026-07-29 |
| [Chapter 54: Appendix — Puppet Certifications and Course Access](54-appendix-puppet-certifications-and-course-access.md) | 2026-07-29 | `bc28e20a` (v1.2.97) | 2 | 2026-07-29 |
| [Chapter 55: Appendix — Docker Certifications and Course Access](55-appendix-docker-certifications-and-course-access.md) | 2026-07-29 | `85257d8b` (v1.2.98) | 2 | 2026-07-29 |
| [Chapter 56: Appendix — Citrix Certifications and Course Access](56-appendix-citrix-certifications-and-course-access.md) | 2026-08-03 | `790cfeea` (v1.2.139) | 1 | 2026-12-07 |
| [Chapter 57: Appendix — IBM Certifications and Course Access](57-appendix-ibm-certifications-and-course-access.md) | 2026-08-03 | `b0bd72b8` (v1.2.140) | 0 | — |
| [Chapter 58: Appendix — Linux (LPI and Linux Foundation) Certifications and Course Access](58-appendix-linux-lpi-lf-certifications-and-course-access.md) | 2026-08-03 | `e1070947` (v1.2.141) | 0 | — |
| [Chapter 59: Appendix — Red Hat Certifications and Course Access](59-appendix-red-hat-certifications-and-course-access.md) | 2026-08-03 | `49552a2b` | 0 | — |
| [Chapter 60: Appendix — Aviatrix Certifications and Course Access](60-appendix-aviatrix-certifications-and-course-access.md) | 2026-08-03 | `2005ae75` (v1.2.143) | 0 | — |
| [Chapter 61: Appendix — Netskope Certifications and Course Access](61-appendix-netskope-certifications-and-course-access.md) | 2026-08-03 | `2ed230f0` | 0 | — |
| [Chapter 62: Appendix — ISA/IEC 62443 Certifications and Course Access](62-appendix-isa-iec-62443-certifications-and-course-access.md) | 2026-08-04 | `9a80627b` (v1.2.146) | 0 | — |
| [Chapter 63: Appendix — OPSWAT Certifications and Course Access](63-appendix-opswat-certifications-and-course-access.md) | 2026-08-04 | `ce164a0d` (v1.2.147) | 1 | 2026-12-07 |
| [Chapter 64: Appendix — Rubrik Certifications and Course Access](64-appendix-rubrik-certifications-and-course-access.md) | 2026-08-04 | `da0a76ed` (v1.2.148) | 0 | — |
| [Chapter 65: Appendix — Practical Offensive/Defensive Certifications (HTB, TCM, INE) and Course Access](65-appendix-practical-offensive-certifications-and-course-access.md) | 2026-08-04 | `f41c0c70` (v1.2.149) | 0 | — |
| [Chapter 66: Appendix — SailPoint Certifications and Course Access](66-appendix-sailpoint-certifications-and-course-access.md) | 2026-08-04 | `1f6384b3` (v1.2.150) | 1 | 2026-12-05 |
| [Chapter 67: Appendix — Commvault Certifications and Course Access](67-appendix-commvault-certifications-and-course-access.md) | 2026-08-04 | `75f5bb5d` (v1.2.151) | 0 | — |
| [Chapter 68: Appendix — SolarWinds Certifications and Course Access](68-appendix-solarwinds-certifications-and-course-access.md) | 2026-08-04 | `6d4c6628` (v1.2.152) | 2 | 2026-12-05 |
| [Chapter 69: Appendix — Confluent Certifications and Course Access](69-appendix-confluent-certifications-and-course-access.md) | 2026-08-04 | `93e4cbda` (v1.2.153) | 2 | 2026-12-07 |
| [Chapter 70: Appendix — GitLab Certifications and Course Access](70-appendix-gitlab-certifications-and-course-access.md) | 2026-08-04 | `08b04853` (v1.2.155) | 1 | 2026-12-05 |
| [Chapter 71: Appendix — Rapid7 Certifications and Course Access](71-appendix-rapid7-certifications-and-course-access.md) | 2026-08-04 | `08ba2114` (v1.2.156) | 0 | — |
| [Chapter 72: Appendix — Everpure (formerly Pure Storage) Certifications and Course Access](72-appendix-everpure-purestorage-certifications-and-course-access.md) | 2026-08-04 | `290f133c` (v1.2.157) | 2 | 2026-12-07 |
| [Chapter 73: Appendix — Deploying Lab Appliance Images on Each Hypervisor](73-appendix-deploying-lab-appliance-images-on-each-hypervisor.md) | 2026-08-13 | `7bd82314` (v1.2.227) | 1 | 2026-08-13 |
| [README.md](../README.md) | 2026-07-22 | `cf5f33ed` | 56 | 2026-07-29 |
| [INDEX.md](../INDEX.md) | 2026-07-22 | `cf5f33ed` | 12 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-22 | `cf5f33ed` | 1 | 2026-07-29 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold no lab under a `### Lab` heading.
- The volume was first written on 2026-07-22, and its last change before this chapter was on 2026-12-07.

## Design Considerations

- **The structure of a chapter.** Each chapter follows
  [templates/chapter.md](../../../templates/chapter.md), and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter
  has no Hands-On Lab: it is a record, not a lesson.
- **What this record cannot show.** The commit history keeps what changed and the
  message of each commit. It does not keep the prompts, the notes, or the sources that
  were read but not cited. The sources of the content are in the References section of
  each chapter and in the [README](../README.md), which records what was checked and when.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The first files of the volume were added on 2026-07-22, in 6 commits:

- `e0819633`: Add the Cisco U. Learning Paths appendix to the Reference Library.
- `cf5f33ed`: Create Volume XCVII — Master Appendices, the single home for appendices.
- `7a2891ea`: Add Volume XXXI — Juniper Networks Certification Tracks — and its appendix.
- `cb2b2451`: Add Volume XXXII — Dell Technologies Certification Tracks — and its appendix.
- `27019ac6`: Extend Volume XVI with the Cortex SecOps and Cloud Security tracks.
- `83d8d055`: Add Volume XXXIII — Fortinet NSE Program (SecOps, Cloud, SASE) — and its appendix.

Read a message in full with `git show <commit>`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-22 | `04883eaf` | — | Currency-correct the new Cisco volumes against live exam lineups | 1 |
| 2026-07-22 | `292a68cf` | — | Consolidate Fortinet into one volume; add exam-end-date column; four-digit zips | 6 |
| 2026-07-23 | `e49c1372` | — | Give VMware the full Broadcom certification treatment (Volume V ch17-20 + appendix 07) | 3 |
| 2026-07-23 | `924fd783` | — | Publish interactive Cisco U. Learning Paths catalog on the live site | 1 |
| 2026-07-23 | `66ecc1e0` | — | Give AWS the full certification treatment (Volume XVII ch10-13 + appendix 08) | 4 |
| 2026-07-23 | `1e86131a` | — | Add Volume XXXIII — Microsoft Azure Certification Tracks | 3 |
| 2026-07-23 | `87801008` | — | Add Volume XXXIV — Google Cloud Certification Tracks | 3 |
| 2026-07-25 | `ec207ba2` | — | Add Zscaler certification appendix (Master Appendices ch11), ship v1.2.37 | 3 |
| 2026-07-26 | `5c9538ae` | — | Add Volume XXXVIII — Microsoft Certifications Beyond Azure + appendix, ship v1.2.40 | 3 |
| 2026-07-26 | `925f3cc9` | v1.2.41 | Add Volume XXXIX — CompTIA Certification Tracks + appendix | 3 |
| 2026-07-26 | `52f8080c` | v1.2.45 | Add 11 missing current Microsoft certs + Azure specialty labs | 1 |
| 2026-07-26 | `65efcef7` | v1.2.46 | Add Volume XL — ISC2 Certification Tracks | 2 |
| 2026-07-26 | `67533009` | v1.2.47 | Add Volume XLI — CNCF and Kubernetes Certification Tracks | 2 |
| 2026-07-26 | `8cfcd320` | v1.2.48 | Add Volume XLII — HashiCorp Certification Tracks | 2 |
| 2026-07-26 | `a919929a` | v1.2.49 | Add Volume XLIII — Offensive Security (OffSec) Certification Tracks | 2 |
| 2026-07-26 | `c748b71a` | v1.2.50 | Add Volume XLIV — ISACA Certification Tracks | 2 |
| 2026-07-26 | `fbf4cb7b` | v1.2.51 | Add Volume XLV — Splunk Certification Tracks | 2 |
| 2026-07-26 | `fdbadc33` | v1.2.52 | Add Volume XLVI — NVIDIA Certification Tracks | 2 |
| 2026-07-26 | `048d9310` | v1.2.53 | Add Volume XLVII — Oracle Certification Tracks | 2 |
| 2026-07-26 | `cf6bab24` | v1.2.54 | Add Volume XLVIII — Databricks Certification Tracks | 2 |
| 2026-07-27 | `e4659d93` | v1.2.55 | Add Volume XLIX — Snowflake Certification Tracks | 2 |
| 2026-07-27 | `29403027` | v1.2.56 | Add Volume L — CrowdStrike Certification Tracks | 2 |
| 2026-07-27 | `314252b1` | v1.2.57 | Add Volume LI — Nutanix Certification Tracks | 2 |
| 2026-07-27 | `83827e00` | v1.2.62 | Add Volume LVI — Infoblox Certification Tracks | 2 |
| 2026-07-27 | `b81db8a7` | v1.2.67 | Add Volume LXI — Cribl Certification Tracks | 2 |
| 2026-07-27 | `95b8ec79` | v1.2.68 | Add Volume LXII — Arista Certification Tracks | 2 |
| 2026-07-27 | `22a3929a` | v1.2.69 | Add Volume LXIII — Public Sector Data Governance (PSDGP) | 2 |
| 2026-07-28 | `f1441339` | v1.2.70 | Add Volume LXIV — HPE Aruba Networking Certification Tracks | 2 |
| 2026-07-28 | `68f8f76f` | v1.2.71 | Add Volume LXV — Palo Alto Networks Certification Tracks | 2 |
| 2026-07-28 | `6511fae3` | v1.2.72 | Add Volume LXVI — F5 Certification Tracks | 2 |
| 2026-07-28 | `b0b99ea6` | v1.2.73 | Add Volume LXVII — Nokia Certification Tracks | 2 |
| 2026-07-28 | `66fd47ce` | v1.2.74 | Add Volume LXVIII — MikroTik Certification Tracks | 2 |
| 2026-07-28 | `5836ff23` | v1.2.75 | Add Volume LXIX — CWNP Certification Tracks | 2 |
| 2026-07-28 | `dbfbaf3d` | v1.2.76 | Add Volume LXX — Trellix Certification Tracks | 2 |
| 2026-07-28 | `3f968ccb` | v1.2.79 | Add Volume LXXIII — Check Point Certification Tracks | 2 |
| 2026-07-28 | `62254cbb` | v1.2.80 | Add Volume LXXIV — GIAC (SANS) Certification Tracks | 2 |
| 2026-07-28 | `ac1104f7` | v1.2.81 | Add Volume LXXV — EC-Council Certification Tracks | 2 |
| 2026-07-28 | `12d7e510` | v1.2.82 | Add Volume LXXVI — Okta Certification Tracks | 2 |
| 2026-07-28 | `78b03e9e` | v1.2.83 | Add Volume LXXVII — CyberArk Certification Tracks | 2 |
| 2026-07-29 | `e9bed2eb` | v1.2.84 | Add Volume LXXVIII — Tenable Certification Tracks | 2 |
| 2026-07-29 | `99d47199` | v1.2.85 | Add Volume LXXIX — Qualys Certification Tracks | 2 |
| 2026-07-29 | `aadcd0c7` | v1.2.86 | Add Volume LXXX — ServiceNow Certification Tracks | 2 |
| 2026-07-29 | `1a34cad7` | v1.2.87 | Add Volume LXXXI — SUSE Certification Tracks | 2 |
| 2026-07-29 | `b690f5e3` | v1.2.88 | Add Volume LXXXII — Alibaba Cloud Certification Tracks | 2 |
| 2026-07-29 | `ac877804` | v1.2.89 | Add Volume LXXXIII — Salesforce Certification Tracks | 2 |
| 2026-07-29 | `fef2ff2b` | v1.2.90 | Add Volume LXXXIV — NetApp Certification Tracks | 2 |
| 2026-07-29 | `30442eb6` | v1.2.91 | Add Volume LXXXV — Veeam Certification Tracks | 2 |
| 2026-07-29 | `ae058df4` | v1.2.92 | Add Volume LXXXVI — Elastic Certification Tracks | 2 |
| 2026-07-29 | `b3efb325` | v1.2.94 | Add Volume LXXXVIII — MongoDB Certification Tracks | 2 |
| 2026-07-29 | `befa1c9a` | v1.2.95 | Add Volume LXXXIX — GitHub Certification Tracks | 2 |
| 2026-07-29 | `4f9bc584` | v1.2.96 | Add Volume XC — Datadog Certification Tracks | 2 |
| 2026-07-29 | `bc28e20a` | v1.2.97 | Add Volume XCI — Puppet Certification Tracks | 2 |
| 2026-07-29 | `85257d8b` | v1.2.98 | Add Volume XCII — Docker Certification Tracks | 2 |
| 2026-07-29 | `c8c05633` | v1.2.99 | Moved the three reference volumes to the numbers 997, 998, and 999 (many volumes) | 58 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 55 |
| 2026-08-03 | `6db04b53` | v1.2.138 | Fixed relative links that a lychee run found broken, and made the validation enforce internal links (many volumes) | 1 |
| 2026-08-03 | `790cfeea` | v1.2.139 | Add Volume CXXII — Citrix Certification Tracks | 1 |
| 2026-08-03 | `b0bd72b8` | v1.2.140 | Add Volume CXXIII — IBM Certification Tracks | 1 |
| 2026-08-03 | `e1070947` | v1.2.141 | Add Volume CXXIV — Linux Foundation and LPI Certification Tracks | 1 |
| 2026-08-03 | `49552a2b` | — | Add Volume CXXV — Red Hat Certification Tracks (v1.2.142); completes Batch A | 1 |
| 2026-08-03 | `2005ae75` | v1.2.143 | Add Volume CXXVI — Aviatrix Certification Tracks | 1 |
| 2026-08-03 | `2ed230f0` | — | Add Volume CXXVII — Netskope Certification Tracks (v1.2.144); completes Batch B | 1 |
| 2026-08-04 | `9a80627b` | v1.2.146 | Add Volume CXXVIII — ISA/IEC 62443 Certification Tracks | 1 |
| 2026-08-04 | `ce164a0d` | v1.2.147 | Add Volume CXXIX — OPSWAT Certification Tracks | 1 |
| 2026-08-04 | `da0a76ed` | v1.2.148 | Add Volume CXXX — Rubrik Certification Tracks | 1 |
| 2026-08-04 | `f41c0c70` | v1.2.149 | Add Volume CXXXI — Practical Offensive and Defensive Certification Tracks (HTB, TCM, INE) | 1 |
| 2026-08-04 | `1f6384b3` | v1.2.150 | Add Volume CXXXII — SailPoint Certification Tracks | 1 |
| 2026-08-04 | `75f5bb5d` | v1.2.151 | Add Volume CXXXIII — Commvault Certification Tracks | 1 |
| 2026-08-04 | `6d4c6628` | v1.2.152 | Add Volume CXXXIV — SolarWinds Certification Tracks | 1 |
| 2026-08-04 | `93e4cbda` | v1.2.153 | Add Volume CXXXV — Confluent Certification Tracks | 1 |
| 2026-08-04 | `32241b7d` | v1.2.154 | Confirm SolarWinds SCP validity, eligibility, and recommended experience | 1 |
| 2026-08-04 | `08b04853` | v1.2.155 | Add Volume CXXXVI — GitLab Certification Tracks | 1 |
| 2026-08-04 | `08ba2114` | v1.2.156 | Add Volume CXXXVII — Rapid7 Certification Tracks | 1 |
| 2026-08-04 | `290f133c` | v1.2.157 | Add Volume CXXXVIII — Everpure (formerly Pure Storage) Certification Tracks | 1 |
| 2026-08-13 | `7bd82314` | v1.2.227 | Added Master Appendices Chapter 73 on deploying lab images on each hypervisor, and pointed labs to it (many volumes) | 1 |
| 2026-08-13 | `75ab477f` | v1.2.229 | Appendix 73: how to determine a unique VM identifier and why it matters | 1 |
| 2026-08-13 | `a4fb5c6a` | v1.2.232 | VMware currency + VCP-CO: retire VCAP-DCV Design/NV Deploy (confirmed via Pearson VUE); add VCP-CO (2V0-32.24) to Volume V ch17 with 55 per-objective Aria labs | 1 |
| 2026-10-17 | `7d06cd5c` | — | Add Volume CLXXIV: NSE 5 FortiSwitch Lab | 1 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 11 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 10 |

### Placeholders with hyphens, 2026-12-24

The placeholders of this volume now use hyphens in place of underscores, as in `<VLAN-ID>`,
like the rest of the book. The change covers 1 placeholder in 1 file, and changes no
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

Volume CMXCVII was first written on 2026-07-22 and last changed on 2026-12-07, before this chapter. Its
73 chapters hold 0 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

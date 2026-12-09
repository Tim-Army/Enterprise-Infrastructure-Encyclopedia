# Volume CCIII — FortiManager STIG and SRG Mapping

**Plan a lab build:** [Lab Selector with the FortiManager labs selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=fortimanager) · **Write the scoping memo:** [Approved Scoping Memo Builder with the FortiManager memo](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=fortimanager)

> A requirement-by-requirement map of **Fortinet FortiManager** to the DISA
> Security Requirements Guide (SRG) that applies to it. DISA publishes no
> FortiManager STIG, so a FortiManager in a DoD environment is assessed against
> the Network Device Management SRG. This volume shows which FortiManager
> release introduced each feature, which SRG requirement it helps meet, and
> the command or GUI location that configures it. Every table has a CSV
> download. A lab chapter tests each of FortiManager's 79 requirements on a
> FortiManager-VM, in the lab that Chapter 999 builds.

## Overview

Volume CCIII is the **FortiManager volume of the Fortinet STIG work**. Volume
numbers 200 to 299 are reserved for that work (see
[Structure.md](../../Structure.md)). The vendor-neutral material this volume
builds on, the framework, the SRG catalog, the Fortinet overview, and the
Cisco overview, stays in [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md).
The content chapter here was Chapter 13 of that volume and
moved on 2026-11-20. Volume CLXXII keeps a short pointer page at the old
chapter number, so earlier links still work.

The volume has four chapters:

- **Chapter 01** is the **FortiManager feature, version, and SRG map**: 487
  FortiManager features (52 core platform features and the 435 features in
  the New Features Guides for FortiManager 7.0 to 8.0), the release that
  introduced each one, the Network Device Management SRG requirement it maps
  to, and the command or GUI location that meets the requirement, with a
  table of 23 prerequisites. A FortiManager can change every managed device,
  so the map gives the most weight to access control, auditing, and
  configuration-change control.
- **Chapter 02** holds the **Network Device Management SRG requirement
  labs**: seventeen labs for the 79 requirements of Chapter 01. A requirement
  FortiManager can meet gets a lab with a positive and a negative test. Lab
  2.17 is a gap lab for the one requirement the unit cannot meet, the check
  of new passwords against a list of compromised passwords: it proves that
  the setting is absent, applies the nearest compensating control, and
  records the disposition.
- **Chapter 90**, the as-built chapter, records how Chapter 01 was built, when, and
  from which sources, what changed after the first build, the move from
  Volume CLXXII, and how the labs were built.
- **Chapter 999** is the **shared lab infrastructure**: a FortiManager-VM on
  release 7.6.8 or a later 7.6 patch on the lab network of Volume CCI, with the FortiGate-VM of
  Volume CCII as its managed device. The labs reuse the service hosts of
  Volume CCI and the mail server of Volume CCII.

## CSV downloads

Each table in Chapter 01 has a CSV copy in this volume's `data/` folder and a
download link on the line above the table. `scripts/python/export_srg_tables.py`
writes the files from the chapter tables, so a file always has the same rows
as its table.

| Chapter | Table | Rows | File in `data/` |
| --- | --- | ---: | --- |
| 01 | FortiManager prerequisites | 23 | `01-fortimanager-feature-version-and-srg-map-prerequisites.csv` |
| 01 | The FortiManager feature map | 487 | `01-fortimanager-feature-version-and-srg-map-feature-map.csv` |
| 01 | Requirement reference | 79 | `01-fortimanager-feature-version-and-srg-map-requirements.csv` |

The files moved with the chapter, so the download addresses changed. The
addresses under `data/volume-172-disa-srgs-and-stigs/` that began with `13-`
no longer exist.

## STIG Viewer checklists

The `checklists/` folder holds one STIG Viewer checklist for the lab FortiManager
(`fmg-203`), `fmg-203_EIE_FortiManager_Y26M12`, in both formats: `.ckl` for STIG Viewer 2 and
`.cklb` for STIG Viewer 3. As DISA's Cisco IOS XE Switch package does, it holds
each lab benchmark as a STIG of its own: Network Device Management SRG (NDM, Chapter 02, 79 items), the one SRG of its labs. Each item has the steps of its lab
as its check text and fix text, a STIG ID, legacy IDs, and CCI numbers. Every
item is Not Reviewed until the labs are run and their results are written in.
Volume CMI's `make-ckl.py` writes it from the results file of the Lab
Selector. It is not a STIG, and DISA has not reviewed it.

The folder also holds the benchmark package the checklist comes from,
`EIE_FortiManager_Y26M12_STIG/` and its zip: the XCCDF benchmark `EIE_FortiManager_NDM_V1R1_Manual-xccdf.xml`, an Overview, and a Revision History.
STIG Viewer can import the benchmarks to start a new checklist.

On the published portal, the volume's page links to all of them in one zip,
`downloads/volume-203-fortimanager-stig-and-srg-mapping/volume-203-fortimanager-stig-and-srg-mapping-checklists.zip`, and each one is also at
`downloads/volume-203-fortimanager-stig-and-srg-mapping/checklists/<file>`.

The lab chapters (Chapter 02) end with a *Checklist Items* section that lays out
each requirement as STIG Viewer shows an item of a STIG, with each CCI's
definition and NIST SP 800-53 controls from the CCI list of DISA. Volume
CMI's `make-stig-doc.py` writes it; a new run replaces it.

## The scoping memo

A STIG scoping memo records the agreed scope for the STIG of a product: which
SRGs apply, what the STIG covers, and which requirements other layers meet. The
authoring organization writes it, and it is meant to be countersigned by the
DISA approver before the STIG is written. The memo for FortiManager selects one
SRG, the Network Device Management SRG, with FortiManager 7.6.8 or later on a
FortiManager-VM as the Target of Evaluation. The managed devices are outside
its scope: a FortiGate keeps its own STIGs. Its title is Approved Scoping Memo:
FortiManager. The memo follows the memo for the FortiSwitch of [Volume
CCI](../volume-201-fortiswitch-stig-and-srg-mapping/README.md) section by
section. It dates from 2026-12-04, and it is not a DISA-published form. It is a
template for the memo of your program: its header has a place for your memo ID
and no version number, and its revision history has one row, for the first
version. Items in `[brackets]` need a decision or a fact from the program, and
items marked "proposed" need confirmation from DISA.

Know these limits before you use the memo:

- No FIPS 140 validation of FortiManager 7.6 was found. Three CAT I
  requirements depend on a validated build: SRG-APP-000179-NDM-000265,
  SRG-APP-000411-NDM-000330, and SRG-APP-000412-NDM-000331. The memo records
  this as risk R1 and as the first of its five decisions.
- 20 of the 99 requirements of the Network Device Management SRG have no
  mapping yet in Chapter 01, two of them CAT I.
- The commands and defaults of the memo were checked against the FortiManager
  7.6.9 CLI Reference on 2026-12-08. The labs of Chapters 02 and 999 were
  written from the 8.0.1 reference, and none has been run. They set the 7.6.7
  and 7.6.8 options that the memo relies on: SHA-256 keys for NTP, and TACACS+
  over TLS where the TACACS+ server takes it.
- The lab has a CA of its own and a certificate file in place of a CAC. It does
  not show trust in the DoD PKI or the second factor that a CAC gives.

The [Approved Scoping Memo Builder](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=fortimanager)
holds the memo. On that page you fill in the open items, change the text and
the table rows, and download the memo as a Word file and as a YAML record, with
its lab diagram. The files are named after the title:
`Approved-Scoping-Memo-FortiManager.docx` and
`Approved-Scoping-Memo-FortiManager.yaml`. The lab diagram has the same name
with `-Lab-Diagram` at the end. The YAML record is the source of the Word file:
the page opens a saved record again and writes the same text and tables from
it. A picture that you put in place of the lab diagram is not in the record, so
you choose it again. Nothing that you type leaves your computer. Your browser
keeps your work in its local storage: the changed text of a memo, until you
select Start over from the original; your choice of lab diagram, until you
select Use the original diagram; and a memo that you opened from a file, until
you select Close the file. It also keeps two settings: the product that you
looked at last, and the option for the file names.

The record and the diagram are in `publishing/interactive/scoping-memo/`, as
`fortimanager.yaml` and `Approved-Scoping-Memo-FortiManager-Lab-Diagram.svg`.
[Chapter 90](chapters/90-as-built-how-this-volume-was-built.md) records how the
memo was written.

## Chapters

1. [FortiManager Feature, Version, and SRG Map](chapters/01-fortimanager-feature-version-and-srg-map.md) — 487 FortiManager features (52 core platform features and every feature in the 7.0 to 8.0 New Features Guides) with the release that introduced each, the NDM SRG requirement it maps to, and the command that meets it.
2. [Network Device Management SRG Requirement Labs](chapters/02-network-device-management-srg-requirement-labs.md) — seventeen labs for the 79 NDM requirements: roles and ADOMs, the management path, logon protections, password policy, authentication servers, certificates, audit events and their content, changes and privileged commands, protecting, storing, and off-loading the event log, time, cryptography, change control for managed devices, configuration backup, and the software release, plus a gap lab for the check of new passwords against a list of compromised passwords.
90. [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) — how and when Chapter 01 was built, from which sources, and what changed after the first build, including the move from Volume CLXXII and the labs of Chapters 02 and 999.
999. [Shared Lab Infrastructure](chapters/999-shared-lab-infrastructure.md) — the lab for this volume's requirement labs: a FortiManager-VM on release 7.6.8 or a later 7.6 patch on the lab network of Volume CCI, the FortiGate-VM of Volume CCII as its managed device, the reused mail server and service hosts, the host or service behind each of the 23 prerequisites, four build labs, and the `baseline-203` snapshots.

## Volume resources

- [Index](INDEX.md) — alphabetized topical index across all four chapters.
- [Glossary](GLOSSARY.md) — definitions for terms used in this volume.

## Related volumes

- **Other Fortinet STIG volumes:** [Volume CCI — FortiSwitch STIG and SRG Mapping](../volume-201-fortiswitch-stig-and-srg-mapping/README.md), [Volume CCII — FortiAnalyzer STIG and SRG Mapping](../volume-202-fortianalyzer-stig-and-srg-mapping/README.md), [Volume CCIV — FortiClient and EMS STIG and SRG Mapping](../volume-204-forticlient-and-ems-stig-and-srg-mapping/README.md).
- [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md)
  for the framework (Chapters 01 to 09), the Fortinet overview (Chapter 10), the
  product maps and crosswalks that have not moved, and the Cisco chapters.
- [Volume CMI — Lab Selector](../volume-901-lab-selector/README.md), whose page plans a lab build for the
  requirement labs of this volume:
  [open it with the FortiManager lab set selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=fortimanager).
- [Volume XIX — Fortinet NSE Certification Program](../volume-019-fortinet-network-security/README.md).

## Lab coverage

Chapters 01 and 90 have **no hands-on labs**, by design: they are reference
chapters that map requirements and record how the volume was built. Chapter
999 has the labs (999.1 to 999.4) that add the FortiManager and its managed
device to the lab network of Volume CCI and take the baseline. Chapter 02 has
the requirement labs that run on that lab: 17 labs for the 79 requirements of
Chapter 01. The Lab column of Chapter 01 links each SRG ID to its lab.

The labs have not been run. Each lab chapter carries a sign-off that stays
pending until a person has run its labs. The commands come from Chapter 01,
which checked them against the FortiManager 8.0.1 CLI Reference, and a test
command or an option that a lab adds comes from that reference too. The one
exception is `config system alert-event`, which Lab 2.10 only tries: the
FortiAnalyzer 8.0.0 CLI Reference documents it for the sister product. The
labs are written for release 7.6.8 or a later 7.6 patch, and they say where
that release differs.

## Software and platform baseline

DISA content is the quarterly release recorded in
[SOFTWARE_VERSIONS.md](../../SOFTWARE_VERSIONS.md).
From that release the chapter uses the Network Device Management SRG V5R5.
Version data in Chapter 01 comes from the FortiManager New Features Guides
for release trains 7.0, 7.2, 7.4, 7.6, and 8.0, which cover FortiManager
7.0.0 through 8.0.1. Commands were checked against the FortiManager 8.0.1 CLI
Reference. The labs of Chapters 02 and 999 are written for a FortiManager-VM
on release 7.6.8 or a later 7.6 patch and for the lab network of Volume CCI.
Confirm the current release of any STIG or SRG on the DoD Cyber Exchange
before assessing against it.

## Building and validating this volume

From the repository root, after completing [SETUP.md](../../SETUP.md):

```bash
scripts/bash/validate.sh
```

```bash
scripts/bash/build-book.sh --format all --volume volume-203-fortimanager-stig-and-srg-mapping
```

After changing a table in Chapter 01, regenerate the CSV downloads
(written to this volume's `data/` folder) and refresh the download links:

```bash
python scripts/python/export_srg_tables.py
```

After adding, renaming, or renumbering a lab, refresh the Lab column of
Chapter 01, then check the labs:

```bash
python .claude/skills/srg-labs-for/labs.py FortiManager --lab-column
```

```bash
python .claude/skills/srg-labs-for/labs.py FortiManager --check
```

See the root [README.md](../../README.md#validation) for the complete
validation and multi-format build reference.

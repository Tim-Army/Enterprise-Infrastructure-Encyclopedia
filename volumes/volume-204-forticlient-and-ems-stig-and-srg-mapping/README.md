# Volume CCIV — FortiClient and EMS STIG and SRG Mapping

**Plan a lab build:** [Lab Selector with the FortiClient and EMS labs selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=forticlient-ems) · **Write the scoping memo:** [Approved Scoping Memo Builder with the FortiClient EMS memo](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=forticlient-ems)

> A requirement-by-requirement map of **Fortinet FortiClient** and
> **FortiClient EMS** (Endpoint Management Server) to the DISA Security
> Requirements Guides (SRGs) that apply to them. DISA publishes no STIG for
> either product, so they are assessed against the Unified Endpoint
> Management (UEM) Server SRG for EMS, the UEM Agent SRG for the managed
> agent, and the VPN SRG for the client's remote access role. This volume
> shows which FortiClient or EMS release introduced each feature, which
> requirement it helps meet, and the EMS GUI pane, FortiClient XML setting,
> or `emscli` command that configures it. Every table has a CSV download.
> Three lab chapters test each of the 243 requirements of the three SRGs on an EMS 8.0 server
> built on each of its four host operating systems, with an endpoint for each
> operating system type of FortiClient, in the lab that Chapter 999 builds.

## Overview

Volume CCIV is the **FortiClient and EMS volume of the Fortinet STIG work**. Volume
numbers 200 to 299 are reserved for that work (see
[Structure.md](../../Structure.md)). The vendor-neutral material this volume
builds on, the framework, the SRG catalog, the Fortinet overview, and the
Cisco overview, stays in [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md).
The content chapter here was Chapter 27 of that volume and
moved on 2026-12-01. Volume CLXXII keeps a short pointer page at the old
chapter number, so earlier links still work.

The volume has six chapters:

- **Chapter 01** is the **FortiClient and EMS feature, version, and SRG map**:
  185 features (63 core platform features and the 122 rows merged from the
  208 entries of the FortiClient & FortiClient EMS New Features Guides for
  7.0 to 8.0), the release of the product that introduced each one, the
  requirement it maps to among 124 (71 UEM Server, 14 UEM Agent, and 39 VPN),
  the pane, XML setting, or command that meets it, and 25 prerequisites. Its
  requirement reference lists all 243 requirements of the three SRGs: the
  124 of the map, and 119 that no feature cites.
- **Chapter 02** holds the **UEM Server SRG requirement labs**: 32 labs for
  the 137 requirements of the SRG. Labs 2.1 to 2.21 cover the 71 requirements
  of the map. Seventeen configure a setting and test it both
  ways. Four gap labs cover the 15 requirements EMS cannot meet: local
  administrator password rules, signed policies, audit records of account
  events, a lockout held until released, and a signature check of updates.
  Labs 2.22 to 2.32 cover the 66 requirements that no feature cites: seven
  test sessions, logon cryptography, audit records, input validation, and
  certificate logon by observation, and four gap labs cover 17 requirements
  for which the guides show no setting.
- **Chapter 03** holds the **UEM Agent SRG requirement labs**: four labs for
  the 14 requirements of the managed FortiClient agent, with one gap lab for
  signed policies and FIPS-validated cryptography on the agent.
- **Chapter 04** holds the **VPN SRG requirement labs**: 22 labs for the 92
  requirements of the SRG. Labs 4.1 to 4.11 cover the 39 requirements of the
  remote access client, with one gap lab for the TLS version of SSL VPN and
  the logout message. Labs 4.12 to 4.22 test the 53 gateway requirements on
  the FortiGate `fgt-202` of the lab, with the FortiOS commands of Volume
  CLXXII Chapter 30, and one of them records the three requirements for
  classified traffic.
- **Chapter 90**, the as-built chapter, records how Chapter 01 was built, when, and
  from which sources, what changed after the first build, the move from
  Volume CLXXII, and how the labs were built.
- **Chapter 999** is the **shared lab infrastructure**: an EMS 8.0 server on
  the lab network of Volume CCI, in a build for each of Ubuntu 24.04, Ubuntu
  22.04, RHEL 9, and CentOS Stream 9, with an Active Directory domain
  controller, a 389 Directory Server, and an endpoint for each of eight
  operating system types. It reuses the FortiGate-VM and the mail server of
  Volume CCII and the service hosts of Volume CCI.

## CSV downloads

Each table in Chapter 01 has a CSV copy in this volume's `data/` folder and a
download link on the line above the table. `scripts/python/export_srg_tables.py`
writes the files from the chapter tables, so a file always has the same rows
as its table.

| Chapter | Table | Rows | File in `data/` |
| --- | --- | ---: | --- |
| 01 | FortiClient and EMS prerequisites | 25 | `01-forticlient-and-ems-feature-version-and-srg-map-prerequisites.csv` |
| 01 | The FortiClient and EMS feature map | 185 | `01-forticlient-and-ems-feature-version-and-srg-map-feature-map.csv` |
| 01 | Requirement reference | 243 | `01-forticlient-and-ems-feature-version-and-srg-map-requirements.csv` |

The files moved with the chapter, so the download addresses changed. The
addresses under `data/volume-172-disa-srgs-and-stigs/` that began with `27-`
no longer exist.

## The scoping memo

A STIG scoping memo records the agreed scope for the STIG of a product: which
SRGs apply, what the STIG covers, and which requirements other layers meet. The
authoring organization writes it, and it is meant to be countersigned by the
DISA approver before the STIG is written. The memo for FortiClient EMS selects
the UEM Server SRG, the UEM Agent SRG, and the client part of the VPN SRG, with
FortiClient EMS 7.4.8 or later on a Linux host, and the FortiClient 7.4 agent
that it manages, as the Target of Evaluation. That the agent is inside the
Target of Evaluation is proposed, and is one of the memo's decisions. The
gateway part of the VPN SRG is proposed for the FortiGate. Its title is
Approved Scoping Memo: FortiClient EMS. It follows the memo for FortiManager of
[Volume CCIII](../volume-203-fortimanager-stig-and-srg-mapping/README.md)
section by section. It dates from 2026-12-08, and it is not a DISA-published
form. It is a template for the memo of your program: its header has a place for
your memo ID and no version number, and its revision history has one row, for
the first version. Items in `[brackets]` need a decision or a fact from the
program, and items marked "proposed" need confirmation from DISA.

Know these limits before you use the memo:

- No FIPS 140 validation of FortiClient EMS was found. The memo records this as
  risk R1.
- 66 of the 137 UEM Server requirements have no mapping yet in Chapter 01, four
  of them CAT I.
- The labs of Chapters 02 to 04 and 999 were written for EMS and FortiClient
  8.0, and none has been run. The commands and defaults of the memo were
  checked against the 7.4 documents, and the memo names the differences that
  it found.

The [Approved Scoping Memo Builder](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=forticlient-ems)
holds the memo. On that page you fill in the open items, change the text and
the table rows, and download the memo as a Word file and as a YAML record, with
its lab diagram. The files are named after the title:
`Approved-Scoping-Memo-FortiClient-EMS.docx` and
`Approved-Scoping-Memo-FortiClient-EMS.yaml`. The lab diagram has the same name
with `-Lab-Diagram` at the end. Nothing that you type leaves your computer, and
your browser keeps your work in its local storage, as
[Volume CCIII](../volume-203-fortimanager-stig-and-srg-mapping/README.md)
describes.

The record and the diagram are in `publishing/interactive/scoping-memo/`, as
`forticlient-ems.yaml` and
`Approved-Scoping-Memo-FortiClient-EMS-Lab-Diagram.svg`.
[Chapter 90](chapters/90-as-built-how-this-volume-was-built.md) records how the
memo was written.

## Chapters

1. [FortiClient and EMS Feature, Version, and SRG Map](chapters/01-forticlient-and-ems-feature-version-and-srg-map.md) — 185 FortiClient and FortiClient EMS features (63 core platform features and every feature in the 7.0 to 8.0 New Features Guides) with the FortiClient or EMS release that introduced each, the UEM Server, UEM Agent, or VPN SRG requirement it maps to, and the EMS GUI pane, FortiClient XML setting, or emscli command that meets it.
2. [Unified Endpoint Management Server SRG Requirement Labs](chapters/02-unified-endpoint-management-server-srg-requirement-labs.md) — 32 labs for the 137 UEM Server SRG requirements: the host and its release, FIPS mode, the console path, certificates, administrators and roles, logon protections, directory and SAML logon, logs, alerts, backup, time, endpoint management, signed installers, sessions, the content of audit records, input validation, certificate logon, and eight gap labs.
3. [Unified Endpoint Management Agent SRG Requirement Labs](chapters/03-unified-endpoint-management-agent-srg-requirement-labs.md) — Four labs for the 14 UEM Agent SRG requirements of FortiClient: enrollment and the disconnect lock, trust in the EMS certificate, agent audit records, and one gap lab.
4. [Virtual Private Network SRG Requirement Labs](chapters/04-virtual-private-network-srg-requirement-labs.md) — 22 labs for the 92 VPN SRG requirements: for the client, the provisioned IPsec tunnel, IKE phase 1 and IPsec phase 2, gateway certificate validation, the banner, user and device authentication, traffic flow, session end, log off-loading, and one gap lab; for the gateway, its log records, sessions, TLS and FIPS cryptography, certificate revocation, prohibited protocols, policies, stored keys, failure, and one gap lab.
90. [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) — how and when Chapter 01 was built, from which sources, and what changed after the first build, including the move from Volume CLXXII and the requirement labs.
999. [Shared Lab Infrastructure](chapters/999-shared-lab-infrastructure.md) — The lab the requirement labs run on, in 18 build labs: the EMS server on each of four host operating systems, two directory servers, the FortiGate, an endpoint for each of eight operating system types, and the baseline.

## Volume resources

- [Index](INDEX.md) — alphabetized topical index across all six chapters.
- [Glossary](GLOSSARY.md) — definitions for terms used in this volume.

## Related volumes

- **Other Fortinet STIG volumes:** [Volume CCI — FortiSwitch STIG and SRG Mapping](../volume-201-fortiswitch-stig-and-srg-mapping/README.md), [Volume CCII — FortiAnalyzer STIG and SRG Mapping](../volume-202-fortianalyzer-stig-and-srg-mapping/README.md), [Volume CCIII — FortiManager STIG and SRG Mapping](../volume-203-fortimanager-stig-and-srg-mapping/README.md).
- [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md)
  for the framework (Chapters 01 to 09), the Fortinet overview (Chapter 10), the
  product maps and crosswalks that have not moved, and the Cisco chapters.
- [Volume XIX — Fortinet NSE Certification Program](../volume-019-fortinet-network-security/README.md).

## Lab coverage

Chapters 01 and 90 have **no hands-on labs**, by design: they are reference
chapters that map requirements and record how the volume was built. Chapter
999 has the labs (999.1 to 999.18) that build the EMS server on each host
operating system, the directory servers, and the endpoints on the lab network
of Volume CCI, and take the baseline. Chapters 02, 03, and 04 have the
requirement labs that run on that lab: 58 labs for the 243 requirements of
Chapter 01's requirement reference. The Lab column of Chapter 01 links each SRG ID to its lab. No lab
has been run yet, and each lab chapter says so.

## Software and platform baseline

DISA content is the quarterly release recorded in
[SOFTWARE_VERSIONS.md](../../SOFTWARE_VERSIONS.md).
From that release the chapter uses the Unified Endpoint Management Server
SRG V2R6, the Unified Endpoint Management Agent SRG V2R2, and the Virtual
Private Network SRG V3R5. Version data in Chapter 01 comes from the
FortiClient & FortiClient EMS New Features Guides for release trains 7.0,
7.2, 7.4, and 8.0, with the release notes of both products used to confirm
the release lists, and the core features from the EMS 7.0.0 Administration
Guide and the FortiClient 7.0.0 XML Reference. GUI panes, XML settings, and
commands were checked against the 8.0.0 EMS Administration Guide,
FortiClient XML Reference, and EMS CLI Reference. The labs of Chapters 02 to
04 and 999 are written for EMS 8.0 and FortiClient 8.0, and for the lab
network of Volume CCI.
Confirm the current release of any STIG or SRG on the DoD Cyber Exchange
before assessing against it.

## Building and validating this volume

From the repository root, after completing [SETUP.md](../../SETUP.md):

```bash
scripts/bash/validate.sh
```

```bash
scripts/bash/build-book.sh --format all --volume volume-204-forticlient-and-ems-stig-and-srg-mapping
```

After changing a table in Chapter 01, regenerate the CSV downloads
(written to this volume's `data/` folder) and refresh the download links:

```bash
python scripts/python/export_srg_tables.py
```

See the root [README.md](../../README.md#validation) for the complete
validation and multi-format build reference.

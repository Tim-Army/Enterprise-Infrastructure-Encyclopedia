# Volume CCIV — FortiClient and EMS STIG and SRG Mapping

> A requirement-by-requirement map of **Fortinet FortiClient** and
> **FortiClient EMS** (Endpoint Management Server) to the DISA Security
> Requirements Guides (SRGs) that apply to them. DISA publishes no STIG for
> either product, so they are assessed against the Unified Endpoint
> Management (UEM) Server SRG for EMS, the UEM Agent SRG for the managed
> agent, and the VPN SRG for the client's remote access role. This volume
> shows which FortiClient or EMS release introduced each feature, which
> requirement it helps meet, and the EMS GUI pane, FortiClient XML setting,
> or `emscli` command that configures it. Every table has a CSV download.

## Overview

Volume CCIV is the **FortiClient and EMS volume of the Fortinet STIG work**. Volume
numbers 200 to 299 are reserved for that work (see
[Structure.md](../../Structure.md)). The vendor-neutral material this volume
builds on, the framework, the SRG catalog, the Fortinet overview, and the
Cisco overview, stays in [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md).
The content chapter here was Chapter 27 of that volume and
moved on 2026-12-01. Volume CLXXII keeps a short pointer page at the old
chapter number, so earlier links still work.

The volume has two chapters:

- **Chapter 01** is the **FortiClient and EMS feature, version, and SRG map**:
  185 features (63 core platform features and the 122 rows merged from the
  208 entries of the FortiClient & FortiClient EMS New Features Guides for
  7.0 to 8.0), the release of the product that introduced each one, the
  requirement it maps to among 124 (71 UEM Server, 14 UEM Agent, and 39 VPN),
  the pane, XML setting, or command that meets it, and 25 prerequisites.
- **Chapter 90**, the as-built chapter, records how Chapter 01 was built, when, and
  from which sources, what changed after the first build, and the move from
  Volume CLXXII.

## CSV downloads

Each table in Chapter 01 has a CSV copy in this volume's `data/` folder and a
download link on the line above the table. `scripts/python/export_srg_tables.py`
writes the files from the chapter tables, so a file always has the same rows
as its table.

| Chapter | Table | Rows | File in `data/` |
| --- | --- | ---: | --- |
| 01 | FortiClient and EMS prerequisites | 25 | `01-forticlient-and-ems-feature-version-and-srg-map-prerequisites.csv` |
| 01 | The FortiClient and EMS feature map | 185 | `01-forticlient-and-ems-feature-version-and-srg-map-feature-map.csv` |
| 01 | Requirement reference | 124 | `01-forticlient-and-ems-feature-version-and-srg-map-requirements.csv` |

The files moved with the chapter, so the download addresses changed. The
addresses under `data/volume-172-disa-srgs-and-stigs/` that began with `27-`
no longer exist.

## Chapters

1. [FortiClient and EMS Feature, Version, and SRG Map](chapters/01-forticlient-and-ems-feature-version-and-srg-map.md) — 185 FortiClient and FortiClient EMS features (63 core platform features and every feature in the 7.0 to 8.0 New Features Guides) with the FortiClient or EMS release that introduced each, the UEM Server, UEM Agent, or VPN SRG requirement it maps to, and the EMS GUI pane, FortiClient XML setting, or emscli command that meets it.
90. [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) — how and when Chapter 01 was built, from which sources, and what changed after the first build, including the move from Volume CLXXII.

## Volume resources

- [Index](INDEX.md) — alphabetized topical index across all two chapters.
- [Glossary](GLOSSARY.md) — definitions for terms used in this volume.

## Related volumes

- **Other Fortinet STIG volumes:** [Volume CCI — FortiSwitch STIG and SRG Mapping](../volume-201-fortiswitch-stig-and-srg-mapping/README.md), [Volume CCII — FortiAnalyzer STIG and SRG Mapping](../volume-202-fortianalyzer-stig-and-srg-mapping/README.md), [Volume CCIII — FortiManager STIG and SRG Mapping](../volume-203-fortimanager-stig-and-srg-mapping/README.md).
- [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md)
  for the framework (Chapters 01 to 09), the Fortinet overview (Chapter 10), the
  product maps and crosswalks that have not moved, and the Cisco chapters.
- [Volume XIX — Fortinet NSE Certification Program](../volume-019-fortinet-network-security/README.md).

## Lab coverage

This volume has **no hands-on labs**, by design. It is a reference. Each
chapter keeps its implementation examples (commands and configuration
snippets) and its knowledge checks, but omits the Hands-On Lab and Lab
Verification sections of the standard chapter template.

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
FortiClient XML Reference, and EMS CLI Reference.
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

# Volume CLXV — Informatica Certification Tracks

> The Informatica Certified Professional Program — verified 6 August 2026 on `now.informatica.com`.
> Informatica is the enterprise **data-management** leader: **data integration** (ETL/ELT), **data quality**,
> **master data management (MDM)**, and **data governance and cataloging**. Its cloud flagship is **IDMC — the
> Intelligent Data Management Cloud** — a single platform of separately-licensed modules powered by **CLAIRE**,
> its AI metadata-intelligence engine; the legacy on-premises flagship is **PowerCenter**. Certifications come
> in two tiers — **Certified Professional** (role-based product knowledge; **70%** to pass, **90 minutes**,
> course-backed, release-dated) and **Certified Practitioner** (implementation-focused, **two-year** validity) —
> across the modules: **Cloud Data Integration (CDI)**, **Cloud Application Integration (CAI)**, **Cloud Data
> Quality**, **MDM** (Developer/Administrator/SaaS), **Cloud Data Governance & Catalog (CDGC)**, and
> **PowerCenter** (plus the **PC→CDI** modernization specialization). Every lab runs **free** in Python. An
> enterprise data-management volume.

## Overview

**Informatica** is the plumbing and governance of the enterprise data environment — the vendor whose tools **move**,
**cleanse**, **master**, **govern**, and **catalog** data for large organizations. If integration moves data
and analytics consume it, Informatica is the layer that makes the data **integrated, trustworthy, governed, and
discoverable** in between. Its cloud platform, **IDMC (the Intelligent Data Management Cloud)**, is a single
environment of **separately-licensed but integrated modules** sharing one **metadata fabric** and one AI engine,
**CLAIRE**. Informatica sits beside the cloud data platforms and BI tools this shelf covers
([Snowflake XLIX](../volume-049-snowflake-certifications/README.md),
[Databricks XLVIII](../volume-048-databricks-certifications/README.md),
[Tableau CLIV](../volume-154-tableau-certifications/README.md),
[MuleSoft CLX](../volume-160-mulesoft-certifications/README.md)) — the data-management layer beneath them.

Chapter 02 covers **IDMC** (the modular platform, the metadata fabric, Secure Agents, and CLAIRE). Chapters
03–08 take the modules: **Cloud Data Integration** (the core ETL/ELT engine), **from PowerCenter to the cloud**
(the legacy engine and its modernization), **Cloud Application Integration** (real-time), **Cloud Data Quality**
(trustworthy data), **Master Data Management** (the golden record), and **Data Governance and Catalog** (knowing
and governing your data). Chapter 09 closes on choosing a path, with a capstone that traces one dataset through
the whole platform.

A theme runs through it: **integrate** (CDI/CAI), **trust** (Data Quality), **master** (MDM), and **govern**
(CDGC) — the full life cycle that turns scattered source data into data an enterprise can rely on.

## Chapters

| Chapter | Title | Labs |
| --- | --- | --- |
| 01 | [The Informatica Certification Program](chapters/01-the-informatica-program.md) | 1.1–1.2 |
| 02 | [IDMC — The Intelligent Data Management Cloud](chapters/02-idmc-platform.md) | 2.1–2.2 |
| 03 | [Cloud Data Integration — The Core](chapters/03-cloud-data-integration.md) | 3.1 |
| 04 | [From PowerCenter to the Cloud](chapters/04-powercenter-to-cloud.md) | 4.1 |
| 05 | [Cloud Application Integration — Real Time](chapters/05-cloud-application-integration.md) | 5.1 |
| 06 | [Cloud Data Quality — Trustworthy Data](chapters/06-data-quality.md) | 6.1 |
| 07 | [Master Data Management — The Golden Record](chapters/07-master-data-management.md) | 7.1 |
| 08 | [Data Governance and Catalog](chapters/08-governance-and-catalog.md) | 8.1 |
| 09 | [Choosing Your Informatica Path](chapters/09-choosing-your-informatica-path.md) | 9.1–9.2 |
| 90 | [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) | — |

## The certifications

Two tiers across the IDMC modules and PowerCenter:

| Tier / module | Certifications |
| --- | --- |
| **Cloud Data Integration (CDI)** | Cloud Data Integration Developer, Professional (+ Practitioner) |
| **Cloud Application Integration (CAI)** | Cloud Application Integration Developer, Professional (+ Practitioner) |
| **Cloud Data Quality** | Cloud Data Quality, Professional (+ Practitioner) |
| **Master Data Management (MDM)** | MDM Developer · MDM Administrator · MDM SaaS (+ Practitioner) |
| **Cloud Data Governance & Catalog (CDGC)** | Cloud Data Governance & Catalog, Professional (+ Practitioner) |
| **PowerCenter (on-prem)** | Data Integration Developer · Administrator; PowerCenter Cloud Edition (CDI-PC) |
| **Modernization** | PC to CDI Modernization Implementation Practitioner |

**Mechanics:** Professional exams are **70%** to pass, **90 minutes**, backed by a matching training course, and
**release-dated** (versioned to a platform release). Practitioner credentials are implementation-focused with a
**two-year** validity.

## What you will be able to do

- Read the Informatica program — the Professional and Practitioner tiers and the module-to-certification map.
- Explain IDMC — the modular platform, the metadata fabric, Secure Agents, and CLAIRE.
- Build a Cloud Data Integration mapping — source, transformations, target — and run it as a task.
- Modernize PowerCenter to the cloud — the object model, the CDI correspondence, and wave-based migration.
- Orchestrate real-time application integration — processes, service connectors, and event triggers.
- Make data trustworthy — profile, cleanse, standardize, validate, and score with Cloud Data Quality.
- Build a golden record — match, merge, survivorship, and stewardship with MDM.
- Govern and catalog data — catalog, lineage, glossary, and CLAIRE-style PII classification.

## Prerequisites

- Familiarity with databases, SQL, and the idea of moving data between systems helps.
- A Linux or macOS host with `python3`. **Informatica certifications** are delivered through Informatica
  University; Professional exams are release-dated and course-backed.

## See also

- [Volume XLIX — Snowflake](../volume-049-snowflake-certifications/README.md) — a cloud data platform Informatica loads and governs.
- [Volume XLVIII — Databricks](../volume-048-databricks-certifications/README.md) — a lakehouse in the same data environment.
- [Volume CLVIII — Cloudera](../volume-158-cloudera-certifications/README.md) — a hybrid data platform Informatica integrates.
- [Volume CLXI — Qlik](../volume-161-qlik-certifications/README.md) and [Volume CLIV — Tableau](../volume-154-tableau-certifications/README.md) — analytics that depend on trustworthy data.
- [Volume CLX — MuleSoft](../volume-160-mulesoft-certifications/README.md) — an API/application-integration peer.

# Volume CLXII — Sophos Certification Tracks

> The Sophos Academy certification program — verified 5 August 2026 on `sophos.com/en-us/training`. Sophos is a
> **defensive cybersecurity** vendor spanning endpoint, network, and managed detection. Sophos Academy offers
> **role-based** technical certifications, earned **per product**, across four tiers: **Technician** (support),
> **Administrator** (day-to-day operations), **Engineer** (configuration), and **Architect** (deployment and
> design). Training is **instructor-led or self-study eLearning**, with **free** foundational training and
> separate customer and partner tracks. The platform beneath is **Sophos Central** (the unified cloud console),
> **Intercept X** (endpoint protection with Deep Learning and **CryptoGuard** anti-ransomware), **Sophos
> Firewall** (NGFW), **Synchronized Security** (the **Security Heartbeat**), and **Sophos MDR** (24/7 managed
> detection and response). Every lab runs **free** in Python. **Defensive throughout.**

## Overview

Sophos is a **cybersecurity vendor** spanning **endpoint protection**, **network security (firewall)**, and
**managed detection and response (MDR)**, unified under **Sophos Central**. Its signature idea is
**Synchronized Security** — products that share threat intelligence and respond together. Sophos is a defensive
peer of the endpoint vendors ([SentinelOne CLI](../volume-151-sentinelone-certifications/README.md),
[CrowdStrike L](../volume-050-crowdstrike-certifications/README.md)) and firewall vendors
([Fortinet XIX](../volume-019-fortinet-network-security/README.md),
[Check Point LXXIII](../volume-073-check-point-certifications/README.md)) this shelf covers.

Chapter 02 covers **Sophos Central** (the unified console). Chapters 03–08 take the platform: **Intercept X**
(endpoint protection and EDR), **CryptoGuard and ransomware defense**, **Sophos Firewall** (NGFW),
**Synchronized Security** (the Security Heartbeat), **Sophos MDR and XDR**, and **operating Sophos**
(administration and deployment). Chapter 09 closes on choosing a path.

A theme runs through it: **behavior-based, defense-in-depth security** — detect the file, block the technique,
stop the encryption, inspect the network — with products that **work together** (Synchronized Security) and a
**24/7 managed SOC** (MDR) for what automation misses.

## Chapters

| Chapter | Title | Labs |
| --- | --- | --- |
| 01 | [The Sophos Academy Certification Program](chapters/01-the-sophos-program.md) | 1.1–1.2 |
| 02 | [Sophos Central — The Unified Cloud Platform](chapters/02-sophos-central.md) | 2.1 |
| 03 | [Intercept X — Endpoint Protection and EDR](chapters/03-intercept-x.md) | 3.1 |
| 04 | [CryptoGuard and Ransomware Defense](chapters/04-cryptoguard-and-ransomware-defense.md) | 4.1 |
| 05 | [Sophos Firewall — Next-Generation Firewall](chapters/05-sophos-firewall.md) | 5.1 |
| 06 | [Synchronized Security — The Security Heartbeat](chapters/06-synchronized-security.md) | 6.1 |
| 07 | [Sophos MDR and XDR](chapters/07-sophos-mdr-and-xdr.md) | 7.1 |
| 08 | [Operating Sophos — Administration and Deployment](chapters/08-operating-sophos.md) | 8.1 |
| 09 | [Choosing Your Sophos Path](chapters/09-choosing-your-sophos-path.md) | 9.1–9.2 |
| 90 | [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) | — |

## The certifications

Four **Sophos Academy** role tiers, earned per product:

| Tier | Validates |
| --- | --- |
| **Technician** | Support and troubleshooting |
| **Administrator** | Day-to-day administration and operations |
| **Engineer** | Configuration and demonstration |
| **Architect** | Deployment and design at scale (e.g., AT15 — Central Endpoint, Intercept X & Server) |

Per-product (Firewall, Central Endpoint/Intercept X & Server, MDR, and more); instructor-led or self-study eLearning; free foundational training.

## What you will be able to do

- Read the role-plus-product program and match a tier to your role.
- Manage the Sophos environment from Sophos Central, the unified cloud console.
- Apply Intercept X endpoint protection — Deep Learning detection, Exploit Prevention, and EDR.
- Defend against ransomware with CryptoGuard (behavior detection and rollback), WipeGuard, and Adaptive Attack Protection.
- Operate Sophos Firewall — TLS inspection, IPS, web/app control, and the Xstream architecture.
- Apply Synchronized Security — the Security Heartbeat and automatic isolation to stop lateral movement.
- Use Sophos MDR/XDR — 24/7 managed detection and response with cross-domain correlation and threat hunting.
- Design and deploy Sophos at scale — segmented policy, update caches, message relays, and AD sync.

## Prerequisites

- Familiarity with endpoint and network security concepts helps.
- A Linux or macOS host with `python3`. **Sophos training** is free (foundational) via Sophos Academy; certifications validate role skill.

## See also

- [Volume CLI — SentinelOne](../volume-151-sentinelone-certifications/README.md), [Volume L — CrowdStrike](../volume-050-crowdstrike-certifications/README.md), and [Volume LXX — Trellix](../volume-070-trellix-certifications/README.md) — endpoint/EDR peers.
- [Volume XIX — Fortinet](../volume-019-fortinet-network-security/README.md), [Volume LXXIII — Check Point](../volume-073-check-point-certifications/README.md), and [Volume XVI — Palo Alto Networks](../volume-016-palo-alto-networks-security/README.md) — NGFW peers.
- [Volume CXXXVII — Rapid7](../volume-137-rapid7-certifications/README.md) and [Volume XLV — Splunk](../volume-045-splunk-certifications/README.md) — detection-and-response / SOC.

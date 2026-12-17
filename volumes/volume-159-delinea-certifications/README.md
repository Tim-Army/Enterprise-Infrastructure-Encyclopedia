# Volume CLIX — Delinea Certification Tracks

> The Delinea Security Academy certification program — verified 5 August 2026 on
> `delinea.com/training/certification-program`. Delinea is a **Privileged Access Management (PAM)** leader,
> formed from the **2021 merger of Thycotic and Centrify**. The Security Academy has **three tiers**:
> **Associate** (self-paced, online-only: e-learning + an online exam), **Engineer** (install/configure/manage
> to best practice, validated through **hands-on lab challenges assessed by a live Delinea expert**, including
> break-fix), and **Consultant** (customizations/integrations — **by invitation only**). Certified professionals
> receive a printable certificate and **digital badges**, and can request **Not-for-Resale (NFR) license keys**
> to practice. Every lab runs **free** in Python. **Defensive throughout** — vaulting credentials, enforcing
> least privilege, governing service accounts, and detecting identity threats.

## Overview

Delinea is a leader in **Privileged Access Management (PAM)** — securing, controlling, and monitoring
**privileged access** (administrator, root, and service accounts), the highest-leverage defensive control
since privileged-credential abuse runs through nearly every breach. Delinea was formed from the **2021 merger
of Thycotic and Centrify**, combining Thycotic's **Secret Server** vault and **Privilege Manager** with
Centrify's **server PAM** and Active Directory bridging, now unified as the **Delinea Platform**. It is one of
the three PAM leaders this shelf covers, alongside [BeyondTrust (CLVI)](../volume-156-beyondtrust-certifications/README.md)
and [CyberArk (LXXVII)](../volume-077-cyberark-certifications/README.md) — the **PAM trio**.

Chapter 02 frames Delinea and the PAM landscape (the Thycotic + Centrify heritage and the unified platform).
Chapters 03–08 take the portfolio: **Secret Server** (the vault), **Privilege Manager** (endpoint least
privilege), **Server PAM** (server privilege and AD bridging), **DevOps Secrets Vault** (machine secrets),
**Account Lifecycle Manager** (service-account governance), and **the Delinea Platform and identity security**
(ITDR, ISPM, analytics). Chapter 09 closes on choosing a path.

A theme runs through it: **eliminate standing privilege** across humans, servers, machines, and service
accounts — then **govern** and **detect**, because prevention is necessary but not sufficient.

## Chapters

| Chapter | Title | Labs |
| --- | --- | --- |
| 01 | [The Delinea Security Academy Certification Program](chapters/01-the-delinea-program.md) | 1.1–1.2 |
| 02 | [Delinea and the PAM Landscape](chapters/02-delinea-and-the-pam-landscape.md) | 2.1 |
| 03 | [Secret Server — The PAM Vault](chapters/03-secret-server.md) | 3.1 |
| 04 | [Privilege Manager — Endpoint Privilege Management](chapters/04-privilege-manager.md) | 4.1 |
| 05 | [Server PAM — Server Privilege and AD Bridging](chapters/05-server-pam.md) | 5.1 |
| 06 | [Secrets for DevOps and Machine Identity](chapters/06-devops-secrets-and-machine-identity.md) | 6.1 |
| 07 | [Account Lifecycle Manager — Governing Service Accounts](chapters/07-account-lifecycle-manager.md) | 7.1 |
| 08 | [The Delinea Platform and Identity Security](chapters/08-the-delinea-platform-and-identity-security.md) | 8.1 |
| 09 | [Choosing Your Delinea/PAM Path](chapters/09-choosing-your-delinea-path.md) | 9.1–9.2 |
| 90 | [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) | — |

## The certifications

Three **Security Academy** tiers, awarding digital badges + printable certificates:

| Tier | For | Format |
| --- | --- | --- |
| **Associate** | Building technical understanding toward Engineer | Self-paced, online-only: e-learning + online exam |
| **Engineer** | Install, configure, manage to best practice | Hands-on lab challenges assessed by a live Delinea expert (incl. break-fix) |
| **Consultant** | Customizations, integrations, extensibility | Coursework + online exam + hands-on labs — **by invitation only** |

Free training via **Delinea University**; **NFR license keys** by request for hands-on practice.

## What you will be able to do

- Read the Security Academy tiers and understand the expert-assessed Engineer model.
- Explain PAM and the Thycotic + Centrify heritage unified under the Delinea Platform.
- Operate Secret Server — policy-driven vaulting, rotation, session recording, keystroke logging.
- Apply endpoint least privilege with Privilege Manager (remove local admin, elevate the app not the user).
- Apply server privilege with Server PAM — granular PEDM, AD bridging, MFA at the server.
- Secure machine identities with DevOps Secrets Vault — short-lived, API-retrieved secrets.
- Govern service accounts across their lifecycle with Account Lifecycle Manager.
- Extend PAM into identity security — Privileged Behavior Analytics, ITDR, and ISPM on the unified platform.

## Prerequisites

- Familiarity with identity, authentication, and systems administration helps.
- A Linux or macOS host with `python3`. **Delinea training** is free via Delinea University; certifications via the Security Academy.

## See also

- [Volume CLVI — BeyondTrust](../volume-156-beyondtrust-certifications/README.md) and [Volume LXXVII — CyberArk](../volume-077-cyberark-certifications/README.md) — the other two PAM leaders; the PAM trio.
- [Volume CXXXII — SailPoint](../volume-132-sailpoint-certifications/README.md) — identity governance (IGA).
- [Volume CL — Ping Identity](../volume-150-ping-identity-certifications/README.md) and [Volume LXXVI — Okta](../volume-076-okta-certifications/README.md) — access management, SSO, MFA.
- [Volume CLV — Sysdig](../volume-155-sysdig-certifications/README.md) and [Volume CXLVII — Wiz](../volume-147-wiz-certifications/README.md) — cloud entitlement (CIEM), adjacent to machine identity and ISPM.

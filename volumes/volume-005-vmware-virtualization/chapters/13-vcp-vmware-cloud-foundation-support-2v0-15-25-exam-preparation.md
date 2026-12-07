# Chapter 13: VCP VMware Cloud Foundation Support 2V0-15.25 Exam Preparation

![Lab flow for this chapter: a baseline health check confirms host connection state, vCenter Server services, NSX Manager cluster status, and DFW/gateway configuration are all healthy. Three faults are then introduced blind: a vCenter machine SSL certificate or LDAPS credential problem (identity domain, diagnosed with vecs-cli and identity-source test-connection), a mis-scoped DFW rule (networking domain, diagnosed with Traceflow and rule hit counters), and a vSAN network partition or datastore loss (storage domain, diagnosed with esxcli vsan cluster get and Skyline Health). Each diagnosis is timed against a 15-minute target, then all three faults are restored to the known-good baseline.](../../../diagrams/volume-005-vmware-virtualization/chapter-13-vcf-support-diagnostic-flow.svg)

*Figure 13-1. Flow used throughout this chapter's Hands-On Lab: three blind faults across identity, networking, and storage domains, each diagnosed and timed against a 15-minute target.*

## Learning Objectives

- Explain the VMware Cloud Foundation (VCF) components a support engineer
  must reason about — SDDC Manager, workload domains, the Identity
  Broker, and VCF Operations — beyond what a standalone-vSphere-focused
  reader has already covered in this volume.
- Map the 2V0-15.25 blueprint's support/troubleshooting-heavy domain
  structure to specific diagnostic skills and where in this volume they
  are grounded.
- Build a troubleshooting-first study plan appropriate to a support-role
  exam, distinct from an architect- or administrator-role exam.
- Practice a structured incident-triage approach across VCF fleet
  deployment, upgrade, licensing, identity, and networking/storage
  failure domains.
- Complete a comprehensive fault-diagnosis lab exercising VCF-adjacent
  troubleshooting skills built on this volume's ESXi, vCenter, and NSX
  chapters.

## Theory and Architecture

This chapter is study and review material for the **VMware Certified
Professional – VMware Cloud Foundation Support (VCP-VCF Support), exam
2V0-15.25**. Confirm current domain names, item count, and exam duration
against Broadcom's published exam guide before relying on this chapter —
it organizes concepts and points to grounding material in this volume; it
is not a reproduction of the blueprint or any exam content.

### Why this exam is different from the administration/architecture exams

The 2V0-15.25 blueprint is explicitly **support-role oriented**: its
stated candidate profile is an L2/L3 support engineer or cloud operations
staff member with hands-on VCF support experience, and its heaviest
weighting sits in diagnostic, break-fix troubleshooting domains rather
than initial design or deployment. This distinguishes it from the
VCP-VCF Administrator exam ([Chapter 14](14-vcp-vmware-cloud-foundation-administrator-2v0-17-25-exam-preparation.md)), which weights deployment and
day-2 operational configuration more heavily, and from the VCP-VVF exams
(Chapters 15–16), which are scoped to the lighter vSphere Foundation
bundle rather than the full VCF stack. Preparation should be weighted
accordingly: deep, repeated diagnostic practice matters more here than
broad initial-deployment procedural memorization.

### VCF components a support engineer must reason about

[Chapter 1](01-vmware-virtualization-architecture-and-design.md) introduced VMware Cloud Foundation at a conceptual level: the
full SDDC stack (vSphere, vSAN, NSX) with **SDDC Manager** as the
lifecycle-management and orchestration layer, organized into a mandatory
**management domain** and one or more **VI workload domains**. A support
engineer's troubleshooting scope extends beyond any single component
covered elsewhere in this volume into VCF-specific orchestration and
fleet-management layers:

- **SDDC Manager** — the central orchestration point for workload domain
  lifecycle (creation, expansion, decommissioning), password/credential
  rotation across managed components, and coordinated multi-component
  upgrades. Support-relevant failure modes include failed workload domain
  creation (commonly due to a prerequisite validation failure — DNS,
  NTP, or a network pool misconfiguration not caught until deployment
  time), and upgrade orchestration failures where one managed component
  (vCenter Server, NSX Manager, an ESXi host) fails its portion of a
  coordinated upgrade sequence, leaving the domain in a partially
  upgraded state that needs targeted remediation rather than a blind
  retry.
- **Fleet management** — the current SDDC Manager capability for
  managing multiple VCF instances (and, at broader scope, multiple
  fleets) from a more centralized operational view, including
  centralized patch/version tracking and, in supported topologies,
  coordinated lifecycle operations across instances. Support scenarios
  here center on node registration failures (a VCF instance failing to
  register into fleet management, typically an identity/certificate
  trust or connectivity issue) and version/compatibility mismatches
  surfaced during fleet-wide operations.
- **Identity Broker** — VCF's centralized identity and federation layer
  for VCF-managed components, extending the identity-federation concepts
  [Chapter 3](03-vcenter-server-deployment-identity-and-recovery.md) covered for vCenter Server specifically to the broader
  fleet/multi-component scope. Support-relevant failure modes include
  authentication/authorization failures traced to a broken federation
  trust relationship (an expired certificate, a misconfigured claim
  mapping) rather than a credential itself being wrong — a distinction
  that materially changes the remediation path.
- **Licensing** — VCF-level license management (as distinct from
  per-product vSphere/NSX licensing) that SDDC Manager tracks and
  enforces across the fleet; support scenarios include license
  application failures during workload domain expansion and expiration-
  driven capability restrictions that present as a feature suddenly
  unavailable rather than an obvious licensing error message.
- **VCF Operations** — the observability and operations-management
  capability (building on the same event/task/alarm data model concepts
  [Chapter 9](09-vsphere-lifecycle-automation-observability-and-troubleshooting.md) covered for vSphere specifically, extended across the full
  VCF stack) used for fleet-wide monitoring, capacity, and compliance
  reporting; support scenarios include data collection gaps (a component
  not reporting into VCF Operations due to a connectivity or credential
  issue) that mask the underlying infrastructure problem being
  investigated.

### Troubleshooting domain structure

The blueprint's troubleshooting-heavy sections organize around specific
failure domains rather than components in isolation — fleet
deployment/upgrade failures, license management, identity/authentication,
and networking/storage/VCF Operations troubleshooting are each treated as
distinct diagnostic skill areas. This chapter's Hands-On Lab is
structured to exercise each of those failure domains using the
grounding material already built in Chapters 2, 3, 9, and 10/11 of this
volume, since VCF's own troubleshooting ultimately traces back down into
the ESXi, vCenter Server, and NSX layers those chapters cover directly.

## Design Considerations

- **Support-role preparation weighting.** Weight study time toward
  diagnostic reasoning and log/event interpretation over initial
  deployment procedure memorization — this exam's candidate profile and
  domain weighting both point toward troubleshooting depth as the
  differentiator, not deployment breadth.
- **Layered troubleshooting mental model.** Practice explicitly
  distinguishing "the underlying vSphere/NSX component has a real fault"
  from "SDDC Manager's view of that component is stale or
  miscommunicated" — these present similarly (a workload domain
  operation failing) but require different remediation paths, and
  conflating them is a common, avoidable diagnostic error.
- **Credential and certificate rotation awareness.** SDDC Manager's
  centralized credential/password rotation across managed components is
  a frequent real-world support scenario (a rotation that partially
  succeeds, leaving one component with a credential SDDC Manager's
  record does not match); understand this workflow's failure modes
  specifically, not just its happy path.
- **Fleet-scope failures versus single-instance failures.** Distinguish
  problems scoped to fleet management/multi-instance coordination from
  problems entirely local to a single VCF instance — the diagnostic
  starting point differs materially between the two.
- **Grounding VCF troubleshooting in this volume's foundations.** Because
  this volume does not carry a dedicated VCF administration chapter, use
  Chapters 2 (ESXi), 3 (vCenter), 9 (lifecycle/observability/log
  architecture), and 10/11 (NSX) as the concrete technical foundation
  beneath VCF-specific orchestration concepts — most VCF support
  scenarios ultimately resolve into a fault in one of those underlying
  layers, surfaced through SDDC Manager's orchestration view.

## Implementation and Automation

### Building a failure-domain-mapped study tracker

```text
# Example self-assessment tracker for the support-exam's failure-domain structure

Failure domain                         | Grounding chapter(s) | Self-rating | Notes
----------------------------------------|------------------------|--------------|----------------------------
Workload domain deployment failures     | 2, 3                    |              | Prereq validation (DNS/NTP/pools)
Upgrade orchestration failures          | 9                       |              | Partial multi-component upgrade
License management issues               | (VCF-specific)          |              | Expiration vs application failure
Identity Broker / federation failures   | 3                       |              | Trust/certificate vs credential
Networking troubleshooting              | 4, 10, 11               |              | VDS, transport fabric, DFW/routing
Storage troubleshooting                 | 6                       |              | vSAN health, datastore connectivity
VCF Operations data-collection gaps     | 9                       |              | Connectivity/credential to collectors
```

### Simulating an SDDC-Manager-adjacent diagnostic workflow in a lab

```bash
# esxcli / PowerCLI: practice the layered diagnostic habit this exam
# rewards — check the underlying component directly before assuming an
# orchestration-layer fault, using tools already covered in Chapters 2, 3, and 9

# 1. Confirm host-level health directly
esxcli system time get
esxcli storage core device list

# 2. Confirm vCenter Server's view is current
```

```powershell
# PowerCLI: confirm vCenter Server's connection state for a host under investigation
Get-VMHost -Name "esxi01.corp.example" | Select-Object Name, ConnectionState
```

```bash
# 3. Only after confirming the underlying component's actual health,
# treat a persisting discrepancy in an orchestration-layer view (SDDC
# Manager, VCF Operations) as an orchestration/reporting-layer problem
# rather than an infrastructure problem
```

### Practicing certificate/credential expiration triage

```bash
# From the vCenter Server appliance shell: list certificate store entries
# and expiration — a directly transferable skill for Identity Broker
# federation-trust troubleshooting, which follows the same
# certificate-validity-first diagnostic pattern
/usr/lib/vmware-vmafd/bin/vecs-cli entry list --store MACHINE_SSL_CERT --text
```

## Validation and Troubleshooting

- **Distinguish orchestration-layer symptoms from infrastructure faults.**
  When a VCF-level operation (workload domain expansion, a coordinated
  upgrade) fails, always check the underlying vSphere/NSX component's own
  logs and status directly (using the tools from Chapters 2, 3, 9, and
  10/11) before assuming SDDC Manager or Identity Broker themselves are
  at fault — this layered check is the single most transferable
  diagnostic habit for this exam's troubleshooting-heavy domains.
- **Prerequisite validation review.** A failed workload domain
  deployment/expansion should prompt reviewing the same prerequisites
  covered in Chapters 2 and 3 for individual host/vCenter deployment —
  DNS forward/reverse resolution, NTP reachability and synchronization,
  and network pool/IP allocation correctness — since VCF-level deployment
  failures very commonly trace back to exactly these foundational
  prerequisites, just surfaced through SDDC Manager's validation layer
  rather than a single component's own installer.
- **Partial-upgrade remediation reasoning.** Practice reasoning through
  (in a lab, never in production) what state a domain is left in when
  one managed component fails mid-upgrade, and what the correct
  remediation sequence is — retrying blindly without first confirming
  which component actually failed and why is a common, costly mistake
  this exam's troubleshooting orientation specifically probes for.
- **License-related feature restriction recognition.** Practice
  recognizing symptoms of a licensing-driven feature restriction (a
  capability unexpectedly unavailable, without an obvious error
  referencing licensing) as distinct from a genuine configuration or
  infrastructure fault — this pattern-recognition skill is difficult to
  build from documentation alone and benefits from deliberate lab
  practice.

## Security and Best Practices

- Register for the exam only through Broadcom's authorized testing
  partner and verify current requirements directly from official
  registration channels before exam day.
- Do not use unauthorized exam dump material; beyond the contractual
  violation, support-role troubleshooting competency specifically cannot
  be validly built from memorized question/answer pairs, since real
  support work requires diagnosing novel symptom combinations, not
  recognizing memorized ones.
- Practice credential rotation and certificate-expiration triage
  exclusively in isolated lab environments — never rehearse these
  procedures, especially partial/interrupted rotation scenarios, against
  production VCF infrastructure.
- Apply the same least-privilege discipline to any lab service accounts
  used for VCF Operations or Identity Broker practice configuration as
  [Chapter 3](03-vcenter-server-deployment-identity-and-recovery.md) and [Chapter 8](08-vsphere-and-nsx-security-architecture.md) establish for production identity and RBAC
  design — building the habit during preparation reinforces it for real
  support engagements.

## References and Knowledge Checks

**References**

- [Broadcom Education Services](https://www.broadcom.com/support/education/vmware) — official 2V0-15.25 exam guide (current
  blueprint domains, item count, exam duration, and candidate profile —
  verify directly before scheduling).
- [VMware Cloud Foundation Documentation](https://techdocs.broadcom.com/us/en/vmware-cis/vcf/vcf-9-0-and-later/9-1.html) — *SDDC Manager*, *Fleet
  Management*, *Identity Broker*, *VCF Operations*.
- [CERTIFICATION_BLUEPRINTS.md](../../../CERTIFICATION_BLUEPRINTS.md) —
  this repository's certification-to-volume mapping.
- [SOFTWARE_VERSIONS.md](../../../SOFTWARE_VERSIONS.md) — dated vSphere
  9.x / NSX 4.x baseline referenced throughout this volume.
- See [Chapter 1](01-vmware-virtualization-architecture-and-design.md) for the conceptual introduction to VCF, SDDC Manager, and
  workload domains.
- See Chapters 2, 3, and 9 for the ESXi, vCenter Server, and lifecycle/
  observability foundations VCF orchestration builds on.
- See Chapters 10 and 11 for the NSX foundations VCF-managed network
  virtualization builds on.

**Knowledge checks** *(original conceptual review questions — not
reproductions of any Broadcom exam item)*

1. Why does this exam's candidate profile and domain weighting call for a
   different preparation emphasis than the VCP-VCF Administrator exam
   covered in [Chapter 14](14-vcp-vmware-cloud-foundation-administrator-2v0-17-25-exam-preparation.md)?
2. Describe the layered diagnostic habit this chapter recommends for any
   VCF orchestration-layer failure, and explain why skipping the
   underlying-component check first is a common, costly mistake.
3. What prerequisite categories (grounded in Chapters 2 and 3) most
   commonly explain a failed workload domain deployment, even though the
   failure surfaces through SDDC Manager rather than a single component's
   installer?
4. How does an Identity Broker federation-trust failure typically present
   differently from a simple wrong-credential failure, and why does that
   distinction change the remediation path?
5. Give an example of a licensing-driven feature restriction symptom that
   could be mistaken for a genuine configuration fault, and explain how a
   support engineer would distinguish the two.

## Hands-On Lab

This chapter carries a topic-level walkthrough lab for **every objective
harvested from the VCP-VCF Support (2V0-15.25) exam guide** — all sit in
Section 5, Troubleshoot, spanning the VCF fleet. Each lab reproduces a fault
and diagnoses it, is mapped in the volume README's coverage table, and ends
**`**Lab verified by:** *pending*`** until a human runs it.

**Shared prerequisites for Labs 13.1–13.10**

- A VCF 9.x fleet (or vSphere + vSAN + NSX lab) with SDDC Manager / VCF
  Operations and NSX Manager reachable, SSH to ESXi for `esxcli`, PowerCLI
  connected, and a bearer token in `$token` for VCF/NSX API calls.
- **Cost:** none beyond lab hardware; each lab restores what it changes.

### Lab 13.1 — Troubleshoot the VCF deployment (Objective 5.1)

**Objective:** Diagnose a bring-up failure from Cloud Builder / SDDC Manager
validation.

```bash
curl -sk -H "Authorization: Bearer $token" \
  "https://sddc-manager.lab/v1/system/prechecks" | jq -r '.status'
grep -iE 'ERROR|FAILED' /var/log/vmware/vcf/domainmanager/*.log | tail -15
```

**Expected result:** the last precheck `status` and any domain-manager
errors — the authoritative record of why bring-up or a domain task stopped.

**Negative test:** a "stuck" task with a green precheck and no domain-manager
error usually lives in a component (vCenter/NSX) below SDDC Manager; the
clean SDDC log redirects the search.

**Rollback:** none (read-only).

### Lab 13.2 — Troubleshoot VCF workload domains (Objective 5.3)

**Objective:** Read workload-domain and cluster health across the fleet.

```bash
curl -sk -H "Authorization: Bearer $token" "https://sddc-manager.lab/v1/domains" \
  | jq -r '.elements[] | "\(.name)\t\(.status)"'
```

**Expected result:** each domain's status (`ACTIVE` / `ERROR`); a domain in
`ERROR` names the failed workload domain to drill into.

**Negative test:** a domain reporting `ACTIVE` while one member host is
disconnected still degrades capacity — cross-check host state, not just
domain status.

**Rollback:** none (read-only).

### Lab 13.3 — Troubleshoot the VCF Operations fleet (Objective 5.4)

**Objective:** Confirm the Operations fleet's collectors are healthy.

```bash
curl -sk -H "Authorization: vRealizeOpsToken $opsToken" -H 'Accept: application/json' \
  "https://vcf-ops.lab/suite-api/api/collectors" \
  | jq -r '.collector[] | "\(.name)\t\(.state)"'
```

**Expected result:** each collector `RUNNING`; a `DOWN` collector explains a
fleet-wide gap in metrics and alerting.

**Negative test:** dashboards render but a collector is `DOWN` — stale data
displayed as current, the trap a collector-state check catches.

**Rollback:** none (read-only).

### Lab 13.4 — Troubleshoot license management (Objective 5.5)

**Objective:** Find a fleet license nearing capacity or expiration.

```powershell
Get-View LicenseManager | Select -ExpandProperty Licenses |
  Select Name, EditionKey, @{N='Used';E={$_.Used}}, @{N='Total';E={$_.Total}}
```

**Expected result:** license usage across the fleet; `Used` approaching
`Total`, or an eval edition, is the finding before a feature is disabled.

**Negative test:** an expired NSX license silently blocks new segment
realization while vSphere keeps running — a partial outage a fleet license
audit surfaces early.

**Rollback:** none (read-only).

### Lab 13.5 — Troubleshoot VCF compute (Objective 5.6)

**Objective:** Locate a compute contention hotspot across domains.

```powershell
Get-Cluster | ForEach-Object {
  $s = $_ | Get-Stat -Stat cpu.usage.average -Realtime -MaxSamples 1 -ErrorAction SilentlyContinue
  [pscustomobject]@{ Cluster=$_.Name; CpuPct=[math]::Round(($s.Value|Measure-Object -Average).Average,1) }
} | Sort-Object CpuPct -Descending
```

**Expected result:** clusters ranked by CPU usage — the hottest cluster is
where compute troubleshooting starts.

**Negative test:** low cluster-average CPU can still hide one host at 100%;
average masks per-host contention, so drill to host stats.

**Rollback:** none (read-only).

### Lab 13.6 — Troubleshoot VCF storage (Objective 5.7)

**Objective:** Check vSAN health across the fleet's clusters.

```bash
esxcli vsan health cluster list 2>/dev/null | head -20
esxcli vsan cluster get | grep -iE 'Health|Members'
```

**Expected result:** vSAN health checks with pass/warn/fail, and cluster
membership — a failed check (e.g. disk balance, network) names the storage
fault.

**Negative test:** a datastore that is full is not a vSAN *health* failure;
health can be green while capacity is the real problem — different fix.

**Rollback:** none (read-only).

### Lab 13.7 — Troubleshoot networking (Objective 5.8)

**Objective:** Trace an overlay reachability fault to a transport-node
tunnel.

```bash
curl -sk -H "Authorization: Bearer $token" \
  "https://nsx.lab/api/v1/transport-nodes/status" \
  | jq -r '.results[] | "\(.node_id)\t\(.status)"' | grep -iv up
```

**Expected result:** any transport node whose tunnel status is not `UP` —
the overlay break localized to a specific host or Edge.

**Negative test:** VMs on the same host communicate fine while cross-host
overlay fails; same-host success hides the tunnel fault a status check
exposes.

**Rollback:** none (read-only).

### Lab 13.8 — Troubleshoot VCF Operations (Objective 5.9)

**Objective:** Read active fleet alerts by criticality.

```bash
curl -sk -H "Authorization: vRealizeOpsToken $opsToken" -H 'Accept: application/json' \
  "https://vcf-ops.lab/suite-api/api/alerts?activeOnly=true" \
  | jq -r '.alerts[] | .alertLevel' | sort | uniq -c
```

**Expected result:** active alerts counted by level — `CRITICAL` counts are
the queue a support engineer works first.

**Negative test:** clearing symptoms without reading the alert's root-cause
recommendation lets it re-fire; the alert detail, not just its presence, is
the fix.

**Rollback:** none (read-only).

### Lab 13.9 — Troubleshoot VCF identity (Objective 5.10)

**Objective:** Diagnose a broken identity source / SSO login.

```powershell
Get-IdentitySource | Select Name, Type, @{N='Domain';E={$_.Domain}}
# confirm the vCenter can reach the identity provider
Test-NetConnection -ComputerName ad.lab.example -Port 636
```

**Expected result:** the configured identity sources and a successful LDAPS
(636) reachability test — a failed connection explains SSO login failures.

**Negative test:** correct identity-source config but a blocked 636 port
still fails every login; reachability, not configuration, is the fault.

**Rollback:** none (read-only).

### Lab 13.10 — Troubleshoot workload mobility (Objective 5.11)

**Objective:** Diagnose why a cross-domain vMotion is refused.

```powershell
$vm = Get-VM lab-mobile
Get-Cluster | Select Name, EVCMode
Move-VM -VM $vm -Destination (Get-VMHost | Select -Last 1) -WhatIf
```

**Expected result:** the target cluster's EVC mode and a `-WhatIf`
validation; an EVC or network-backing mismatch is reported before the move
is attempted.

**Negative test:** a VM attached to a segment that does not exist on the
destination host cannot migrate; the missing port group, not CPU, blocks
mobility.

**Rollback:** none (`-WhatIf` performs no migration).

### Lab 13.11 — Layered VCF-support diagnostic workflow (integrative)

**Objective:** Practice a layered, VCF-support-style diagnostic workflow
across networking, storage, and identity failure domains using this
volume's ESXi, vCenter Server, and NSX foundations, including deliberately
introduced faults diagnosed without reference material.

**Prerequisites**

- A lab environment with vCenter Server ([Chapter 3](03-vcenter-server-deployment-identity-and-recovery.md)), at least two ESXi
  hosts ([Chapter 2](02-esxi-installation-configuration-and-host-operations.md)), a VDS ([Chapter 4](04-vsphere-virtual-networking.md)), and NSX Manager with a prepared
  transport fabric ([Chapter 10](10-installing-vmware-nsx.md)) already in place.
- A lab partner to introduce faults blind, or a personal discipline of
  introducing a fault and waiting at least a day before attempting
  diagnosis, to better simulate genuine unknown-fault conditions.

**Steps**

1. Confirm baseline health across all layers before introducing any
   fault: host connection state, vCenter Server service status, NSX
   Manager cluster status, and DFW/gateway configuration, using the
   `esxcli`/PowerCLI/API commands from Chapters 2, 3, 9, and 10/11.

   **Expected result:** every layer reports healthy, establishing a known
   good baseline.

2. **Fault 1 (identity/certificate domain):** allow (or simulate) a
   vCenter Server machine SSL certificate to approach or reach
   expiration, or deliberately misconfigure an LDAPS identity source
   binding credential.

   **Expected result (diagnosis):** using `vecs-cli` and identity source
   test-connection tooling from [Chapter 3](03-vcenter-server-deployment-identity-and-recovery.md), correctly identify whether the
   symptom traces to a certificate/trust problem or a credential problem
   — without reference material.

3. **Fault 2 (networking domain):** deliberately misconfigure a DFW rule's
   Applied To scope ([Chapter 11](11-configuring-vmware-nsx.md)) so that an intended application flow is
   unexpectedly blocked.

   **Expected result (diagnosis):** using Traceflow and DFW rule hit
   counters, correctly identify the misscoped rule as the root cause
   without reference material.

4. **Fault 3 (storage domain):** simulate a vSAN network partition (as in
   the [Chapter 6](06-vsphere-storage-and-vsan.md) lab's MTU-mismatch scenario) or a datastore connectivity
   loss.

   **Expected result (diagnosis):** using `esxcli vsan cluster get` and
   Skyline Health ([Chapter 6](06-vsphere-storage-and-vsan.md)), correctly identify the partition/
   connectivity root cause without reference material.

5. For each fault, document the diagnostic sequence actually used (which
   command/tool was checked first, second, third) and compare it against
   this chapter's recommended layered approach (underlying component
   first, orchestration/reporting layer second).

6. Time each diagnosis from fault introduction to root-cause
   identification; a target of under 15 minutes per fault, unaided, is a
   reasonable readiness signal for the support exam's troubleshooting
   domains.

7. **Rollback:** restore all three faults to their known-good baseline
   configuration (renew/replace the certificate or correct the
   credential, correct the DFW rule scope, restore vSAN network/datastore
   connectivity), and confirm the baseline health check from step 1
   passes again.

## Lab Verification

Complete this sign-off once the lab has been run end to end, including the
negative test. Until then, the lab is unverified.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

The VCP-VCF Support (2V0-15.25) exam is explicitly troubleshooting-
oriented, weighting fleet deployment/upgrade failures, license
management, Identity Broker/authentication issues, and networking/
storage/VCF Operations diagnostics more heavily than initial deployment
procedure. Because this volume does not carry a dedicated VCF
administration chapter, effective preparation grounds VCF-specific
orchestration troubleshooting in the ESXi, vCenter Server, lifecycle/
observability, and NSX foundations covered in Chapters 2, 3, 9, 10, and
11, applying a consistent layered diagnostic habit: check the underlying
infrastructure component directly before assuming an orchestration or
reporting layer fault. Deliberate, timed, unaided fault-diagnosis practice
is the most direct rehearsal for this exam's actual domain weighting.

- [ ] Can explain why this exam's preparation emphasis differs from the
      administrator/architect-oriented VCF and VVF exams.
- [ ] Can describe SDDC Manager, fleet management, Identity Broker, and
      VCF Operations at a support-relevant level of detail.
- [ ] Can apply the layered diagnostic habit (infrastructure layer before
      orchestration layer) consistently.
- [ ] Can diagnose a certificate/credential, a DFW scoping, and a storage
      connectivity fault without reference material.
- [ ] Has verified the current live exam guide against this chapter's
      summary before scheduling.
- [ ] Completed the comprehensive hands-on lab, including all three
      negative-test fault diagnoses and cleanup.

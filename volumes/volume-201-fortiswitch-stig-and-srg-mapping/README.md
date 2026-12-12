# Volume CCI — FortiSwitch STIG and SRG Mapping

**Download this volume:** [Word (.docx)](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-201-fortiswitch-stig-and-srg-mapping/volume-201-fortiswitch-stig-and-srg-mapping.docx) · [PDF](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-201-fortiswitch-stig-and-srg-mapping/volume-201-fortiswitch-stig-and-srg-mapping.pdf) · **Lab scripts:** [all platforms (.zip)](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/volume-901-lab-selector-lab-scripts.zip) · **Plan a lab build:** [Lab Selector with the FortiSwitch labs selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=fortiswitch) · **Write the scoping memo:** [Approved Scoping Memo Builder with the FortiSwitch memo](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=fortiswitch)

> A requirement-by-requirement map of **Fortinet FortiSwitch** to the DISA
> Security Requirements Guides (SRGs) that apply to it, and two crosswalks that
> align the Cisco switch STIGs with FortiSwitch settings. DISA publishes no
> FortiSwitch STIG, so a FortiSwitch in a DoD environment is assessed against
> the SRGs for its functions. This volume shows which FortiSwitchOS release
> lists each feature, which SRG requirement it helps meet, and the command that
> configures it. It also carries the SRG mapping workbook behind those chapters,
> with a searchable table and CSV downloads. The later chapters add labs that
> cover every requirement in the crosswalk, the shared lab network they run on,
> an optional console server lab, and scripts that build the lab's virtual
> machines.

## Overview

Volume CCI is the **FortiSwitch volume of the Fortinet STIG work**. Volume
numbers 200 to 299 are reserved for that work (see
[Structure.md](../../Structure.md)). The vendor-neutral material it builds on,
the framework, the SRG catalog, the Fortinet overview, and the Cisco switch
map, stays in [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md).
The three content chapters here were Chapters 11, 33, and 37 of that volume and
moved on 2026-11-04. Volume CLXXII keeps a short pointer page at each old
chapter number, so earlier links still work.

The volume has sixteen chapters:

- **Chapter 01** is the **FortiSwitch feature, version, and SRG map**: 197
  FortiSwitchOS 8.0.0 features, the release that first lists each one, the
  Layer 2 Switch, Network Device Management, Router, or AAA Services SRG
  requirement it maps to, and the command that meets the requirement, with a
  prerequisites table and a Reference and Page column that points to the
  FortiSwitchOS 7.6.7 documentation.
- **Chapter 02** is the **FortiSwitch and Cisco Catalyst Switch STIG
  crosswalk**: all 152 rules of the Cisco IOS XE Switch STIGs aligned, through
  the SRG requirement each implements, with the FortiSwitch setting and command
  that meets it, so the Cisco rules can serve as a FortiSwitch checklist.
- **Chapter 03** is the **Cisco NX-OS Switch and FortiSwitch STIG crosswalk**:
  141 of the 142 Cisco NX-OS Switch STIG rules aligned the same way, reusing Chapter
  02's FortiSwitch side where the requirements match.
- **Chapters 04 to 07** are the **requirement labs**, one chapter per SRG
  family, covering all 181 distinct requirements in the crosswalk. Chapter 04
  covers the Layer 2 Switch SRG (29 requirements), Chapter 05 the Network Device
  Management SRG (53), Chapter 06 the Router SRG (92), and Chapter 07 the AAA
  Services SRG (7). A requirement FortiSwitch can meet gets a lab with a positive
  and a negative test. A requirement it cannot meet gets a gap lab that proves
  the setting is absent, applies the nearest compensating control, and records
  the disposition. Every lab runs on the network from Chapter 999.
- **Chapter 08** is the **OpenGear IM7216-2-DAC-LMV console server (firmware 5.5.3)** and an **optional console lab**: what the device can do, how it joins the Chapter 999 network on segment 0 at `.13` with one new segment (1) for break-glass access, and seven labs for serial access to both switches, RADIUS logins, logging, hardening, break-glass and cellular access, and recovery from a lost management path. A second diagram shows the console paths.
- **Chapters 09 to 14** automate the creation of the Chapter 999 virtual machines, one chapter for each place they can run: **VMware ESXi 7, 8, and 9** (Chapter 09), **VMware vCenter 7, 8, and 9, and Dell VxRail** (Chapter 10), **VMware Workstation Pro for Windows** (Chapter 11), **Proxmox VE** (Chapter 12), **WSL** (Chapter 13, the service hosts only), and **KVM and libvirt** (Chapter 14). All read one manifest of thirteen machines and one cloud-init seed tool, so a machine has the same name, addresses, and packages on every platform. Each machine can use its own Linux flavor (Ubuntu 24.04 and 26.04, Debian 13, Rocky Linux 10, AlmaLinux 10, Fedora 43, Red Hat Enterprise Linux 10, DoW STIG-hardened Ubuntu and Red Hat, and, from an ISO you supply, Windows 11, Windows Server 2022 and 2025, Linux Mint, and Tiny Core; experimental except Ubuntu 24.04), and the scripts can apply Red Hat, Ubuntu Pro, Windows, vSphere, and Proxmox keys from a license file. The [Lab Selector](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html) of [Volume CMI](../volume-901-lab-selector/README.md) turns your choices (the labs to run, platform, version, machine names, flavors, sizes, VLANs, and addresses) into a manifest, the commands to run, a checklist, and the lab walkthroughs of that build. It was the Lab Builder of this volume until 2026-11-20, and the scripts moved to Volume CMI with it. The scripts are [downloadable as one zip](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/volume-901-lab-selector-lab-scripts.zip). The Proxmox VE and Workstation Pro scripts have built the lab machines on real hosts. The ESXi, vCenter, VxRail, KVM, and WSL scripts have not been run against a real host yet. [Chapter 09](chapters/09-esxi-7-8-and-9-lab-virtual-machine-automation.md) says what was tested.
- **Chapter 90**, the as-built chapter, records how Chapters 01 to 03 and the
  workbook were built, when, and from which sources, and what changed after the
  first build. It also records how Chapter 08 and the lab scripts of Chapters
  09 to 14 were built, what was tested, and the lessons from that work.
- **Chapter 999**, the **shared lab infrastructure**, defines the lab that
  every requirement lab in this volume runs in: the address plan (`10.200.0.0/16`
  for IPv4 and `fd00:db8:201::/112` for IPv6), the hosts and services that
  satisfy the workbook's prerequisites P1 to P17, without P7, and the baseline of the two
  switches under test. It is numbered 999 so that it stays last.

The Cisco side of the crosswalks lives in Volume CLXXII: the
[Cisco overview](../volume-172-disa-srgs-and-stigs/chapters/31-cisco-products-stigs-and-srg-mapping.md)
and the
[Cisco Catalyst switch map](../volume-172-disa-srgs-and-stigs/chapters/32-cisco-catalyst-switch-feature-version-and-stig-map.md).

## STIG Viewer checklists

The `checklists/` folder holds one STIG Viewer checklist for FortiSwitch,
`fortiswitch_EIE_FortiSwitch_Y26M12`, in both formats: `.ckl` for STIG Viewer 2
and `.cklb` for STIG Viewer 3. As DISA's Cisco IOS XE Switch package does, it
holds each SRG as a STIG of its own: Layer 2 Switch (L2S), Network Device
Management (NDM), and Router (RTR), 174 items in all. A checklist covers every
FortiSwitch model; the lab switches (`sw-648f-1`, FS-648F-FPOE, and
`sw-2048f-1`, FS-2048F) share it, and a requirement that only one model
supports says so in its lab. It comes from the lab benchmarks of Chapters 04
to 06, so each item has the steps of its lab as its check text and fix text, a
FortiSwitch STIG ID, legacy IDs, and CCI numbers. Every item is Not Reviewed
until the labs are run and their results are written in. Volume CMI's
`make-ckl.py` writes it from the results file of the Lab Selector. It is not a
STIG, and DISA has not reviewed it.

The folder also holds the benchmark package the checklist comes from,
`EIE_FortiSwitch_Y26M12_STIG/` and its zip: one XCCDF benchmark for each SRG
(`EIE_FortiSwitch_L2S_V1R1_Manual-xccdf.xml`, `_NDM_`, and `_RTR_`), an
Overview, and a Revision History. STIG Viewer can import the benchmarks to
start a new checklist. The AAA Services benchmark of Chapter 07 is archived in
`EIE_FortiSwitch_archive/`, because that SRG applies to the AAA server, not to
the switch; `make-ckl.py --include-archived` adds it back to a checklist.

On the published portal, the volume's page links to all of them in one zip,
`downloads/volume-201-fortiswitch-stig-and-srg-mapping/volume-201-fortiswitch-stig-and-srg-mapping-checklists.zip`,
and each one is also at
`downloads/volume-201-fortiswitch-stig-and-srg-mapping/checklists/<file>`.

## The SRG mapping workbook

The `data/` folder holds the workbook
`01-fortiswitch-feature-version-and-srg-map-feature-map-20261209.xlsx`, a
working copy of the FortiSwitch SRG mapping. Its main sheets are the original
Milestone-1 sheet, the FortiSwitch-versus-Cisco crosswalk (376 rows), the
prerequisites list (16 entries), the references, and a FortiSwitchOS 7.6.7
model-support sheet (235 features, for the FS-648F-FPOE and FS-2048F). Each
crosswalk row records the SRG ID, severity, the Cisco and FortiSwitch settings,
the command, the documentation reference and page, and who verified the
command in the CLI or the GUI.

Three CSV files carry the crosswalk, prerequisites, and model-support sheets.
`scripts/python/export_srg_workbook.py` writes them, and also writes a
self-contained interactive page with search, filters, sorting, and CSV
download. On the published portal the page is at `interactive/fortiswitch-srg-crosswalk.html`.

Two cautions apply to the workbook. A row marked with an "x" in the
documentation column was found in the documentation but still needs
verification in the CLI or the GUI; a row counts as verified only when a CLI or
GUI verifier is recorded. The SRG IDs and SRG versions were compared with a
third-party mirror (Cyber Trackr) and still need confirmation against DISA's
own files.

## The scoping memo

A STIG scoping memo records the agreed scope for the STIG of a product: which
SRGs apply, what the STIG covers, and which requirements other layers meet. The
authoring organization writes it, and it is meant to be countersigned by the
DISA approver before the STIG is written. The memo for the FortiSwitch selects
the four SRGs of this volume, with FortiSwitchOS 7.6.x on the FortiSwitch 2048F
and 648F-FPOE as the Target of Evaluation. Its title is Approved Scoping Memo:
FortiSwitch. It dates from 2026-10-29, and it is not a DISA-published form. It
is a template for the memo of your program: its header has a place for your
memo ID and no version number, and its revision history has one row, for the
first version. Items in `[brackets]` need a decision or a fact from the
program, and items marked "proposed" need confirmation from DISA.

The [Approved Scoping Memo Builder](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/interactive/approved-scoping-memo.html?preset=fortiswitch)
holds the memo. On that page you fill in the open items, change the text and
the table rows, and download the memo as a Word file and as a YAML record,
with its lab diagram. The files are named after the title:
`Approved-Scoping-Memo-FortiSwitch.docx` and
`Approved-Scoping-Memo-FortiSwitch.yaml`. The lab diagram has the same name
with `-Lab-Diagram` at the end. The YAML record is the source of the Word file:
the page opens a saved record again and writes the same text and tables from
it. A picture that you put in place of the lab diagram is not in the record, so
you choose it again. Nothing that you type leaves your computer. Your browser
keeps your work in its local storage: the changed text of a memo, until you
select Start over from the original; your choice of lab diagram, until you
select Use the original diagram; and a memo that you opened from a file, until
you select Close the file. It also keeps two settings: the product that you
looked at last, and the option for the file names. The same page holds the memo
for FortiAnalyzer of
[Volume CCII](../volume-202-fortianalyzer-stig-and-srg-mapping/README.md) and
the memo for FortiManager of
[Volume CCIII](../volume-203-fortimanager-stig-and-srg-mapping/README.md).

The record and the diagram are in `publishing/interactive/scoping-memo/`, as
`fortiswitch.yaml` and `Approved-Scoping-Memo-FortiSwitch-Lab-Diagram.png`.
[Chapter 90](chapters/90-as-built-how-this-volume-was-built.md) records how the
page writes the files and how it is checked.

## Chapters

1. [FortiSwitch Feature, Version, and SRG Map](chapters/01-fortiswitch-feature-version-and-srg-map.md) — 197 FortiSwitchOS 8.0.0 features with the releases that list them, the Layer 2 Switch, NDM, Router, or AAA Services SRG requirement each maps to, and the command that meets it.
2. [FortiSwitch and Cisco Catalyst Switch STIG Crosswalk](chapters/02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md) — all 152 Cisco IOS XE Switch STIG rules aligned, through the SRG requirement each implements, with the FortiSwitch setting and verified FortiSwitchOS 8.0.0 command that meets it (31 same requirement, 55 equivalent setting, 16 partial, 28 not supported, 20 not applicable, 2 by procedure), plus the 22 FortiSwitch SRG requirements no Cisco rule covers.
3. [Cisco NX-OS Switch and FortiSwitch STIG Crosswalk](chapters/03-cisco-nx-os-switch-and-fortiswitch-stig-crosswalk.md) — 141 of the 142 Cisco NX-OS Switch STIG rules (NDM, L2S, RTR) aligned through their SRG IDs with a corrected, script-verified Nexus 9000 NX-OS 10.5(x) command and the FortiSwitch setting and FortiSwitchOS 8.0.0 command that meet the same requirement (29 same requirement, 57 equivalent setting, 17 partial, 19 not supported, 17 not applicable, 2 by procedure; 120 rows reuse Chapter 02's FortiSwitch side), with vPC, VXLAN EVPN, and CoPP notes and the 22 FortiSwitch SRG requirements no NX-OS rule covers.
4. [Layer 2 Switch SRG Requirement Labs](chapters/04-layer-2-switch-srg-requirement-labs.md) — eight labs for the 29 Layer 2 Switch requirements: 802.1X and MAB, spanning tree guards, flood control, DHCP snooping, DAI and IP source guard, VLAN hygiene, fail-secure and resilience, session capture with port mirroring, and a gap lab for VTP and UDLD.
5. [Network Device Management SRG Requirement Labs](chapters/05-network-device-management-srg-requirement-labs.md) — twelve labs for the 53 Network Device Management requirements: administrator access control, logon protections, password policy, audit events, audit content and time, storage and off-load, FIPS and SNMPv3, authentication servers and certificates, backup and firmware integrity, audit of privileged functions and session times, replay-resistant access, and denial-of-service safeguards.
6. [Router SRG Requirement Labs](chapters/06-router-srg-requirement-labs.md) — ten requirement labs for the 46 Router requirements FortiSwitch can meet (interface hygiene, ACL flow control, perimeter filtering, control plane, routing authentication, BGP protection, VRFs, multicast, hashed keys with lifetimes, call-home and fragmented ICMP) and six gap labs for the 46 it cannot (MPLS, provider edge, rendezvous point, MSDP, IPv6 extension headers, Cisco-specific behaviors).
7. [AAA Services SRG Requirement Labs](chapters/07-aaa-services-srg-requirement-labs.md) — four labs for the 7 AAA Services requirements: RadSec (RADIUS over TLS) with certificate validation, 802.1X with a secure EAP type, RADIUS accounting, and a unique shared secret per client.
8. [OpenGear IM7216-2-DAC-LMV Console Server (Firmware 5.5.3) and Optional Console Lab](chapters/08-opengear-im7216-console-server-and-optional-console-lab.md) — what the console server can do, how it joins the Chapter 999 network on segment 0 at `.13` plus one new break-glass segment (1), a console-access diagram, and seven labs: serial access to both switches, RADIUS logins, logging and SNMPv3, hardening, break-glass and cellular access, and recovery from a lost management path.
9. [Automating the Lab Virtual Machines on VMware ESXi 7, 8, and 9](chapters/09-esxi-7-8-and-9-lab-virtual-machine-automation.md) — the thirteen lab machines, the shared manifest and cloud-init seeds, virtual switches and trunk port groups, and a PowerCLI script that builds them on a standalone ESXi 7, 8, or 9 host.
10. [Automating the Lab Virtual Machines Through VMware vCenter 7, 8, and 9](chapters/10-vcenter-7-8-and-9-lab-virtual-machine-automation.md) — the same build through vCenter: a template and clones, a VM folder, standard or distributed switches, the distributed switch and hardware versions for vSphere 7, 8, and 9, and the options that build the lab on Dell VxRail.
11. [Automating the Lab Virtual Machines in VMware Workstation Pro for Windows](chapters/11-vmware-workstation-pro-lab-virtual-machine-automation.md) — three virtual networks (one bridged, one host-only, and one NAT), guest-side VLAN tagging, and a script that drives `ovftool`, `vmrun`, and the `.vmx` files.
12. [Automating the Lab Virtual Machines on Proxmox VE](chapters/12-proxmox-ve-lab-virtual-machine-automation.md) — VLAN-aware bridges, cloud-init snippets, and a `qm` script that creates and starts the machines.
13. [Automating the Lab Service Hosts in WSL](chapters/13-wsl-lab-host-automation.md) — what WSL can and cannot build for this lab: eight service hosts as distributions that share one kernel and network namespace.
14. [Automating the Lab Virtual Machines on KVM and libvirt](chapters/14-kvm-libvirt-lab-virtual-machine-automation.md) — plain Linux bridges with guest-side VLAN tagging, a copy-on-write disk for each machine, and a `virt-install` script that builds the lab on any Linux host.
90. [As-Built — How This Volume Was Built](chapters/90-as-built-how-this-volume-was-built.md) — how and when Chapters 01 to 03 and the SRG mapping workbook were built, from which sources, and what changed after the first build, including the move from Volume CLXXII, and how Chapter 08 and the lab scripts of Chapters 09 to 14 were built and tested.
999. [Shared Lab Infrastructure](chapters/999-shared-lab-infrastructure.md) — the lab network for this volume's requirement labs: the `10.200.0.0/16` and `fd00:db8:201::/112` address plans split into segments, the routed links and routing peers, the service hosts behind prerequisites P1 to P17, without P7, and six labs that build and baseline the gateway, services, and both switches.

## Volume resources

- [Index](INDEX.md) — alphabetized topical index across all sixteen chapters.
- [Glossary](GLOSSARY.md) — definitions for terms used in this volume.

## Related volumes

- **Other Fortinet STIG volumes:** [Volume CCII — FortiAnalyzer STIG and SRG Mapping](../volume-202-fortianalyzer-stig-and-srg-mapping/README.md), [Volume CCIII — FortiManager STIG and SRG Mapping](../volume-203-fortimanager-stig-and-srg-mapping/README.md), [Volume CCIV — FortiClient and EMS STIG and SRG Mapping](../volume-204-forticlient-and-ems-stig-and-srg-mapping/README.md).
- [Volume CLXXII — DISA SRGs and STIGs](../volume-172-disa-srgs-and-stigs/README.md)
  for the framework (Chapters 01 to 09), the Fortinet overview (Chapter 10), the
  other Fortinet product maps, and the Cisco chapters this volume's crosswalks
  use.
- [Volume CLXXIV — NSE 5 FortiSwitch Lab](../volume-174-nse-5-fortiswitch-lab/README.md),
  whose hardening lab reuses commands from Chapters 01 to 03.
- [Volume XIX — Fortinet NSE Certification Program](../volume-019-fortinet-network-security/README.md).

## Lab coverage

Chapters 01 to 03 and 90 have **no hands-on labs**, by design: they are
reference chapters that map requirements and record how the volume was built.
Chapter 999 has the labs (999.1 to 999.6) that build the shared lab network and
baseline both switches. Chapters 04 to 07 have the requirement labs that run on
that network, one chapter per SRG family. Chapter 08 has the optional console server labs (8.1 to 8.7). Chapters 09 to 14 each have a build lab for one platform, with the scripts in the `lab-scripts` folder of [Volume CMI](../volume-901-lab-selector/README.md). For a
FortiLink-managed FortiSwitch lab built around an exam blueprint, see Volume
CLXXIV.

## Software and platform baseline

DISA content is the 2026-10 quarterly release recorded in
[SOFTWARE_VERSIONS.md](../../SOFTWARE_VERSIONS.md). Version data in Chapters
01 to 03 comes from the FortiSwitchOS feature matrices for 7.0.0 through
8.0.0; the documentation references and the workbook use FortiSwitchOS 7.6.7.
Confirm the current release of any STIG or SRG on the DoD Cyber Exchange
before assessing against it.

The lab automation in Chapters 09 to 14 targets VMware ESXi and vCenter 7.0,
8.0, and 9.0 (PowerCLI 13.3 for 7 and 8, and the PowerCLI release that
supports vSphere 9 for 9.0), Dell VxRail 8.0.x and 9.0.x, Workstation Pro
26H1 U1, Proxmox VE 8.1 and later, KVM with virt-install 4.0 and
later, WSL 2, and the Ubuntu Server 24.04 LTS cloud image (other flavors are
experimental). To use another flavor, pick it in the Lab Selector, or set
`flavor` on a machine (or `default_flavor` for all machines) in
`lab-scripts/common/lab201-vms.json` of Volume CMI.

## Building and validating this volume

From the repository root, after completing [SETUP.md](../../SETUP.md):

```bash
scripts/bash/validate.sh
```

```bash
scripts/bash/build-book.sh --format all --volume volume-201-fortiswitch-stig-and-srg-mapping
```

After changing a table in Chapters 01 to 03, regenerate the CSV downloads
(written to this volume's `data/` folder) and refresh the download links:

```bash
python scripts/python/export_srg_tables.py
```

After changing the workbook, regenerate the workbook CSV files and the
interactive page:

```bash
python scripts/python/export_srg_workbook.py
```

See the root [README.md](../../README.md#validation) for the complete
validation and multi-format build reference.

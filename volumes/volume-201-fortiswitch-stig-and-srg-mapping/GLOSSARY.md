# Volume CCI Glossary

Definitions for terms used in **Volume CCI — FortiSwitch STIG and SRG Mapping**.
See the [master glossary](../../GLOSSARY.md) for cross-volume terms and the
[Volume CLXXII glossary](../volume-172-disa-srgs-and-stigs/GLOSSARY.md) for
the SRG and STIG terms this volume builds on.

- **/112 lab block** — the IPv6 prefix `fd00:db8:201::/112` that holds the lab's IPv6 addresses; its last 16 bits are the segment and host, so it splits into /120 segments and cannot support SLAAC.
- **Advanced Features License** — the Fortinet license (FS-SW-LIC-600 for the FS-648F-FPOE, FS-SW-LIC-2000 for the FS-2048F) that enables Layer 3 features such as OSPF and BGP on a FortiSwitch; rows that need it list it as a prerequisite.
- **Baseline snapshot** — the saved state of every lab virtual machine and of both switch configurations that each requirement lab starts from and returns to.
- **Break-glass access** — a path to a device that does not depend on the production network, used when the normal management path is lost; in this lab, NET2 of the console server on segment 1.
- **Build adapter** — the extra network adapter on `lab201-wan` that every lab machine has during the build, so cloud-init can install packages; it is removed afterwards.
- **Cloud-init (NoCloud)** — the first-boot configuration tool in cloud images; the NoCloud source reads `user-data`, `meta-data`, and `network-config` from a CD-ROM labeled `cidata`, or from files a hypervisor supplies.
- **Console server** — a device that connects to the serial console ports of other devices and offers them over the network, usually through SSH; the OpenGear IM7216-2-DAC-LMV in Chapter 08 is one.
- **FIPS-CC mode** — the FortiSwitchOS operating mode that restricts the switch to FIPS 140 and Common Criteria validated behavior; the mapped release is the FIPS-CC image.
- **Flavor** — the Linux distribution and release a lab machine starts from, such as Ubuntu 24.04 LTS or Rocky Linux 10. `flavors.json` lists them, with their package names and which machine types each can run.
- **FortiLink** — Fortinet's protocol for managing FortiSwitch units from a FortiGate; in managed mode, the switch's configuration lives on the FortiGate.
- **FortiSwitchOS Feature Matrix** — Fortinet's per-release document listing every FortiSwitch feature and the model series that support it.
- **Gap lab** — a lab for an SRG requirement that FortiSwitch cannot meet: it proves the setting is absent, applies the nearest compensating control, and records the disposition and residual risk.
- **Guest tagging (VGT)** — VLAN tagging done by the guest operating system, which sees tagged frames; on ESXi it is a port group with VLAN ID 4095.
- **Interactive crosswalk table** — the self-contained web page generated from the SRG mapping workbook, with search, filters, sorting, and CSV download for the crosswalk, prerequisites, and model-support sheets.
- **Lab Selector** — the browser page of Volume CMI that turns your choices (the labs to run, platform, machine names and sizes, address block) into a manifest, the commands to run, a checklist, and the lab walkthroughs. It was the Lab Builder of this volume until 2026-11-20.
- **License file** — the JSON file `licenses.local.json` that holds the keys the lab scripts can apply (Red Hat, Ubuntu Pro, Windows, vSphere, Proxmox). It stays on your computer and out of the repository and the zip.
- **Manifest (lab201-vms.json)** — the one file that lists the lab machines, their sizes, networks, and IPv4 addresses, read by every platform script in Chapters 09 to 14.
- **Model support sheet** — the workbook sheet that records, for each FortiSwitchOS 7.6.7 feature, whether the FS-648F-FPOE and FS-2048F support it.
- **Negative test** — a test that tries to break a control and shows that it blocks what it should; it pairs with a positive test that shows the control permits what it should.
- **Out-of-band management** — management access over a network or link that carries no production traffic; segment 0 and the console server's serial and cellular paths are examples.
- **Override (Lab Selector)** — the per-machine box that lets a size go below its proposed minimum.
- **RadSec** — RADIUS carried inside a TLS session (RFC 6614), used to encrypt credentials between a switch and a RADIUS server.
- **Requirement lab** — a lab that configures the FortiSwitch setting for an SRG requirement and proves it with a positive and a negative test.
- **Routed link** — a point-to-point link (L1 to L5) between two routers in the lab, addressed with a /31 in IPv4 and a /127 in IPv6.
- **Segment (lab)** — one IPv4 network, a /28 unless it needs another size, and one /120 IPv6 network. The number of the segment is its VLAN ID and the address group of its IPv6 network.
- **Serial pinout (X1 and X2)** — the OpenGear per-port setting that matches the RJ45 wiring of a console cable; X2 is Cisco Straight (the default) and X1 is Cisco Rolled.
- **SRG mapping workbook** — the Excel workbook that holds the FortiSwitch crosswalk of SRG requirements to FortiSwitch settings, commands, documentation references, and verification status.
- **STIG crosswalk** — an alignment of one vendor's STIG rules with another platform's settings through the SRG requirement each rule implements, used where the second platform, such as FortiSwitch, has no STIG of its own.
- **STIG scoping memo** — the memo that records the agreed scope for the STIG of a product: which SRGs apply, what the STIG covers, and which requirements other layers meet. The Approved Scoping Memo Builder page holds a template of the memo and writes it as a Word file and a YAML record. Its title is Approved Scoping Memo, with the product after a colon.
- **STIG-hardened flavor** — a Red Hat or Ubuntu flavor that applies the DISA STIG on its first boot, then reboots once. It asks for a password for `sudo` and records the findings the lab accepts.
- **Supernet (lab)** — the block that holds every lab network: `10.200.0.0/22` in the plan of Chapter 999, from `10.200.0.0` to `10.200.3.255`. One route to it covers the lab. It is the first row of the Segments table.
- **Target of Evaluation (TOE)** — the product, release, and platform that a scoping memo covers; in the memo of this volume, FortiSwitchOS 7.6.x on the FortiSwitch 2048F and 648F-FPOE.
- **Virtual hardware version (vmx-N)** — the VMware virtual machine hardware level, which limits the hosts that can run the machine.
- **Virtual switch tagging (VST)** — VLAN tagging done by the virtual switch, so the guest sees untagged frames.
- **vPC (virtual port channel)** — a Cisco Nexus feature that lets two switches present one port channel to a downstream device; FortiSwitch provides the same function with MCLAG.
- **"x" marker** — a workbook cell value meaning a feature was found in the documentation but has not yet been verified in the CLI or the GUI; a row counts as verified only when a CLI or GUI verifier is recorded.

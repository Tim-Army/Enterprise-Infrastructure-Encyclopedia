# Chapter 90: As-Built — How This Volume Was Built

## Learning Objectives

- Say when each part of Volume III was written, and in which commit.
- List the changes made to the volume after it was written, and tell the changes made to
  this volume alone from those made to many volumes at once.
- Find the full record of any change in the commit history of the repository.
- Know what this chapter does not record, and where to look for it.

## Theory and Architecture

Volume III, *Cisco Enterprise Networking*, has 15 chapters besides this one, a README, an INDEX, and a GLOSSARY.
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
| [Chapter 01: Cisco Enterprise Architecture and IOS XE Foundations](01-cisco-enterprise-architecture-and-ios-xe-foundations.md) | 2026-07-18 | `3df0c7e0` | 8 | 2026-12-05 |
| [Chapter 02: Catalyst Campus Switching and Resiliency](02-catalyst-campus-switching-and-resiliency.md) | 2026-07-18 | `3df0c7e0` | 7 | 2026-08-12 |
| [Chapter 03: Cisco Enterprise Routing and Path Control](03-cisco-enterprise-routing-and-path-control.md) | 2026-07-18 | `3df0c7e0` | 9 | 2026-12-07 |
| [Chapter 04: Enterprise WAN, Internet Edge, and Catalyst SD-WAN](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md) | 2026-07-18 | `3df0c7e0` | 8 | 2026-12-07 |
| [Chapter 05: Catalyst Wireless Architecture and Operations](05-catalyst-wireless-architecture-and-operations.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 06: Cisco Network Services, QoS, and Application Delivery](06-cisco-network-services-qos-and-application-delivery.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 07: Cisco Identity, Access Control, and Segmentation](07-cisco-identity-access-control-and-segmentation.md) | 2026-07-18 | `f2548dd8` | 7 | 2026-08-12 |
| [Chapter 08: IOS XE Programmability and Network Automation](08-ios-xe-programmability-and-network-automation.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 09: Catalyst Center, SD-Access, Assurance, and Operations](09-catalyst-center-sd-access-assurance-and-operations.md) | 2026-07-18 | `f2548dd8` | 8 | 2026-12-07 |
| [Chapter 10: CCNA Labs — Network Infrastructure and Connectivity](10-ccna-network-infrastructure-and-connectivity-labs.md) | 2026-12-08 | `90d7497b` | 7 | 2026-12-13 |
| [Chapter 11: CCNA Labs — Switching and Network Access](11-ccna-switching-and-network-access-labs.md) | 2026-12-09 | `98606d22` | 6 | 2026-12-13 |
| [Chapter 12: CCNA Labs — IP Routing](12-ccna-ip-routing-labs.md) | 2026-12-09 | `0ecad54a` | 4 | 2026-12-13 |
| [Chapter 13: CCNA Labs — Network Services and Security](13-ccna-network-services-and-security-labs.md) | 2026-12-09 | `36422d1f` | 4 | 2026-12-13 |
| [Chapter 14: CCNA Labs — AI, and Network Operations and Management](14-ccna-ai-and-network-operations-and-management-labs.md) | 2026-12-13 | `5366f173` | 4 | 2026-12-13 |
| [Chapter 999: CCNA Lab Infrastructure](999-ccna-lab-infrastructure.md) | 2026-12-08 | `d423cd45` | 15 | 2026-12-13 |
| [README.md](../README.md) | 2026-07-18 | `f2548dd8` | 16 | 2026-12-13 |
| [INDEX.md](../INDEX.md) | 2026-07-18 | `f2548dd8` | 1 | 2026-07-29 |
| [GLOSSARY.md](../GLOSSARY.md) | 2026-07-18 | `f2548dd8` | 2 | 2026-12-07 |
| Chapter 90: As-Built — How This Volume Was Built (this chapter) | 2026-12-17 | — | — | — |

### The volume today

- The chapters hold 291 labs, each under a `### Lab` heading in a Hands-On Lab section.
- The 195 labs of Chapters 01 to 09 and 999 have a **Rollback** step, which reverts what
  the lab changed; the 96 labs of the CCNA, ENCOR, and ENARSI chapters (10 to 25) end with
  **Return to baseline** (Lab 999.4) instead.
- 26 of 26 chapters have a Lab Verification section, and every sign-off is pending.
- The volume was first written on 2026-07-18, and its last change before this chapter was on 2026-12-13. The counts above were brought up to date on 2026-12-21, with the ENCOR labs and Chapters 21 to 25.

## Design Considerations

- **The structure of a chapter.** Each chapter follows
  [templates/chapter.md](../../../templates/chapter.md), and
  [EDITORIAL_STANDARDS.md](../../../EDITORIAL_STANDARDS.md) sets the rules. This chapter
  has no Hands-On Lab: it is a record, not a lesson.
- **A pending sign-off is deliberate.** A Lab Verification section says who ran a lab
  end to end, and when. A name and a date there would claim a run, so the fields stay
  *pending* until someone runs the lab.
- **What this record cannot show.** The commit history keeps what changed and the
  message of each commit. It does not keep the prompts, the notes, or the sources that
  were read but not cited. The sources of the content are in the References section of
  each chapter and in the [README](../README.md), which records what was checked and when.
- **Keep this chapter current.** A change to the volume adds a line to *Changes after the
  volume was written* and updates the table above, in the same commit.

## Implementation and Automation

### How the volume was written

The first files of the volume were added on 2026-07-18, in 2 commits:

- `3df0c7e0`: First pass of chapter content for the first 24 volumes, written by parallel authoring agents; the run stopped at a usage limit, so most volumes were left incomplete.
- `f2548dd8`: Completed the chapters of Volumes III, IV, VII, IX, XII, XVII, XX, XXI, and XXII with their README, INDEX, and GLOSSARY, and continued the others.

Read a message in full with `git show <commit>`.

### Changes after the volume was written

Oldest first. *Files* counts the files of this volume that the commit changed. A
change marked *many volumes* changed ten or more volumes at once.

| Date | Commit | Release | Change | Files |
| --- | --- | --- | --- | --- |
| 2026-07-18 | `7ca6ce85` | — | Generate pnpm-lock.yaml and get CI validation passing | 2 |
| 2026-07-18 | `7ea645fa` | — | Turned prose mentions of chapters and volumes into links, resolved against book.yml (many volumes) | 9 |
| 2026-07-19 | `80116c6b` | — | Linked the external citations of the References sections to their sources (many volumes) | 8 |
| 2026-07-19 | `8b77f8e3` | — | Add lab topology/flow diagrams to Volume III (Cisco Enterprise Networking) | 9 |
| 2026-07-20 | `fa70f174` | — | Add Cisco exam plans and study materials to Volume III | 1 |
| 2026-07-21 | `89260cc5` | — | Correct the ENCOR study plan: v1.2 removed wireless | 1 |
| 2026-07-21 | `e0899d67` | — | Added a Lab Verification section after each Hands-On Lab, with the sign-off left pending (many volumes) | 9 |
| 2026-07-22 | `1c517e2b` | — | Add the CCNP Wireless track to Volume III | 1 |
| 2026-07-22 | `83b08d0d` | — | Add CCIE lab readiness to each Cisco track volume | 1 |
| 2026-07-24 | `ebfc576b` | — | Backfill Volume III (Cisco Enterprise) with topic-level walkthrough labs | 10 |
| 2026-07-25 | `baa6f3ec` | — | Add Cisco CCIE AI module: AI DOO practical + Automation 350-901 v2.0 | 1 |
| 2026-07-29 | `3a8e0820` | v1.2.100 | Widened the volume folder names to three digits (a rename of each folder) and rebuilt book.yml (many volumes) | 12 |
| 2026-08-12 | `6ccbba0f` | v1.2.225 | Added a Rollback procedure at the end of every lab (many volumes) | 9 |
| 2026-12-05 | `908c4967` | — | Replaced British spellings and words with American ones (many volumes) | 2 |
| 2026-12-07 | `ebee8c54` | — | Replaced estate, expiry, one-off, and bespoke with environment, expiration, one-time, and custom (many volumes) | 8 |
| 2026-12-08 | `d423cd45` | — | Vol III: Chapter 999, the CCNA 200-301 v2.0 lab infrastructure | 2 |
| 2026-12-08 | `912744ce` | — | Vol III: Chapter 999, corrections from six reviews of the CCNA lab | 1 |
| 2026-12-08 | `90d7497b` | — | Vol III: Chapter 10, CCNA v2.0 domain 1.0 labs | 3 |
| 2026-12-08 | `fe72eadb` | — | Vol III: Chapters 10 and 999, corrections from a second review round | 2 |
| 2026-12-08 | `384b7696` | — | Vol III: Chapters 10 and 999, corrections from a third review round | 2 |
| 2026-12-09 | `da119193` | — | Vol III: Chapters 10 and 999, corrections from a fourth review round | 2 |
| 2026-12-09 | `4a0d504f` | — | Vol III: Chapter 999, an optional east-west variant with a second access switch | 1 |
| 2026-12-09 | `98606d22` | — | Vol III: Chapter 11, CCNA labs for domain 2.0 Switching and Network Access | 3 |
| 2026-12-09 | `b444e61f` | — | Vol III: Chapter 11 review round 1 fixes | 2 |
| 2026-12-09 | `187b508b` | — | Vol III: Chapter 11 review round 2 fixes | 2 |
| 2026-12-09 | `7c75aea6` | — | Vol III: Chapter 11 review round 3 fixes | 1 |
| 2026-12-09 | `0ecad54a` | — | Vol III: Chapter 12, CCNA labs for domain 3.0 IP Routing | 3 |
| 2026-12-09 | `9c9e6fcf` | — | Vol III: Chapter 12 review round 2 fixes | 1 |
| 2026-12-09 | `36422d1f` | — | Vol III: Chapter 13, CCNA labs for domain 4.0 Network Services and Security | 3 |
| 2026-12-13 | `5366f173` | — | Vol III: Chapter 14, CCNA labs for domain 5.0 AI, and Network Operations and Management | 3 |
| 2026-12-13 | `379af337` | — | Vol III: corrections from the second review of Chapter 14 | 4 |
| 2026-12-13 | `b113cabb` | — | Vol III: corrections from the third review of the CCNA lab chapters | 6 |
| 2026-12-13 | `bcf21bc9` | — | Vol III: corrections from the fourth review of the CCNA lab chapters | 6 |
| 2026-12-13 | `77cd9a87` | — | Vol III: corrections from the fifth review of the CCNA lab chapters | 6 |

### The CCNA labs in the Lab Selector, 2026-12-17

The CCNA labs of Chapters 10 to 14 and the labs of Chapter 999 became the first
certification lab set of the Lab Selector of
[Volume CMI](../../volume-901-lab-selector/README.md), with the id `ccna` and the
prefix `ccna`, so a lab is `ccna-12.3` in the page, in `PROGRESS.md`, and in the
evidence folders. The page reads the labs, their **Uses.** lines, and the
**Address plan** table of Chapter 999 as they were; it lists `emu-003`, `r1-003`,
and `ap-003` as hosts that no script builds. The role of `ap-003` in that table
now says *(optional)*, the word the page reads, because only the wireless lab on
CML uses it. Chapter 999 and the README link the page with the set selected.

### Topology files from the Lab Selector, 2026-12-18

The zip of a build with the CCNA labs now holds the core topology of Chapter 999 as a
file for containerlab, CML, and GNS3, each also with the east-west variant. *Scripted
builds* in Chapter 999 says so. The files carry the nodes and the cabling only. Their
formats were checked against the containerlab documentation, the schemas of the GNS3
server, and example CML labs that Cisco publishes; every file parses, and every link
names a node and an interface of the file. None was loaded on an emulator.

### ENCOR labs: Chapter 15 and the r3 variant, 2026-12-18

The ENCOR labs start with Chapter 15, domain 1.0 *Architecture* of the 350-401 ENCOR v1.2
exam topics, read from Cisco's exam topics page on 2026-12-18 (six domains: Architecture
15 percent, Virtualization 10, Infrastructure 30, Network Assurance 10, Security 20, and
Automation and Artificial Intelligence 15). The plan is one chapter for each domain,
Chapters 15 to 20, on the lab of Chapter 999. Chapter 15 has five labs: design tiers, HSRP
with tracking on r1 and r2 and a paper part on SSO, Catalyst SD-WAN and SD-Access as paper
labs, and a QoS policy on r1 read with its counters. Chapter 999 gained *The ENCOR
additions*: the AS numbers of the eBGP labs, an optional r3 variant with its nodes, links,
addresses, and baseline steps, and a step of Lab 999.2 that records which ENCOR features
the router image accepts. No step of Chapter 15 or of the additions was run on a platform.
*Scripted builds* in Chapter 999 now also says that the Lab Selector asks whether the
build is for CML-Free or a paid CML tier. A review found that two tests of Lab 15.2 would
not behave as written: the failover ping went to sw2, whose replies return through r1, and
shutting r1's interface makes HSRP resign at once instead of waiting for the hold timer.
The ping now goes to r2, the router failure is staged on sw1, and the lab says that r2
reaches the shared lab only through r1. The review also corrected the Packet Tracer note
for `track`, the QoS prerequisite, and two notes of Chapter 999 (RESTCONF needs AAA, and
r3's host name). A second review found that the pings from VLAN 10 to `gw-201` depend on a
policy of `gw-201` that was not checked; the chapter now names r1's uplink as the target
of Lab 15.2's reachability checks if they fail. It also corrected the wording of the
router failure, the Uses line of Lab 15.5, and the wrapping of three paragraphs. A third
review found that pc1, isolated from the internet, cannot install a `ping` that sets the
TOS byte; Lab 15.5 now checks for one and otherwise sends the EF pings from r1, and its
marking test uses unmarked pings from pc1. It also corrected the Packet Tracer interface
names of the HSRP block, added IP SLA to the features that Chapter 999 says an image may
lack, asked for a baseline of its own for the r3 variant, and added to Design
Considerations the facts that three knowledge checks ask for. A fourth review found that Lab
15.2 still named only `gw-201` after the fallback was added, and long lines; the lab now
names the reachability target and asks to record it.

### ENCOR labs: Chapter 16, Virtualization, 2026-12-18

Chapter 16 covers domain 2.0 *Virtualization* of the ENCOR v1.2 exam topics, 10 percent of
the exam, with the objectives as Cisco's exam topics PDF for v1.2 words them. It has four
labs: device virtualization read from the emulator that runs the lab, VRF-lite with the same
addresses in two VRFs between r1 and r2, a GRE tunnel between their loopbacks protected by
IKEv2 and IPsec, and LISP and VXLAN as a paper lab. Labs 16.2 and 16.3 use the router link
and need no switch. Whether IOL-XE accepts the IPsec lines was not checked; Lab 16.3 says to
use Cat8000v or read that part on paper if it does not. No step of Chapter 16 was run on a
platform.
A review found that the default routes of the baseline change three faults: a ping in the
global table goes to `gw-201` and back rather than finding no route, and a recursive or
wrong tunnel destination is resolved by the default route and sends GRE out to the shared
lab. Faults 1 and 3 of Lab 16.3 now remove the default route first and put it back last.
The review also hedged the Packet Tracer and `show platform` notes, named the IKEv2
objects of r2, and added a check after the tag fault of Lab 16.2.
A second review found that removing r2's default route cuts SSH to r2, so that fault now
runs from the console or through r1, and that a wrong tunnel destination stops the IPsec
SA rather than surely the IKEv2 SA; it also added why `vrf forwarding` clears an address.

### The r3 variant in the topology files, 2026-12-18

The Lab Selector now writes a third file for each emulator, `ccna-r3.clab.yml`,
`ccna-r3-cml.yaml`, and `ccna-r3.gns3`, with r3 cabled from r1 `e0/3` to r3 `e0/1` and from
r2 `e0/3` to r3 `e0/2`, so Chapter 999 no longer says to add r3 by hand. Like the other
topology files, none was loaded on an emulator.

### ENCOR labs: Chapter 17, Infrastructure, 2026-12-19

Chapter 17 covers domain 3.0 *Infrastructure* of the ENCOR v1.2 exam topics, 30 percent of
the exam, with one lab for each of its eleven parts, worded as Cisco's exam topics PDF for
v1.2 words them. The switching labs (17.1 to 17.3) run on sw1, sw2, and sw3: DTP modes,
LACP, PAgP, and static channels, and MST with root guard and BPDU guard. The routing and
service labs run on r1 and r2: EIGRP beside OSPF, a second OSPF area behind r2 with
summarization and filtering, eBGP with r3 in the r3 variant, policy-based routing, NTP
with PTP on paper, NAT with a pool, VRRPv3 for IPv4 and IPv6, and PIM sparse mode with the
RPF check. The chapter reuses the blocks of Chapters 10 to 12 and adds Block O, static
routes between the loopbacks. Whether IOL accepts EIGRP named mode, VRRPv3, `ip
multicast-routing distributed`, and policy-based routing was not checked; each lab says
what to do if a line is rejected. No step of Chapter 17 was run on a platform.
A review found five tests that would not behave as written. A NAT fault sent untranslated
replies to the shared lab, so r1 now discards the pool to `Null0`. The pool-exhaustion
fault changed a pool in use. The RPF fault also cut the join toward the RP, so it now
sends from an address that r2 reaches over VLAN 99. The EIGRP paths were equal, so r1 now
gives VLAN 100 more delay. The root guard on sw1 alone let sw3 become root through sw2.
The review also added an NTP source interface, a counter for the policy-based routing
test, a tighter OSPF summary, and the answers of three knowledge checks.
A second review found no faults in those fixes. A third, of the six labs that the second
did not trace, found three more. MST left the root of instance 0 to chance, which could
put sw3 behind its own root guard, so sw1 and sw2 now set it. The DTP faults set dynamic
modes on ports that still had `nonegotiate`. The EtherChannel rebuilds changed the
protocol of members still in a channel group. It also added what the OSPF network type
mismatch does, the spanning tree message of a native VLAN mismatch, and the console for
the root guard fault.
A fourth review, of Labs 17.1 to 17.3, found no faults in those fixes. It moved the native
VLAN mismatch to VLAN 30, which the trunk carries, and added the expected result of the
MST region mismatch, a fallback for an image that keeps a port-channel's protocol, a
spanning tree check of the bundle, and a rebuild of LACP before the EtherChannel faults.
A fifth review, of the chapter as a whole, found no faults; it brought *Where the labs
run* and the shared prerequisites up to date with the labs, and corrected the rule for the
smallest EIGRP variance.

### The ENCOR labs on the Lab Selector, 2026-12-19

The Lab Selector now offers the ENCOR labs of Chapters 15 to 17 as an option of the CCNA
lab set, **Include the ENCOR labs**, since they run on the same lab. Chapter 999 says so
where it describes the page.

### ENCOR labs: Chapter 18, Network Assurance, 2026-12-19

Chapter 18 covers domain 4.0 of the ENCOR v1.2 exam topics, *Network Assurance*, read from
Cisco's exam topics document, with one lab for each of its six objectives: diagnosis with
ping, traceroute, SNMP, syslog, and a conditional debug (18.1), Flexible NetFlow exported to
`admin-201` (18.2), local SPAN, RSPAN over VLAN 901, and ERSPAN to `admin-201` (18.3), IP
SLA with a tracked default route on r2 and a UDP jitter operation (18.4), Catalyst Center on
paper (18.5), and NETCONF and RESTCONF on r1 (18.6). Lab 18.1 enters the SNMP and syslog
steps of Labs 14.4 and 14.6 again. The collectors are on the Admin segment with r1's uplink,
so the new traffic does not cross the policy of `gw-201`. Chapter 18 joins the ENCOR option
of the Lab Selector. No step was run on a platform.
A review found four steps that would not behave as written: a Linux `traceroute` sends UDP
probes, which the ICMP fault of Lab 18.1 let through, so it now uses `-I`; `debug ip
packet` takes only a numbered ACL; an ERSPAN session comes up only after its destination is
complete, so `no shutdown` is last; and a SPAN fault reused a destination port that the
RSPAN session still held. It also corrected what r1 does with an ERSPAN destination that
does not answer ARP, made the failover of Lab 18.4 ping r1's uplink instead of `gw-201`,
whose own ICMP policy was not checked, added a fallback to the native model in Lab 18.6,
and made the knowledge checks match the chapter.
A second review found no faults in those fixes. It added the request body of the native
model to the fallback of Lab 18.6, said that IOS limits unreachables so that some
traceroute probes show `*`, gave a fallback for a `traceroute` without `-I`, corrected what
goes on the wire for an ERSPAN destination with no host, and named the policy of Volume CCI
that lets r1's traps, syslog, and NTP through `gw-201`.
A third review, of the chapter as a whole, found no faults. It completed the Return to
baseline steps (the debug condition, the `tcpdump` captures, which are now saved as files
for the evidence, and the logs followed on `svc-201a`), named the interfaces and devices
that some steps left implicit, made the order of the route change of Lab 18.4 explicit,
and kept each inline command on one line.
A fourth review, a fresh trace of every lab, found that the Uses lines of Labs 18.1, 18.2,
and 18.4 left out sw2, which carries VLAN 99 between r1 and r2, so r2 would be unreachable
if sw2 were stopped; they now name it. It also made the ERSPAN step ping r1 (Lab 18.3 does
not use r2), proved the backup path of Lab 18.4 with `show ip cef` instead of a one-hop
`traceroute`, and wrote the RESTCONF bodies with the list entry as an array, as RFC 8040
encodes it.
A fifth review found that Lab 18.1 left the trap receiver of Lab 14.4 on `svc-201a`,
which its Return to baseline now removes, and that `tcpdump -w` shows nothing while it
runs, so the captures now add `--print` and are written in the evidence folder. It also
gave the RSPAN trunk block for each switch, a command to find the interface of
`admin-201`, and a note on what Packet Tracer cannot run.
A sixth review found that this cleanup still left out the saved `usmUser` line and the
restart of `snmptrapd`; Lab 18.1 now lists every step of the Return to baseline of Lab
14.4. It also said that Packet Tracer runs none of the SNMPv3 part.
A seventh review, of the change as a whole, found that Lab 999.2 step 5 of Chapter 999
said the lab of objective 4.6 sets up a user with privilege 15; it now names Lab 18.6 for
`aaa new-model` and Lab 999.3 for the user.

### ENCOR labs: Chapter 19, Security, 2026-12-19

Chapter 19 covers domain 5.0 of the ENCOR v1.2 exam topics, *Security*, with one lab for
each objective or part: lines, local users, privilege levels, and login blocking on r1
(19.1); a privilege level that `radius-201a` returns, and command authorization and
accounting with TACACS+ where a server runs (19.2); an IPv4 ACL edited by sequence number,
the same policy with object groups, and an IPv6 ACL whose implicit neighbor discovery
permits an explicit deny removes (19.3); CoPP that polices ICMP to r1 and leaves SSH alone
(19.4); REST API security on r1's RESTCONF, with Basic authentication, the certificate, and
an ACL, and a paper part on tokens (19.5); and security design on paper (19.6). It builds
on Lab 13.1 and reuses Lab 18.6 step 1. Chapter 19 joins the ENCOR option of the Lab
Selector. No step was run on a platform.

A first review traced every lab. It found that a user at level 5 gets the `#` prompt, not
`>`; that an outbound ACL does not filter r1's own replies, so only the ping to r2 fails in
fault 3 of Lab 19.3; that copying all of Lab 13.1 step 2 would replace the RADIUS lists of
Lab 19.2, and that its command authorization test needs a level 15 session; that the IPv6
fault denies pc1's solicitations as well as its advertisements; and smaller points (the
minimum length of the lab passwords, the full quiet-mode log names, an unused Block E, and
a miscount in Lab 19.5). Each is corrected.

A second review found that the vty ACL fault of Lab 19.1 could put the restored entry after
`deny any log` and lock SSH out, so the ACL now has sequence numbers and the fault uses
them; that Lab 19.2 did not warn that the console asks for a username after `aaa
new-model`; that `curl -s` without `-k` hides the certificate error; that the restore of
the CoPP order fault left an SSH entry behind; that the plain HTTP fault of Lab 19.5 was
stated too firmly; and that the checklist claimed an untested timeout. Each is corrected.

A third review found that the `grep` of Lab 19.5 hid the `401` status line; that r1's
router advertisements on VLAN 10 could give pc1 a second address outside the IPv6 ACL, so
Lab 19.3 now suppresses them; that the ordering fault of Lab 19.3 named entry 5 where the
student's ACL is already renumbered; that `show aaa sessions` counts nothing and the
FreeRADIUS log needs `auth = yes`; and that two references to Lab 999.1 step 3 promised a
users-file entry it does not show. Each is corrected.

### ENCOR labs: Chapter 20, Automation and AI, 2026-12-20

Chapter 20 covers domain 6.0 of the ENCOR v1.2 exam topics, *Automation and AI*, and
completes the ENCOR labs of this volume. A Python script reads r1's interfaces over
RESTCONF and writes JSON, and a JSON file is built and broken by hand (20.1, objectives 6.1
and 6.2); the module `ietf-interfaces` is fetched with NETCONF `get-schema` and mapped to
the data (20.2); the Catalyst Center and SD-WAN Manager APIs are described on paper (20.3);
RESTCONF returns each common code on purpose, from `201` for a new loopback to `409` for a
second one (20.4); one EEM applet undoes a shutdown and one collects data on demand (20.5);
and the Ansible project of Lab 14.5 runs again to compare agentless and agent-based tools
(20.6). It reuses Lab 18.6 step 1. Chapter 20 joins the ENCOR option of the Lab Selector.
No step was run on a platform.

A first review traced every lab. It found that shutting r1's `Ethernet0/0` makes the
script of Lab 20.1 fail at once with `No route to host`, not wait, so the timeout fault now
drops the requests silently with an ACL and `no ip unreachables`; that r1's `Ethernet0/1`
is the link to r2, not to sw1; that `maxrun` does not stop an EEM loop and `ratelimit`
does; that r1's log shows Ansible's login, not its commands; and smaller points (catching
the short SSH session, and the XML entities of `get-schema`). Each is corrected.

A second review found that Lab 20.6 read a login line that only Lab 14.6 configures, so
the lab now sets `login on-success log` itself; that three knowledge checks (the order of
EEM actions, `get` with a default, and what `PATCH` does on a second create) had no answer
in the chapter; that the title names AI though no objective of the domain does, which the
chapter now says, pointing to Labs 14.1 and 14.2; that IOL may have `unix:` in place of
`flash:`; and smaller points (the shell variables of Lab 20.4, a wider `grep`, the native
fallback of Lab 20.2, and how to remove an EEM action). Each is corrected.

A third review found that the wrong-type fault of the native fallback could be accepted,
so it now sends a string for the number leaf `mtu`; that the Validation table sent the
reader to Lab 19.5 for `verify=False`, which that lab does not name; and that `show file
systems` finds the default file system more plainly than `dir ?`. Each is corrected.

A fourth review, of the change as a whole, found that the design note on controller APIs
described SD-WAN Manager as sending a token with each request, where Lab 20.3 rightly says
a session cookie and an XSRF token; it also corrected the error tags of a missing key and
two wordings. Each is corrected.

### ENCOR labs: a review of Chapters 15 to 20 as a set, 2026-12-20

A review of the six ENCOR lab chapters together found no clash of addresses, VLANs, or
names between them and no two labs that teach one thing in conflicting ways. It found that
Lab 999.2 step 5 did not test EEM, which Lab 20.5 needs, so step 5 now has an EEM applet
and Chapter 20 names the alternative; that Chapter 999 named only the features of step 5
as risks of the image, and now points to the labs that test the others; that Chapter 16
sent the reader to step 4 of Lab 999.2 instead of Lab 16.3; that Chapter 19 cited a rogue
trunk that Lab 17.1 does not have; that Chapter 20 disagreed with itself on the devices of
Lab 20.5 and did not say where the address of `Loopback20` (Lab 20.4) lies; and that Lab 19.5 did not say that Lab 18.6 step 1 also turns on NETCONF. It
evened out the structure: Chapters 15 and 16 now have the sections *How this chapter uses
the CCNA labs* and *Where the labs run*, and every ENCOR chapter's Lab Verification has
both the completion rule with its evidence folder and the pending sign-off. The README's
certification table now names the ENCOR lab chapters, and *The volume today* above is
recounted.

### ENARSI labs: Chapter 21, Layer 3 Policy, 2026-12-20

The ENARSI labs follow the 300-410 ENARSI v1.1 exam topics, read from Cisco's exam topics
page, in five chapters: two for domain 1.0 (Layer 3, 35 percent), and one each for VPN,
infrastructure security, and infrastructure services. Chapter 21 covers objectives 1.1 to
1.8. Block P runs OSPF between r1 and r2 and EIGRP from each to r3 of the r3 variant, whose
four loopbacks (`172.16.232.0/22`, outside the address plan) are the routes to redistribute.
On it, Lab 21.1 redistributes through a route map that filters, tags, and sets the metric,
and changes the installed source by distance; Lab 21.2 shows the suboptimal path of two
redistribution points and fixes it with distances and tags, and reads split horizon and
poisoning; Lab 21.3 summarizes in EIGRP and on the OSPF ASBR. Lab 21.4 finds six faults in
the policy-based routing of Lab 17.7 and the VRF-Lite of Lab 16.2, and Lab 21.5 compares
the failure time of OSPF with and without BFD. No step was run on a platform.

A first review found that Lab 21.3 summarized in EIGRP before OSPF, so the OSPF summary
and its `area range` fault showed nothing; the lab now does the OSPF summary first, on the
four `/24` routes, and the EIGRP summary after it, and its too-wide summary is a `/20` that
leaves r3's loopback alone. It found that the distance fix of Lab 21.2 came before the
tags, which hid the feedback that tags stop; the tags now come first, after a step that
shows the feedback on r3. It also found that `show route-map` counts only policy-based
routing, that the poisoning needs `debug ip eigrp`, that the global route of the VRF fault
resolves through r1's default route, and that BFD on one side lists a session that never
comes up; each is corrected, and two knowledge checks gained their answers.
A second review found that the global table of r1 has its default route to `gw-201`, so
the global ping of Lab 21.4 times out instead of failing at once; that r2 takes the long
path in the first fault of Lab 21.2 whichever router redistributed first; and that part B
of Lab 21.3 did not say that the OSPF summary stays. Each is corrected, and Lab 21.5 now
says that OSPF stays up when BFD runs on one side only. A third review, with the Lab
Selector option, found that Chapter 999 still described r3 as for ENCOR only, now for
ENCOR and ENARSI; that Lab 21.5 asked for a log line of the ACL, which IOS does not write,
and now takes the start time from `end`; and that the local-policy fault of Lab 21.4 named
a counter line that matches only pc1. Each is corrected.
A fourth review found that Lab 21.5 compared times from two routers whose clocks are not
synchronized; the lab now reads all its times on r2, which drops r1's packets and logs the
same failure.
A fifth review found that a start time typed by hand could fall after the failure; the
lab now has the block pasted at once, and names the log messages to record.

### ENARSI labs: Chapter 22, EIGRP, OSPF, and BGP, 2026-12-21

Chapter 22 covers objectives 1.9 to 1.11 in seven labs, without repeating Labs 17.4 to
17.6. Lab 22.1 authenticates named-mode EIGRP for IPv4 and IPv6 between r1 and r2 and
breaks the neighbor five ways; Lab 22.2 reads the feasibility condition on the triangle of
the r3 variant, makes a feasible successor with a delay, balances over unequal paths, and
breaks transit with a stub. Block Q runs OSPF on the router link and loopbacks; on it, Lab
22.3 steps the link through four network types and authenticates OSPFv2 and OSPFv3, and
Lab 22.4 joins an area behind r3 through a virtual link and changes area 1 through stub,
totally stubby, and NSSA. Labs 22.5 to 22.7 peer r1 and r2 by iBGP and r3 by eBGP from
a private 4-byte AS, change the best path with MED and local preference, filter both ways,
and build a route reflector and BGP for VRF-Lite. No step was run on a platform.

A first review found steps that would not behave as written. r2's baseline default route
reached every next hop, so the next-hop faults of Labs 22.5 and 22.7 now remove it first,
and the fault of Lab 22.7 filters r3's loopback on r2 rather than breaking r3's session.
The `^$` filter of Lab 22.6 passed r2's loopback too, and is now a prefix list; removing
one route reflector client changes nothing, so the fault now removes both; one side with
`update-source` is enough, so that fault removes both; and the wrong AS is refused by r1,
not r3. Lab 22.3 mismatched a network type that sends no hellos, Lab 22.2 did not say that
the link you shut goes active itself, and Lab 22.1 did not say that removing an address
family removes its authentication. Each is corrected.
A second review found that the wrong AS fault of Lab 22.5 needs r1's password to stay in
place, and that r3 has no intra-area route to read in Lab 22.4; both are corrected, and
Lab 22.1 gained a paper part on classic mode and EIGRP in a VRF.
A third review found no step that fails. A fourth, read as a learner and against the exam
topics, found that the timers fault of Lab 22.5 read the wrong neighbor on r3 and that
Lab 22.1 did not say to return from HMAC to MD5; both are corrected, and Lab 22.2 now
reads an equal-cost route.

### ENARSI labs: Chapter 23, VPN Technologies, 2026-12-21

Chapter 23 covers domain 2.0 in five labs. The exam topics say *describe* for MPLS, so Labs
23.1 and 23.2 are paper labs with their expected answers: a packet followed by its labels
through four routers, and a route and a packet of a Layer 3 VPN between two sites, each with
faults. Block R builds a DMVPN with r1 as hub and r2 and r3 as spokes, over static routes
between the loopbacks, with EIGRP on the tunnel; Block S protects it with IKEv2 and IPsec.
Lab 23.3 shows that the hub learns its spokes, Lab 23.4 breaks the protection four ways, and
Lab 23.5 takes the DMVPN through phases 1, 2, and 3. Chapter 04 has a phase 3 design, and
Lab 16.3 a point-to-point tunnel; the chapter points to both. No step was run on a platform.

A review corrected the following. Fault 4 of Lab 23.4 clears the sessions of both spokes, so
it now restarts both tunnels. The expected answers of Labs 23.1 and 23.2 were too absolute
about large packets, and did not name the table that shows each fault. In Chapter 04, the
hub of the DMVPN phase 3 example had no `ip nhrp redirect`, which phase 3 needs; it now
does.

A second review completed the undo of the last fault of Lab 23.5, and added what the reader
sees on r1 when EIGRP comes up and resets, when it appears, and how to see log messages over
SSH. It also carried the redirect into Lab 4.30, whose test pinged the tunnel addresses and
so could not tell phase 3 from phase 2; the test now uses the loopbacks.

A third review corrected the command and the expected result of that test, which show a
next-hop override, and the remedy for large labeled packets in Lab 23.1, a larger interface MTU.

A fourth review gave the expected answers of two questions in Labs 23.3 and 23.5 and turned
off the debugs. It also found that steps 6 to 8 of Lab 4.30 could not be done as printed:
ISP-B had no interface, and the failover test shut the port that is also the tunnel source,
which withdraws the route without the tracking. The lab now names its two ISP routers, the
example has the ISP-B interface and a probe with a source interface, and the test makes
ISP-A fail behind a port that stays up. A review of that rewrite added the transport
addresses and underlay routes of the spokes, without which the overlay never came up, and
changed the negative-test box of Figure 4-1 to match.
A second review of it put the default routes of step 6 in order, left out the NAT inside
interface, which the hub does not have, completed the rollback, named the interfaces, gave
step 8 a longer wait, and corrected the prompt of `mode transport`. A last review of the
whole change added `ip tcp adjust-mss 1360` to the DMVPN examples of Chapter 04, as
Chapter 23 has it.

### ENARSI labs: Chapter 24, Infrastructure Security, 2026-12-21

Chapter 24 covers domain 3.0 in five labs. Three of its objectives say *troubleshoot*, so
Labs 24.1 to 24.4 each build a working state and then plant faults as tickets: the
symptom a user reports, then the expected cause. Lab 24.1 runs logins through TACACS+,
RADIUS, and the local database (Block T); Lab 24.2 restricts the lines with a standard ACL
and pc1 with an extended, time-based one; Lab 24.3 filters IPv6 and checks spoofed sources
with uRPF in strict and loose mode; Lab 24.4 protects r1 with a CoPP policy while OSPF and
eBGP run to r2. Lab 24.5 describes IPv6 first-hop security on paper. The chapter builds on
Labs 13.1, 13.6, 13.7, 19.2, 19.3, and 19.4, and does not repeat them. No step was run on a
platform.

A review corrected the following. In ticket 3 of Lab 24.1, gw-201 drops the requests from the
new source, so no server logs them. Two faults moved a filter from `in` to `out`, but IOS keeps
both directions, so each now removes the `in` one first. Ticket 3 of Lab 24.3 got its expected
answer, ticket 3 of Lab 24.4 a symptom that the counters can show, and Lab 24.3 an ordinary ping
before each spoofed one, without which pc1 cannot resolve r1 from a spoofed address. Smaller
corrections concern the AAA timeouts, the SNMP host name, and the IPv6 fragment row of Lab 24.5.

A second review found that pc1's SSH to r1 was refused by the lines from the start, so two
tickets of Lab 24.2 now describe the change from a refusal to a timeout, and Lab 24.3 no longer
says that the SSH works. A line with a sequence number that exists is refused, not replaced, so
the tickets that change an ACL line now remove it first.

### ENARSI labs: Chapter 25, Infrastructure Services, 2026-12-21

Chapter 25 covers domain 4.0 in seven labs, and completes the ENARSI lab chapters. Every
objective says *troubleshoot*, so Labs 25.1 to 25.6 each build a working state and plant
faults as tickets, as Chapter 24 does: device management by SSH, HTTPS, SCP, and TFTP;
SNMPv2c and SNMPv3 with traps; logging, a conditional debug, and a telemetry subscription;
DHCP for IPv4 and IPv6 from r2 through a relay on r1; IP SLA with echo, TCP, and jitter
operations and two tracks; and Flexible NetFlow exported as v9 and as IPFIX. Lab 25.7 reads
Catalyst Center Assurance health scores on paper. The chapter builds on Labs 10.7, 13.2,
14.4, 14.6, 18.1, 18.2, 18.4, and 18.5. No step was run on a platform.

Four reviews of the chapter as a reader would run it found these, all corrected:

- Lab 25.3: the console logs warnings only, so a debug ticket could not show on it. The
  link messages include `%LINK-3-UPDOWN`, which a trap level of errors still sends. The
  conditional debug now uses `debug ip packet` with an ACL, as Lab 18.1 does.
- Lab 25.5: the TCP operation takes `control disable`, so it needs no responder, and a
  change of port deletes and enters the operation again.
- Lab 25.1: the new RSA key needs the old host key removed on `admin-201`, and may need a
  new HTTPS certificate.
- Lab 25.6: the NetFlow version sits at offset `0x001c` of a `tcpdump -X` dump. Ticket 1
  now clears the cache before the test, and Ticket 3 was reworded to what the reader can
  see.
- Lab 25.3: Ticket 3 adds the new condition before it removes the old one; Lab 25.4 names
  the DHCP events debug; Lab 25.1 removes an old HTTPS trustpoint if needed, and accepts a
  WebUI answer from HTTPS; Lab 25.4 says why its static route is there.
- Lab 25.2: the trap receiver's cleanup now removes the saved user, as Lab 14.4 does.
- Lab 25.1: the TFTP ticket's ACL logs UDP with its ports, the SCP ticket says that SSH
  lands at privilege 1, and the Return to baseline removes the host key that Ticket 1
  made.
- Smaller wording in Labs 25.4 and 25.7.

### ENARSI labs: a review of Chapters 21 to 25 as a set, 2026-12-22

A review of the five ENARSI chapters together found these, all corrected:

- Objective 1.11 was listed twice, for Labs 22.5 and 22.7; Lab 22.7 now lists 1.11.d only.
- The parent objectives 3.2 and 1.10.c were missing from the overviews of Chapters 24 and
  22.
- Chapter 24 called two VLAN 100 addresses outside the address plan, and named the wrong
  step that removes pc1's addresses.
- Chapters 21 and 22 lacked the note on reading log messages and debugs over SSH, and did
  not say why their faults are planted in the open while Chapters 24 and 25 use tickets.
- Chapter 22 did not define `<PEER>`, nor name the labs that start from the r3 variant.

### Packet Tracer notes: a review of Chapters 10 to 25, 2026-12-23

A review of the Packet Tracer notes found these, all corrected:

- The README said that Packet Tracer covers the CCNA blueprint and no CCNP lab; it now
  points to each chapter's *Where the labs run*.
- Chapter 17 had no Packet Tracer note; it now has one, with VRRP replaced by HSRP as in
  Lab 12.4.
- Chapter 25 ran Lab 25.1 without SCP, which Lab 13.2 runs between r1 and r2; it now does
  the same.
- Chapter 19 left CoPP open, which Chapter 24 rules out; Lab 19.4 is now a paper lab there.
- Chapter 16 now gives the IKEv1 fallback of Lab 13.5.
- Chapters 21 and 25 now ask the reader to record what Packet Tracer accepts of route
  maps, policy-based routing, VRF-Lite, syslog, HTTPS, and IP SLA echo operations, where
  they had been silent or had called the lab paper; Chapter 22 now has the reader try the
  OSPFv2 parts of Labs 22.3 and 22.4 and the BGP neighbor steps of Lab 22.5, and record
  what Packet Tracer rejects.
- One line of Chapter 18 lacked its indent.

### Placeholders with hyphens, 2026-12-24

The volume wrote its placeholders in two ways, `<LAB_ADMIN>` and `<LAB-PSK>`. All now use
hyphens. The change covers 92 placeholders in 15 chapters (01, 04, 05, 07 to 10, 12 to 14, 19,
20, 24, 25, and 999), and changes no command. Other volumes keep the underscore, so the
`<LAB-ADMIN>` of this volume is written `<LAB_ADMIN>` in Volume CCI.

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
| `git log` of a file shows only recent commits | The folder of the volume was renamed on 2026-07-29, and `git log` stops at a rename | Add `--follow` |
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

Volume III was first written on 2026-07-18 and last changed on 2026-12-13, before this chapter. Its
15 chapters hold 224 labs. This chapter records each part, the commit that wrote it, and every later
change, from the commit history.

- [ ] Can find the commit that wrote each chapter.
- [ ] Can tell a change to many volumes from a change to this volume alone.
- [ ] Can read the full message of a commit with `git show`.
- [ ] Knows where the sources of the content are recorded.
- [ ] Knows to update this chapter in the same commit as a change to the volume.

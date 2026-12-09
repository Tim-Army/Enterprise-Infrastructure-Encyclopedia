# Chapter 999: Shared Lab Infrastructure

## Learning Objectives

- Use the lab address plan: `10.200.0.0/16` for IPv4 and
  `fd00:db8:201::/112` for IPv6, split into the segments every lab in this
  volume shares.
- Name the hosts, services, and links the labs depend on, and tie each one to
  the prerequisite (P1 to P17) it satisfies.
- Build the gateway, the service hosts, and the baseline configuration of the
  two switches under test.
- Connect a switch to RADIUS, syslog, NTP, SNMPv3, flow collectors, and a
  backup server, and prove each connection.
- Reserve address space for a new lab without overlapping an existing one.
- Reset the lab to the baseline between labs and keep evidence for each run.

## Theory and Architecture

### What this chapter is for

Chapters 01 to 03 map FortiSwitch settings to SRG requirements, and every
requirement a lab proves needs something around the switch: an authentication
server, a log server, a time source, a routing peer, a host that misbehaves.
This chapter defines that surroundings once. A lab chapter in this volume does
not draw its own network. It names the segments, hosts, and prerequisites it
uses from this chapter, lists only what it adds, and starts from the baseline
this chapter builds.

The chapter is numbered 999 so that it stays last, after the as-built chapter,
and so that its number does not change as lab chapters are added before it.

### The two switches under test

The workbook behind Chapters 01 to 03 records support for two models, so the
lab has one of each.

| Name | Model | License for Layer 3 features | Role |
| --- | --- | --- | --- |
| `sw-648f-1` | FS-648F-FPOE | Advanced Features License `FS-SW-LIC-600` | Access switch: 802.1X, MAB, DHCP snooping, port security, and routing |
| `sw-2048f-1` | FS-2048F | Advanced Features License `FS-SW-LIC-2000` | Aggregation switch: routing, VXLAN, and the second end of every pair test |

Several requirements are not supported on every model (for example dynamic ARP
inspection and uRPF on the FS-648F-FPOE). Prerequisite P9 in the workbook is
the check: a lab for such a requirement names the model it runs on, and a lab
for a requirement the model cannot meet records the gap instead of a result.
FortiSwitch has no virtual appliance, so the switches are hardware. Everything
else in the lab can be virtual.

### Optional east-west switches

The labs need the two switches above and no more. A lab that wants to see
traffic cross between switches of one layer can add one or both of these
optional switches. The Lab Selector
([Volume CMI, Chapter 01](../../volume-901-lab-selector/chapters/01-the-lab-selector.md))
offers each as a check box, with two more for the links of `sw-648f-1`
below, and all are off in a new build.

| Name | Model | Role | Links (optional) |
| --- | --- | --- | --- |
| `sw-648f-2` | FS-648F-FPOE | Optional second access switch: the access role of `sw-648f-1` | C-B to `sw-2048f-1`; C-D to `sw-2048f-2` when that switch is in; A-C to `sw-648f-1` when the direct link is chosen |
| `sw-2048f-2` | FS-2048F | Optional second aggregation switch: an MCLAG pair with `sw-2048f-1` | B-D to `sw-2048f-1`, the inter-chassis link (ICL) of the pair; A-D to `sw-648f-1`, a member of its MCLAG uplink when it is dual-homed; C-D to `sw-648f-2` when that switch is in |

- **Second access switch.** Endpoints on `sw-648f-1` and on `sw-648f-2`
  reach each other through the aggregation layer, so their traffic crosses
  east-west. With the direct link A-C, an 802.1Q trunk between the two access
  switches, it can also take the short way.
- **Second aggregation switch.** `sw-2048f-1` and `sw-2048f-2` are an MCLAG
  pair (Chapter 01 maps MCLAG to the Layer 2 Switch SRG). Link B-D is the
  inter-chassis link: on each end, `config switch trunk`, `edit icl-bd`,
  `set members <PORT_B_D>`, `set mclag-icl enable`. The ports of the two
  aggregation switches that face `sw-648f-2` are one MCLAG trunk
  (`set mclag enable`), so its uplinks C-B and C-D form one link aggregation
  group. Link A-D is a plain 802.1Q trunk, so the links of `sw-648f-1` stay as
  the labs describe them, and spanning tree blocks A-D while `sw-2048f-1` is
  the root bridge, unless `sw-648f-1` is dual-homed (below).
- **Dual-homed `sw-648f-1`.** With the second aggregation switch, the Lab
  Selector can dual-home `sw-648f-1` to `sw-2048f-1` and `sw-2048f-2`. Its port
  of routed link L5 (link A-B, `<PORT_A_B>`) and link A-D become one LAG, and
  the pair ends it as one MCLAG trunk, like the uplink of `sw-648f-2`. On
  `sw-648f-1`: `config switch trunk`, `edit mclag-a`, `set mode lacp-active`,
  `set members <PORT_A_B> <PORT_A_D>`. On `sw-2048f-1`: the same trunk with
  `set members <PORT_A_B>` and `set mclag enable`. On `sw-2048f-2`: the same
  trunk with `set members <PORT_A_D>` and `set mclag enable`. Allow VLAN 2005
  on the trunk and the ICL, because L5 now rides the LAG. The port of L5 is the
  one chosen because it is the Layer 2 path between the two switches that the
  labs already name, so `sw-648f-1` keeps one uplink and spanning tree blocks
  nothing. Pulling the port of L5 (Lab 4.4) then leaves `sw-648f-1` up
  through `sw-2048f-2`; pull A-D too to see the topology change. The LAG of
  Lab 4.7 still takes two other ports.
- **Addresses.** An optional switch is Layer 2 only: it has the two
  management addresses and no routed link or loopback. `sw-648f-2` is host
  number 10 (`10.200.0.10` and `10.200.0.90`), and `sw-2048f-2` is host
  number 9 (`10.200.0.9` and `10.200.0.89`), because `og-201` has host 13 of
  OOB-Mgmt and [Chapter 08](08-opengear-im7216-console-server-and-optional-console-lab.md)
  gives host 14 of Switch-Mgmt to a switch for a time.
- **Build.** Baseline each one with Lab 999.3 and its own host number. Every
  link is a trunk with the lab VLANs, native VLAN 99. The trunks to `gw-201`
  stay as they are: an optional switch reaches the gateway through the
  aggregation layer. The ports are placeholders (`<PORT_C_B>`, `<PORT_C_D>`,
  `<PORT_A_C>`, `<PORT_A_D>`, `<PORT_B_D>`, and `<PORT_A_B>`, the port of
  L5) that name the port of the link on the switch you configure.

The requirement labs were written for two switches. A lab that pulls the link
between the switches or reads the spanning tree sees the added links too, so
note them in your results.

### Topology

![Shared lab network. Two FortiSwitches, sw-648f-1 (FS-648F-FPOE) and sw-2048f-1 (FS-2048F), are joined by routed link L5 (VLAN 2005). Each has an 802.1Q trunk to one hypervisor that hosts the gateway gw-201, the service hosts svc-201a and svc-201b, ca-201, dhcp-201, ldap-201, admin-201, the segment 7 hosts, an optional FortiGate fgt-201, and the routing peers rtr-peer-1 (AS 65202) and rtr-peer-2 (AS 65203). Routed links L1 and L2 join sw-648f-1 to the peers, and L3 and L4 join sw-2048f-1 to the peers. Test endpoints connect directly to the switches, and a dashed out-of-band management network joins each switch's management port to gw-201.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-999-shared-lab-topology.svg)

Everything above the switches is virtual and runs on one hypervisor. Each
switch needs one trunk to the hypervisor (T1 and T2 in the diagram), its
management port, one port for each routed link (L1 to L5), and one port for
each physical test endpoint.

### Address plan

All lab addresses come from two blocks.

| Block | Use |
| --- | --- |
| `10.200.0.0/16` | IPv4. Each lab network takes a small block of it, from its first address on. |
| `fd00:db8:201::/112` | IPv6. The last 16 bits are `<segment><host>` in hexadecimal, so segment 5 (`0x05`) is `fd00:db8:201::500/120`. |

An IPv4 network takes the smallest block that holds its hosts. That is a /28,
with 14 host addresses, unless the network needs another size. Four networks
do:

- **Lab-Services is a /27.** It holds 19 addresses: the gateway, the 12
  service addresses and `ldap-201` of this volume, and the 5 hosts that
  Volumes CCII and CCIII add. A /28 has room for 14.
- **Peer1-Nets and Peer2-Nets are a /24 each.**
  [Lab 6.6](06-router-srg-requirement-labs.md) accepts no BGP prefix longer
  than a /24 and tests that with a /25, so a peer has to advertise a /24.
- **FortiLink is a /30.** It holds `fgt-201` and the one switch that
  [Lab 4.2](04-layer-2-switch-srg-requirement-labs.md) puts in managed mode.
  The switch takes its address from `fgt-201`.

Each network takes the lowest free block of its size, in the order of the
Segments table, from `10.200.0.0`. The 14 small networks fill `10.200.0.0`
to `10.200.0.227`, the two peer networks take the next two /24 blocks, and
the whole lab fits `10.200.0.0/22`. That block is the supernet of the lab, so
one route to it covers every lab network. The first row of the Segments table
gives its first and its last address.

The IPv6 block is a /112, which holds 65,536 addresses, enough for 256 /120
segments of 256 addresses each. A /112 cannot be split into /64 subnets, and
stateless address autoconfiguration (SLAAC) needs a /64, so IPv6 hosts in this
lab take static addresses or addresses from a stateful DHCPv6 server. A
lab that needs router advertisements uses a link-local test as described in
its own chapter. The prefix is in the unique local range (`fc00::/7`), so it is
never routed on the internet.

A host has a host number: its place in the block of its network, counted from
the address of the network. Its IPv4 address is the address of the network plus
the host number, and the last two hexadecimal digits of its IPv6 address are
the host number. So host 10 of segment 3 is `10.200.0.74`, which is
`10.200.0.64` plus 10, and `fd00:db8:201::30a`. A host keeps one number in IPv4
and IPv6. The host numbers follow one convention in every segment.

| Host number | Use |
| --- | --- |
| 1 | Default gateway (`gw-201`, or the peer router on a routed segment) |
| 2 | Infrastructure that shares a segment with hosts (`dhcp-201`) |
| 3 to 9 | DHCP scope of a user segment |
| 10 to 14 | Static servers and hosts. Test endpoints and attackers take the highest numbers |

Lab-Services has host numbers up to 30. Numbers 10 to 21 are the service
addresses of this volume, and the hosts that other volumes add start at 22.
The routed links and the loopbacks have no gateway and no broadcast address,
so they can use every address of their block.

#### Segments

| Segment | VLAN | Name | IPv4 | IPv6 | Gateway | Purpose |
| --- | --- | --- | --- | --- | --- | --- |
| all | all | Supernet | `10.200.0.0/22` | `fd00:db8:201::/112` | none | The whole lab, from its first IPv4 address `10.200.0.0` to its last, `10.200.3.255` |
| 0 | none (physical) | OOB-Mgmt | `10.200.0.0/28` | `fd00:db8:201::/120` | `10.200.0.1` gw-201 | Switch management ports, gateway management port |
| 1 | none (isolated LAN) | Console-OOB | `10.200.0.16/28` | `fd00:db8:201::100/120` | none | Optional: break-glass network for the console server's NET2 and `oob-admin-201` (Chapter 08) |
| 2 | 2 | Lab-Services | `10.200.0.32/27` | `fd00:db8:201::200/120` | `10.200.0.33` gw-201 | RADIUS, syslog, NTP, SNMP, flow, files, CA, DHCP, LDAP |
| 3 | 3 | Admin | `10.200.0.64/28` | `fd00:db8:201::300/120` | `10.200.0.65` gw-201 | Administrator workstation and jump host |
| 4 | 4 | Switch-Mgmt | `10.200.0.80/28` | `fd00:db8:201::400/120` | `10.200.0.81` gw-201 | In-band management SVIs of the switches (P10) |
| 5 | 5 | Users-8021X | `10.200.0.96/28` | `fd00:db8:201::500/120` | `10.200.0.97` gw-201 | 802.1X authenticated endpoints |
| 6 | 6 | Users-MAB | `10.200.0.112/28` | `fd00:db8:201::600/120` | `10.200.0.113` gw-201 | MAC authentication bypass endpoints |
| 7 | 7 | Static-Hosts | `10.200.0.128/28` | `fd00:db8:201::700/120` | `10.200.0.129` gw-201 | Hosts without DHCP; IP-to-MAC bindings (P14); test attacker |
| 8 | 8 | Guest-AuthFail | `10.200.0.144/28` | `fd00:db8:201::800/120` | `10.200.0.145` gw-201 | Guest and authentication-failure VLAN |
| 9 | 2001-2005 | Routed-Links | `10.200.0.160/28` | `fd00:db8:201::900/120` | none | Point-to-point links, one /31 (IPv4) and /127 (IPv6) each |
| 10 | behind rtr-peer-1 | Peer1-Nets | `10.200.1.0/24` | `fd00:db8:201::a00/120` | rtr-peer-1 | Prefixes advertised by rtr-peer-1 (AS 65202) |
| 11 | behind rtr-peer-2 | Peer2-Nets | `10.200.2.0/24` | `fd00:db8:201::b00/120` | rtr-peer-2 | Prefixes advertised by rtr-peer-2 (AS 65203) |
| 12 | behind rtr-peer-1 | Mcast-Source | `10.200.0.176/28` | `fd00:db8:201::c00/120` | rtr-peer-1 | Multicast source network for PIM-SSM labs |
| 13 | 13 (VNI 13) | VXLAN-Tenant | `10.200.0.192/28` | `fd00:db8:201::d00/120` | none | Tenant network carried over VXLAN between the two switches |
| 14 | none (loopbacks) | Loopbacks | `10.200.0.208/28` | `fd00:db8:201::e00/120` | none | One /32 and /128 per router |
| 15 | FortiLink | FortiLink | `10.200.0.224/30` | `fd00:db8:201::f00/120` | `10.200.0.225` fgt-201 | FortiLink interface of fgt-201 (managed-mode labs only) |
| 60 | 60 | Unused | none | none | none | Parking VLAN for unused ports; no hosts, no gateway |
| 99 | 99 | Native-Dead | none | none | none | Native VLAN on trunks; no hosts, no gateway |

The first row is the supernet of the lab and no segment: every network of the
rows under it lies in that block.

Segment 0 is the out-of-band network: it is reached through the switches'
management ports (and, in the optional console lab of
[Chapter 08](08-opengear-im7216-console-server-and-optional-console-lab.md),
the console server's NET1) and never carries test traffic.

A segment number and its VLAN ID are one number. No VLAN has the number 1,
because VLAN 1 is the default VLAN of a switch, so segment 1 is a network
without a VLAN. Segments 60 and 99 are VLANs that carry no hosts, and they take
no subnet. The routed links share one block and keep VLANs 2001 to 2005.

An IPv4 address does not show its segment: find the block that holds the
address in the table. The IPv6 address does show it, in the digits before the
host number. A lab that needs its own segment takes the next free number after
15 and records it in its own chapter.

The Lab Selector ([Volume CMI, Chapter 01](../../volume-901-lab-selector/chapters/01-the-lab-selector.md))
builds this plan as it stands when a build uses every network of the table
and starts at `10.200.0.0`. A build that leaves a network out keeps the
out-of-band network and the shared segments in the blocks they have here,
because every build has them, and places each other network that it uses in
the lowest free block of its size. A build that starts at another address
moves every network by the same distance. The VLAN IDs and the IPv6 addresses
are the ones of this chapter in every build, because they come from the
segment number and the host number. The copy of this chapter in the Lab
Selector's zip holds the values of its build, and so does `LAB-VALUES.md`.

#### Hosts

| Host | Role | Prerequisite | Segment | IPv4 | IPv6 |
| --- | --- | --- | --- | --- | --- |
| gw-201 | Default gateway and firewall: FortiGate-VM or a Linux router VM | P7 (if a FortiGate) | 0 (management port) | `10.200.0.1` | `fd00:db8:201::1` |
|  |  |  | 2 | `10.200.0.33` | `fd00:db8:201::201` |
|  |  |  | 3 | `10.200.0.65` | `fd00:db8:201::301` |
|  |  |  | 4 | `10.200.0.81` | `fd00:db8:201::401` |
|  |  |  | 5 | `10.200.0.97` | `fd00:db8:201::501` |
|  |  |  | 6 | `10.200.0.113` | `fd00:db8:201::601` |
|  |  |  | 7 | `10.200.0.129` | `fd00:db8:201::701` |
|  |  |  | 8 | `10.200.0.145` | `fd00:db8:201::801` |
| radius-201a | RADIUS server 1 (FreeRADIUS) on svc-201a | P1, P2 | 2 | `10.200.0.42` | `fd00:db8:201::20a` |
| radius-201b | RADIUS server 2 on svc-201b | P1, P2 | 2 | `10.200.0.43` | `fd00:db8:201::20b` |
| tacacs-201 | TACACS+ server (optional) on svc-201a | P1 | 2 | `10.200.0.44` | `fd00:db8:201::20c` |
| syslog-201a | Central syslog 1 (rsyslog, TLS over TCP) on svc-201a | P4 | 2 | `10.200.0.45` | `fd00:db8:201::20d` |
| syslog-201b | Central syslog 2 on svc-201b | P4 | 2 | `10.200.0.46` | `fd00:db8:201::20e` |
| ntp-201a | Authenticated NTP server 1 (chrony) on svc-201a | P5 | 2 | `10.200.0.47` | `fd00:db8:201::20f` |
| ntp-201b | Authenticated NTP server 2 on svc-201b | P5 | 2 | `10.200.0.48` | `fd00:db8:201::210` |
| nms-201 | SNMPv3 manager on svc-201a | P6 | 2 | `10.200.0.49` | `fd00:db8:201::211` |
| flow-201 | sFlow, NetFlow, and IPFIX collector on svc-201b | P17 | 2 | `10.200.0.50` | `fd00:db8:201::212` |
| files-201 | SFTP and TFTP server on svc-201b | P15, P16 | 2 | `10.200.0.51` | `fd00:db8:201::213` |
| ca-201 | Lab certificate authority with SCEP (stands in for the DoD CA) | P3 | 2 | `10.200.0.52` | `fd00:db8:201::214` |
| dhcp-201 | DHCP server (Kea); also on VLANs 5, 6, and 8 | P12 | 2 (management) | `10.200.0.53` | `fd00:db8:201::215` |
|  |  |  | 5 (scope: host numbers 3 to 9) | `10.200.0.98` | `fd00:db8:201::502` |
|  |  |  | 6 (scope: host numbers 3 to 9) | `10.200.0.114` | `fd00:db8:201::602` |
|  |  |  | 8 (scope: host numbers 3 to 9) | `10.200.0.146` | `fd00:db8:201::802` |
| ldap-201 | LDAP directory (389 Directory Server) for remote authentication | P1 | 2 | `10.200.0.41` | `fd00:db8:201::209` |
| admin-201 | Administrator workstation and jump host |  | 3 | `10.200.0.74` | `fd00:db8:201::30a` |
| sw-648f-1 | FS-648F-FPOE under test | P8, P9, P10 | 0 (management port) | `10.200.0.11` | `fd00:db8:201::b` |
|  |  |  | 4 (management SVI) | `10.200.0.91` | `fd00:db8:201::40b` |
|  |  |  | 14 (loopback) | `10.200.0.219` | `fd00:db8:201::e0b` |
| sw-2048f-1 | FS-2048F under test | P8, P9, P10 | 0 (management port) | `10.200.0.12` | `fd00:db8:201::c` |
|  |  |  | 4 (management SVI) | `10.200.0.92` | `fd00:db8:201::40c` |
|  |  |  | 14 (loopback) | `10.200.0.220` | `fd00:db8:201::e0c` |
| sw-648f-2 | Optional second access switch (FS-648F-FPOE) | P8, P9, P10 | 0 (management port) | `10.200.0.10` | `fd00:db8:201::a` |
|  |  |  | 4 (management SVI) | `10.200.0.90` | `fd00:db8:201::40a` |
| sw-2048f-2 | Optional second aggregation switch (FS-2048F) | P8, P9, P10 | 0 (management port) | `10.200.0.9` | `fd00:db8:201::9` |
|  |  |  | 4 (management SVI) | `10.200.0.89` | `fd00:db8:201::409` |
| fgt-201 | FortiGate for FortiLink managed mode (optional) | P7 | 15 (FortiLink interface) | `10.200.0.225` | `fd00:db8:201::f01` |
| rtr-peer-1 | Routing peer 1 (FRR VM or FortiGate-VM), AS 65202 | P11 | 14 (loopback) | `10.200.0.221` | `fd00:db8:201::e0d` |
| rtr-peer-2 | Routing peer 2, AS 65203 | P11 | 14 (loopback) | `10.200.0.222` | `fd00:db8:201::e0e` |
| static-1 | Statically addressed host | P14 | 7 | `10.200.0.138` | `fd00:db8:201::70a` |
| static-2 | Statically addressed host | P14 | 7 | `10.200.0.139` | `fd00:db8:201::70b` |
| attacker-201 | Test host for spoofing and flooding tests |  | 7 | `10.200.0.142` | `fd00:db8:201::70e` |
| og-201 | Optional OpenGear console server (Chapter 08) |  | 0 (NET1) | `10.200.0.13` | `fd00:db8:201::d` |
|  |  |  | 1 (NET2) | `10.200.0.18` | `fd00:db8:201::102` |
| oob-admin-201 | Optional break-glass laptop (Chapter 08) |  | 1 | `10.200.0.26` | `fd00:db8:201::10a` |
| mcast-src-201 | Multicast source behind rtr-peer-1 |  | 12 | `10.200.0.186` | `fd00:db8:201::c0a` |
| vx-host-a | VXLAN tenant host on sw-648f-1 |  | 13 | `10.200.0.202` | `fd00:db8:201::d0a` |
| vx-host-b | VXLAN tenant host on sw-2048f-1 |  | 13 | `10.200.0.203` | `fd00:db8:201::d0b` |

The service hosts are two Linux virtual machines (`svc-201a` and `svc-201b`)
that each carry several of the service addresses as secondary addresses. Two
physical hosts for each service would mean more machines than the labs need,
but the requirements ask for two servers (two log servers, two NTP sources), so
each pair is split across the two machines.

#### Routed links

Each link between two routers is a /31 in IPv4 (RFC 3021) and a /127 in IPv6
(RFC 6164), with the lower address on the first router named.

| Link | VLAN | Lower address (IPv4) | Upper address (IPv4) | Lower address (IPv6) | Upper address (IPv6) | Ends |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | 2001 | `10.200.0.160/31` (sw-648f-1) | `10.200.0.161/31` (rtr-peer-1) | `fd00:db8:201::900/127` | `fd00:db8:201::901/127` | sw-648f-1 to rtr-peer-1 |
| L2 | 2002 | `10.200.0.162/31` (sw-648f-1) | `10.200.0.163/31` (rtr-peer-2) | `fd00:db8:201::902/127` | `fd00:db8:201::903/127` | sw-648f-1 to rtr-peer-2 |
| L3 | 2003 | `10.200.0.164/31` (sw-2048f-1) | `10.200.0.165/31` (rtr-peer-1) | `fd00:db8:201::904/127` | `fd00:db8:201::905/127` | sw-2048f-1 to rtr-peer-1 |
| L4 | 2004 | `10.200.0.166/31` (sw-2048f-1) | `10.200.0.167/31` (rtr-peer-2) | `fd00:db8:201::906/127` | `fd00:db8:201::907/127` | sw-2048f-1 to rtr-peer-2 |
| L5 | 2005 | `10.200.0.168/31` (sw-648f-1) | `10.200.0.169/31` (sw-2048f-1) | `fd00:db8:201::908/127` | `fd00:db8:201::909/127` | sw-648f-1 to sw-2048f-1 |

Each link is a VLAN (2001 to 2005) with a Layer 3 interface on each end. Routed
protocol labs use these links and no others.

#### Routing parameters

| Item | Value |
| --- | --- |
| Lab switches | Autonomous system 65201 (private range, RFC 6996) |
| `rtr-peer-1` | AS 65202 |
| `rtr-peer-2` | AS 65203 |
| OSPF and OSPFv3 | Area `0.0.0.0` on L5; per-lab areas are set in the lab |
| Router ID | The router's IPv4 loopback in the Hosts table |
| Multicast | PIM-SSM range `232.0.0.0/8` and `ff3e::/32`; source `mcast-src-201` |
| VXLAN | VNI 13 carries segment 13 |
| Routing keys | One key per lab, generated for that lab; never reused between labs |

### How prerequisites map to this lab

The workbook lists 17 prerequisites (P1 to P17). This chapter satisfies each
one with a host or a baseline setting, so a lab chapter can say "P4" and mean
`syslog-201a` and `syslog-201b`.

| Prerequisite | Satisfied by |
| --- | --- |
| P1, P2: RADIUS or TACACS+ servers and a user group | `radius-201a`, `radius-201b`, and `tacacs-201` (optional), with the group `lab-radius` on each switch; `ldap-201` for LDAP as a second remote source |
| P3: PKI and the DoD CA certificate | `ca-201`, a lab CA with SCEP. It stands in for the DoD CA, so a lab can prove the mechanism but not DoD trust |
| P4: Central syslog with TLS over TCP | `syslog-201a`, `syslog-201b` |
| P5: Authenticated NTP | `ntp-201a`, `ntp-201b` |
| P6: SNMPv3 manager | `nms-201` |
| P7: FortiGate managing the switch over FortiLink | `fgt-201` on segment 15, used only by managed-mode labs |
| P8: Advanced Features License | Installed on both switches (Lab 999.3) |
| P9: A model that supports the feature | `sw-648f-1` and `sw-2048f-1` |
| P10: Management interface with an address | The VLAN 4 management SVI on each switch |
| P11: Routing protocol with matching keys on every peer | `rtr-peer-1`, `rtr-peer-2`, and L1 to L5 |
| P12: DHCP snooping on the VLAN | `dhcp-201` is the trusted server; each lab enables snooping per VLAN |
| P13: User, native, management, and unused VLANs | VLANs 2 to 99 on the switches (Lab 999.3) |
| P14: IP-to-MAC bindings for static hosts | `static-1`, `static-2` on segment 7 |
| P15: SFTP server for configuration backups | `files-201` |
| P16: File server for firmware images | `files-201` (TFTP) |
| P17: Flow collector | `flow-201` |

## Design Considerations

- **A network takes the smallest block that holds it.** Until 2026-11-24 every
  lab network was a /24 whose third octet was the segment number, so an address
  showed its VLAN. That plan spent 4,096 addresses on a lab that uses about 60
  and made the lab a /20. With a /28 for a network unless it needs another
  size, the lab is 740 addresses in a /22, and a build without the routing
  peers fits a /24. The price is that an IPv4 address no longer shows its
  segment. The segment number is still the VLAN ID, and it is still in the IPv6
  address.
- **FortiLink is a /30 and not a /31.** A /31 has the two addresses that
  FortiLink needs here. This lab has not tested a FortiLink interface on a /31,
  where the switch takes its address by DHCP, so it uses the smallest subnet
  that works like every other one.
- **IPv4 and IPv6 are dual-stack from the start.** Several requirements name
  IPv6 (for example the Router SRG's IPv6 requirements and the IPv6 forms of the
  FortiSwitch features), and adding a second address family to a finished lab is
  harder than building both at once.
- **One gateway, not one per segment.** `gw-201` holds host number 1, the
  first host address, on every shared segment. The switches carry only the
  management SVI in the baseline, so a
  Layer 2 lab proves its own switch behavior and a Layer 3 lab adds interfaces
  deliberately. If the switches also routed the user segments, a failed test
  could not be separated from a routing side effect.
- **The routed peers are separate from the gateway.** Router requirements
  (neighbor authentication, route filtering, maximum prefixes) need an
  adversary-shaped peer that can send bad routes. `rtr-peer-1` and
  `rtr-peer-2` are for that, and `gw-201` stays quiet.
- **Two of every redundant service.** The requirements ask for two log servers,
  two NTP sources, and two authentication servers. The lab proves that the
  switch fails over, which one server cannot show.
- **A lab CA is not the DoD CA.** `ca-201` lets a lab prove certificate
  enrollment, RadSec, and syslog TLS. It cannot prove that the switch trusts the
  DoD PKI. Where a requirement names the DoD CA, the lab chapter says what the
  test covers and what stays a procedural check.
- **Hardware you do not own.** The FS-648F-FPOE and FS-2048F are the models in
  the workbook. A lab run on another FortiSwitch model proves the command, not
  the model's support, and the chapter records the model it used.
- **Isolation.** `10.200.0.0/16` is separate from the `10.30.x.x` addresses of
  the lab in Volume CM, and from the `10.255.1.0/24` FortiLink network in Volume
  CLXXIV. Do not route the lab into either. `gw-201` NATs to the internet only
  for package installs and firmware downloads.
- **Secrets are generated, stored, and never shown in the book.** The command
  samples use `<SECRET>` placeholders. A lab generates its own values (for
  example `openssl rand -base64 24`) and keeps them in a password manager.

## Implementation and Automation

### Addressing and naming rules

1. Take the segment from the table above. Do not create a segment in 0 to 15
   without adding it to this chapter first.
2. A lab that needs its own segment takes the next free number after 15, but
   not 60 or 99, which are VLANs of the lab. It uses that number as the VLAN ID,
   takes the lowest free IPv4 block that holds its hosts (a /28 unless it needs
   another size), and records the VLAN, the IPv4 block, and the IPv6 /120 in
   its own chapter.
3. Hostnames are lowercase, end in the instance number (`-1`, `-201a`), and
   match the DNS-style names in the host table. Set them with
   `config system global` and `set hostname` on a switch.
4. Never give a host the first or the last address of its block. They are the
   network address and the broadcast address. A routed link and a loopback are
   the exception, because a /31 and a /32 have neither.

### Lab design for each requirement

Every lab chapter that follows this one has the same shape, so a lab can be run
from a clean state and compared with the baseline:

1. State the requirement (SRG ID and text) and the workbook row.
2. Name the segments, hosts, and prerequisites from this chapter it uses.
3. Start from the baseline snapshot (Lab 999.6).
4. Configure the FortiSwitch setting.
5. Run a positive test that shows the requirement met.
6. Run a negative test that shows the control blocks what it should.
7. Collect evidence (command output, a log line, a capture) as described under
   *Evidence*.
8. Return to the baseline.

### Evidence

Store each run in `evidence/<lab>/<date>/` on `admin-201`: the switch
configuration before and after (`show full-configuration`), the command output
that proves the result, the relevant log lines from `syslog-201a`, and a short
note of the model and FortiSwitchOS version (`get system status`). A finished
lab sign-off points at that folder.

## Validation and Troubleshooting

Check the shared infrastructure in this order. If a step fails, fix it before
you run a requirement lab.

| Step | Check | Expected |
| --- | --- | --- |
| 1 | From `admin-201`, `ping 10.200.0.91` and `ping -6 fd00:db8:201::40b` | Replies from `sw-648f-1` |
| 2 | From `sw-648f-1`, `execute ping 10.200.0.42` | Replies from `radius-201a` |
| 3 | `get system status` on each switch | The model you expect and a 7.6.x FortiSwitchOS release |
| 4 | `execute license status` on each switch | The Advanced Features License is valid |
| 5 | `diagnose sys ntp status` | `synchronized: yes`, with `10.200.0.47` or `10.200.0.48` marked `selected` |
| 6 | Log in with a RADIUS account | The Access-Accept appears in the FreeRADIUS log (`auth = yes`) or a capture, and the login in `syslog-201a` |
| 7 | `execute backup config sftp upload/<FILE> 10.200.0.51 backup <PASSWORD>` | The file appears in `/home/backup/upload/` on `files-201` |

| Symptom | Cause | Fix |
| --- | --- | --- |
| A switch cannot reach any service | The trunk does not carry VLAN 4, or the native VLAN is wrong | Check `allowed-vlans` and `native-vlan` on the trunk port, and the VLAN subinterfaces on `gw-201` |
| RADIUS login fails but the server is reachable | The shared secret differs, or the switch is not a client | Match the secret and add the switch's source address to `clients.conf` |
| The FreeRADIUS log shows `invalid Message-Authenticator! (Shared secret is incorrect.)` and the switch gets no reply | The secret on the switch differs from the client's `secret` in `clients.conf`; with `require_message_authenticator` the server drops the request without an answer | Type the secret again on the switch (by hand on FIPS-CC), for `secret` and `secondary-secret` alike, and test with `diagnose test authserver radius` |
| A RADIUS sign-in works, but the FreeRADIUS log has no line for it | FreeRADIUS logs no sign-ins by default (`auth = no`) | Set `auth = yes` in the `log` section of `radiusd.conf`, or capture UDP 1812 |
| Syslog arrives on UDP but not over TLS | The CA certificate is not trusted, the port differs, or the switch has no certificate for the session | Use port 6514 on both ends, install the lab CA on the switch, and `set certificate Fortinet_Factory` in the syslog setting |
| TLS sessions (syslog) or SFTP backups start and then stall, while ping works | Full-size frames are lost on the path: the virtual machines tag their own VLANs, and a 1500-byte packet with its 4-byte tag did not cross to the physical switch ports in Lab 202 | Test with `ping -M do -s 1472`. After the change, 1468 is the largest size that passes (MTU 1496). Lab 202 set MTU 1496 on the VLAN 4 interface of `gw-201`, and other VLANs that reach switch ports may need it too |
| NTP never synchronizes | The key ID or key differs between the switch and `chrony` | Match `key-id` and `key` (the whole key from `chrony.keys`), wait two minutes, and check `diagnose sys ntp status` for `selected` |
| `snmpwalk` to the management SVI times out | SNMP is off in `config system snmp sysinfo`, or the SVI does not allow SNMP | `set status enable` in `sysinfo`, and `set allowaccess ping ssh snmp` on the SVI |
| Traps arrive (a capture shows them) but `snmptrap.log` stays empty | No `createUser` line for the engine ID of the switch, or rsyslog cannot write `/var/log/lab201/snmp` | Add the line (`add-snmptrap-users.sh`) and make the folder `syslog:adm`, mode 750 |
| A link end answers IPv4 but not IPv6 | No `ip6-allowaccess ping` on the interface, or IPv6 duplicate address detection failed because another switch holds the address | Set `ip6-allowaccess ping`, and remove the leftover interface from the other switch |
| `sudo ls /var/log/lab201/*.log` reports `No such file or directory` though the files exist | Your own shell expands the `*` before `sudo` runs, and your user cannot read the folder | Let a root shell expand it: `sudo sh -c 'ls -l /var/log/lab201/*.log'` |
| NTP stops synchronizing after the NTP hosts restart | `chrony` reaches no upstream server and has no `local` line | Add the `local` line and the `server` line of Lab 999.2 to `chrony.conf`, or give the two hosts internet access |
| `admin-201` shows `NTPSynchronized=no`, and `timedatectl timesync-status` names `ntp.ubuntu.com` | `systemd-timesyncd` still has the Ubuntu default server, which the machine can neither resolve nor reach | Set `NTP=` to the two lab servers in `/etc/systemd/timesyncd.conf.d/lab201.conf` (Lab 999.2 step 2) and restart `systemd-timesyncd` |
| IPv6 pings fail while IPv4 works | A /112 host tried SLAAC, or the host has no static IPv6 address | Set the address statically; SLAAC cannot work on a /112 |
| A routed link is up but a route is missing | The peer does not know the lab prefix | Add the prefix on the peer, then check the routing table |

## Security and Best Practices

- **Treat the lab as hostile to itself.** `attacker-201` exists to break rules.
  Keep the lab off every production network, and keep `gw-201`'s default
  policy at deny.
- **Allow only what each segment needs.** The gateway policy below permits the
  switch management and test VLANs to reach the service ports they use and
  nothing else.
- **No shared secrets between labs.** Generate new RADIUS, NTP, SNMPv3, and
  routing keys for each lab, and delete them in the cleanup step.
- **Use the strongest settings that the requirement names.** The baseline uses
  SNMPv3 with SHA-2 authentication and AES-256 privacy, TLS for syslog, and SSH for
  management. Do not enable Telnet, HTTP, or SNMPv1/v2c to make a test easier.
- **Back up before every change.** A saved configuration is what makes a lab
  repeatable (Lab 999.6).
- **Record what each lab did not prove.** A lab on a lab CA, or on a model that
  does not support the feature, says so in its sign-off.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortiswitch-feature-version-and-srg-map.md) for the features,
  commands, and prerequisites P1 to P17 this chapter satisfies, and
  [Chapters 02](02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md) and
  [03](03-cisco-nx-os-switch-and-fortiswitch-stig-crosswalk.md) for the rules
  the labs prove.
- [Chapter 90](90-as-built-how-this-volume-was-built.md) for the workbook.
- FortiSwitchOS 7.6.7 CLI Reference and Administration Guide (Fortinet
  Document Library). The switch commands in this chapter were checked against
  the CLI Reference text.
- RFC 3021 (31-bit prefixes), RFC 4193 (unique local addresses), RFC 6164
  (127-bit IPv6 prefixes), and RFC 6996 (private autonomous system numbers).
- [Volume CM, Tim's Lab Gear](../../volume-900-tims-lab-gear/README.md) for the
  hypervisor host, and
  [Volume CLXXIV](../../volume-174-nse-5-fortiswitch-lab/README.md) for a
  FortiLink-based FortiSwitch lab that uses a different address plan.

**Knowledge checks:**

1. What is the host number of a lab host, and where is it in the IPv4 address
   and in the IPv6 address?
2. Why can the IPv6 block not use SLAAC, and how do hosts get addresses?
3. Which host satisfies P4, and why are there two of them?
4. Why are the routed peers separate from `gw-201`?
5. What can `ca-201` prove, and what can it not?
6. Where does a new lab take its segment from?
7. What is in the evidence folder after a lab run?

## Hands-On Lab

**Shared prerequisites.** One FS-648F-FPOE and one FS-2048F on FortiSwitchOS
7.6.x, with a console cable or serial adapter for each. A hypervisor with
enough capacity for about nine small virtual machines (a router, two service
hosts, a CA, a DHCP server, an admin workstation, two routing peers, and test
hosts) and a physical network interface that can carry an 802.1Q trunk to each
switch. Ubuntu Server LTS images for the Linux machines (Volume XXI covers the
installation). An Advanced Features License key for each switch. Cost: the two
switches and the licenses; the virtual machines run on hardware you already
have.

Placeholders used below: `<SECRET>` is a value you generate for this lab.
`<PORT_TRUNK>`, `<PORT_MGMT>`, `<PORT_EP1>` and so on are physical switch port
names; read them with `get switch interface status` and write them in your
lab notes before you start.

**Working over SSH.** You need a console only until a machine or a switch
answers on the lab network. After that, work from your own computer over SSH
through `admin-201`: `ssh -J <ADMIN_USER>@<ADMIN_201> <ADMIN_USER>@<HOST>`,
where `<ADMIN_201>` is the address of `admin-201` that your computer reaches.
Some machines stay out of reach of `admin-201` until the switches route the
links of Lab 999.5: `rtr-peer-1`, `rtr-peer-2`, and `mcast-src-201`, which
sit behind the routed links. Use the hypervisor console for those. A switch
ends an idle SSH session after the time in `set admintimeout <MINUTES>` under
`config system global`; raise it for the lab if the sessions drop while you
read. Lab 202 did not test that setting on the 7.6.0 interim FIPS-CC build.

**Version notes.** The labs of this chapter were run on FortiSwitchOS 7.6.0
interim (build 8073) in FIPS-CC mode in Lab 202 (2026-12-09). A step where
that build behaves differently has a short **FIPS-CC:** note. A 7.6.x GA
release without FIPS-CC mode may not need it.

**Automated build.** [Chapters 09 to 14](09-esxi-7-8-and-9-lab-virtual-machine-automation.md)
script the creation of the virtual machines below (not their service
configuration) on ESXi, vCenter, Dell VxRail, Workstation Pro, Proxmox VE, KVM, and WSL. They give
each machine its name, addresses, and packages, and `gw-201` its VLAN interfaces
and the baseline policy of this lab, so you can skip the netplan and `nftables`
steps of Lab 999.1 for the gateway if you use them.

### Lab 999.1 — Build the gateway and the VLANs

Goal: a gateway that holds the first host address of every shared segment,
routes between them,
and allows only the traffic the baseline needs.

1. Create the virtual machine `gw-201` with a NIC on the lab trunk and a second
   NIC on your internet-facing network. This procedure uses a Linux router. A
   FortiGate-VM works equally well (and doubles as `fgt-201` for managed-mode
   labs).
2. Give the trunk NIC VLAN subinterfaces and addresses. With netplan, save this
   as `/etc/netplan/60-lab201.yaml` (replace `eth1` with the trunk NIC):

   ```yaml
   network:
     version: 2
     ethernets:
       eth1: {}
     vlans:
       vlan2: { id: 2, link: eth1, addresses: ["10.200.0.33/27", "fd00:db8:201::201/120"] }
       vlan3: { id: 3, link: eth1, addresses: ["10.200.0.65/28", "fd00:db8:201::301/120"] }
       vlan4: { id: 4, link: eth1, addresses: ["10.200.0.81/28", "fd00:db8:201::401/120"] }
       vlan5: { id: 5, link: eth1, addresses: ["10.200.0.97/28", "fd00:db8:201::501/120"] }
       vlan6: { id: 6, link: eth1, addresses: ["10.200.0.113/28", "fd00:db8:201::601/120"] }
       vlan7: { id: 7, link: eth1, addresses: ["10.200.0.129/28", "fd00:db8:201::701/120"] }
       vlan8: { id: 8, link: eth1, addresses: ["10.200.0.145/28", "fd00:db8:201::801/120"] }
   ```

   Run `sudo netplan apply`. Segment 0 (out-of-band) is a separate NIC
   attached to the switches' management ports; give it `10.200.0.1/28` and
   `fd00:db8:201::1/120` the same way.

   The machines that the build scripts make use other names than `eth1`
   and `ens18` in these examples. Their NICs are `nic0`, `nic1`, and
   `nic2`. On `gw-201` the uplink is `nic0`, the trunk NIC sits under the
   bridge `br-trunk`, and the VLAN interfaces are `vlan2` to `vlan8`. On the
   other machines a VLAN interface is `nic<N>v<VLAN>`, for example `nic1v2`
   for VLAN 2 on `nic1`. Read the names with `ip -br link` before you edit a
   file.
3. Turn on forwarding for both address families:

   ```bash
   printf 'net.ipv4.ip_forward=1\nnet.ipv6.conf.all.forwarding=1\n' | sudo tee /etc/sysctl.d/60-lab201.conf
   sudo sysctl --system
   ```

4. Install the baseline policy. It drops forwarded traffic by default, lets the
   switch management segments reach the service ports, lets the services reply
   and manage the switches, and lets the admin segment reach everything for
   administration. Endpoints on the user segments reach nothing beyond their own
   segment, except ping:

   ```bash
   sudo nft -f - <<'EOF'
   table inet lab201 {
     set svc4 { type ipv4_addr; flags interval; elements = { 10.200.0.32/27 } }
     set mgmt4 { type ipv4_addr; flags interval; elements = { 10.200.0.0/28, 10.200.0.80/28 } }
     set svc6 { type ipv6_addr; flags interval; elements = { fd00:db8:201::200/120 } }
     set mgmt6 { type ipv6_addr; flags interval; elements = { fd00:db8:201::/120, fd00:db8:201::400/120 } }
     ct helper tftp-helper { type "tftp" protocol udp; }
     chain forward {
       type filter hook forward priority 0; policy drop;
       ct state established,related accept
       udp dport 69 ct helper set "tftp-helper"
       ip saddr 10.200.0.64/28 accept
       ip6 saddr fd00:db8:201::300/120 accept
       ip saddr @mgmt4 ip daddr @svc4 tcp dport { 22, 389, 514, 636, 6514 } accept
       ip saddr @mgmt4 ip daddr @svc4 udp dport { 69, 123, 161, 162, 514, 1812, 1813, 2055, 4739, 6343 } accept
       ip6 saddr @mgmt6 ip6 daddr @svc6 tcp dport { 22, 389, 514, 636, 6514 } accept
       ip6 saddr @mgmt6 ip6 daddr @svc6 udp dport { 69, 123, 161, 162, 514, 1812, 1813, 2055, 4739, 6343 } accept
       ip saddr @svc4 ip daddr @mgmt4 accept
       ip6 saddr @svc6 ip6 daddr @mgmt6 accept
       icmp type echo-request accept
       icmpv6 type { echo-request, nd-neighbor-solicit, nd-neighbor-advert } accept
     }
   }
   EOF
   sudo nft list ruleset | sudo tee /etc/nftables.conf
   sudo systemctl enable --now nftables
   ```

   The ports are 22 (SFTP), 69 (TFTP), 123 (NTP), 161 and 162 (SNMP), 389
   and 636 (LDAP and LDAPS), 514 and 6514 (syslog), 1812 and 1813 (RADIUS),
   2055 (IPFIX, where `nfcapd` listens) and 4739 (the IANA IPFIX port, unused here), and 6343 (sFlow). Adjust them if you change a service's port. The switches
   reach the services through `gw-201`, so a failed test points at this policy
   first. The `tftp-helper` lines are needed: a TFTP server answers from a
   new port, so without the connection-tracking helper the data packets are
   a new flow that the `drop` policy stops. The client then creates an empty
   file and reports `Transfer timed out`. With the helper, the data flow is
   related to the request, and the first rule carries it, for `admin-201`
   and for a switch's `execute backup config tftp` alike.
5. Add masquerading on the internet NIC only if you want package installs from
   the lab, and remove it when the build is done.

**Expected result.** From `admin-201`, the gateway address of each segment from
2 to 8 answers a ping over IPv4 and IPv6.

### Lab 999.2 — Build the service hosts

Goal: the servers behind P1 to P6, P12, and P15 to P17, each reachable at the
address in the host table.

1. Create `svc-201a` and `svc-201b` (Ubuntu Server LTS) on VLAN 2. Add the
   service addresses to each as secondary addresses, for example on `svc-201a`:

   ```yaml
   network:
     version: 2
     ethernets:
       ens18:
         addresses:
           - 10.200.0.42/27
           - 10.200.0.44/27
           - 10.200.0.45/27
           - 10.200.0.47/27
           - 10.200.0.49/27
           - fd00:db8:201::20a/120
           - fd00:db8:201::20c/120
           - fd00:db8:201::20d/120
           - fd00:db8:201::20f/120
           - fd00:db8:201::211/120
         routes:
           - { to: default, via: 10.200.0.33 }
   ```

   `svc-201b` carries `10.200.0.43`, `10.200.0.46`, `10.200.0.48`,
   `10.200.0.50`, and `10.200.0.51` the same way.
2. **Time (P5).** On both hosts install chrony and make each an authenticated
   server for the lab. In `/etc/chrony/chrony.conf` keep the upstream `pool`
   or `server` lines, then add:

   ```text
   allow 10.200.0.0/16
   allow fd00:db8:201::/112
   keyfile /etc/chrony/chrony.keys
   local stratum 10 orphan
   server 10.200.0.48 iburst
   ```

   That is the text for `svc-201a`. On `svc-201b` the last line names the
   other server, `server 10.200.0.47 iburst`. In `/etc/chrony/chrony.keys`
   add one key line, `1 SHA1 <SECRET>`, then restart `chrony`.

   The `local` line lets chrony serve the clock of its own machine when it
   reaches no upstream server. The lab needs that line. After the build
   adapters are removed, the two hosts have no way to the internet, unless
   the lab has an uplink to an external firewall that gives them internet
   access (the Lab Selector, sections 10 and 11). Without the line, the
   switches do not synchronize once the hosts have restarted. The `orphan`
   option and the `server` line keep the two hosts on one time: each polls
   the other, one serves its own clock, and the other follows it. The
   switches poll both servers, and two clocks that drift apart would leave
   them without a time they can trust. In Lab 202, with no upstream server,
   one host served its own clock at stratum 10 and the other followed it at
   stratum 11 (`chronyc tracking`), so a stratum of 10 on one host and 11 on
   the other is the expected state. That lab's `svc-201a` had
   `local stratum 11` instead of 10; it still worked, but use the line
   above on both hosts.

   The other Linux machines are clients. Ubuntu's `systemd-timesyncd` ships
   with the server `ntp.ubuntu.com`, which a lab machine can neither resolve
   nor reach once its build adapter is gone, so it never synchronizes, and
   `timedatectl timesync-status` shows `Server: n/a (ntp.ubuntu.com)` with
   `Packet count: 0`. Point `admin-201`, `ca-201`, `dhcp-201`, the static
   hosts, `attacker-201`, and the two peers at the lab servers with
   `/etc/systemd/timesyncd.conf.d/lab201.conf`:

   ```text
   [Time]
   NTP=10.200.0.47 10.200.0.48
   FallbackNTP=
   ```

   Then `systemctl restart systemd-timesyncd`. The chrony `allow` lines
   admit the plain SNTP queries of timesyncd. The build scripts write that
   file on every client machine and restart the service (`ntp_servers` in
   the manifest), so on a machine they built only the check remains. Check
   the running configuration, not a one-time query: on `admin-201`,
   `timedatectl timesync-status` names `10.200.0.47` or `10.200.0.48` as the
   server, with a stratum and a packet count above zero, and
   `timedatectl show -p NTPSynchronized` prints `NTPSynchronized=yes`.
3. **Syslog with TLS (P4).** Install `rsyslog` and `rsyslog-gnutls`. Issue a
   server certificate from `ca-201` (step 6) and add `/etc/rsyslog.d/10-lab201.conf`:

   ```text
   module(load="imtcp"
          StreamDriver.Name="gtls"
          StreamDriver.Mode="1"
          StreamDriver.Authmode="anon")
   global(DefaultNetstreamDriverCAFile="/etc/ssl/lab201/ca.pem"
          DefaultNetstreamDriverCertFile="/etc/ssl/lab201/server.pem"
          DefaultNetstreamDriverKeyFile="/etc/ssl/lab201/server.key")
   input(type="imtcp" port="6514")
   template(name="PerHost" type="string" string="/var/log/lab201/%HOSTNAME%.log")
   *.* ?PerHost
   ```

   Create `/var/log/lab201` (owner `syslog`, group `adm`, mode 750). rsyslog
   drops its privileges to the `syslog` user, so the key has to be readable
   by that user: `chown root:syslog /etc/ssl/lab201/server.key` and
   `chmod 640` on it. The two certificates stay world-readable. Ubuntu
   confines `rsyslogd` with AppArmor, and its profile allows neither
   `/etc/ssl/lab201/` nor `/var/log/lab201/`, so add both to the local
   override and reload the profile:

   ```bash
   sudo tee /etc/apparmor.d/local/usr.sbin.rsyslogd <<'EOF'
   /etc/ssl/lab201/ r,
   /etc/ssl/lab201/* r,
   /var/log/lab201/ rw,
   /var/log/lab201/** rw,
   EOF
   sudo apparmor_parser -r /etc/apparmor.d/usr.sbin.rsyslogd
   ```

   Check the configuration with `rsyslogd -N1`, restart `rsyslog`, and
   confirm the listener on port 6514 with `ss -lnt`. Without the override,
   `rsyslog` starts, the journal shows an AppArmor denial, and nothing
   listens on 6514.
4. **RADIUS (P1, P2).** Install `freeradius`. In
   `/etc/freeradius/3.0/clients.conf` add a client for each switch network, with
   a different `<SECRET>` per lab:

   ```text
   client switches-oob {
       ipaddr = 10.200.0.0/28
       secret = <SECRET>
       require_message_authenticator = yes
       limit_proxy_state = yes
   }
   client switches-mgmt {
       ipaddr = 10.200.0.80/28
       secret = <SECRET>
       require_message_authenticator = yes
       limit_proxy_state = yes
   }
   ```

   The last two lines of each block are the hardening against BlastRADIUS
   (CVE-2024-3596): the server drops an Access-Request without a
   Message-Authenticator attribute. `limit_proxy_state` exists only in
   recent FreeRADIUS 3.2 releases; if `freeradius -C` rejects it, remove that
   line and keep the other. In Lab 202 the blocks had neither
   line. FreeRADIUS logged a BlastRADIUS warning for the `localhost` client
   at every start, and when the first request from a switch arrived with a
   Message-Authenticator it set `require_message_authenticator = true` for
   `switches-mgmt` by itself and said so in the log. The switches send the
   attribute, so the setting costs nothing. Lab 202 did not exercise
   `limit_proxy_state`.

   Write the blocks over several lines as shown. FreeRADIUS 3.2 refuses the
   one-line form with semicolons (`Expected comma`). Add a test user at the
   top of `/etc/freeradius/3.0/mods-config/files/authorize`, for example
   `labtest Cleartext-Password := "<PASSWORD>"`. The labs use `labtest` as
   that user, and Lab 999.4 makes it the lab administrator. That is the file
   the `files` module reads on Ubuntu 24.04; `/etc/freeradius/3.0/users` is
   a separate file there that nothing reads. Check the configuration with
   `freeradius -C`, restart `freeradius`, and
   test it locally with `radtest labtest <PASSWORD> 127.0.0.1 0 testing123`
   (use the local `localhost` client's secret). Run the same configuration on
   `svc-201b` with its own secret.

   If the password of `labtest` is lost, `reset-labtest.sh` in
   `lab-scripts/common/tools/` of the Lab Selector's zip sets a new one. Run
   it on each service host as the admin user: it reads the password at a
   hidden prompt, keeps a backup of the `authorize` file, checks the new file
   with `freeradius -C`, restarts FreeRADIUS, and sends one `radtest`.

   FreeRADIUS does not log an accepted or rejected sign-in by default
   (`auth = no` in the `log` section of `/etc/freeradius/3.0/radiusd.conf`).
   Set `auth = yes` there, or capture the exchange with
   `sudo tcpdump -ni <NIC> udp port 1812`, when a lab needs to see it.
5. **Collectors and file server (P15, P16, P17), on `svc-201b`.** Install
   `openssh-server` and `tftpd-hpa`. In `/etc/default/tftpd-hpa` set
   `TFTP_DIRECTORY` and `TFTP_ADDRESS` (`10.200.0.51:69`), and
   `TFTP_OPTIONS="--secure --create"` so that a switch can upload a file that
   does not exist yet. With `--create`, the TFTP directory has to be writable
   by the `tftp` user: `chown tftp:tftp /srv/tftp` (mode 755). Lab 202 found
   it owned by `root:nogroup`, and every upload failed with
   `Error code 0: Permission denied` until the owner changed. Test it from
   `admin-201`, whose build installs the `tftp-hpa` client:
   `tftp 10.200.0.51 -c put <FILE>`. Read the output, not the exit code: the
   client exits with 0 even when the server refuses the file. The service
   hosts have no TFTP client.

   Create a backup user with an SFTP-only chroot. Ubuntu already has a system
   user `backup` with the home directory `/var/backups` and no login shell,
   so a `useradd -m backup` does nothing. Move it instead:
   `usermod -d /home/backup -s /usr/sbin/nologin backup`, then set its
   password with `chpasswd`. The chroot directory `/home/backup` must be
   owned by root with mode 755, because `sshd` refuses a chroot that anyone
   else can write, and the writable place is a subdirectory, `upload`, owned
   by `backup`. The build scripts create both directories on the service
   hosts (Chapters 09 to 14), so on a machine they built only the `usermod`,
   the password, and this file remain,
   `/etc/ssh/sshd_config.d/60-lab201-sftp.conf`:

   ```text
   Match User backup
       ChrootDirectory /home/backup
       ForceCommand internal-sftp
       PasswordAuthentication yes
       AllowTcpForwarding no
       X11Forwarding no
   ```

   Check it with `sshd -t` and reload `ssh`. Then install `nfdump` for
   NetFlow and IPFIX and run
   `nfcapd -b 10.200.0.50 -p 2055 -w /var/lib/lab201/nfcapd` as a service.
   The `nfdump` package starts a unit of its own, `nfdump.service`, an
   `nfcapd` on `0.0.0.0:2055`. Disable it first
   (`systemctl disable --now nfdump`), or the lab collector cannot bind its
   address. Run `sflowtool -4 -p 6343 -l` for sFlow the same way, with its
   output appended to `/var/log/lab201/sflow.log`. `sflowtool` has no
   bind-address option and listens on every address. `sflowtool` is not in the
   Ubuntu 24.04 or Debian 13 repositories, and the Red Hat family catalog has no
   package for it, so the build scripts compile it from the upstream source
   (release v6.11, `source_builds` in `flavors.json`) and record
   `source_built=sflowtool-v6.11` in `/etc/lab201-vm`. That needs internet access to
   GitHub from the build NIC. If the build fails, the line `source_build_failed=sflowtool`
   is written there instead.
6. **Certificates (P3), on `ca-201`.** Install a small CA with SCEP support (for
   example `step-ca`). `ca-201` has no internet access by design, and
   `step-cli` and `step-ca` are not in the Ubuntu repositories, so download
   their `.deb` files on a service host, copy them over with `scp`, and
   install them with `apt install ./step-cli_*.deb ./step-ca_*.deb`. Create
   the CA with `step ca init --deployment-type standalone` under
   `STEPPATH=/etc/step-ca`, owned by a system user `step`, with the CA
   password in a root-only file under `/etc/step-ca/secrets/`. The package
   ships no systemd unit, so write `/etc/systemd/system/step-ca.service`:

   ```text
   [Unit]
   Description=Lab 201 certificate authority (step-ca)
   After=network-online.target
   Wants=network-online.target

   [Service]
   User=step
   Group=step
   Environment=STEPPATH=/etc/step-ca
   ExecStart=/usr/bin/step-ca /etc/step-ca/config/ca.json --password-file /etc/step-ca/secrets/password.txt
   Restart=on-failure
   AmbientCapabilities=CAP_NET_BIND_SERVICE
   NoNewPrivileges=yes
   ProtectSystem=full
   ReadWritePaths=/etc/step-ca
   ProtectHome=yes

   [Install]
   WantedBy=multi-user.target
   ```

   `ProtectSystem=full` makes `/etc` read-only for the service, so the
   `ReadWritePaths=/etc/step-ca` line is needed, or the CA fails to open its
   database. Three more things about step-ca:

   - The default lifetime of a leaf certificate is 24 hours. Before issuing
     the server certificates, set `authority.claims` in `ca.json`
     (`maxTLSCertDuration` to `17520h` and `defaultTLSCertDuration` to
     `8760h`) and restart the service.
   - The SCEP provisioner needs an RSA decryption key, and the intermediate
     of a new CA is ECDSA. Make an RSA certificate with
     `step certificate create --kty RSA --size 2048 --profile leaf`, signed
     by the intermediate, and pass it to
     `step ca provisioner add <NAME> --type SCEP --challenge <SECRET>` with
     `--scep-decrypter-certificate-file` and `--scep-decrypter-key-file`.
   - `step ca certificate` writes the leaf and the intermediate together
     into `server.pem`, so verify the chain with
     `openssl verify -CAfile ca.pem -untrusted server.pem server.pem`. A
     plain `openssl verify` stops with `unable to get local issuer
     certificate`.

   Issue the two service certificates with the service addresses of each
   host as subject alternative names, and export the root certificate to
   `/etc/ssl/lab201/ca.pem` on every host that needs it. This CA is for the
   lab only.
7. **DHCP (P12), on `dhcp-201`.** Give the machine NICs on
   VLANs 2, 5, 6, and 8, with `10.200.0.53` on VLAN 2 and host number 2 on the
   others. Install `kea-dhcp4-server` and define one subnet per user VLAN. The
   pool is host numbers 3 to 9 of the segment, the router is the gateway of the
   segment, and the DNS server is `10.200.0.33`:

   | VLAN | Subnet | Pool | Router |
   | --- | --- | --- | --- |
   | 5 | `10.200.0.96/28` | `10.200.0.99` to `10.200.0.105` | `10.200.0.97` |
   | 6 | `10.200.0.112/28` | `10.200.0.115` to `10.200.0.121` | `10.200.0.113` |
   | 8 | `10.200.0.144/28` | `10.200.0.147` to `10.200.0.153` | `10.200.0.145` |

8. **SNMPv3 manager (P6), on `svc-201a`.** Install `snmp` (for `snmpwalk`) and
   `snmptrapd`. The user you create on the switch in Lab 999.4 is the one you
   query with, and the trap receiver needs the same user. Build the receiver
   now, but add its `createUser` lines after Lab 999.4 step 4, because they
   need the engine ID of each switch. Ubuntu runs
   `snmptrapd` as the user `Debian-snmp` from a hardened, socket-activated
   unit, which changes three things:

   - `/etc/snmp/snmptrapd.conf` must be readable by `Debian-snmp`
     (`chown Debian-snmp:Debian-snmp`, `chmod 600`). It holds one
     `createUser -e <ENGINE_ID> <USER> SHA-256 <SECRET> AES-256 <SECRET>`
     line for each switch, where `<ENGINE_ID>` is the engine ID of that
     switch (Lab 999.4 step 4 says where it comes from), and
     `authUser log,execute <USER> priv`. A trap from an engine ID that has
     no `createUser` line is dropped without a log line.
     `add-snmptrap-users.sh` in `lab-scripts/common/tools/` writes these
     lines: `./add-snmptrap-users.sh lab-snmp <ENGINE_ID_1> <ENGINE_ID_2>`,
     with the two passwords read at hidden prompts.
   - The bind address comes from the socket unit, not from `snmpTrapdAddr`.
     Write the drop-in `/etc/systemd/system/snmptrapd.socket.d/lab201.conf`:

     ```text
     [Socket]
     ListenDatagram=
     ListenDatagram=10.200.0.49:162
     ```

   - The unit cannot write under `/var/log`. Send the traps to syslog with
     a drop-in for the service, `/etc/systemd/system/snmptrapd.service.d/lab201.conf`,
     that replaces `ExecStart=` with `/usr/sbin/snmptrapd -Lsd -f`, and let
     rsyslog file them with
     `if $programname == 'snmptrapd' then /var/log/lab201/snmp/snmptrap.log`
     in `/etc/rsyslog.d/20-lab201-snmptrap.conf`. rsyslog runs as `syslog`,
     so make `/var/log/lab201/snmp` `syslog:adm` with mode 750; in Lab 202
     it was `root:root`, and no trap log appeared until the owner changed.

   Run `systemctl daemon-reload`, restart `snmptrapd.socket` and
   `snmptrapd.service`, and confirm the listener on `10.200.0.49:162` with
   `ss -lnu`. A local `snmptrap -v3 -e <ENGINE_ID> -u <USER> -l authPriv ...`
   with the engine ID of a `createUser` line writes one line to the log.
8a. **LDAP directory (P1), on `ldap-201`.** The second remote source of
   administrator accounts, beside RADIUS. Install `389-ds-base` and
   `ldap-utils` (the build does), generate the Directory Manager password
   into a root-only file, and create one instance with `dscreate from-file`:

   ```text
   [general]
   config_version = 2
   full_machine_name = ldap-201
   [slapd]
   instance_name = lab201
   root_password = <SECRET>
   port = 389
   secure_port = 636
   self_sign_cert = False
   [backend-userroot]
   suffix = dc=lab201,dc=lab
   create_suffix_entry = True
   ```

   On `ca-201`, issue a server certificate with `step ca certificate` for
   the subject alternative names `ldap-201`, `10.200.0.41`, and
   `fd00:db8:201::209`, and copy it with the root certificate to
   `ldap-201`. Import both and turn TLS on:

   ```bash
   sudo dsconf -D "cn=Directory Manager" -w <SECRET> ldap://localhost:389 security ca-certificate add --file ca.pem --name Lab201-CA
   sudo dsctl lab201 tls import-server-key-cert server.pem server.key
   sudo dsconf -D "cn=Directory Manager" -w <SECRET> ldap://localhost:389 security set --tls-protocol-min TLS1.2
   sudo dsconf -D "cn=Directory Manager" -w <SECRET> ldap://localhost:389 security enable
   sudo dsctl lab201 restart
   ```

   With `ldapadd`, add `ou=people`, `ou=groups`, and `ou=services` under the
   suffix, a test user `uid=ldaptest,ou=people` (`inetOrgPerson`), a group
   `cn=netadmins,ou=groups` (`groupOfNames`, with the test user as `member`),
   and a read-only bind account `uid=switchbind,ou=services` for the
   switches, each with its own `<SECRET>`. Give the bind account an ACI on
   the suffix that allows `read,search,compare` on every attribute, let a
   user write only its own `userPassword`, and refuse anonymous reads with
   `dsconf ... config replace nsslapd-allow-anonymous-access=rootdse`, then
   restart the instance. Test it from `ldap-201` itself, with the lab CA as
   `LDAPTLS_CACERT`:

   - `ldapsearch -x -H ldaps://10.200.0.41:636 -D uid=switchbind,ou=services,dc=lab201,dc=lab -w <SECRET> -b dc=lab201,dc=lab '(uid=ldaptest)' dn memberOf`
     returns the test user with `cn=netadmins` as its group.
   - `ldapwhoami -x -H ldaps://10.200.0.41:636 -D uid=ldaptest,ou=people,dc=lab201,dc=lab -w <SECRET>`
     prints the user's DN.
   - An anonymous `ldapsearch -x -H ldap://10.200.0.41:389 -b dc=lab201,dc=lab '(uid=ldaptest)'`
     is refused with result 48 (`inappropriateAuthentication`).

   If the passwords of `switchbind` and `ldaptest` are lost,
   `reset-ldap-passwords.sh <LDAP_ADDRESS>` in `lab-scripts/common/tools/`
   sets new ones on `ldap-201` (it reads them at hidden prompts) and runs the
   two bind tests above.

   The switch side, `config user ldap`, is in Lab 999.4 beside the RADIUS
   servers. `ldap-201` has no internet access, like `ca-201`.
9. **Snapshot every virtual machine.** The `baseline-201` snapshot that the
   build scripts take predates the service configuration of this lab, and
   Lab 999.6 retakes it only at the end of this chapter, so a return to the
   baseline in between would undo this lab. Shut the machines down and take a
   new baseline of each one with the script of your platform (Chapters 09
   to 14), with the preview first. On VMware Workstation:

   ```powershell
   .\Deploy-Lab201-Workstation.ps1 -Action Snapshot -WhatIf
   .\Deploy-Lab201-Workstation.ps1 -Action Snapshot
   ```

   Keep the default name. When `baseline-201` exists, the script names the
   new snapshot `baseline-201-2`, `-3`, and so on, and `-Action Restore`
   returns to the newest of them, so a normal restore keeps this lab's work.
   A snapshot with a name of its own is restored only when you name it with
   `-SnapshotName`. Start the machines again afterward.

**Expected result.** Each service answers locally, and `ss -lntu` shows the
listeners on the right addresses, with `10.200.0.41:389` and `10.200.0.41:636`
on `ldap-201`. Three checks prove the services across the
gateway before the switches join:

- **TFTP from `admin-201`.** `tftp 10.200.0.51 -m binary -c put <FILE>`,
  then `-c get` of the same file, and `cmp` shows the two files identical.
  An empty file on the server and `Transfer timed out` mean the helper of
  Lab 999.1 step 4 is missing on `gw-201`.
- **SFTP as `backup`.** A public key in
  `/home/backup/.ssh/authorized_keys` on `svc-201b` (owned by `backup`,
  mode 600, the directory mode 700) works inside the chroot. From
  `admin-201`, `sftp -o StrictHostKeyChecking=accept-new backup@10.200.0.51`
  (the option stores the host key on the first connection without a
  prompt) lands in `/` of the chroot, and
  `put <FILE> upload/` succeeds. `ssh backup@10.200.0.51` is refused with
  `This service allows sftp connections only`. The switches keep using the
  password.
- **A DHCP lease.** `attacker-201` needs no extra package. Add a VLAN 5
  sub-interface to its trunk NIC, ask once with BusyBox, and remove the
  interface again. Use the VLAN ID of segment 5 in your build: a build whose
  plan gives the segments other VLAN IDs (`LAB-VALUES.md`) needs that ID in
  `id 5`.

  ```bash
  sudo ip link add link nic1 name dhcptest5 type vlan id 5 && sudo ip link set dhcptest5 up
  printf '#!/bin/sh\n[ "$1" = bound ] && echo "ip=$ip router=$router dns=$dns server=$serverid"\n' | sudo tee /tmp/show-lease.sh >/dev/null
  sudo chmod +x /tmp/show-lease.sh
  sudo timeout 20 busybox udhcpc -i dhcptest5 -n -q -f -s /tmp/show-lease.sh
  sudo ip link del dhcptest5
  ```

  The lease is the first pool address, `10.200.0.99`, from `10.200.0.98`,
  with the router `10.200.0.97` and the DNS server `10.200.0.33`, and
  `/var/lib/kea/kea-leases4.csv` on `dhcp-201` has the row. The address is
  not configured on the interface, and the interface is gone afterward.

### Lab 999.3 — Baseline the switches

Goal: both switches have a hostname, the Advanced Features License, the
shared VLANs, a trunk, and a management SVI that `gw-201` can reach. Run this
on each switch, with the values for `sw-648f-1` shown (`sw-2048f-1` uses
host number 12: `10.200.0.92` and `fd00:db8:201::40c`).

**Read before you write.** A switch may come to the lab with a configuration,
and it may be shared with another lab or with other equipment. Before each
step, show the part of the configuration it changes (`show switch vlan`,
`show switch interface <PORT>`, `show system interface`,
`show router static`, `show log syslogd setting`, and so on). Confirm the
wiring early with `get switch lldp neighbors-summary`: it names the device
and port at the far end of each link, so you know which port is the trunk
and which links join the switches before you set a VLAN on them. On a shared
switch, add to the configuration and never overwrite it:

- take the next free entry of a table (a static route, an NTP server, a
  flow collector) and leave the entries that exist;
- take a free log server slot (`syslogd`, `syslogd2`, `syslogd3`) and leave
  the ones in use;
- give the lab's own objects names that do not clash (`lab-radius`,
  `lab-snmp`, an interface name): if the name exists, add a suffix;
- route only the lab supernet (`10.200.0.0/22` and `fd00:db8:201::/112`)
  through `gw-201` and do not add a second default route.

1. Connect to the console, then set the hostname and read the model. Set
   the time zone of the lab too, the same on every switch, so that log
   times compare. In Lab 202 the two switches had different zones, and
   their log lines were two hours apart although both clocks were right.
   Lab 202 did not run `set timezone`; `set timezone ?` lists the zones:

   ```text
   config system global
       set hostname sw-648f-1
       set timezone <TIMEZONE>
   end
   get system status
   ```

2. Add the license and check it:

   ```text
   execute license add <LICENSE_KEY>
   execute license status
   ```

3. Create the VLANs from the plan (P13). Repeat the block for 2, 3, 4, 5,
   6, 7, 8, 60, and 99:

   ```text
   config switch vlan
       edit 4
           set description SWITCH-MGMT
       next
       edit 99
           set description NATIVE-DEAD
       next
   end
   ```

4. Make the trunk to `gw-201`:

   ```text
   config switch interface
       edit <PORT_TRUNK>
           set native-vlan 99
           set allowed-vlans 2,3,4,5,6,7,8
       next
   end
   ```

   A switch that reaches `gw-201` through another switch needs the same
   VLANs on every link of that path, on both ends: the inter-switch links
   and the trunk of the other switch. Add them to the list each port has,
   and do not replace that list on a shared switch. In Lab 202 one switch
   reached the gateway only through two other switches, and the path worked
   once each link on it carried the lab VLANs.

5. Give the switch an in-band management address (P10) and a route to the
   gateway. The management SVI sits on the switch's `internal` interface,
   which carries a VLAN only when it is in its `allowed-vlans`, so add VLAN
   4 there first, after the VLANs it already allows:

   ```text
   config switch interface
       edit internal
           set allowed-vlans <EXISTING_VLANS>,4
       next
   end
   ```

   Then make the SVI. Allow SNMP on it from the start, because Lab 999.4
   queries the switch over this address, and limit management to SSH,
   ping, and SNMP:

   ```text
   config system interface
       edit mgmt-svi
           set vlanid 4
           set interface internal
           set ip 10.200.0.91 255.255.255.240
           set allowaccess ping ssh snmp
           config ipv6
               set ip6-address fd00:db8:201::40b/120
           end
       next
   end
   config router static
       edit 1
           set dst 0.0.0.0 0.0.0.0
           set gateway 10.200.0.81
       next
   end
   config router static6
       edit 1
           set dst ::/0
           set gateway fd00:db8:201::401
       next
   end
   ```

   Set `vlanid` before `interface`. On the 7.6.0 interim FIPS-CC build of
   Lab 202, `set interface internal` first printed a `command parse error` line; the
   SVI still came up on `internal`, and with `vlanid` first the line did
   not appear.

   On a switch that already has a default route (another lab's, for
   example), do not add a second one. Take the next free entry of
   `config router static` and `config router static6` and route only the
   lab supernet, `set dst 10.200.0.0 255.255.252.0` and
   `set dst fd00:db8:201::/112`, through the same gateways.

6. Address the out-of-band management port the same way
   (`10.200.0.11/28`, `fd00:db8:201::b/120`), reading its name from
   `get system interface physical`. If you reach the switch through that
   port already, on another management network, leave its address alone:
   a new address ends the session you are working in. Record the address
   it has in your lab notes and use it as the out-of-band address. Lab 202
   kept the existing management addresses of its switches this way.
7. Park the unused ports (`<PORT_UNUSED>`) in VLAN 60 and set them down.
   Park only a port that is down and has no configuration of its own: show
   each port before you change it. A port that is up, has a description, or
   carries VLANs other than the defaults belongs to someone, so leave it.
   Keep two lists in your lab notes: the parked ports, and the ports you
   reserve for the labs (test endpoints, routed links), which stay enabled.

**Expected result.** `execute ping 10.200.0.81` and `execute ping6
fd00:db8:201::401` succeed from the switch, and `admin-201` reaches
`10.200.0.91` over SSH.

### Lab 999.4 — Connect the switch to the services

Goal: authentication, logging, time, SNMPv3, flow export, and backup, each
proven.

Several secrets go into the switch in this lab, and each has to match one
on a server. Fill in where each one comes from before you start:

| Switch setting | Must match | Where it is set |
| --- | --- | --- |
| `config user radius`: `secret` and `secondary-secret` | The `secret` of the client blocks in `clients.conf` on `svc-201a` and on `svc-201b` | Lab 999.2 step 4 |
| `config user ldap`: `password` | The password of `uid=switchbind,ou=services` | Lab 999.2 step 8a |
| `config system ntp`: `key` of each server | The key of key ID 1 in `/etc/chrony/chrony.keys` | Lab 999.2 step 2 |
| `config system snmp user`: `auth-pwd` and `priv-pwd` | The two passwords of the `createUser` lines on `svc-201a` | Lab 999.2 step 8 |
| `config system admin`: `password` of the lab administrator | No server: the local fallback password | This lab, step 6 |
| `execute backup config sftp`: the password | The password of `backup` on `svc-201b` | Lab 999.2 step 5 |
| Sign-in as the lab administrator | The password of `labtest` in `authorize` | Lab 999.2 step 4 |

**FIPS-CC:** each `set secret`, `set password`, `set auth-pwd`, and
`set priv-pwd` line asks for the value again in Lab 202. Check `set key` the same way. A pasted block makes the
next pasted line the confirmation, and the line fails with
`Entries don't match`. Type each of those lines and its confirmation by
hand, and paste only the other lines. In Lab 202 the CLI at first rejected
the RADIUS secret confirmation even for typed values, and the secrets were
set in the web interface; later the same lines typed by hand worked. The
confirmation also prints the value in the terminal, so treat every value
typed this way as seen (Lab 999.6 step 1).

1. RADIUS and a group (P1, P2). Use the lab values from Lab 999.2. One
   entry holds both servers, the primary and the secondary, and each server
   needs its own secret line; an entry with a `secondary-server` and no
   `secondary-secret` cannot reach the second server:

   ```text
   config user radius
       edit radius-201
           set server 10.200.0.42
           set secret <SECRET>
           set secondary-server 10.200.0.43
           set secondary-secret <SECRET>
       next
   end
   config user group
       edit lab-radius
           set member radius-201
       next
   end
   diagnose test authserver radius radius-201 pap labtest <PASSWORD>
   ```

   The test prints whether the server accepted `labtest`. Lab 202 used this
   layout, one entry with both servers, on both switches.

   An LDAP server as the second remote source (P1), with the bind account
   and the lab CA of Lab 999.2 step 8a. Import the lab CA on the switch
   first. Paste the root certificate from `/etc/ssl/lab201/ca.pem` between
   the quotes, with its `BEGIN` and `END` lines:

   ```text
   config system certificate ca
       edit lab201-ca
           set ca "<PEM>"
       next
   end
   get system certificate ca lab201-ca
   ```

   **FIPS-CC:** the build has no CLI command to fetch a certificate by TFTP
   or SCP (`execute certificate ca` gives `command parse error`), so the
   pasted PEM is the way in. Then the server, with the settings in this
   order: `secure ldaps` before `ca-cert`, and `type regular` before
   `username` and `password`. On the 7.6.0 interim FIPS-CC build,
   `ca-cert` appears among the settings only once `secure` is `ldaps`, and
   `username` and `password` only once `type` is `regular`:

   ```text
   config user ldap
       edit ldap-201
           set server 10.200.0.41
           set port 636
           set secure ldaps
           set type regular
           set cnid uid
           set dn ou=people,dc=lab201,dc=lab
           set ca-cert lab201-ca
           set username uid=switchbind,ou=services,dc=lab201,dc=lab
           set password <SECRET>
       next
   end
   config user group
       edit lab-ldap
           set member ldap-201
       next
   end
   diagnose test authserver ldap ldap-201 ldaptest <PASSWORD>
   ```

   In Lab 202 the test succeeded on both switches and named the group
   `netadmins`.

2. Syslog to both log servers (P4). The switch opens the TLS session with a
   certificate of its own and checks the server against the lab CA of step
   1. Set the certificate and send from the management SVI:

   ```text
   config log syslogd setting
       set status enable
       set server 10.200.0.45
       set mode reliable
       set port 6514
       set enc-algorithm high
       set certificate Fortinet_Factory
       set source-ip 10.200.0.91
   end
   config log syslogd2 setting
       set status enable
       set server 10.200.0.46
       set mode reliable
       set port 6514
       set enc-algorithm high
       set certificate Fortinet_Factory
       set source-ip 10.200.0.91
   end
   diagnose log test
   ```

   `diagnose log test` writes a set of test events, so the log servers have
   something to receive at once. In Lab 202, on the 7.6.0 interim FIPS-CC
   build, the switch did not open TCP 6514 until `set certificate
   Fortinet_Factory` was there, and it rejected the server's certificate
   until the lab CA was imported. That build has three log server slots,
   `syslogd`, `syslogd2`, and `syslogd3`, and no `syslogd4`; on a shared
   switch, use the free ones. The log file on the server takes the switch's
   address as its name, `/var/log/lab201/10.200.0.91.log`, not its host
   name.

3. Authenticated NTP (P5). The block sets no key type: a server entry
   authenticates with SHA1 under NTPv4, its default, and with MD5 only when
   `set ntpv3 enable` turns it to NTPv3. SHA1 matches the key of Lab 999.2
   step 2, so leave `ntpv3` off. The key is the whole value from
   `chrony.keys`. On a shared switch, add entries 3 and 4 instead of
   overwriting 1 and 2:

   ```text
   config system ntp
       set ntpsync enable
       set authentication enable
       config ntpserver
           edit 1
               set server 10.200.0.47
               set authentication enable
               set key-id 1
               set key <SECRET>
           next
           edit 2
               set server 10.200.0.48
               set authentication enable
               set key-id 1
               set key <SECRET>
           next
       end
   end
   diagnose sys ntp status
   ```

   `diagnose sys ntp status` shows `synchronized: yes` and one server
   marked `selected`. It takes about two minutes after a key change before
   a server is selected, so wait before you change the key again. A server
   that stays `no data` while `reachable` has a wrong key. `chronyc
   clients` on the server lists the switch either way, so it does not
   prove authentication.

4. SNMP on the switch, then an SNMPv3 user (P6). SNMP is off for the whole
   switch until `config system snmp sysinfo` turns it on, and a user alone
   does not answer. Set the system description, contact, and location
   there too, because a manager reads them as `sysDescr`, `sysContact`, and
   `sysLocation`:

   ```text
   config system snmp sysinfo
       set status enable
       set description <DESCRIPTION>
       set contact-info <CONTACT>
       set location <LOCATION>
   end
   config system snmp user
       edit lab-snmp
           set security-level auth-priv
           set auth-proto sha256
           set auth-pwd <SECRET>
           set priv-proto aes256
           set priv-pwd <SECRET>
           set queries enable
           set notify-hosts 10.200.0.49
       next
   end
   ```

   The trap receiver on `svc-201a` (Lab 999.2 step 8) accepts an SNMPv3 trap
   only from an engine ID it has a `createUser -e` line for, so each switch
   needs a line of its own. With SNMP enabled, `get system snmp sysinfo`
   shows the engine ID of the switch (`engine-id`): `0x8000304404`
   followed by the serial number of the switch in hexadecimal ASCII. Before
   SNMP is enabled the field is empty. Put that value in the `createUser -e`
   line of that switch on `svc-201a` (Lab 999.2 step 8, or
   `add-snmptrap-users.sh`). A trap from an unknown engine ID is dropped
   without a log line, so a missing trap points here first. Send a test trap
   from the switch with `diagnose snmp trap send`, and look for it in
   `/var/log/lab201/snmp/snmptrap.log`.

5. Flow export (P17). The collector `flow-201` runs `nfcapd` on port 2055
   (Lab 999.2 step 5), so the IPFIX collector uses that port. On a shared
   switch, take the next free collector entry:

   ```text
   config system sflow
       config collectors
           edit 1
               set ip 10.200.0.50
           next
       end
   end
   config system flow-export
       set format ipfix
       config collectors
           edit 1
               set ip 10.200.0.50
               set port 2055
               set transport udp
           next
       end
   end
   ```

   Both sFlow and flow export see only the traffic of ports with packet
   sampling on, and no port has it by default. Turn it on for each port
   whose traffic you want, for example the trunk:

   ```text
   config switch interface
       edit <PORT_TRUNK>
           set packet-sampler enabled
           set packet-sample-rate 512
           set sflow-counter-interval 10
       next
   end
   ```

   sFlow counter samples then arrive about every `sflow-counter-interval`
   seconds. Flow export is slower: a flow is exported only when it expires
   (`timeout-udp` 300 seconds, `timeout-tcp` 3600 seconds in
   `get system flow-export`), and the templates go out every 5 minutes
   (`template-export-period`). At 1 packet in 512, a quiet lab yields few
   flows; use a lower rate for the test if you need more. Check the switch
   side without a collector with `get system flow-export-data statistics`
   (flows exported, records and packets sent, send errors) and
   `get system flow-export-data flows`.

6. Point a lab administrator at the group (P2). The labs use `labtest`, the
   RADIUS test user of Lab 999.2 step 4. Keep the local `admin` account for
   recovery:

   ```text
   config system admin
       edit labtest
           set accprofile super_admin
           set remote-auth enable
           set remote-group lab-radius
       next
   end
   ```

   Then type `set password <PASSWORD>` and its confirmation by hand before
   `next`. **FIPS-CC:** the build refuses an administrator without a local
   password even with `remote-auth enable`: `next` prints
   `password must be set` and discards the entry. The local password is a
   fallback when no RADIUS server answers. Make it differ from the RADIUS
   password of `labtest`, or a successful sign-in does not show which of
   the two was checked.

7. Prove each one:
   - Log in over SSH as `labtest` with the RADIUS password, and confirm the
     Access-Request and the Access-Accept on `svc-201a`, in the FreeRADIUS
     log with `auth = yes` or in a capture of UDP 1812 (Lab 999.2 step 4).
   - `diagnose sys ntp status` on the switch: one server `selected`.
   - From `svc-201a`: `snmpwalk -v3 -l authPriv -u lab-snmp -a SHA-256 -A <SECRET> -x AES-256 -X <SECRET> 10.200.0.91 1.3.6.1.2.1.1`.
   - `diagnose snmp trap send`, and the trap in
     `/var/log/lab201/snmp/snmptrap.log` on `svc-201a`.
   - Confirm a configuration-change log line in
     `/var/log/lab201/10.200.0.91.log` on both log servers.
   - sFlow samples from the switch with `sflowtool`, and the IPFIX counters
     of `get system flow-export-data statistics`.
   - `execute backup config sftp upload/<FILE> 10.200.0.51 backup
     <PASSWORD>`, and confirm the file in `/home/backup/upload/` on
     `files-201`. The chroot lets `backup` write only under `upload/`, so
     the file name needs that folder. The switch takes the password only as
     the last argument, so it shows in the terminal: treat it as seen (Lab
     999.6 step 1). If a backup stays at 0 bytes, run it again; in Lab 202
     one first try stalled and the second worked (an MTU problem is
     suspected, see the troubleshooting table).

**Expected result.** All the checks pass on `sw-648f-1` and again on
`sw-2048f-1`. If the AES-256 SNMP query fails, check which privacy protocol
the manager supports and note it for the SNMP requirement lab. In Lab 202
everything passed on both switches except IPFIX: the packets reached
`nfcapd` and the switch reported no send errors, but `nfdump` stored no
flows (the records showed protocol 0). Treat IPFIX as unproven until a lab
shows stored flows.

### Lab 999.5 — Build the routed links and the peers

Goal: L1 to L5 up, with each peer reachable by its loopback.

1. Create VLANs 2001 to 2005 and add them to the correct ports (`<PORT_L1>` and
   so on), tagged on both ends of each link.
2. Address each link on the switch end with a Layer 3 interface, for example L1
   on `sw-648f-1`:

   ```text
   config system interface
       edit l1
           set interface internal
           set vlanid 2001
           set ip 10.200.0.160 255.255.255.254
           config ipv6
               set ip6-address fd00:db8:201::900/127
               set ip6-allowaccess ping
           end
       next
   end
   ```

   and give `sw-2048f-1` the other end of L5 (`10.200.0.169/31`,
   `fd00:db8:201::909/127`). Without `ip6-allowaccess ping` the switch end
   does not answer an IPv6 ping; in Lab 202 the links answered over IPv6
   only after it was set on every link interface. On a shared switch, check
   with `show system interface` that no other switch already holds a link
   address (a leftover from an earlier build, for example): Lab 202 found
   such leftovers, and IPv6 duplicate address detection failed on the new
   interfaces until they were removed. After you add an IPv6 address, wait a
   few seconds for duplicate address detection to finish before you ping.
3. Build `rtr-peer-1` and `rtr-peer-2` as small FRR virtual machines (or
   FortiGate-VMs). Give each its link addresses, its loopback
   (`10.200.0.221/32` and `fd00:db8:201::e0d/128` for peer 1;
   `10.200.0.222/32` and `fd00:db8:201::e0e/128` for peer 2), and the stub
   prefixes `10.200.1.0/24` (peer 1) and `10.200.2.0/24` (peer 2).
4. Verify reachability only: `execute ping 10.200.0.161` from `sw-648f-1`, and
   the same for every link. Do not enable a routing protocol in this lab. Each
   routing lab turns on the protocol it tests and the keys it uses.

**Expected result.** Every link end answers a ping over IPv4 and IPv6.

### Lab 999.6 — Take the baseline and reset to it

Goal: a saved state that every lab starts from.

1. First replace every secret that appeared in a terminal during the build
   (the FIPS-CC confirmations of Lab 999.4, the SFTP password, a value
   pasted on a command line), on the switch and on the server it matches,
   so that the baseline holds no value anyone has seen. Then, on each
   switch, save the configuration on the flash and off the switch, with one
   file per switch:

   ```text
   execute backup config flash baseline-201
   execute backup config sftp upload/baseline-201-sw-648f-1.conf 10.200.0.51 backup <PASSWORD>
   ```

   The file name is `baseline-<LAB>-<SWITCH>.conf`, so the files of the two
   switches, and of two labs, never overwrite each other.

2. Snapshot every virtual machine with the script of your platform, as in
   Lab 999.2 step 9. The snapshot is `baseline-201`, or the next free
   `baseline-201-<N>`.
3. To reset between labs, restore the virtual machine snapshots and reload the
   baseline configuration from `files-201`. Use the commands in the FortiSwitchOS
   CLI Reference (`execute restore config`) and confirm the result with
   `show full-configuration`.
4. Create `evidence/` on `admin-201` and add a text file named `lab-notes.md`
   with the model, serial number, FortiSwitchOS version, ports, and the
   `<SECRET>` handling you used (where they are stored, not their values).

**Expected result.** After a reset, Labs 999.1 to 999.5 checks pass without any
edit.

### Cleanup

Delete the lab's `<SECRET>` values from every host when you finish a run of
labs, remove masquerading from `gw-201`, and, if you leave the lab idle,
shut the virtual machines down. The switches keep the baseline configuration.

## Lab Verification

Complete this sign-off once Labs 999.1 to 999.6 have been run end to end,
including the validation table. Until then, the labs are unverified, and the
commands in this chapter have been checked against the CLI Reference text but
not run.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter defines the lab every requirement lab in this volume runs in. The
address plan gives each segment the smallest IPv4 block that holds it, from the
start of `10.200.0.0/16`, and splits `fd00:db8:201::/112` into /120 segments
with the segment numbers, which are the VLAN IDs.
Two switches, a gateway, two service hosts, a CA, a DHCP server, an admin
workstation, and two routing peers satisfy prerequisites P1 to P17, and a
baseline snapshot lets each lab start from a known state.

- [ ] Can find the segment and the VLAN of an address in the Segments table.
- [ ] Can say why the IPv6 block uses static addresses and not SLAAC.
- [ ] Can map each prerequisite P1 to P17 to a host.
- [ ] Has built the gateway, the service hosts, and both switch baselines.
- [ ] Has proven RADIUS, syslog, NTP, SNMPv3, flow export, and backup from each
      switch.
- [ ] Can reset the lab to the baseline and keep evidence for each run.

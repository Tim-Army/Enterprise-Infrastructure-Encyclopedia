# Chapter 999: CCNA Lab Infrastructure

## Learning Objectives

- Build the CCNA lab of this volume on one of four platforms: Cisco Modeling Labs (CML),
  GNS3, EVE-NG or containerlab with your own images, or Cisco Packet Tracer.
- Explain why the core topology has five network devices and three helper nodes.
- Address the lab from its plan, and connect it to the shared lab of Volume CCI where the
  platform allows it.
- Take a baseline of the lab and reset to it between labs.
- Record what your platform cannot do, so that a lab that depends on it is marked and not
  faked.
- Add the optional r3 variant and the AS numbers that the ENCOR labs of Chapters 15 to 20
  and the ENARSI labs of Chapter 21 use.

## Theory and Architecture

### What this chapter is for

This volume holds labs for the Cisco CCNA exam, 200-301 v2.0, in Chapters 10 to 14, one
chapter for each of the five domains of its exam topics. Read this chapter first, because
every lab starts from the state it builds: the topology, its addresses, and its baseline.

The ENCOR labs of Chapters 15 to 20, one chapter for each domain of the 350-401 ENCOR v1.2
exam topics, run on the same lab. *The ENCOR additions* below says what they add.

The exam topics come from Cisco's *Implementing and Administering Cisco Solutions (200-301
CCNA) v2.0* exam topics document. The [README](../README.md) of this volume records the
change of version: the last day to test on version 1.1 is 2 February 2027, and version 2.0
is first testable on 3 February 2027. Check both dates on Cisco's exam page before you plan
a test. The labs follow version 2.0 only.

### The four platforms

| Platform | What it is | Images | Limits that shape the labs |
| --- | --- | --- | --- |
| Cisco Modeling Labs (CML) 2.11 | A Cisco network emulator, run as a VM or on bare metal, with a web GUI and a REST API | Included. CML-Free has IOL, IOL-L2, ASAv, Ubuntu, Alpine, and Desktop nodes. A Catalyst 9800-CL controller is on the supplemental image ISO. Cisco's pages disagree on access point and wireless client images (see *The wireless topology*) | CML-Free runs 5 network devices and 5 auxiliary nodes at once. External connectors and unmanaged switches count toward neither. The CML-Free page counts an access point as a network device and a wireless client as an auxiliary node |
| GNS3 with the GNS3 VM | An open-source emulator with a desktop GUI and a server API | None included: you supply the images under your own license | The memory of the host |
| EVE-NG or containerlab | Emulators that run the same kinds of images; containerlab builds a lab from a YAML file | None included: you supply them | The memory of the host |
| Cisco Packet Tracer | A network simulator from the Cisco Networking Academy, free with an account | Built in | A simulator with its own command set, which cannot connect to the shared lab |

The facts about CML come from Cisco's CML-Free page and the CML release notes, checked on
8 December 2026. Everything else this chapter says about a platform, including the GNS3,
EVE-NG, containerlab, and Packet Tracer device names, the reset methods of Lab 999.4, and
which images route, was **not** checked against vendor documentation. So each lab names
the features it needs, and its evidence records what your platform did. A lab that your
platform cannot run is recorded as not run on that platform, with the reason.

### The core topology

The core topology fits CML-Free: five network devices and three of the five auxiliary nodes.
The same topology is built on the other platforms, so a lab reads the same everywhere.
Interface names are those of IOL; the interface map of Lab 999.2 translates them for other
images.

| Node | Role | CML | GNS3, EVE-NG, containerlab | Packet Tracer |
| --- | --- | --- | --- | --- |
| r1 | Edge router: uplink, PAT for the user VLANs, OSPF | IOL-XE | An IOS XE image: IOL-XE or Cat8000v | ISR4331 |
| r2 | Second router: OSPF, DHCP server | IOL-XE | An IOS XE image: IOL-XE or Cat8000v | ISR4331 |
| sw1 | Distribution switch: SVIs, HSRP, VRRP, OSPF | IOL-L2-XE | An IOS XE Layer 2 image (IOL-L2) or IOSvL2 | 3650-24PS |
| sw2 | Distribution switch: SVIs, HSRP, VRRP, OSPF | IOL-L2-XE | An IOS XE Layer 2 image (IOL-L2) or IOSvL2 | 3650-24PS |
| sw3 | Access switch: edge ports, port security, Layer 2 security | IOL-L2-XE | An IOS XE Layer 2 image (IOL-L2) or IOSvL2 | 2960-24TT |
| pc1 | Linux client on VLAN 10 | Desktop | A Linux VM or container | PC |
| pc2 | Linux client on VLAN 20 | Alpine | A Linux VM or container | PC |
| sw4 | Second access switch, in the east-west variant only | IOL-L2-XE | An IOS XE Layer 2 image (IOL-L2) or IOSvL2 | 2960-24TT |
| pc3 | Linux client on VLAN 10 behind sw4, in the east-west variant only | Alpine | A Linux VM or container | PC |
| r3 | External BGP peer in AS 65003 (ENCOR) and the EIGRP side of the redistribution labs (ENARSI), in the r3 variant only | IOL-XE | An IOS XE image: IOL-XE or Cat8000v | ISR4331 |
| srv3 | DNS server (BIND) on VLAN 30 | Ubuntu | A Linux VM or container | Server (DNS service) |
| ext | Bridge to the Admin segment of the shared lab | External connector | Cloud node (GNS3, EVE-NG); a host bridge (containerlab) | None |

Objective 4.3 names NAT/PAT on IOS XE routers, so the routers run IOS XE. An IOL image that
you supply may be an older classic IOS build: check `show version`. The labs do not use
IOSv for routers.

On containerlab, the routers are kind `cisco_iol`, the switches kind `cisco_iol` with
`type: L2`, and a Cat8000v kind `cisco_c8000v`. IOSvL2 has no containerlab kind of its own,
so use IOL-L2 there. The documentation of the kind `cisco_iol` says that containerlab keeps
`Ethernet0/0` for management unless the node sets `mgmt-intf`. This topology uses `e0/0` on every
device, so set `mgmt-intf: Ethernet3/3` on every IOL node; no lab uses that port. The key needs
containerlab 0.80.0 or later, and an IOL image built with vrnetlab of September 13, 2026
(pull request 526) or later. The other kinds were not checked against the documentation.

### What the switch images must do

sw1 and sw2 route: they hold the SVIs, OSPF, HSRP, and VRRP labs. Whether a Layer 2 image
routes, and which of these it supports, was not checked for any platform. Lab 999.2 has you
test `ip routing`, `ipv6 unicast-routing`, `router ospf`, `router ospfv3`, `standby`, and
`vrrp` on a switch node and record the result. If the switch image lacks VRRP, the VRRP lab
runs on r1 and r2 on the transit VLAN instead; if it cannot route at all, record that the
SVI, FHRP, and switch OSPF labs are not run on that platform.

#### Links

| Link | End A | End B | Baseline |
| --- | --- | --- | --- |
| Uplink | r1 `e0/0` | ext | Routed, `10.200.0.76/28` |
| Router link | r1 `e0/1` | r2 `e0/1` | Up, no address (the routing labs add `172.16.0.0/30`) |
| r1 to sw1 | r1 `e0/2` | sw1 `e0/0` | Trunk on sw1; r1 has subinterface `e0/2.99` (the routing labs add `e0/2.100`) |
| r2 to sw2 | r2 `e0/2` | sw2 `e0/0` | Trunk on sw2; r2 has subinterface `e0/2.99` (the routing labs add `e0/2.100`) |
| sw1 to sw2, link 1 | sw1 `e0/1` | sw2 `e0/1` | 802.1Q trunk |
| sw1 to sw2, link 2 | sw1 `e0/2` | sw2 `e0/2` | Cabled and shut down on both ends, so that spanning tree has one link between the two switches to reason about until Lab 11.1 bundles both links with LACP |
| sw1 to sw3 | sw1 `e0/3` | sw3 `e0/0` | 802.1Q trunk |
| sw2 to sw3 | sw2 `e0/3` | sw3 `e0/1` | 802.1Q trunk |
| srv3 | srv3 | sw1 `e1/0` | Access port, VLAN 30 |
| srv3 internet | srv3, second interface | A NAT connector or node | Address by DHCP; used only to install BIND (Lab 999.3) |
| pc1 | pc1 | sw3 `e0/2` | Access port, VLAN 10 |
| pc2 | pc2 | sw3 `e0/3` | Access port, VLAN 20 |
| sw1 to sw4 | sw1 `e1/1` | sw4 `e0/0` | 802.1Q trunk (east-west variant) |
| sw2 to sw4 | sw2 `e1/0` | sw4 `e0/1` | 802.1Q trunk (east-west variant) |
| sw3 to sw4 | sw3 `e1/0` | sw4 `e1/0` | 802.1Q trunk (east-west variant, with the direct link only) |
| pc3 | pc3 | sw4 `e0/2` | Access port, VLAN 10 (east-west variant) |
| r1 to r3 | r1 `e0/3` | r3 `e0/1` | Up, no address (r3 variant; the ENCOR and ENARSI labs add `172.16.0.4/30`) |
| r2 to r3 | r2 `e0/3` | r3 `e0/2` | Up, no address (r3 variant; the ENCOR and ENARSI labs add `172.16.0.8/30`) |

The trunks between switches, and the switch end of each router link, allow VLANs 10, 20,
30, 99, 100, and 999, with native VLAN 999. The routers have no native-VLAN subinterface, so
a switch may log a CDP native VLAN mismatch on the router link; that log is expected.

sw1 needs a fifth port, `e1/0`, which is in the second slot of an IOL node. Give each switch
node at least eight interfaces (two slots) in its settings when you add it, before it first
starts.

#### The wireless topology

Wireless needs a controller, an access point, and a wireless client, `wc1`. The wireless
labs use a second topology: r1, sw1, sw3, the controller, one access point, and `wc1`,
with pc1 and srv3. r2, sw2, and pc2 are stopped, and Lab 10.5 recables sw1 `e0/2` and sw3
`e0/3`, so on CML-Free the network devices stay at five.

Cisco's pages disagree about CML. The CML-Free page and the CML 2.11 release notes name
wireless access points and wireless clients among the node kinds that the limits count. The
Catalyst 9800-CL page says that CML offers no images for access points or wireless
clients, and that the 9800-CL, which is on the supplemental image ISO, manages *physical*
access points through a bridged external connector. Check the node list of your release:

- **Packet Tracer** has a wireless controller, lightweight access points, and laptops with a
  wireless module, and is the first choice for the wireless labs.
- **CML** with access point and wireless client nodes: build the topology with them.
- **CML** without them: the 9800-CL with a physical access point and a physical client on the
  bridged network, if you have them. A physical access point is not a CML node; it takes
  ap-003 (`10.200.0.77`) from the address plan (Lab 10.5).
- **Otherwise**, including GNS3, EVE-NG, and containerlab: the wireless labs are paper labs,
  and the lab records that. This volume supplies no captured outputs: read the sample outputs
  in Cisco's configuration guides for the 9800 and for AireOS controllers.

The wireless topology has no baseline of its own: Lab 10.5 builds it from the baseline.

#### The east-west variant

The east-west variant adds a second access switch, sw4, with a client, pc3, on VLAN 10, so
that traffic between two access switches can be seen: pc1 on sw3 and pc3 on sw4 are in the
same VLAN on different switches. sw4 uplinks to sw1 and sw2, as sw3 does, so east-west
traffic goes through the distribution layer. With the **direct link**, a trunk from sw3
`e1/0` to sw4 `e1/0` also joins the two access switches, so east-west traffic can skip the
distribution layer, and spanning tree blocks one port of the new loop.

The variant is optional. Choose it, with or without the direct link, when you build the
baseline (Lab 999.3), and keep that choice for the whole run: the baseline then includes sw4
and pc3. It makes six network devices, one more than CML-Free runs, so on CML-Free stop r2
while a lab uses sw4, and run only labs that do not need r2; on a paid CML tier, GNS3,
EVE-NG, containerlab, or Packet Tracer, the limit does not apply. A lab that uses the
variant says so in its Uses line. Without it, sw1 `e1/1`, sw2 `e1/0`, and sw3 `e1/0` stay
unused.

#### The ENCOR additions

The ENCOR labs of Chapters 15 to 20 start from the same baseline. They add two things.

- **AS numbers.** The eBGP labs put r1 in AS 65001 and r2 in AS 65002, peering over the
  router link, `172.16.0.0/30`, which the routing labs address. ENCOR asks for eBGP between
  directly connected neighbors only (objective 3.2.c), so two routers are enough.
- **The r3 variant.** r3 is an optional third router in AS 65003, cabled to the unused
  `e0/3` ports of r1 and r2. With it, r1 and r2 each learn a prefix of r3 over two paths,
  so the best-path labs have a real choice to make. Choose it when you build the baseline
  (Lab 999.3), as you would the east-west variant. It makes six network devices, one more
  than CML-Free runs, so on CML-Free stop a switch that the lab does not name in its Uses
  line; the BGP labs and the redistribution labs of Chapter 21 use no switch. A lab that
  uses r3 says so in its Uses line. Without the variant, r1 `e0/3` and r2 `e0/3` stay
  unused. The Lab Selector writes a topology file of the r3 variant for each emulator (see
  *Scripted builds*). Take the baseline of the r3 variant as a file or snapshot of its own
  (step 7 of Lab 999.3), and restore that
  one in Lab 999.4.

Some ENCOR objectives need features an IOL image may lack: NETCONF and RESTCONF (objective
4.6), ERSPAN (4.3), Flexible NetFlow (4.2), IP SLA (4.4), CoPP (5.2.b), and EEM (6.6).
Which of them IOL-XE supports was not checked. Lab 999.2 has you test them on a router node
and record the result. A few other features are tested in the lab that uses them, as its
chapter's Shared prerequisites say: MQC queuing (Lab 15.5), IKEv2 and IPsec (Lab 16.3),
and EIGRP named mode, VRRPv3, distributed multicast routing, and policy-based routing
(Chapter 17). A lab that needs a missing feature names Cat8000v for r1 as the
alternative, which runs them all but needs more memory, or records the lab as not run on
that platform.

### Topology

```text
            Admin segment of the shared lab (VLAN 3, 10.200.0.64/28)
                                  |
                                 ext
                                  | e0/0  10.200.0.76
                                 r1 e0/1 ----------- e0/1 r2
                                  | e0/2                  | e0/2
                                  | trunk                 | trunk
                                  | e0/0                  | e0/0
                    srv3 -- e1/0 sw1 e0/1 ======== e0/1 sw2
                                     e0/2 -------- e0/2      (shut in the baseline)
                                  | e0/3                  | e0/3
                                  |        trunks         |
                                  | e0/0                  | e0/1
                                  +---------- sw3 --------+
                                        e0/2 /   \ e0/3
                                          pc1     pc2
```

### Address plan

The internal addresses come from `172.16.0.0/16` and `fd00:db8:3::/48`, which the shared
lab does not use. The VLAN number is the third octet of IPv4 and is written with the same
digits as the fourth group of IPv6 (VLAN 100 is `fd00:db8:3:100::/64`, a hexadecimal 100).

| VLAN or link | Name | IPv4 | IPv6 | Gateway |
| --- | --- | --- | --- | --- |
| 10 | Users | `172.16.10.0/24` | `fd00:db8:3:10::/64` | `172.16.10.1` (HSRP; sw1 active) |
| 20 | Voice-IoT | `172.16.20.0/24` | `fd00:db8:3:20::/64` | `172.16.20.1` (HSRP; sw2 active) |
| 30 | Servers | `172.16.30.0/24` | `fd00:db8:3:30::/64` | `172.16.30.1` (VRRP; sw1 master) |
| 99 | Mgmt | `172.16.99.0/24` | `fd00:db8:3:99::/64` | `172.16.99.1` (r1) |
| 100 | Transit (OSPF broadcast segment, DR/BDR) | `172.16.100.0/24` | `fd00:db8:3:100::/64` | none |
| 999 | Native-Unused | none | none | none |
| r1–r2 | Point-to-point link | `172.16.0.0/30` | `fd00:db8:3:1::/64` | none |
| r1 loopback | Router ID | `172.16.255.1/32` | `fd00:db8:3:ff::1/128` | none |
| r2 loopback | Router ID | `172.16.255.2/32` | `fd00:db8:3:ff::2/128` | none |
| r1–r3 | Point-to-point link (r3 variant) | `172.16.0.4/30` | `fd00:db8:3:2::/64` | none |
| r2–r3 | Point-to-point link (r3 variant) | `172.16.0.8/30` | `fd00:db8:3:3::/64` | none |
| r3 loopback | Router ID (r3 variant) | `172.16.255.3/32` | `fd00:db8:3:ff::3/128` | none |

The address of each device in each VLAN:

| Device | VLAN 99 (baseline) | VLAN 100 (routing labs) | VLANs 10, 20, 30 (switching labs) |
| --- | --- | --- | --- |
| r1 | `172.16.99.1` | `172.16.100.1` | none |
| r2 | `172.16.99.2` | `172.16.100.2` | none |
| sw1 | `172.16.99.11` | `172.16.100.11` | `.2` |
| sw2 | `172.16.99.12` | `172.16.100.12` | `.3` |
| sw3 | `172.16.99.13` | none | none |
| sw4 (east-west variant) | `172.16.99.14` | none | none |
| srv3 | none | none | `172.16.30.10` |

r2 serves DHCP from host numbers 100 to 199: for VLAN 10 from Lab 10.7, and for VLAN 20
in the routing labs (Chapter 12). Only the wireless lab (Lab 10.5) uses temporary pools on
r1. In the DHCP lab (Lab 10.7), r1 relays to r2 over the router link; once the routing labs
add VLAN 100, sw1 and sw2 relay from their SVIs to `172.16.100.2`. The switching labs
(Chapter 11) give the clients static addresses.
The Rapid PVST+ roots (Lab 11.5): sw1 is the primary root of VLANs 10, 30, 99, 100, and 999
and the secondary of VLAN 20; sw2 the reverse.

Three addresses are added on the Admin segment of the shared lab, `10.200.0.64/28` (segment
3). Its host numbers are 1 to 14 (`10.200.0.65` to `10.200.0.78`). gw-201 has host number 1
and admin-201 host number 10. Packet Tracer uses none of them.

| Host | Role | From | IPv4 | IPv6 |
| --- | --- | --- | --- | --- |
| emu-003 | Emulator server: the CML, GNS3, or EVE-NG VM, or the containerlab host | This volume | `10.200.0.75` | `fd00:db8:201::30b` |
| r1-003 | Uplink of r1 through the external connector | This volume | `10.200.0.76` | `fd00:db8:201::30c` |
| ap-003 | A physical access point for the wireless labs on CML, Lab 10.5 (optional) | This volume | `10.200.0.77` | `fd00:db8:201::30d` |
| gw-201 | Default gateway of the Admin segment | Volume CCI | `10.200.0.65` | See Volume CCI |
| radius-201a | RADIUS server 1 | Volume CCI | `10.200.0.42` | `fd00:db8:201::20a` |
| tacacs-201 | TACACS+ server | Volume CCI | `10.200.0.44` | `fd00:db8:201::20c` |
| syslog-201a | Central syslog 1 | Volume CCI | `10.200.0.45` | `fd00:db8:201::20d` |
| ntp-201a | NTP server 1 | Volume CCI | `10.200.0.47` | `fd00:db8:201::20f` |
| nms-201 | SNMPv3 manager | Volume CCI | `10.200.0.49` | `fd00:db8:201::211` |
| files-201 | SFTP server | Volume CCI | `10.200.0.51` | `fd00:db8:201::213` |
| admin-201 | Administrator workstation, and the Ansible control host | Volume CCI | `10.200.0.74` | `fd00:db8:201::30a` |

### How the CCNA lab reaches the shared lab

Ansible, SNMP polling, and SSH file transfer start on a shared-lab host and connect to a
CCNA device, so the shared lab must route to the CCNA lab, not only accept traffic from it.
Lab 999.1 adds a route to `172.16.0.0/16` through `10.200.0.76` on gw-201 and on admin-201,
and r1 routes the management VLAN, `172.16.99.0/24`, without translation. The reused servers
accept `172.16.99.0/24` and `10.200.0.76` as clients.

PAT, from the NAT lab (Lab 13.3), translates only the user VLANs 10, 20, and 30 to
`10.200.0.76`. In the baseline the switches reach the shared lab through r1 by their VLAN 99
addresses; r2, sw2, and sw3 reach r1 only on VLAN 99 until the routing labs add OSPF.

IPv6 stays inside the CCNA lab. The plan reserves `fd00:db8:201::30c` for r1's uplink, which
Lab 999.3 sets; the shared lab has no IPv6 route to the CCNA lab.

### The baseline

The baseline is the state after Lab 999.3: every network device has a host name, a local
administrator, an enable secret, SSH, and an address on VLAN 99; the switches have their
default gateway and VTP transparent mode; the links are up as the Links table says; r1 has its
uplink and its default route; and srv3 has its address and serves the zone `ccna.lab` with
BIND. Routing protocols, FHRP, DHCP, NAT, ACLs, the EtherChannel, the spanning-tree roots, and
the security features are not in the baseline: the labs add them. A lab that needs another
lab's work says so in its Uses line.

## Design Considerations

- **Fit CML-Free first.** A topology that runs on the free tier runs everywhere. The limit
  of five network devices is why the labs use one access switch and no third router.
- **IOS XE where the exam names it.** IOL-XE, IOL-L2-XE, and Cat8000v run IOS XE.
- **Mark what a platform cannot do.** Some features may be missing or not enforced on a
  platform. These were not checked for every platform:
  - Power over Ethernet on an emulator, which has no power to give.
  - Storm control and RA guard on a virtual switch: the commands may be accepted without
    taking effect, so the labs test the effect, not only the command.
  - Physical cable faults (objective 1.1) on any emulator: the labs stage logical faults,
    such as a shut port, a speed or duplex mismatch, or an error-disabled port, and read
    captured outputs for the physical ones.
  - SFTP and Ansible on Packet Tracer.
- **Not every edge device exists.** Objective 2.2 names edge ports for access points, VoIP
  phones, virtualized hosts, and appliances, with PoE and LACP. The core topology has Linux
  hosts only. The edge-port labs configure those ports and say which parts are configuration
  only, and use Packet Tracer's phones and access points where it has them.
- **Clients beyond Linux.** Objective 1.6 names Windows, macOS, and Linux clients. pc1 and
  pc2 are Linux. For Windows and macOS, use your own computer on the shared lab, or a VM you
  supply, and record which you used.
- **Reuse the shared lab.** RADIUS, TACACS+, syslog, NTP, SNMP, SFTP, and the Ansible host
  already exist in Volume CCI. Packet Tracer cannot reach them, so on it the labs use the
  servers that Packet Tracer simulates.
- **Objectives that ask you to describe still get a lab.** Objectives that ask you to
  describe or interpret (for example 1.2, 1.5, 3.4, 4.5, 5.1, and 5.3) get labs that
  observe, read outputs, or compare, and say so. For 1.2, the hypervisor is `emu-003` and the
  containers are those of containerlab or the Linux nodes.

## Implementation and Automation

### Naming and placeholders

- Node names are lowercase: `r1`, `sw1`, `pc1`. The host name on the device is the same.
- Interface names differ by image: IOL uses `Ethernet0/0` (`e0/0`), Cat8000v
  `GigabitEthernet1`, and Packet Tracer's ISR4331 `GigabitEthernet0/0/0`. The labs write
  IOL names. The interface map of Lab 999.2 translates them.
- `<ADMIN>` is your local administrator, `<PASSWORD>` a password you generate for the run,
  `<SECRET>` a shared secret or key that Lab 999.1 sets on a reused server, and
  `<LAB_ADMIN>` the test administrator of `radius-201a` and `tacacs-201` (Lab 999.1).

### Packet Tracer

Packet Tracer runs the same labs with its own device models and a smaller command set. What the
labs say about its commands comes from the command lists of Cisco's [Packet Tracer
help](https://tutorials.ptnetacad.net/help/default/index.htm), version 9.0. Nothing was tried
in Packet Tracer, and a command that is not listed may still work: record what yours does.

| IOL interface | r1, r2 (ISR4331) | sw1, sw2 (3650-24PS) | sw3, sw4 (2960-24TT) |
| --- | --- | --- | --- |
| `e0/0` | `g0/0/0` | `g1/0/1` | `g0/1` |
| `e0/1` | `g0/0/1` | `g1/0/2` | `g0/2` |
| `e0/2` | `g0/0/2` | `g1/0/3` | `fa0/1` |
| `e0/3` | none | `g1/0/4` | `fa0/2` |
| `e1/0` | none | `g1/0/5` | `fa0/24` (the direct link) |
| `e1/1` | none | `g1/0/6` (sw1) | none |

The ISR4331's `g0/0/2` is an SFP slot, and takes no cable until it has a module. On r1 and r2,
before you configure them, open the Physical tab, turn the power off, drag a `GLC-T` (copper)
module into the empty SFP slot, and turn the power on. Then connect a copper cable. A device
that you turn off later loses what you did not save.

Packet Tracer has no link to the shared lab. Add a PC, `adm1`, at `10.200.0.65/28` with the
gateway `10.200.0.76`, on r1 `g0/0/0`, as part of the baseline. It stands in for the Admin
segment and for `admin-201`, and it keeps r1's uplink up, so that r1's default route is in its
table.

The Linux nodes are Packet Tracer PCs (pc1, pc2) and a Server (srv3). Where a lab gives a
Linux command, use the equivalent:

| Linux | Packet Tracer PC or Server |
| --- | --- |
| `ip addr add`, `ip route add default` | IP Configuration: address, mask, and default gateway |
| DNS server in `/etc/resolv.conf` | IP Configuration: DNS server |
| `ip addr`, `ip route` | `ipconfig /all` in the Command Prompt |
| `ip neigh` | `arp -a` |
| `traceroute` | `tracert` |
| `dhclient`, `udhcpc`; release | IP Configuration set to DHCP; `ipconfig /renew`, `ipconfig /release` |
| `sysctl` for router advertisements | IPv6 Configuration set to Automatic; `ipv6config` (Packet Tracer builds the interface ID by EUI-64 only) |
| BIND on srv3 | The Server's DNS service |

Some IOS commands of the labs are not in Packet Tracer's command lists, for example `show ip
dhcp server statistics`, `clear ip dhcp binding`, `debug ip dhcp server packet`, `release
dhcp`, `clear counters`, `show lacp`, `show interfaces status err-disabled`, and, on the 3650,
`show spanning-tree inconsistentports`. `ping` and `traceroute` take no options on one line:
enter the command alone, and answer its prompts. To clear DHCP bindings, try removing the pool
and entering it again. Where one is rejected, use Simulation mode with an event filter for the
protocol (DHCP, ARP, ICMP, STP) to see the same packets, and record the missing command as a
platform limit. A Packet Tracer PC may accept a setting that Linux refuses, or refuse one that
Linux accepts: record what it does. Packet Tracer may ask for the key size after `crypto key
generate rsa`; answer 2048.

### Scripted builds

CML has a REST API and the `virl2_client` Python library, the GNS3 server has a REST API,
and containerlab builds a lab from a YAML topology file. Each can build the core topology
from a script. The Lab Selector of [Volume CMI](../../volume-901-lab-selector/README.md)
plans a build for the CCNA labs: [open it with the Cisco CCNA lab set selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=ccna),
and it lists `emu-003`, `r1-003`, and `ap-003` with their addresses as hosts that no
script builds. Its zip holds a `topology/` folder with the core topology as a file for
containerlab (`ccna.clab.yml`), CML (`ccna-cml.yaml`), and GNS3 (`ccna.gns3`), and a
second file of each with the east-west variant and its direct link, and a third with the
r3 variant (`ccna-r3.clab.yml`, `ccna-r3-cml.yaml`, `ccna-r3.gns3`). The files hold the
nodes and the cabling of the Nodes and Links tables, with no configuration: Lab 999.3
still builds the baseline. Before you load one, set your images, and connect the uplink of
r1 to the Admin segment as `topology/README.txt` says. The files were written from the
documentation of each emulator and from Cisco's example labs, and none was loaded on an
emulator before it was published; record in the evidence of Lab 999.2 what you had to
change. The page also asks whether you build on CML-Free or a paid CML tier, and its notes
say which node to stop when a variant has more network devices than CML-Free runs, and
whether to include the ENCOR labs of Chapters 15 to 20, whose walkthroughs then join the
zip. Packet
Tracer has no such file: build the topology in the Packet Tracer GUI and save the `.pkt`
file.

### Evidence

Keep the evidence of each lab in `evidence/<lab>/<date>/` on `admin-201`, as Volume CCI
does. With Packet Tracer, keep it on the computer that runs Packet Tracer, with the saved
`.pkt` file. Name the platform, its version, and the images in a text file in each folder.

## Validation and Troubleshooting

After Lab 999.3, and after every reset:

- Every network device answers `show version` and shows its host name.
- `show cdp neighbors` on sw1 lists r1, sw2 (on `e0/1` only), and sw3; on r1, it lists sw1
  and r2.
- `show interfaces trunk` on sw1 lists `e0/0`, `e0/1`, and `e0/3`, with VLANs 10, 20, 30,
  99, 100, and 999 allowed and VLAN 999 native.
- From sw1, `ping 172.16.99.1` (r1), `ping 172.16.99.2` (r2), `ping 172.16.99.12` (sw2), and
  `ping 172.16.99.13` (sw3) succeed.
- In the east-west variant, `show cdp neighbors` on sw4 lists sw1 and sw2 (and sw3 with the
  direct link), `ping 172.16.99.14` from sw1 succeeds, and with the direct link `show
  spanning-tree vlan 10` on sw3 and sw4 shows one blocked port on the loop.
- From `admin-201`, SSH reaches r1 at `10.200.0.76`, and, after Lab 999.1's routes, sw1 at
  `172.16.99.11`. On Packet Tracer, SSH from `adm1` instead.
- On srv3, `ip addr` shows `172.16.30.10`, and `dig @127.0.0.1 r1.ccna.lab` answers
  `172.16.10.1`.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A node does not start on CML | Five network devices are already running on CML-Free, or the server is short of memory | Stop a node; give the server more memory |
| `admin-201` cannot reach r1 | The external connector or cloud node is not bridged to the Admin network, or the hypervisor drops frames from r1's MAC address | Bridge it to the network that carries VLAN 3. On a VMware port group, allow promiscuous mode and forged transmits (or MAC learning) |
| `admin-201` reaches r1 but not sw1 | No route to `172.16.0.0/16`, or sw1 has no default gateway | Add the routes of Lab 999.1; set `ip default-gateway 172.16.99.1` |
| sw1 pings a server of Volume CCI, but RADIUS, syslog, or NTP fails | The policy of gw-201 drops it | Add the rules of Lab 999.1 step 2, and read `nft list ruleset` |
| `admin-201` reaches r1 but not sw1, and sw1 shows `ip routing` | `ip default-gateway` does not apply while a switch routes | Add `ip route 0.0.0.0 0.0.0.0 172.16.99.1` |
| srv3 has no address or no BIND after a reset | The reset erased its disk | Run srv3's script of Lab 999.3 step 5 again; on CML, check its cloud-init configuration |
| ARP fails across an IOL-to-IOL link with an outbound ACL | A known issue of IOL in CML 2.11 | Cisco gives no workaround. This chapter suggests applying the ACL inbound on the other side; record it |
| After a reset, the VLANs are gone and `Vlan99` is down | The switch was in VTP server mode, which keeps VLANs in `vlan.dat` and not in the configuration | Enter `vtp mode transparent` and the VLANs of Lab 999.3 step 3 again, then take the baseline again |
| After a reset, a device refuses SSH, and `show ip ssh` says that SSH is disabled | The RSA key is not part of a configuration file | On its console, `crypto key generate rsa modulus 2048` |
| A command is rejected | The image or Packet Tracer does not have it | Record it as a platform limit in the lab's evidence |

## Security and Best Practices

- The lab is isolated: only r1 reaches the shared lab. srv3's NAT link reaches the internet,
  for package installs only; srv3 routes only `172.16.0.0/16` into the lab, so it answers
  the CCNA lab and not the shared lab.
- Generate the passwords of each run, and never commit them or the shared secrets. Write
  them as `<PASSWORD>` or `<SECRET>` in the evidence.
- Use images under a license you hold. CML includes its images; for GNS3, EVE-NG, and
  containerlab, obtain the images from Cisco under your own agreement.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- Cisco, [CML-Free](https://developer.cisco.com/docs/modeling-labs/cml-free/) and the
  [CML release notes](https://developer.cisco.com/docs/modeling-labs/cml-release-notes/).
- [Volume CCI, Chapter 999](../../volume-201-fortiswitch-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md),
  the shared lab.

**Knowledge checks:**

1. Why does the core topology have exactly five network devices?
2. Why do the routers run IOS XE and not IOSv?
3. Why is the second link between sw1 and sw2 shut down in the baseline?
4. Why does PAT translate the user VLANs but not the management VLAN?
5. How does a lab record a feature that your platform does not have?

## Hands-On Lab

### Lab 999.1 — Prepare the shared lab for the CCNA lab

**Goal.** The shared lab routes to the CCNA lab, and the reused servers of Volume CCI
accept it as a client. Skip this lab on Packet Tracer.

**Uses.** `gw-201`, `radius-201a`, `tacacs-201`, `syslog-201a`, `ntp-201a`, `nms-201`,
`files-201`, `admin-201`.

1. Confirm that the shared lab runs: from `admin-201`, ping `10.200.0.65` and each reused
   host of the address plan.
2. On `gw-201` and on `admin-201`, add a static route to `172.16.0.0/16` through
   `10.200.0.76`. Put it in the netplan file, under the interface that holds the host's
   VLAN 3 address, so that it survives a restart, and run `netplan apply`:

   ```yaml
   routes:
     - { to: 172.16.0.0/16, via: 10.200.0.76 }
   ```

   If that interface already has a `routes` list, add only the second line to it. The file that
   Volume CCI gives for a gateway built by hand has each VLAN interface on one line, so there
   add `routes: [{ to: 172.16.0.0/16, via: 10.200.0.76 }]` inside the braces of `vlan3`, after
   a comma. Then let the traffic through the policy of gw-201, which drops what it does not
   name. The Lab-Services segment of Volume CCI (segment 2, `10.200.0.32/27`) holds the reused
   servers. On the Linux gateway of Volume CCI, as root:

   ```text
   nft add rule inet lab201 forward ip saddr 172.16.99.0/24 ip daddr 10.200.0.32/27 tcp dport { 22, 49 } accept
   nft add rule inet lab201 forward ip saddr { 172.16.99.0/24, 172.16.98.1 } ip daddr 10.200.0.32/27 udp dport { 123, 514, 1812, 1813 } accept
   nft add rule inet lab201 forward ip saddr 10.200.0.32/27 ip daddr 10.200.0.76 udp dport 161 accept
   { echo 'flush ruleset'; nft list ruleset; } > /etc/nftables.conf
   ```

   The first two let the devices on VLAN 99 reach the servers, and the third lets the SNMP
   manager poll r1. Lab 13.1 uses `172.16.98.1` as an address that is not a RADIUS client. The
   line `flush ruleset` keeps a reload of the file from adding every rule twice. If you repeat
   this step, list the chain first, and add only the rules that are missing. r1 itself is on
   the Admin segment, which the policy already allows. If gw-201 is another firewall, such as a
   FortiGate, allow the same traffic there.
3. On `radius-201a`, add `172.16.99.0/24` and `10.200.0.76` as clients with a shared secret,
   `<SECRET>`, and add a test administrator, `<LAB_ADMIN>`. If you copy a client block of Volume
   CCI, it has `require_message_authenticator = yes`: the server then drops the requests of an
   IOS release that does not send this attribute, without an answer. For such a release, set it
   to `no` in the CCNA client blocks only, and record it.

   Volume CCI names `tacacs-201` as optional and does not install a server there. For the
   TACACS+ half of Lab 13.1, install a TACACS+ server of your choice on `svc-201a`, listening on
   `10.200.0.44`, TCP port 49, with the same clients, `<SECRET>`, and `<LAB_ADMIN>`. Which package
   your release of Linux has was not checked. Without one, record that half as not run.
4. On `syslog-201a`, accept plain syslog over UDP 514 into a file of its own. The server of
   Volume CCI listens for syslog over TLS only, on TCP port 6514. Its step 3 (Volume CCI, Lab
   999.2) must be done, because it makes the folder `/var/log/lab201` and lets `rsyslogd` write
   there. Then, as root, write `/etc/rsyslog.d/30-ccna.conf`:

   ```text
   module(load="imudp")
   input(type="imudp" address="10.200.0.45" port="514")
   if $fromhost-ip startswith "172.16.99." or $fromhost-ip == "10.200.0.76" then {
     action(type="omfile" file="/var/log/lab201/ccna.log")
   }
   ```

   Check it with `rsyslogd -N1`, restart `rsyslog`, and confirm the listener with `ss -lnu`. The
   rule of Volume CCI also writes a second copy to a file named after each host. The CCNA labs
   read syslog content (objective 5.6); they do not need TLS.
5. On `svc-201a`, which holds `ntp-201a`, add `allow 172.16.99.0/24` to
   `/etc/chrony/chrony.conf`, and restart `chrony`. The line `allow 10.200.0.0/16` of Volume CCI
   already covers r1.
6. On `svc-201b`, which holds `files-201`, add an account with `adduser ccna`, which asks for
   its password and gives it a normal shell, and make a folder for configurations and images in
   its home. A service host that the scripts of Volume CCI built accepts passwords from its
   account `backup` only, so also write `/etc/ssh/sshd_config.d/70-ccna.conf`, check it with `sshd
   -t`, and reload `ssh`:

   ```text
   Match User ccna
       PasswordAuthentication yes
       AllowTcpForwarding no
       X11Forwarding no
   ```

7. On `nms-201`, record the SNMPv3 user name `ccna-snmp`, which Lab 14.4 creates on r1.
8. On `admin-201`, install Ansible, the `cisco.ios` collection, and `ansible-pylibssh`, for
   Labs 14.3 and 14.5. Do it before step 9, which can take away the host's internet access.
9. If the service hosts still have the build adapter of Volume CCI, remove it: their default
   route goes out of it, so their answers to the CCNA lab would leave the wrong way. A restore
   of Volume CCI's baseline snapshot undoes this lab, so take a new snapshot
   now. Both restart the machines: check the routes of step 2 again afterward.

**Expected result.** `ip route` on `admin-201` shows the route to `172.16.0.0/16`; `nft list
chain inet lab201 forward` on gw-201 lists the three rules; the client entries are in the files
of FreeRADIUS and chrony; `ss -lnu` on `svc-201a` lists `10.200.0.45:514`; `sftp
ccna@10.200.0.51` from `admin-201` logs in with the password; and `ansible-galaxy collection
list cisco.ios` on `admin-201` lists the collection.

**Rollback.** When the CCNA lab is retired, remove the routes from the netplan files, the
client entries, `<LAB_ADMIN>`, the TACACS+ server if you installed one, the two files of steps
4 and 6, the account `ccna`, the SNMPv3 user, and, if nothing else uses it, Ansible. Then
restart `freeradius`, `chrony`, and `rsyslog`, and reload `ssh`. On gw-201, `nft -a list chain
inet lab201 forward` shows the handle of each rule: delete the three with `nft delete rule inet
lab201 forward handle <NUMBER>`, and save the policy again as in step 2, or they return at the
next boot. Then take a new baseline snapshot of the shared lab, or its next restore brings
these changes back.

### Lab 999.2 — Deploy the platform

**Goal.** The platform runs, the interface map is filled in, and what the switch image can
do is recorded.

**Uses.** `emu-003`, or the computer that runs Packet Tracer.

1. Deploy one platform:
   - **CML.** Deploy CML 2.11 (Free or a paid tier) on the hypervisor as `emu-003`, at
     `10.200.0.75/28` with the gateway `10.200.0.65`. Give it the memory and CPUs that the
     release notes ask for.
   - **GNS3.** Deploy the GNS3 VM as `emu-003`, connect a GNS3 client to it, and import
     your IOS XE router and switch images and a Linux image.
   - **EVE-NG or containerlab.** Deploy the server as `emu-003`, and add your images.
   - **Packet Tracer.** Install the current release on your computer.
2. Record the platform, its version, and the image of each node in
   `evidence/999.2/<date>/platform.txt`.
3. Fill in the interface map: for each row of the Links table, the interface name on each
   end for your images.
4. Start one router node and check that `show version` reports IOS XE. Start one switch
   node with eight interfaces, and record whether it routes by default: `show
   running-config | include ip routing`. Then enter these lines, record which are accepted
   in `platform.txt`, and delete both nodes. HSRP and VRRP are on different SVIs, because
   some releases refuse two FHRP protocols on one interface.

   ```text
   ip routing
   ipv6 unicast-routing
   router ospf 1
   router ospfv3 1
   fhrp version vrrp v3
   interface Vlan99
    ip address 172.16.99.250 255.255.255.0
    standby 1 ip 172.16.99.254
   interface Vlan30
    ip address 172.16.30.250 255.255.255.0
    vrrp 1 address-family ipv4
     address 172.16.30.253 primary
   ```

5. If you plan to run the ENCOR labs, start a router node with the image you chose for r1,
   enter these lines, and record in `platform.txt` which it accepts. Each block tests one
   feature: NETCONF and RESTCONF, a Flexible NetFlow record, an ERSPAN source session, an IP
   SLA operation, a CoPP policy, and an EEM applet. Then delete the node. For a feature the
   image rejects, test Cat8000v the same way if you can run it, and record that too.

   ```text
   netconf-yang
   restconf
   ip http secure-server
   flow record ENCOR-TEST
    match ipv4 source address
    collect counter bytes
    exit
   monitor session 1 type erspan-source
    exit
   ip sla 1
    icmp-echo 172.16.99.1
    exit
   ip access-list extended ENCOR-TEST
    permit tcp any any eq 22
    exit
   class-map match-all ENCOR-TEST
    match access-group name ENCOR-TEST
    exit
   policy-map ENCOR-TEST
    class ENCOR-TEST
     police 32000
    exit
    exit
   control-plane
    service-policy input ENCOR-TEST
    exit
   event manager applet ENCOR-TEST
    event none
    action 1.0 syslog msg "ENCOR-TEST"
    exit
   ```

   Accepted lines do not yet prove that RESTCONF works: it also needs `aaa new-model`,
   which Lab 18.6 adds, and a user with privilege 15, which `<ADMIN>` has from Lab 999.3.
   `monitor session 1 type erspan-source` may need the router to have a source interface
   before it is accepted; record any message.
6. On CML, if you plan to run the wireless labs there, load the Catalyst 9800-CL from the
   supplemental image ISO, start it once, and record in `platform.txt` whether CML-Free
   accepts it and the memory it uses. Then delete it.

**Expected result.** The platform starts a router node and a switch node and shows their
consoles, and `platform.txt` lists what the switch image accepted.

**Rollback.** Delete the test nodes.

### Lab 999.3 — Build the core topology and the baseline

**Goal.** The core topology runs with the baseline configuration.

**Uses.** All nodes of the core topology, and `admin-201`.

1. Add the nodes and the links of the Links table, with eight interfaces on each switch. On
   CML, add an external connector in bridge mode to the Admin network; on GNS3 and EVE-NG, a
   cloud node bridged to it; on containerlab, a host bridge to it. Give srv3 its second
   link, to a network with internet access: on CML, an external connector in NAT mode;
   elsewhere, the platform's NAT node or network. It stays in the baseline, so that srv3 can
   install BIND again after a reset (step 5).
2. On every network device, set the host name, a local administrator, and SSH. For sw1 (on
   r1, r2, sw2, and sw3 the same with their own host names):

   ```text
   hostname sw1
   username <ADMIN> privilege 15 secret <PASSWORD>
   enable secret <PASSWORD>
   cdp run
   ip domain name ccna.lab
   crypto key generate rsa modulus 2048
   ip ssh version 2
   line vty 0 15
    login local
    transport input ssh
   ```

   Packet Tracer may want `ip domain-name` in place of `ip domain name`. CDP is on by default
   on most images; `cdp run` makes sure of it.
3. On sw1, sw2, and sw3, create the VLANs, configure the ports of the Links table, give the
   switch its VLAN 99 address, and set its default gateway. VTP transparent mode keeps the VLANs
   in the
   configuration, so that they are in the files that step 7 exports; in server mode, the IOS
   default, they are only in `vlan.dat`. sw1:

   ```text
   vtp mode transparent
   vlan 10
    name Users
   vlan 20
    name Voice-IoT
   vlan 30
    name Servers
   vlan 99
    name Mgmt
   vlan 100
    name Transit
   vlan 999
    name Native-Unused
   interface range Ethernet0/0 - 1 , Ethernet0/3
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
    no shutdown
   interface Ethernet0/2
    shutdown
   interface Ethernet1/0
    switchport mode access
    switchport access vlan 30
    no shutdown
   interface Vlan99
    ip address 172.16.99.11 255.255.255.0
    no shutdown
   ip default-gateway 172.16.99.1
   ```

   sw2: the same VTP mode, VLANs, and trunk ports, `e0/2` shut down, no `e1/0`, and:

   ```text
   interface Vlan99
    ip address 172.16.99.12 255.255.255.0
    no shutdown
   ip default-gateway 172.16.99.1
   ```

   sw3: the same VTP mode and VLANs, and:

   ```text
   interface range Ethernet0/0 - 1
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
    no shutdown
   interface Ethernet0/2
    switchport mode access
    switchport access vlan 10
    no shutdown
   interface Ethernet0/3
    switchport mode access
    switchport access vlan 20
    no shutdown
   interface Vlan99
    ip address 172.16.99.13 255.255.255.0
    no shutdown
   ip default-gateway 172.16.99.1
   ```

   In the east-west variant, also make sw1 `e1/1` and sw2 `e1/0` trunks with the lines of
   sw1's trunk ports, and configure sw4 as sw3, with `172.16.99.14` on `Vlan99`, `e0/2` in
   VLAN 10 for pc3, and `e0/3` shut down. With the direct link, make sw3 `e1/0` and sw4
   `e1/0` trunks too.

   If an image rejects `switchport trunk encapsulation dot1q`, it supports 802.1Q only: leave
   the line out. If Lab 999.2 found that the switch image routes by default, also add `ip route
   0.0.0.0 0.0.0.0 172.16.99.1` on each switch, because `ip default-gateway` applies only while
   a switch does not route. Once a lab enables `ip routing` on sw1 or sw2, `ip default-gateway`
   no longer applies there, and the lab adds a default route in its place. On Packet Tracer,
   drag an `AC-POWER-SUPPLY` module into each 3650 in its Physical tab: without one the switch
   has no power.
4. On r1 and r2, bring up the links and add the VLAN 99 subinterface. On r1, give the uplink
   its addresses and a default route. r1:

   ```text
   ipv6 unicast-routing
   interface Ethernet0/0
    ip address 10.200.0.76 255.255.255.240
    ipv6 address fd00:db8:201::30c/120
    no shutdown
   interface Ethernet0/1
    no shutdown
   interface Ethernet0/2
    no shutdown
   interface Ethernet0/2.99
    encapsulation dot1Q 99
    ip address 172.16.99.1 255.255.255.0
   ip route 0.0.0.0 0.0.0.0 10.200.0.65
   ```

   r2: the same, but leave out `ipv6 unicast-routing`, the `Ethernet0/0` lines, and r1's
   default route. Put `172.16.99.2` on `e0/2.99`, and add `ip route 0.0.0.0 0.0.0.0
   172.16.99.1`.

   In the r3 variant, also bring up `Ethernet0/3` on r1 and r2 (`no shutdown`), and give r3
   the lines of step 2 with the host name `r3`, a loopback, and its two links. r3 `e0/0`
   stays unused:

   ```text
   interface Loopback0
    ip address 172.16.255.3 255.255.255.255
   interface Ethernet0/1
    no shutdown
   interface Ethernet0/2
    no shutdown
   ```

   r3 has no address on VLAN 99, so reach it from its console until a lab addresses its
   links.
5. Build srv3 with this script, as root. `<IF>` is the VLAN 30 interface and `<NAT_IF>` the
   NAT link, from `ip link`. On CML, put the script in the node's cloud-init configuration
   (its `runcmd` list), so that it runs again whenever a wiped srv3 starts. On the other
   platforms, keep the script on `admin-201` and run it again after a reset that erased
   srv3.

   ```text
   ip addr add 172.16.30.10/24 dev <IF>
   ip link set <IF> up
   ip route add 172.16.0.0/16 via 172.16.30.1
   dhclient <NAT_IF> || dhcpcd <NAT_IF>
   apt-get update
   apt-get install -y bind9 bind9-dnsutils
   grep -q ccna.lab /etc/bind/named.conf.local || cat >> /etc/bind/named.conf.local <<'EOF'
   zone "ccna.lab" { type master; file "/etc/bind/db.ccna.lab"; };
   EOF
   cat > /etc/bind/db.ccna.lab <<'EOF'
   $TTL 300
   @    IN SOA srv3.ccna.lab. admin.ccna.lab. ( 1 3600 600 86400 300 )
        IN NS  srv3.ccna.lab.
   srv3 IN A   172.16.30.10
   r1   IN A   172.16.10.1
   EOF
   named-checkconf
   named-checkzone ccna.lab /etc/bind/db.ccna.lab
   systemctl restart named
   ```

   The NAT link gets srv3's default route, so the lab is reached by the route to
   `172.16.0.0/16`. Its gateway answers once a lab gives VLAN 30 one: r1's `e0/2.30` in Lab
   10.6, or the VRRP lab. If the NAT link already has an address, the `dhclient` line does
   no harm; if neither client exists, bring the link up with the image's network settings.
   Lab 10.6 queries the zone, and the DNS lab of Chapter 13 (Lab 13.4) builds on it. On
   Packet Tracer, srv3 is a Server with no NAT link: turn on its DNS service and add the A
   records `srv3.ccna.lab` and `r1.ccna.lab`.
6. On each switch, check that `show running-config | section ^vlan` lists the VLANs (on Packet
   Tracer, whose file holds them anyway, read `show vlan brief` if the filter is rejected).
   Then save the configuration of every device (`copy running-config startup-config`).
7. Take the baseline:
   - **CML.** Extract the configurations of all nodes (the lab's Extract Configs action),
     then export the lab as a YAML file, which also holds srv3's cloud-init configuration.
     Whether the export holds the configurations without that step was not checked.
   - **GNS3.** Stop all nodes, then take a snapshot named `baseline-003`.
   - **EVE-NG.** Export the configurations of all nodes (More actions, then Export all
     CFGs), and keep the files.
   - **containerlab.** Save the configurations of all nodes (`containerlab save`). Copy the
     saved files next to the topology file, and set each node's `startup-config:` to its
     file, because a cleanup deletes the lab directory that `save` writes to.
   - **Packet Tracer.** Save the file as `ccna-baseline.pkt`.

**Expected result.** The checks of *Validation and Troubleshooting* pass.

**Rollback.** Delete the lab from the platform.

### Lab 999.4 — Reset to the baseline

**Goal.** Every lab starts from the baseline.

**Uses.** All nodes of the core topology, and the reused hosts that the last lab changed.

1. Restore the baseline. None of these methods was checked against the platform's
   documentation; confirm the first reset with the checks below.
   - **CML.** Stop and wipe the lab, delete it, and import the YAML file of the baseline.
     srv3 runs its cloud-init script when it starts.
   - **GNS3.** Stop all nodes, and restore the snapshot `baseline-003`.
   - **EVE-NG.** Set the nodes' startup configurations to the exported ones (More actions,
     then Set nodes startup-cfg to exported), and wipe the nodes. Run srv3's script again.
   - **containerlab.** `containerlab destroy -t <FILE> --cleanup`, then `containerlab deploy
     -t <FILE>`, where `<FILE>` is the topology file. Run srv3's script again.
   - **Packet Tracer.** Open `ccna-baseline.pkt`.
2. On each network device, read `show ip ssh`. The RSA key is not part of a configuration file,
   so a wipe can remove it. If SSH is disabled, enter `crypto key generate rsa modulus 2048` in
   global configuration on the console.
3. Put back by hand anything a lab changed on a reused host of Volume CCI.

**Expected result.** After a reset, the checks of *Validation and Troubleshooting* pass
with no edit other than the RSA key of step 2.

**Rollback.** None: this lab changes nothing that it does not also restore.

### Cleanup

When a run of labs ends, wipe or delete the lab on the platform, which removes the run's
passwords with it, and shut `emu-003` down. If the CCNA lab will not return, also do the
Rollback of Lab 999.1.

## Lab Verification

Complete this sign-off once Labs 999.1 to 999.4 have been run end to end on at least one
platform. Until then the lab is unverified: this chapter was written from the exam topics,
Cisco's CML documentation, and Volume CCI's Chapter 999, and no node of it has been built.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter builds the CCNA lab of Volume III on CML, GNS3, EVE-NG or containerlab, or
Packet Tracer: five network devices that fit CML-Free, three helper nodes, a wireless
variant, and a routed connection to the shared lab of Volume CCI. Labs 999.1 to 999.4
prepare the shared lab, deploy the platform, build the baseline, and reset to it.

- [ ] Can name the five network devices and the image each runs on your platform.
- [ ] Can address any node from the plan.
- [ ] Has recorded what the switch image of the platform can do.
- [ ] Has taken the baseline and reset to it.
- [ ] Knows how a lab records a feature that the platform does not have.

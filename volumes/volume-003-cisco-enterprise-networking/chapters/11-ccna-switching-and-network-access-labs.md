# Chapter 11: CCNA Labs — Switching and Network Access

## Learning Objectives

- Configure the links between switches and from switch to router: Layer 2 and Layer 3
  physical interfaces, 802.1Q trunks, an LACP EtherChannel, and switch virtual interfaces.
- Configure edge ports for desktops, IoT devices, access points, IP phones, virtualized
  hosts, and network appliances.
- Check the lab's documentation against what CDP and LLDP report.
- Troubleshoot Layer 2 and Layer 3 connectivity with show commands, logs, ping, extended
  ping, traceroute, and packet capture.
- Configure Rapid PVST+: the root bridges, port roles and states, PortFast, and the guards.

## Theory and Architecture

Domain 2.0 of the CCNA 200-301 v2.0 exam topics, *Switching and Network Access*, is 25
percent of the exam. It has five objectives, and this chapter has one lab for each. All labs
run on the CCNA lab of [Chapter 999](999-ccna-lab-infrastructure.md) and start from its
baseline, except where a Uses line says a lab continues from Lab 11.1.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 11.1 | 2.1 Configure network infrastructure connectivity (switch-to-switch and switch-to-router): 2.1.a Layer 2/Layer 3 physical interfaces; 2.1.b Layer 2 802.1Q trunk interfaces; 2.1.c Layer 2/Layer 3 LACP port-channel/EtherChannel; 2.1.d Switch virtual interface (SVI) | Configure and troubleshoot |
| 11.2 | 2.2 Configure Layer 2 switch port attributes for edge-host connectivity (VLAN, PoE, port channel, and LACP): 2.2.a Desktop, printer, and IOT appliances; 2.2.b Wireless access points (standalone and controller based); 2.2.c Voice over IP phone; 2.2.d Virtualized hosts; 2.2.e Network appliances | Configure and troubleshoot, and a paper part for PoE |
| 11.3 | 2.3 Validate the accuracy of network documentation using CDP and LLDP | Configure and troubleshoot |
| 11.4 | 2.4 Troubleshoot basic Layer 2/Layer 3 connectivity and device operations using show commands (including show logs), ping, extended ping, trace route, and packet capture output | Troubleshoot |
| 11.5 | 2.5 Configure operations of the Rapid Per VLAN Spanning Tree Protocol (Rapid PVST+): 2.5.a Root port, root bridge (primary/secondary), and other port names; 2.5.b Port states and roles; 2.5.c PortFast; 2.5.d Root guard, loop guard, and BPDU guard | Configure and troubleshoot |

The kinds are those of [Chapter 10](10-ccna-network-infrastructure-and-connectivity-labs.md):
a **configure** lab proves its work with a positive test and breaks it on purpose in a
negative test, undoing each fault before the next.

### The switching design these labs build

The baseline has VLANs and trunks but no routing on the switches, a single active link
between sw1 and sw2, and spanning tree at the image's default mode and priorities. This
chapter turns it into the distribution and access design of Chapter 999:

- Lab 11.1 bundles the two sw1 to sw2 links into `Port-channel1` with LACP, turns on
  routing on sw1 and sw2, and gives them SVIs on VLANs 10, 20, and 30 at host numbers `.2`
  and `.3`. The gateway addresses `.1` belong to HSRP and VRRP, which Chapter 12
  adds (objective 3.4); until then a client in these labs uses `.2`, sw1's SVI, as its
  gateway.
- Lab 11.2 builds the edge ports of sw3.
- Lab 11.5 sets the Rapid PVST+ roots of the address plan: sw1 is the primary root of VLANs
  10, 30, 99, 100, and 999 and the secondary of VLAN 20; sw2 the reverse. VLAN 999, the
  native VLAN, has a root set too, so that an access switch never wins it by a low MAC
  address and trips root guard.

Labs 11.2 to 11.5 each say whether they start from the baseline or continue from Lab 11.1.
Lab 999.4 resets everything. To run a lab that continues from Lab 11.1 after a reset, run
Lab 11.1 steps 2 to 4 first. Without a reset, the edge-port settings of Lab 11.2 and LLDP
from Lab 11.3 may remain; they do no harm to the later labs.

### Shared prerequisites

- The baseline of Chapter 999 (Lab 999.3), and Chapter 999's interface map for images other
  than IOL.
- Lab 999.2's record of whether the switch image routes. If it does not, Lab 11.1's SVI
  step, routed port, and Layer 3 EtherChannel cannot be run on that platform: record that,
  and run the rest. The later labs then use Chapter 10's Block A on r1 as the gateway of
  VLAN 10, with an `e0/2.20` subinterface in the same way for VLAN 20, and Blocks C and D
  with `.1` in place of `.2`.
- The routes of Lab 999.1, for the SSH check from `admin-201` in Lab 11.1. On Packet Tracer,
  SSH from sw1 to sw2 instead.
- A shell with root rights on the Linux nodes, as in Chapter 10. Blocks C and D below
  replace Chapter 10's Block B, with sw1's SVI as gateway.
- Packages. Labs 11.2 (on pc2) and 11.4 (on pc1) need `iproute2` on Alpine: busybox `ip`
  has no `type bond` or `neigh replace`, and older builds have no `type vlan`. Lab 11.3 can
  use `lldpd`. Installing needs internet access, which pc1 and pc2 do not have in this
  chapter: install through the platform's NAT or external connector, or use an image that
  already has them. A reset that wipes or redeploys the nodes removes the packages, so
  install them again after it, or use such an image.
- For the packet captures of Lab 11.4, the capture tool of your platform: CML's link
  capture, Wireshark from GNS3 or EVE-NG (EVE-NG Community needs the Client Integration
  Pack; Pro has a browser capture), `tcpdump` in the node's network namespace on
  containerlab (`sudo ip netns exec clab-<LAB>-pc1 tcpdump -nn -i eth1 -w pc1.pcap` on the
  containerlab host, which needs `tcpdump`; read the file with `tcpdump -nn -e -r pc1.pcap`
  or Wireshark), or Simulation mode on Packet Tracer.

## Design Considerations

- **One link between sw1 and sw2 until it is a bundle.** The baseline shuts `e0/2` on both
  ends so that spanning tree has one path to reason about. Lab 11.1 brings it up only as a
  member of `Port-channel1`, never as a separate link.
- **Routing on a switch changes its default route.** Once `ip routing` is on, `ip
  default-gateway` no longer applies. Lab 11.1 adds `ip route 0.0.0.0 0.0.0.0 172.16.99.1`
  in the same step, or the switch loses its path to the shared lab.
- **No return route to the user VLANs yet.** r1 has no route to `172.16.10.0/24`,
  `172.16.20.0/24`, or `172.16.30.0/24` until the routing chapter adds OSPF. Tests in this
  chapter that leave the switches use the management VLAN, or stay inside the CCNA lab.
- **Emulators have no PoE and no phones.** Lab 11.2 configures the voice VLAN and PoE commands
  where the image takes them, reads `show power inline` on Packet Tracer's 3650, which has PoE,
  and has a paper part for the rest. The IOL response to `power inline` was not checked. On
  Packet Tracer sw3 is a 2960, whose command list has neither `power inline` nor `switchport
  trunk encapsulation dot1q`: leave out both there.
- **An LACP partner for a host.** An appliance with two links in an LACP bundle needs a host
  that can bond. Lab 11.2 uses a Linux bond on pc2 with a second link; Packet Tracer's PC
  has one network card, so that step is not run there. On a container platform
  (containerlab, or Docker nodes on GNS3 and EVE-NG) the `bonding` and `8021q` kernel
  modules come from the host. The kernel usually loads them on first use; if `ip link add`
  reports an unknown type, load them on the host (`modprobe bonding max_bonds=0`, which
  makes no stray `bond0` there, and `modprobe 8021q`). The container also needs the
  NET_ADMIN capability, which containerlab's Linux nodes have; check it on GNS3 and EVE-NG.
- **The east-west variant.** If the baseline includes sw4 (Chapter 999, *The east-west
  variant*), Labs 11.3 and 11.5 have extra steps for it. With the direct link, spanning tree
  has a second loop to block. The variant makes six network devices: on CML-Free, stop r2
  while sw4 runs, as Chapter 999 says.

## Implementation and Automation

Commands are in the order to enter them, with the addresses of Chapter 999 and IOL
interface names. The placeholders are those of Chapter 999, and `<IF>` is a Linux node's
interface (often `eth0`; on containerlab `eth0` is the management interface, and the lab
links are `eth1` and up).

**Block C, pc1 on VLAN 10 with sw1's SVI as gateway (Linux, as root):**

```text
ip -4 addr flush dev <IF>
ip addr add 172.16.10.100/24 dev <IF>
ip route replace default via 172.16.10.2
```

**Block D, pc2 on VLAN 20 with sw1's SVI as gateway:**

```text
ip -4 addr flush dev <IF>
ip addr add 172.16.20.100/24 dev <IF>
ip route replace default via 172.16.20.2
```

`replace` also works where the node already has a default route, as containerlab's Linux
nodes do through their management interface. Stop any DHCP client first, as Chapter 10
says. On Packet Tracer, set the same values in
the PC's IP Configuration window.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| `Port-channel1` is down, members flagged `(I)` or `(s)` | The far end has no LACP, or the members differ in trunk or access mode, speed, duplex, allowed VLANs, or native VLAN | `show etherchannel summary`, `show lacp neighbor`, `show running-config interface` on both ends |
| Members `(P)` on one end and `(I)` or `(s)` on the other, or one end's port-channel err-disabled (`channel-misconfig`) | One end is `mode on`, the other `active` or `passive` | `show etherchannel detail`, `show interfaces status err-disabled` |
| Two LACP ends both `passive` | Neither starts the negotiation | `show lacp internal` |
| A VLAN does not cross a trunk | Not in the allowed list, not created, or pruned | `show interfaces trunk` (the three VLAN lists), `show vlan brief` |
| An SVI is `up/down` (`administratively down` means it is shut) | Its VLAN does not exist, or no port in that VLAN is up and forwarding | `show vlan brief`, `show interfaces trunk`, `show spanning-tree vlan` |
| A switch loses the shared lab after `ip routing` | `ip default-gateway` no longer applies | `show ip route`; add the default route |
| An IP phone gets the data VLAN | No `switchport voice vlan`, or CDP or LLDP-MED off on the port | `show interfaces switchport`, `show cdp neighbors detail` |
| A neighbor is missing from CDP or LLDP | The protocol is off globally or on the port, or the link is down | `show cdp interface`, `show lldp`, `show lldp interface` |
| A port is `err-disabled` | BPDU guard, or another protection | `show interfaces status err-disabled`, the log |
| A port is `root-inconsistent` or `loop-inconsistent` | Root guard saw a better BPDU, or loop guard stopped receiving BPDUs | `show spanning-tree inconsistentports`, `show spanning-tree vlan <N>` |
| A host cannot reach its gateway | Its port is in the wrong VLAN, or its mask puts the gateway off-subnet | `show mac address-table`, `show interfaces switchport`, the host's address and route |
| Late collisions on one end, CRC errors on the other | A duplex mismatch | The duplex line and counters of `show interfaces` on both ends, `%CDP-4-DUPLEX_MISMATCH` |
| One host is unreachable while its subnet is fine | A more specific route, such as a host route to `Null0` | `show ip route <ADDRESS>`, traceroute |

Packet Tracer lists `show spanning-tree inconsistentports` on the 2960 only. On the 3650, read
the port's state in `show spanning-tree vlan <N>` and the log instead.

## Security and Best Practices

- Do not use VLAN 1, and do not carry user VLANs as native: the lab's native VLAN is 999,
  with no hosts on it.
- Allow only the VLANs a trunk needs, and turn off negotiation (`switchport nonegotiate`)
  on trunks whose far end is known.
- Turn on PortFast and BPDU guard on every edge port, and root guard on the distribution
  ports that face the access layer.
- Turn CDP and LLDP off on ports that face untrusted hosts or other networks: they tell
  whoever listens the model, software version, and addresses of the switch. Keep them on
  ports where phones need them.
- Shut unused ports and put them in an unused VLAN (999 here), so that a device plugged
  in lands nowhere; Lab 11.2 step 6 does this on sw3.
- Port security, DHCP snooping, and the other Layer 2 protections are objective 4.7, in
  Chapter 13.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- [Chapter 999](999-ccna-lab-infrastructure.md), the CCNA lab, and
  [Chapter 02](02-catalyst-campus-switching-and-resiliency.md) for the campus switching
  background.

**Knowledge checks:**

1. Which LACP mode pairs form a bundle, and which do not?
2. Name four settings that must match on every member of an EtherChannel.
3. Which of the three VLAN lists in `show interfaces trunk` drops a VLAN that is allowed but
   missing from the switch's VLAN database?
4. An SVI is `up/down`. Name two causes.
5. Why does an IP phone port carry two VLANs while staying an access port?
6. Which CDP and LLDP fields check a documented link, and which command shows the far-end
   port?
7. What does extended ping let you set that a plain ping does not, and why does the source
   address matter on a router with many interfaces?
8. How is the root bridge elected, and what does `spanning-tree vlan 10 root primary`
   actually set?
9. Name the Rapid PVST+ port roles and port states, and the state an alternate port is in.
10. What is the difference between root guard, loop guard, and BPDU guard: where does each
    go, and what does each protect against?

## Hands-On Lab

### Lab 11.1 — Trunks, an LACP EtherChannel, routed ports, and SVIs

**Goal.** Bundle the two links between sw1 and sw2 with LACP, check every trunk, use a
switch port as a Layer 3 interface, and route between VLANs on SVIs.

| Objective | Topic |
| --- | --- |
| 2.1 | Configure network infrastructure connectivity (switch-to-switch and switch-to-router) |
| 2.1.a | Layer 2/Layer 3 physical interfaces |
| 2.1.b | Layer 2 802.1Q trunk interfaces |
| 2.1.c | Layer 2/Layer 3 LACP port-channel/EtherChannel |
| 2.1.d | Switch virtual interface (SVI) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and pc2, from the baseline. Labs 11.2 to 11.5 say when
they continue from this lab's end state.

**Configure.**

1. Read the trunks of the baseline on sw1, sw2, and sw3, and the trunk to r1:

   ```text
   show interfaces trunk
   show interfaces Ethernet0/0 switchport
   show vlan brief
   ```

   Note the three VLAN lists of `show interfaces trunk`: allowed, allowed and active in the
   management domain, and forwarding (not pruned and not blocked by spanning tree). A VLAN
   that is allowed but not created on the switch is missing from the second list.

   Read the Layer 2 physical side too: `show interfaces status` gives each port's speed,
   duplex, and VLAN or `trunk`. On sw1 `e0/3`, add `description to sw3 e0/0`, and set
   `speed` and `duplex` if the image takes them (record it if not); return them to `auto`.
2. On sw1 and sw2, bundle `e0/1` and `e0/2` into `Port-channel1` with LACP. The members take
   the trunk settings of the port-channel. On each:

   ```text
   interface range Ethernet0/1 - 2
    shutdown
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
    switchport nonegotiate
    channel-group 1 mode active
   interface Port-channel1
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
    switchport nonegotiate
   interface range Ethernet0/1 - 2
    no shutdown
   ```

   Leave out the encapsulation lines where the image takes 802.1Q only. LACP forms a bundle
   with `active` on both ends or `active` against `passive`; `passive` against `passive`
   does not, and `on` bundles only against `on`. Every member must match in trunk or access
   mode, speed, duplex, allowed VLANs, and native VLAN.
3. On sw1 and sw2, turn on routing, add the default route that replaces `ip
   default-gateway`, and add the SVIs. sw1:

   ```text
   ip route 0.0.0.0 0.0.0.0 172.16.99.1
   ip routing
   interface Vlan10
    ip address 172.16.10.2 255.255.255.0
    no shutdown
   interface Vlan20
    ip address 172.16.20.2 255.255.255.0
    no shutdown
   interface Vlan30
    ip address 172.16.30.2 255.255.255.0
    no shutdown
   ```

   sw2: the same with `.3` in place of `.2`. The default route goes in first, so that an
   SSH session does not lose its return path when `ip routing` turns off `ip
   default-gateway`; to be safe, enter this step from the console.
4. Put pc1 on Block C and pc2 on Block D, so that both use sw1's SVIs as gateway.
5. A routed physical port, switch to router. The only cable from sw2 to r2 is a trunk, so
   for this test turn sw2 `e0/0` into a routed port and address r2's main interface:

   ```text
   ! sw2
   interface Ethernet0/0
    no switchport
    ip address 172.16.102.1 255.255.255.252
   ! r2
   interface Ethernet0/2
    ip address 172.16.102.2 255.255.255.252
   ```

   `172.16.102.0/30` is a test subnet outside the address plan. While sw2 `e0/0` is routed,
   r2's VLAN 99 subinterface has no trunk to ride, so r2 is reached only by its console or
   from sw2. Undo after the test: on r2, `no ip address` on `Ethernet0/2`; on sw2,
   `default interface Ethernet0/0`, then the trunk lines of Lab 999.3 for it. If the image
   refuses `no switchport`, record it and skip this step.
6. A Layer 3 EtherChannel, briefly. On sw1 and sw2, turn `Port-channel1` into a routed
   bundle and back:

   ```text
   ! sw1 (sw2 the same with .2)
   interface range Ethernet0/1 - 2
    shutdown
   no interface Port-channel1
   interface Port-channel1
    no switchport
    ip address 172.16.112.1 255.255.255.252
   interface range Ethernet0/1 - 2
    no switchport
    channel-group 1 mode active
    no shutdown
   ```

   `172.16.112.0/30` is a test subnet outside the address plan. While the bundle is routed,
   no VLAN crosses between sw1 and sw2, and sw2's VLAN 99 path is only through sw3. Ping
   `172.16.112.2` from sw1, read `show etherchannel summary` (the port-channel flags `RU`, routed
   and in use), then undo: shut the members, `no channel-group 1` on them, `no interface
   Port-channel1`, `default interface range Ethernet0/1 - 2`, `shutdown` on both again, and
   step 2. The order above, members shut before the port-channel goes, applies to the first
   conversion too; if the image refuses `no interface Port-channel1` while members still
   name it, remove `channel-group 1` from them first. If the image refuses `no switchport`
   on a member, record it and skip this step.

**Positive test.**

- `show etherchannel summary` on sw1 and sw2 shows `Po1(SU)` with both members `(P)`, and
  `show lacp neighbor` shows the other switch on both ports. `show interfaces trunk` lists
  `Po1`, not `Et0/1` or `Et0/2`.
- `show ip interface brief` on sw1 and sw2 shows `Vlan10`, `Vlan20`, and `Vlan30` `up/up`.
- From pc1, ping `172.16.10.2`, then pc2 at `172.16.20.100`: VLAN 10 to VLAN 20 is routed by
  sw1. `traceroute 172.16.20.100` from pc1 shows two lines, `172.16.10.2` and then
  `172.16.20.100`: one routed hop.
- In step 5, `ping 172.16.102.2` from sw2 succeeds, and `show interfaces Ethernet0/0
  switchport` on sw2 says `Switchport: Disabled`.
- After steps 5 and 6 are undone, sw1, sw2, and sw3 still reach `172.16.99.1`, and SSH to
  sw2 from `admin-201` works (on Packet Tracer, from sw1).

**Negative test.** Stage each fault, read it, and undo it before the next:

1. On sw1 and sw2, `channel-group 1 mode passive` on both members: no bundle forms. Read
   `show etherchannel summary` and `show lacp internal`. Members flagged `(I)` still forward
   as two separate trunks, and spanning tree blocks one, so traffic still flows; members
   flagged `(s)` carry nothing. Set both back to `active`.
2. On sw2 `Ethernet0/2` only, `switchport trunk native vlan 99`. Read the member's flag
   (suspended, or stand-alone) and the log. Undo.
3. On sw1, shut both members, `no channel-group 1`, then `channel-group 1 mode on` on both
   and `no shutdown`. IOS does not let one group mix `on` with LACP, so change both members.
   sw1 bundles without LACP; sw2's members wait for LACP and stay `(I)` or `(s)`, and sw1's
   EtherChannel misconfiguration guard may err-disable its side (`channel-misconfig`).
   Read both ends and the log. Undo: the same steps back to `mode active`, and `shutdown`
   and `no shutdown` on `Port-channel1` if it was err-disabled.
4. On sw1, `switchport trunk allowed vlan remove 20` on `Port-channel1`. Nothing breaks:
   sw2's `Vlan20` stays up through its trunks to sw3 and r2, and VLAN 20 between sw1 and sw2
   now runs through sw3. Read `show interfaces trunk` on both: on sw1, VLAN 20 is gone from
   all three lists of `Po1`; on sw2 it is still allowed and forwarding, because each end
   sets its own allowed list and sw1 drops what sw2 sends. Read `show spanning-tree vlan 20`
   on sw3, where both uplinks now forward because the loop is gone in VLAN 20. Undo with
   `switchport trunk allowed vlan add 20`.
5. On sw1, `no vlan 30`. `Vlan30` goes `up/down`, VLAN 30 leaves the active list of every
   trunk on sw1, and srv3's port `e1/0` goes inactive. Read all three, and `show vlan brief`
   on sw2, which should still have VLAN 30. Recreate it with `vlan 30` and `name Servers`.
6. On sw1, `no ip routing`. pc1 can no longer reach pc2. Read `show ip route`. Undo with
   `ip routing`, and add `ip route 0.0.0.0 0.0.0.0 172.16.99.1` again if it is gone.

**Evidence.** The baseline trunks of step 1, the EtherChannel and LACP outputs, the SVIs,
the ping and traceroute of the positive test, the routed port and routed bundle, and for each
fault the output that showed it.

**Return to baseline.** Lab 999.4, unless a later lab continues from here.

### Lab 11.2 — Edge ports: hosts, access points, phones, virtualized hosts, and appliances

**Goal.** Configure the access ports of sw3 for each kind of host the exam names, and find
the fault when a host lands in the wrong VLAN or a bundle does not form.

| Objective | Topic |
| --- | --- |
| 2.2 | Configure Layer 2 switch port attributes for edge-host connectivity (VLAN, PoE, port channel, and LACP) |
| 2.2.a | Desktop, printer, and IOT appliances |
| 2.2.b | Wireless access points (standalone and controller based) |
| 2.2.c | Voice over IP phone |
| 2.2.d | Virtualized hosts |
| 2.2.e | Network appliances |

**Uses.** sw3, pc1, and pc2, continuing from Lab 11.1 (sw1's SVIs are the gateways). For
step 5, a second link from sw3 `e1/1` to pc2, added in the emulator with pc2 stopped: on CML,
add an interface in the node's Interfaces pane; on GNS3, Configure, Network, and raise the
adapter count; on EVE-NG, Edit and raise the Ethernet count; then add the link. On
containerlab, add the link to the topology file and run `containerlab deploy --reconfigure`,
which rebuilds every node, so do it before you start (`containerlab tools veth create`
can add a link without a redeploy, where your version has it). On containerlab `<IF2>` is
`eth2`.
Packet Tracer cannot run step 5: its PC has one network card. On Packet Tracer, sw3's
`e1/2` and `e1/3`, which Chapter 999's map does not name, are `fa0/3` and `fa0/4`.

Run negative tests 1 and 2 after step 2, and negative tests 3 and 4 where their steps say,
before that step's undo.

**Configure.**

1. **Desktop, printer, and IoT.** On sw3, the port of pc1 (a desktop) and a port for a
   printer or IoT device, `e1/2`, with nothing connected:

   ```text
   interface Ethernet0/2
    description pc1 desktop
    switchport mode access
    switchport access vlan 10
    switchport nonegotiate
    spanning-tree portfast
    spanning-tree bpduguard enable
   interface Ethernet1/2
    description printer or IoT
    switchport mode access
    switchport access vlan 20
    switchport nonegotiate
    spanning-tree portfast
    spanning-tree bpduguard enable
    power inline auto
    shutdown
   ```

   VLAN 20 is the plan's Voice-IoT VLAN. A port with nothing connected stays shut down. An
   IoT device or a small printer may draw PoE (`power inline auto`). A desktop does not: on
   a desktop-only port, `power inline never` stops the switch from offering power. It is not
   set on `e0/2`, because step 2 puts a phone there.
2. **IP phone.** On sw3 `e0/2`, pc1's port, add a voice VLAN, as if pc1 were plugged into a
   phone's PC port:

   ```text
   interface Ethernet0/2
    switchport voice vlan 20
    power inline auto
   ```

   The phone learns VLAN 20 from CDP (or LLDP-MED) and tags its own traffic; pc1 stays
   untagged in VLAN 10. The port stays an access port: the voice VLAN is the one tagged VLAN
   it carries besides the untagged data VLAN. If the image rejects `power inline`, record
   it. Read `show interfaces Ethernet0/2 switchport` (the access and voice VLANs) and `show
   power inline`.
3. **Access point.** One port, `e1/3`, with nothing connected, configured first for a
   controller-based AP and then for a standalone one:

   ```text
   interface Ethernet1/3
    description AP, controller based (local mode)
    switchport mode access
    switchport access vlan 99
    switchport nonegotiate
    spanning-tree portfast
    power inline auto
    shutdown
   ```

   A controller-based AP in local mode tunnels client traffic to the controller with CAPWAP,
   so it needs one VLAN that reaches the controller. A standalone (autonomous) AP puts each
   WLAN on its own VLAN, so its port is a trunk. So is the port of a FlexConnect AP, which is
   controller based but switches client traffic locally:

   ```text
   interface Ethernet1/3
    description AP, standalone or FlexConnect
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 99
    switchport trunk allowed vlan 10,20,99
    switchport nonegotiate
    spanning-tree portfast trunk
    power inline auto
    shutdown
   ```

   Enter the first, read `show running-config interface Ethernet1/3`, then replace it with
   the second (`default interface Ethernet1/3` first). The native VLAN 99 is a deliberate
   exception to the lab's native VLAN 999: the AP takes its own management address
   untagged. Access points draw PoE, often 802.3at or 802.3bt for the newer models. An AP
   with two uplinks, or a controller, may also bundle them with LACP, as in step 5.
4. **Virtualized host.** A hypervisor with VMs in several VLANs takes a trunk, often over
   an LACP bundle of two or more uplinks (step 5 builds one). Make pc2's
   port a trunk and give pc2 VLAN subinterfaces, as a hypervisor's virtual switch would:

   ```text
   ! sw3
   interface Ethernet0/3
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20
    switchport nonegotiate
    spanning-tree portfast trunk
   ```

   An image that refuses `spanning-tree portfast trunk` wants `spanning-tree portfast edge
   trunk` (Lab 11.5 step 5).

   On pc2, as root:

   ```text
   ip addr flush dev <IF>
   ip link add link <IF> name <IF>.10 type vlan id 10
   ip link add link <IF> name <IF>.20 type vlan id 20
   ip link set <IF>.10 up
   ip link set <IF>.20 up
   ip addr add 172.16.10.110/24 dev <IF>.10
   ip addr add 172.16.20.100/24 dev <IF>.20
   ```

   On Packet Tracer, configure sw3's side only, and record that neither the PC nor the
   Server can tag. Run the positive test of step 4 and negative test 3, then undo: `ip link
   del <IF>.10`, `ip link del <IF>.20`, Block D on pc2, and on sw3 `default interface
   Ethernet0/3` and the access lines of Lab 999.3.
5. **Network appliance with an LACP bundle.** An appliance such as a server, a firewall, or
   a storage array often has two links in an LACP bundle. On sw3, bundle `e0/3` and `e1/1`
   to pc2:

   ```text
   interface range Ethernet0/3 , Ethernet1/1
    shutdown
    switchport mode access
    switchport access vlan 20
    channel-group 2 mode active
   interface Port-channel2
    switchport mode access
    switchport access vlan 20
   interface range Ethernet0/3 , Ethernet1/1
    no shutdown
   ```

   On pc2, as root, a bond in 802.3ad (LACP) mode over its two interfaces, `<IF>` and
   `<IF2>`:

   ```text
   ip addr flush dev <IF>
   ip link add bond0 type bond mode 802.3ad miimon 100 lacp_rate fast
   ip link set <IF> down
   ip link set <IF2> down
   ip link set <IF> master bond0
   ip link set <IF2> master bond0
   ip link set bond0 up
   ip addr add 172.16.20.100/24 dev bond0
   ip route replace default via 172.16.20.2
   ```

   If the kernel has no bonding support, record it and read sw3's side alone: the members stay
   `(I)` or `(s)` with no partner. If the bond does not form and `/proc/net/bonding/bond0`
   shows an unknown speed or duplex, as virtual network cards can, run `ethtool -s <IF> speed
   1000 duplex full` on both members, set each down and up again so that the bond reads the new
   values, or give pc2 another type of card. Run the positive test of step 5 and negative test
   4, then undo: on pc2, `ip link del bond0` (which takes its members down), `ip link set <IF>
   up`, `ip link set <IF2> down`, and Block D; on sw3, shut the members, `no interface
   Port-channel2`, `default interface range Ethernet0/3 , Ethernet1/1`, and the access lines of
   Lab 999.3 on `e0/3`. On EVE-NG and containerlab, a reset does not remove the link and
   network card you added: delete them, and put the containerlab topology file back.
6. **Unused ports.** On sw3, put every port with no host or link in VLAN 999 and shut it:
   `e1/1` once step 5 is undone, and `e1/0` unless the east-west variant uses the direct
   link. On Packet Tracer, use the unused `fa0/x` ports instead. For example:

   ```text
   interface Ethernet1/1
    description unused
    switchport mode access
    switchport access vlan 999
    shutdown
   ```

   A device plugged into such a port gets no link, and if the port is ever enabled by
   mistake, it lands in a VLAN with no gateway and no hosts.

**Paper part: PoE.** An emulator has no power. Answer from Cisco's documents or a real
switch, and name the source: the power classes of 802.3af, 802.3at, and 802.3bt, and the
watts at the switch port for each; what `power inline auto`, `power inline never`, and
`power inline static max <milliwatts>` do; and what `show power inline` reports. On Packet Tracer, connect
an IP phone to a 3650 port and record `show power inline`.

**Positive test.**

- `show interfaces status` on sw3 shows each port in its VLAN (`trunk` for the trunks).
- `show interfaces Ethernet0/2 switchport` shows access VLAN 10 and voice VLAN 20, and pc1
  still pings `172.16.10.2`.
- In step 4, pc2 pings `172.16.10.2` from `<IF>.10` and `172.16.20.2` from `<IF>.20`, and
  `show mac address-table interface Ethernet0/3` on sw3 shows pc2's MAC address in both
  VLANs.
- In step 5, `show etherchannel summary` on sw3 shows `Po2(SU)` with both members `(P)`, `cat
  /proc/net/bonding/bond0` on pc2 shows sw3's system MAC address (`Partner Mac Address`, under
  `802.3ad info`), and pc2 pings `172.16.20.2` with either link down. Take a link down on pc2
  (`ip link set <IF2> down`), which `miimon` sees at once; shutting it on sw3 may not take
  pc2's end down on an emulator, and then failover waits for LACP (about 3 seconds with
  `lacp_rate fast`). In the same way, sw3 may not see the link that you took down on pc2, and
  may send to it until its own LACP timeout (90 seconds at the normal rate): wait that long
  before you call the test failed. Record the loss.

**Negative test.** Stage each fault, read it, and undo it before the next:

1. pc1's port in the wrong VLAN: `switchport access vlan 30` on sw3 `e0/2` (not 20, the
   voice VLAN of that port). pc1 cannot ping its gateway, and `show mac address-table` shows
   its MAC in VLAN 30. Undo.
2. A VLAN that does not exist: `switchport access vlan 50` on `e0/2`. Read `show interfaces
   Ethernet0/2 switchport` and the log (the switch may create VLAN 50, or call the port
   inactive). Undo, and `no vlan 50` if it was created.
3. In step 4, leave VLAN 10 out of the trunk's allowed list: `<IF>.10` gets nothing. Undo.
4. In step 5, set pc2's bond to round robin: `ip link del bond0`, then `ip link add bond0
   type bond mode balance-rr miimon 100` (no `lacp_rate`, which only 802.3ad accepts), and
   the remaining lines of step 5. sw3 gets no LACP partner, and its members are suspended
   or stand-alone. Read both sides. Undo the same way, with the `ip link add` line of step
   5.

**Evidence.** The running configuration of each edge port, `show interfaces status`, `show
interfaces switchport` for the phone port, the trunk and bond outputs, the PoE answers, and
for each fault the output that showed it.

**Return to baseline.** Lab 999.4.

### Lab 11.3 — Validate the documentation with CDP and LLDP

**Goal.** Check Chapter 999's Links table against what CDP and LLDP report, and find a link
that is documented wrongly.

| Objective | Topic |
| --- | --- |
| 2.3 | Validate the accuracy of network documentation using CDP and LLDP |

**Uses.** All network devices, from the baseline or from Lab 11.1's end state. In the
east-west variant, sw4 too; on CML-Free, stop r2 then and mark its rows not checked, or
check the sw4 rows in a separate pass.

**Configure.**

1. CDP is on by default on IOS. On every network device, check it and turn on LLDP, which is
   off by default:

   ```text
   show cdp
   lldp run
   ```

2. On each device, read its neighbors:

   ```text
   show cdp neighbors
   show cdp neighbors detail
   show lldp neighbors
   show lldp neighbors detail
   ```

3. Fill in a table with one row for each link of Chapter 999's Links table: the documented
   ends, the ends CDP reports (Device ID, Local Intrf, Port ID), the ends LLDP reports, and
   whether they agree. Add the platform, software version, and management address from the
   detail output for each neighbor.
4. On the trunk to r1, read whether sw1 logs `%CDP-4-NATIVE_VLAN_MISMATCH`: the router has
   no native-VLAN subinterface, and Chapter 999 says a mismatch log may appear there.
   Record what yours does.
5. Optionally, on pc1, install and start `lldpd`: `apk add lldpd` and `rc-service lldpd
   start` on Alpine; `apt-get update` and `apt-get install lldpd` on Ubuntu, which starts
   it; or run `lldpd` directly where the image has no init system. sw3 then lists pc1 under
   LLDP. Record whether it also appears under CDP: lldpd sends CDP only when started with
   `-c`, which the service's options file may set.

**Positive test.** Every link between network devices that is up (r1 to r2, r1 to sw1, r2
to sw2, sw1 to sw2, sw1 and sw2 to sw3, and the sw4 links in the east-west variant) appears
in your table with both ends agreeing between documentation, CDP, and LLDP. Links to hosts
and to `ext` show no neighbor, because those ends send neither protocol (pc1 under LLDP if
lldpd runs); check them with `show mac address-table` instead. A shut link does not appear,
and you say why: from the baseline that includes sw1 to sw2 link 2, which from Lab 11.1's
end state is up as a member of `Po1` and appears on both `e0/1` and `e0/2`.

**Negative test.** Stage each fault and undo it before the next:

1. A wrong document. Ask a partner to swap sw3's two uplinks in the emulator, or not,
   without telling you: sw3 `e0/0` to sw2 `e0/3`, and sw3 `e0/1` to sw1 `e0/3`. Find any
   swap from CDP alone and record the rows that no longer match the table. Put the cables
   back and check that the table matches again. On Packet Tracer, move the cables in the
   same way. Working alone, make the swap and check it the next day.
2. On sw3 `e0/0`, `no cdp enable`: sw1 keeps sw3 until the CDP hold time runs out (180
   seconds by default), then loses it under CDP but keeps it under LLDP. `clear cdp table`
   on sw1 shortens the wait. Undo.
3. On sw3 `e0/0`, `no lldp transmit`: after the LLDP hold time (120 seconds by default), or
   `clear lldp table` on sw1, sw1 loses sw3 under LLDP. Undo with `lldp transmit`.
4. On sw1, `no cdp run`, and read `show cdp neighbors` on sw1, sw2, and sw3. Note how long
   sw3 keeps sw1 (the hold time). Undo with `cdp run`.

**Evidence.** Your table, with the outputs behind it, and for each fault what changed.

**Return to baseline.** Lab 999.4 (or `no lldp run` everywhere and stop `lldpd` on pc1, if
you continue).

### Lab 11.4 — Troubleshoot with show commands, logs, ping, traceroute, and packet capture

**Goal.** Find staged faults in Layer 2 and Layer 3 connectivity with the tools the exam
names, and read a packet capture.

| Objective | Topic |
| --- | --- |
| 2.4 | Troubleshoot basic Layer 2/Layer 3 connectivity and device operations using show commands (including show logs), ping, extended ping, trace route, and packet capture output |

**Uses.** r1, sw1, sw2, sw3, pc1, and pc2, continuing from Lab 11.1 (`Port-channel1` and the
SVIs). The packet capture tool of your platform.

**Configure.**

1. On every switch, keep the log in a buffer with timestamps, so that `show logging` has
   the events:

   ```text
   service timestamps log datetime msec
   logging buffered 64000 informational
   ```

2. Learn the healthy state, and keep it as the reference for the faults. Read the device
   too: `show version` (image, uptime, and the reason for the last reload), `show processes
   cpu sorted`, `show inventory`, and the error counters of `show interfaces`.
   - On sw1: `show ip interface brief`, `show interfaces status`, `show vlan brief`, `show
     interfaces trunk`, `show etherchannel summary`, `show mac address-table dynamic`, `show
     ip arp`, `show ip route`, `show logging`.
   - On pc1: `ip addr`, `ip route`, `ip neigh`.
3. Extended ping and traceroute from sw1. In privileged EXEC mode, enter `ping` alone and
   answer the prompts: target `172.16.99.1`, repeat 20, size 1400, source `Vlan10`, and set
   the DF bit. The other prompts set the timeout, the type of service, the data pattern, and
   a sweep of sizes. Then the one-line form, and a traceroute:

   ```text
   ping 172.16.99.1 source Vlan10 repeat 20 size 1400 df-bit
   traceroute 172.16.20.100
   ```

   Then `ping 172.16.99.1 source Vlan99`. Expect the ping sourced from `Vlan10` to fail and
   the one from `Vlan99` to succeed: r1 has no route back to `172.16.10.0/24` yet. That is
   the point of choosing the source: on any router or Layer 3 switch, the reply returns to
   the source address, so the source tests the return route for that subnet.
4. Capture. On the link from sw3 `e0/2` to pc1, start a capture with your platform's tool,
   and on the sw3 uplink that `show spanning-tree vlan 10` on sw3 shows as its root port.
   The roots are still the defaults here; if sw3 is the root of VLAN 10, it has no root
   port: capture on `e0/0`, toward sw1, and record that sw3 won by its MAC address.
   On pc1, `ip neigh flush dev <IF>`, so that the ARP exchange is captured, then ping
   `172.16.20.100` and stop the captures. On Packet Tracer, use Simulation mode: Edit
   Filters, select ARP and ICMP only, and open a PDU at the trunk to see its 802.1Q header.
   Where the image supports it, an IOS XE embedded packet capture works too (not checked
   on IOL):

   ```text
   monitor capture CAP interface Ethernet0/2 both
   monitor capture CAP match any
   monitor capture CAP start
   monitor capture CAP stop
   show monitor capture CAP buffer brief
   ```

   In the capture, find the ARP request for `172.16.10.2` and its reply, the ICMP echo
   request and reply, and on the uplink the 802.1Q tag with its VLAN ID. A frame in the
   native VLAN carries no tag.

**Positive test.** The reference outputs of step 2, the two pings of step 3 with the reason
one fails, the traceroute hops, and a capture with the frames of step 4 identified.

**Negative test.** Ask a partner to stage these, or stage them yourself in a random order and
leave a gap before you look. For each, start from a symptom ("pc1 cannot reach pc2"), say
which tool you used first and why, and record the output that pointed to the cause. Undo
each before the next.

1. sw3 `e0/2` shut down.
2. pc1's mask set to `/25` with address `172.16.10.200` (gateway `.2` now off-subnet).
3. VLAN 20 removed from the allowed list of both sw3 uplinks, `e0/0` and `e0/1`. Removing
   it from one alone causes no outage: spanning tree moves VLAN 20 to the other path.
4. `Vlan20` on sw1 shut down.
5. A static ARP entry on pc1 for `172.16.10.2` with a wrong MAC address (`ip neigh replace
   172.16.10.2 lladdr 00:00:5e:00:53:01 dev <IF>`, with `iproute2`); remove it with `ip
   neigh del 172.16.10.2 dev <IF>`, because `ip neigh flush` skips permanent entries.
6. On sw1, `ip route 172.16.20.0 255.255.255.0 Null0`. The connected route still wins:
   record why (prefix length is the same; a connected route has administrative distance 0).
   Then change it to `ip route 172.16.20.100 255.255.255.255 Null0` and find the fault from
   `show ip route 172.16.20.100` and traceroute.
7. A duplex mismatch, where the image takes `duplex`: `duplex half` on sw3 `e0/0` only.
   Find it from the duplex line and the error and collision counters of `show interfaces`
   on both ends, and any `%CDP-4-DUPLEX_MISMATCH` log.

**Evidence.** Steps 2 to 4, and for each fault the symptom, the tool, and the output.

**Return to baseline.** Lab 999.4.

### Lab 11.5 — Rapid PVST+: roots, roles, states, PortFast, and the guards

**Goal.** Set the roots of the address plan, predict and read every port's role and state,
and protect the edges and the root with PortFast and the guards.

| Objective | Topic |
| --- | --- |
| 2.5 | Configure operations of the Rapid Per VLAN Spanning Tree Protocol (Rapid PVST+) |
| 2.5.a | Root port, root bridge (primary/secondary), and other port names |
| 2.5.b | Port states and roles |
| 2.5.c | PortFast |
| 2.5.d | Root guard, loop guard, and BPDU guard |

**Uses.** sw1, sw2, sw3, pc1, and pc2, continuing from Lab 11.1 (`Port-channel1`). In the
east-west variant, sw4 and pc3 too; on CML-Free, stop r2, which this lab does not use.

**Configure.**

1. Before you change anything, read `show spanning-tree summary` and `show spanning-tree
   vlan 10` on each switch. Record the mode, the root bridge of VLANs 10 and 20, and why it
   won. The bridge ID is the priority (a multiple of 4096) plus the VLAN number as the
   extended system ID, then the MAC address; the lowest bridge ID wins. Default priority
   32768 in VLAN 10 shows as 32778.
2. On sw1, sw2, and sw3 (and sw4):

   ```text
   spanning-tree mode rapid-pvst
   ```

3. Set the roots of the address plan. sw1:

   ```text
   spanning-tree vlan 10,30,99,100,999 root primary
   spanning-tree vlan 20 root secondary
   ```

   sw2:

   ```text
   spanning-tree vlan 20 root primary
   spanning-tree vlan 10,30,99,100,999 root secondary
   ```

   Read the priorities the macros set with `show running-config | include spanning-tree
   vlan`: `root primary` sets 24576, or 4096 below the current root's priority if that is
   lower; `root secondary` sets 28672.
4. **Predict, then read.** Before you look, write down for VLANs 10 and 20 the role and
   state of every port on sw1, sw2, and sw3: root port, designated port, or alternate, and
   forwarding, learning, or discarding. Then check with `show spanning-tree vlan 10` and
   `show spanning-tree vlan 20` on each. Expect sw3's root port to point at sw1 in VLAN 10
   and at sw2 in VLAN 20, with its other uplink alternate and discarding. Note the cost of
   `Po1` against a single link, and its link type (`P2p`). In the east-west variant with the
   direct link, predict which end of sw3 to sw4 is alternate.

   The other port names: a **backup** port is a second port of the same switch on a shared
   segment, so it cannot appear on this lab's point-to-point links; a shut port has the
   **disabled** role, though `show spanning-tree vlan` leaves a shut port out; a PortFast port shows `Edge` in its type. The legacy 802.1D states
   disabled, blocking, and listening all map to the Rapid PVST+ state **discarding**.
5. **PortFast and BPDU guard** on the edge ports of sw3 (and sw4), per port:

   ```text
   interface range Ethernet0/2 - 3
    spanning-tree portfast
    spanning-tree bpduguard enable
   ```

   or globally with `spanning-tree portfast default` and `spanning-tree portfast bpduguard
   default`, which apply to every access port. Images that want the `edge` keyword take
   `spanning-tree portfast edge`, `spanning-tree portfast edge trunk`, `spanning-tree
   portfast edge default`, and `spanning-tree portfast edge bpduguard default`; record
   which form yours takes. Read `show spanning-tree interface Ethernet0/2 detail`.
6. **Root guard** on the distribution ports that face the access layer, so that no access
   switch can become root. sw1 `e0/3` and sw2 `e0/3` (and sw1 `e1/1`, sw2 `e1/0` for sw4):

   ```text
   interface Ethernet0/3
    spanning-tree guard root
   ```

7. **Loop guard** on sw3's uplinks, so that a port that stops receiving BPDUs is not moved
   to forwarding:

   ```text
   interface range Ethernet0/0 - 1
    spanning-tree guard loop
   ```

   or globally with `spanning-tree loopguard default`. In the east-west variant, set it on
   sw4's uplinks too, and on sw3 `e1/0` and sw4 `e1/0` with the direct link.

**Positive test.**

- `show spanning-tree root` on every switch names sw1 as root of VLANs 10, 30, 99, 100, and
  999, and sw2 of VLAN 20.
- Your prediction of step 4 matches, or you can explain each difference.
- Shut sw3 `e0/0`, so that sw3 sees its own link go down: its alternate port to sw2 becomes
  its root port for VLAN 10 within a second or two, and a continuous ping from pc1 to
  `172.16.10.2` loses no more than a few packets. Record how many. `no shutdown` again.
  Shutting sw1's end instead may leave sw3's end up on an emulator; loop guard then blocks
  `e0/0` after about 6 seconds of missed BPDUs before `e0/1` takes over.
- `show spanning-tree interface Ethernet0/2 portfast` on sw3 says enabled, and the port goes
  straight to forwarding when pc1's link comes up.

**Negative test.** Stage each fault, read it, and undo it before the next:

1. **Root guard.** On sw3, `spanning-tree vlan 10 priority 0`. sw1 and sw2 put their ports
   to sw3 in `root-inconsistent` for VLAN 10: read `show spanning-tree inconsistentports`
   and the `%SPANTREE-2-ROOTGUARD_BLOCK` log. sw3 becomes an island in VLAN 10, so pc1
   loses its gateway until the fault is undone. In the east-west variant with the direct
   link, sw4 makes `e1/0` its root port, sw1 `e1/1` and sw2 `e1/0` go `root-inconsistent`
   too, and sw4 and pc3 join the island. Remove the priority and read the ports recover on
   their own.
2. **BPDU guard.** On sw3, turn on `spanning-tree bpduguard enable` on `e1/0` in the
   east-west variant with the direct link, or temporarily on uplink `e0/1`. The BPDUs from
   the other switch put it in `err-disabled`. Read `show interfaces status err-disabled` and
   the log. Remove the line, then `shutdown` and `no shutdown`. To watch automatic recovery
   instead, set `errdisable recovery cause bpduguard` and `errdisable recovery interval 30`
   before you remove the line, remove it, and wait without shutting the port.
3. **Loop guard.** On sw2 `e0/3`, `spanning-tree bpdufilter enable`, so that sw2 stops
   sending BPDUs to sw3 in every VLAN. sw3's port `e0/1`, alternate in VLANs 10, 30, 99,
   100, and 999, would otherwise move to forwarding and make a loop; loop guard puts it in
   `loop-inconsistent` instead. In VLAN 20, where `e0/1` was sw3's root port, it goes
   `loop-inconsistent` too, and `e0/0` becomes the root port. Read `show spanning-tree
   inconsistentports`, `show spanning-tree vlan 20` on sw3, and the
   `%SPANTREE-2-LOOPGUARD_BLOCK` log. Remove the filter: the port recovers. Optionally
   repeat with loop guard off on sw3: after about 6 seconds (three missed hellos) `e0/1`
   becomes designated and, with no agreement from sw2, forwards after about 30 seconds,
   making a loop in every VLAN (on an emulator, a loop may not show as a storm).
4. **Without PortFast.** On sw3 `e0/2`, `spanning-tree portfast disable` (this also
   overrides a global PortFast default), shut and unshut the port, and time how long pc1
   waits before its first ping succeeds: expect about 30 seconds, discarding then learning
   then forwarding, because a host sends no agreement. Remove the line.
5. **Wrong root.** Change sw2's VLAN 10 priority to 4096. Read the new root, sw3's new root
   port, and how the traffic path of VLAN 10 now differs from the gateway on sw1. Undo with
   `spanning-tree vlan 10 root secondary`.

**Packet Tracer.** Its command lists have root guard, BPDU guard, BPDU filter, and PortFast,
but no loop guard and no `errdisable recovery`: step 7, negative test 3, and the automatic
recovery of negative test 2 are paper parts. Find a disabled port with `show interfaces
status`.

**Evidence.** The default state of step 1, your prediction and the outputs of step 4, the
positive tests, and for each fault the inconsistent ports, the logs, and the recovery.

**Return to baseline.** Lab 999.4.

## Lab Verification

Complete this sign-off once Labs 11.1 to 11.5 have been run end to end on at least one
platform. Until then the labs are unverified: this chapter was written from the exam topics
and Chapter 999, and no lab of it has been run.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter covers domain 2.0 of the CCNA v2.0 exam topics with one lab for each of its
five objectives: infrastructure links, edge ports, CDP and LLDP, troubleshooting tools, and
Rapid PVST+.

- [ ] Can build and verify an 802.1Q trunk and read its three VLAN lists.
- [ ] Can bundle links with LACP, Layer 2 and Layer 3, and find why a member will not join.
- [ ] Can route between VLANs on SVIs, and use a switch port as a routed port.
- [ ] Can configure edge ports for desktops, IoT, access points, phones, virtualized hosts,
      and appliances.
- [ ] Can check a link table against CDP and LLDP.
- [ ] Can find a fault with show commands, the log, extended ping, traceroute, and a capture.
- [ ] Can set the Rapid PVST+ roots, predict every port's role and state, and use PortFast,
      BPDU guard, root guard, and loop guard.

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
baseline, except where a Uses line says a lab continues from the one before it.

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
  and `.3`. The gateway addresses `.1` belong to HSRP and VRRP, which the routing chapter
  adds (objective 3.4); until then a client in these labs uses `.2`, sw1's SVI, as its
  gateway.
- Lab 11.2 builds the edge ports of sw3.
- Lab 11.5 sets the Rapid PVST+ roots of the address plan: sw1 is the primary root of VLANs
  10, 30, 99, and 100 and the secondary of VLAN 20; sw2 the reverse.

Labs 11.2 to 11.5 each say whether they start from the baseline or continue from Lab 11.1.
Lab 999.4 resets everything.

### Shared prerequisites

- The baseline of Chapter 999 (Lab 999.3), and Chapter 999's interface map for images other
  than IOL.
- Lab 999.2's record of whether the switch image routes. If it does not, Lab 11.1's SVI
  steps and the Layer 3 EtherChannel step cannot be run on that platform: record that, and
  run the rest.
- A shell with root rights on the Linux nodes, as in Chapter 10. Blocks A and B of
  Chapter 10 are used here too: Block B with the gateway changed is written out where it is
  used.
- For the packet captures of Lab 11.4, the capture tool of your platform: CML's link
  capture, Wireshark from GNS3 or EVE-NG, `tcpdump` in the node's network namespace on
  containerlab, or Simulation mode on Packet Tracer.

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
- **Emulators have no PoE and no phones.** Lab 11.2 configures the voice VLAN and PoE
  commands where the image takes them, reads `show power inline` on Packet Tracer's 3650,
  which has PoE, and has a paper part for the rest. Neither PoE on Packet Tracer nor the IOL
  response to `power inline` was checked.
- **An LACP partner for a host.** An appliance with two links in an LACP bundle needs a
  host that can bond. Lab 11.2 uses a Linux bond on pc2 with a second link; Packet Tracer's
  PC has one network card, so that step is not run there.
- **The east-west variant.** If the baseline includes sw4 (Chapter 999, *The east-west
  variant*), Labs 11.3 and 11.5 have extra rows for it. With the direct link, spanning tree
  has a second loop to block.

## Implementation and Automation

Commands are in the order to enter them, with the addresses of Chapter 999 and IOL
interface names. The placeholders are those of Chapter 999, and `<IF>` is a Linux node's
interface (often `eth0`).

**Block C, pc1 on VLAN 10 with sw1's SVI as gateway (Linux, as root):**

```text
ip addr flush dev <IF>
ip addr add 172.16.10.100/24 dev <IF>
ip route add default via 172.16.10.2
```

**Block D, pc2 on VLAN 20 with sw1's SVI as gateway:**

```text
ip addr flush dev <IF>
ip addr add 172.16.20.100/24 dev <IF>
ip route add default via 172.16.20.2
```

Stop any DHCP client first, as Chapter 10 says. On Packet Tracer, set the same values in
the PC's IP Configuration window.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| `Port-channel1` is down, members flagged `(I)` or `(s)` | The far end has no LACP, or the members differ in mode, speed, VLANs, or native VLAN | `show etherchannel summary`, `show lacp neighbor`, `show running-config interface` on both ends |
| Members flagged `(P)` on one end and `(D)` on the other | One end is `mode on`, the other `active` or `passive` | `show etherchannel detail` |
| Two LACP ends both `passive` | Neither starts the negotiation | `show lacp internal` |
| A VLAN does not cross a trunk | Not in the allowed list, not created, or pruned | `show interfaces trunk` (the three VLAN lists), `show vlan brief` |
| An SVI is `down/down` | Its VLAN does not exist, or no port in that VLAN is up and forwarding | `show vlan brief`, `show interfaces trunk`, `show spanning-tree vlan` |
| A switch loses the shared lab after `ip routing` | `ip default-gateway` no longer applies | `show ip route`; add the default route |
| An IP phone gets the data VLAN | No `switchport voice vlan`, or CDP or LLDP-MED off on the port | `show interfaces switchport`, `show cdp neighbors detail` |
| A neighbor is missing from CDP or LLDP | The protocol is off globally or on the port, or the link is down | `show cdp interface`, `show lldp`, `show lldp interface` |
| A port is `err-disabled` | BPDU guard, or another protection | `show interfaces status err-disabled`, the log |
| A port is `root-inconsistent` or `loop-inconsistent` | Root guard saw a better BPDU, or loop guard stopped receiving BPDUs | `show spanning-tree inconsistentports`, `show spanning-tree vlan <N>` |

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

**Uses.** r1, sw1, sw2, sw3, pc1, and pc2, from the baseline. Labs 11.2 to 11.5 say when
they continue from this lab's end state.

**Configure.**

1. Read the trunks of the baseline on sw1, sw2, and sw3, and the trunk to r1:

   ```text
   show interfaces trunk
   show interfaces Ethernet0/0 switchport
   show vlan brief
   ```

   Note the three VLAN lists of `show interfaces trunk`: allowed, allowed and active in the
   management domain, and forwarding (not pruned and not blocked by spanning tree).
2. On sw1 and sw2, bundle `e0/1` and `e0/2` into `Port-channel1` with LACP. The members take
   the trunk settings of the port-channel. On each:

   ```text
   interface range Ethernet0/1 - 2
    shutdown
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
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

   Leave out the encapsulation lines where the image takes 802.1Q only. Optionally set
   `lacp port-priority` or `channel-group 1 mode passive` on sw2: `active` on one end is
   enough.
3. On sw1 and sw2, turn on routing, add the default route that replaces `ip
   default-gateway`, and add the SVIs. sw1:

   ```text
   ip routing
   ip route 0.0.0.0 0.0.0.0 172.16.99.1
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

   sw2: the same with `.3` in place of `.2`.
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
   `default interface Ethernet0/0`, then the trunk lines of Lab 999.3 for it.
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
   across the bundle, read `show etherchannel summary` (the protocol flag `RU`, routed and
   in use), then undo: shut the members, `no interface Port-channel1`, `default interface
   range Ethernet0/1 - 2`, and step 2 again. If the image refuses `no switchport` on a
   member, record it and skip this step.

**Positive test.**

- `show etherchannel summary` on sw1 and sw2 shows `Po1(SU)` with both members `(P)`, and
  `show lacp neighbor` shows the other switch on both ports. `show interfaces trunk` lists
  `Po1`, not `Et0/1` or `Et0/2`.
- `show ip interface brief` on sw1 and sw2 shows `Vlan10`, `Vlan20`, and `Vlan30` `up/up`.
- From pc1, ping `172.16.10.2`, then pc2 at `172.16.20.100`: VLAN 10 to VLAN 20 is routed by
  sw1. `traceroute 172.16.20.100` from pc1 shows one hop, `172.16.10.2`.
- In step 5, `ping 172.16.102.2` from sw2 succeeds, and `show interfaces Ethernet0/0
  switchport` on sw2 says `Switchport: Disabled`.
- After steps 5 and 6 are undone, sw1, sw2, and sw3 still reach `172.16.99.1`, and SSH to
  sw2 from `admin-201` works.

**Negative test.** Stage each fault, read it, and undo it before the next:

1. On sw2, `channel-group 1 mode passive` on both members while sw1 is also `passive`: no
   bundle forms. Read `show etherchannel summary` and `show lacp internal`. Set sw1 back to
   `active`.
2. On sw2 `Ethernet0/2` only, `switchport trunk native vlan 99`. Read the member's flag
   (suspended, or stand-alone) and the log. Undo.
3. On sw1 `Ethernet0/2` only, `channel-group 1 mode on` (remove the old line first). sw1
   tries to bundle without LACP, sw2 waits for LACP. Read both ends. Undo.
4. On sw1, `switchport trunk allowed vlan remove 20` on `Port-channel1`. pc2 can still ping
   `172.16.20.2` (sw1's SVI is reached through sw3), but sw2's `Vlan20` may go down if no
   other VLAN 20 port is up on sw2. Read `show interfaces trunk` and `show ip interface
   brief` on sw2. Undo with `switchport trunk allowed vlan add 20`.
5. On sw1, `no vlan 30`. `Vlan30` goes `up/down`, and VLAN 30 leaves the active list of
   every trunk on sw1. Read both. Recreate it with `vlan 30` and `name Servers`.
6. On sw1, `no ip routing`. pc1 can no longer reach pc2. Read `show ip route`. Undo, and
   check that the default route is still there.

**Evidence.** The baseline trunks of step 1, the EtherChannel and LACP outputs, the SVIs,
the ping and traceroute of the positive test, the routed port and routed bundle, and for each
fault the output that showed it.

**Return to baseline.** Lab 999.4, unless the next lab continues from here.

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
step 5, a second link from sw3 `e1/1` to pc2, added in the emulator: on CML and EVE-NG add an
interface to pc2 and the link; on GNS3 the same; on containerlab add the link to the topology
file and redeploy. Packet Tracer cannot run step 5: its PC has one network card.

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
    shutdown
   ```

   VLAN 20 is the plan's Voice-IoT VLAN. A port with nothing connected stays shut down.
2. **IP phone.** On sw3 `e0/2`, pc1's port, add a voice VLAN, as if pc1 were plugged into a
   phone's PC port:

   ```text
   interface Ethernet0/2
    switchport voice vlan 20
    power inline auto
   ```

   The phone learns VLAN 20 from CDP (or LLDP-MED) and tags its own traffic; pc1 stays
   untagged in VLAN 10. If the image rejects `power inline`, record it. Read `show
   interfaces Ethernet0/2 switchport` (the access and voice VLANs) and `show power inline`.
3. **Access point.** Two ports, `e1/3` for each kind of AP, with nothing connected:

   ```text
   interface Ethernet1/3
    description AP, controller based (local mode)
    switchport mode access
    switchport access vlan 99
    spanning-tree portfast
   ```

   A controller-based AP in local mode tunnels client traffic to the controller with CAPWAP,
   so it needs one VLAN that reaches the controller. A standalone (autonomous) AP, or a
   FlexConnect AP that switches traffic locally, puts each WLAN on its own VLAN, so its port
   is a trunk:

   ```text
   interface Ethernet1/3
    description AP, standalone or FlexConnect
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 99
    switchport trunk allowed vlan 10,20,99
    spanning-tree portfast trunk
   ```

   Enter the first, read `show running-config interface Ethernet1/3`, then replace it with
   the second (`default interface Ethernet1/3` first). Leave it shut down.
4. **Virtualized host.** A hypervisor with VMs in several VLANs takes a trunk. Make pc2's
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

   On Alpine, `apk add iproute2` first if `type vlan` is refused. On Packet Tracer, use a
   Server with the port as a trunk, and record that the PC cannot tag. Undo after the test:
   `ip link del <IF>.10`, `ip link del <IF>.20`, Block D on pc2, and on sw3 `default interface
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
   ip link add bond0 type bond mode 802.3ad
   ip link set <IF> down
   ip link set <IF2> down
   ip link set <IF> master bond0
   ip link set <IF2> master bond0
   ip link set bond0 up
   ip addr add 172.16.20.100/24 dev bond0
   ip route add default via 172.16.20.2
   ```

   If the image has no bonding module, record it and read sw3's side alone: the members
   stay `(I)` or `(s)` with no partner. Undo after the test: on pc2, `ip link del bond0` and
   Block D; on sw3, shut the members, `no interface Port-channel2`, `default interface range
   Ethernet0/3 , Ethernet1/1`, the access lines of Lab 999.3 on `e0/3`, and `shutdown` on
   `e1/1`.

**Paper part: PoE.** An emulator has no power. Answer from Cisco's documents or a real
switch, and name the source: the power classes of 802.3af, 802.3at, and 802.3bt, and the
watts at the switch port for each; what `power inline auto`, `power inline never`, and
`power inline static max` do; and what `show power inline` reports. On Packet Tracer, connect
an IP phone to a 3650 port and record `show power inline`.

**Positive test.**

- `show interfaces status` on sw3 shows each port in its VLAN (`trunk` for the trunks).
- `show interfaces Ethernet0/2 switchport` shows access VLAN 10 and voice VLAN 20, and pc1
  still pings `172.16.10.2`.
- In step 4, pc2 pings `172.16.10.2` from `<IF>.10` and `172.16.20.2` from `<IF>.20`, and
  `show mac address-table interface Ethernet0/3` on sw3 shows pc2's MAC address in both
  VLANs.
- In step 5, `show etherchannel summary` on sw3 shows `Po2(SU)` with both members `(P)`,
  `cat /proc/net/bonding/bond0` on pc2 shows the partner's system MAC address, and pc2
  pings `172.16.20.2` with either link shut down on sw3.

**Negative test.** Stage each fault, read it, and undo it before the next:

1. pc1's port in the wrong VLAN: `switchport access vlan 20` on sw3 `e0/2`. pc1 cannot ping
   its gateway, and `show mac address-table` shows its MAC in VLAN 20. Undo.
2. A VLAN that does not exist: `switchport access vlan 50` on `e0/2`. Read `show interfaces
   Ethernet0/2 switchport` and the log (the switch may create VLAN 50, or call the port
   inactive). Undo, and `no vlan 50` if it was created.
3. In step 4, leave VLAN 10 out of the trunk's allowed list: `<IF>.10` gets nothing. Undo.
4. In step 5, set pc2's bond to `mode balance-rr` (delete and recreate the bond): sw3 gets no
   LACP partner, and its members are suspended or stand-alone. Read both sides. Undo.

**Evidence.** The running configuration of each edge port, `show interfaces status`, `show
interfaces switchport` for the phone port, the trunk and bond outputs, the PoE answers, and
for each fault the output that showed it.

**Return to baseline.** Lab 999.4, unless the next lab continues from here.

### Lab 11.3 — Validate the documentation with CDP and LLDP

**Goal.** Check Chapter 999's Links table against what CDP and LLDP report, and find a link
that is documented wrongly.

| Objective | Topic |
| --- | --- |
| 2.3 | Validate the accuracy of network documentation using CDP and LLDP |

**Uses.** All network devices, from the baseline or from Lab 11.1's end state. In the
east-west variant, sw4 too.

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
4. On the trunk to r1, compare the native VLAN CDP reports on sw1 with the baseline: the
   router has no native-VLAN subinterface, and Chapter 999 says a mismatch log is expected
   there.
5. Optionally, on pc1, install `lldpd` (`apk add lldpd` on Alpine, `apt-get install lldpd`
   on Ubuntu) and start it: sw3 then lists pc1 under LLDP but not CDP.

**Positive test.** Every link of the Links table that is up appears in your table with both
ends agreeing between documentation, CDP, and LLDP. The shut links (sw1 to sw2 link 2 in the
baseline, and the unused ports) do not appear, and you say why.

**Negative test.** Stage each fault and undo it before the next:

1. A wrong document. Recable sw3's two uplinks in the emulator: sw3 `e0/0` to sw2 `e0/3`,
   and sw3 `e0/1` to sw1 `e0/3`. Do not tell yourself which; ask a partner to do it, or do it
   and wait a day. Find the swap from CDP alone, and correct the table, not the cables. Put
   the cables back. On Packet Tracer, move the cables in the same way.
2. On sw3 `e0/0`, `no cdp enable`: sw1 loses sw3 under CDP but keeps it under LLDP. Undo.
3. On sw3 `e0/0`, `no lldp transmit`: sw1 loses sw3 under LLDP. Undo with `lldp transmit`.
4. On sw1, `no cdp run`, and read `show cdp neighbors` on sw1, sw2, and sw3. Note how long
   sw3 keeps sw1 (the hold time). Undo with `cdp run`.

**Evidence.** Your table, with the outputs behind it, and for each fault what changed.

**Return to baseline.** Lab 999.4 (or `no lldp run` everywhere, if you continue).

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

2. Learn the healthy state, and keep it as the reference for the faults:
   - On sw1: `show ip interface brief`, `show interfaces status`, `show vlan brief`, `show
     interfaces trunk`, `show etherchannel summary`, `show mac address-table dynamic`, `show
     ip arp`, `show ip route`, `show logging`.
   - On pc1: `ip addr`, `ip route`, `ip neigh`.
3. Extended ping and traceroute from sw1. In privileged EXEC mode, enter `ping` alone and
   answer the prompts: target `172.16.99.1`, repeat 20, size 1400, source `Vlan10`, and set
   the DF bit. Then the one-line form, and a traceroute:

   ```text
   ping 172.16.99.1 source Vlan10 repeat 20 size 1400 df-bit
   traceroute 172.16.20.100
   ```

   The ping sourced from `Vlan10` fails, though one sourced from `Vlan99` works: r1 has no
   route back to `172.16.10.0/24` yet. That is the point of choosing the source.
4. Capture. On the link from sw3 `e0/2` to pc1, start a capture with your platform's tool,
   then ping `172.16.20.100` from pc1 and stop it. On Packet Tracer, use Simulation mode with
   the ARP and ICMP filters. Where the image supports it, an IOS XE embedded packet
   capture works too (not checked on IOL):

   ```text
   monitor capture CAP interface Ethernet0/2 both
   monitor capture CAP match any
   monitor capture CAP start
   monitor capture CAP stop
   show monitor capture CAP buffer brief
   ```

   In the capture, find the ARP request for `172.16.10.2` and its reply, the ICMP echo
   request and reply, and on a trunk link (capture sw1 `e0/3` too) the 802.1Q tag with
   its VLAN ID. A capture on a native-VLAN frame shows no tag.

**Positive test.** The reference outputs of step 2, the two pings of step 3 with the reason
one fails, the traceroute hops, and a capture with the frames of step 4 identified.

**Negative test.** Ask a partner to stage these, or stage them yourself in a random order and
leave a gap before you look. For each, start from a symptom ("pc1 cannot reach pc2"), say
which tool you used first and why, and record the output that pointed to the cause. Undo
each before the next.

1. sw3 `e0/2` shut down.
2. pc1's mask set to `/25` with address `172.16.10.200` (gateway `.2` now off-subnet).
3. VLAN 20 removed from the allowed list of sw1 `e0/3`.
4. `Vlan20` on sw1 shut down.
5. A static ARP entry on pc1 for `172.16.10.2` with a wrong MAC address (`ip neigh replace
   172.16.10.2 lladdr 00:00:5e:00:53:01 dev <IF>`); remove it with `ip neigh flush dev
   <IF>`.
6. On sw1, `ip route 172.16.20.0 255.255.255.0 Null0`. The connected route still wins:
   record why (prefix length is the same; a connected route has administrative distance 0).
   Then change it to `ip route 172.16.20.100 255.255.255.255 Null0` and find the fault from
   `show ip route 172.16.20.100` and traceroute.

**Evidence.** Steps 2 to 4, and for each fault the symptom, the tool, and the output.

**Return to baseline.** Lab 999.4, unless the next lab continues from here.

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
east-west variant, sw4 and pc3 too.

**Configure.**

1. Before you change anything, read `show spanning-tree summary` and `show spanning-tree
   vlan 10` on each switch. Record the mode, the root bridge of VLANs 10 and 20, and why it
   won (lowest priority, then lowest MAC address).
2. On sw1, sw2, and sw3 (and sw4):

   ```text
   spanning-tree mode rapid-pvst
   ```

3. Set the roots of the address plan. sw1:

   ```text
   spanning-tree vlan 10,30,99,100 root primary
   spanning-tree vlan 20 root secondary
   ```

   sw2:

   ```text
   spanning-tree vlan 20 root primary
   spanning-tree vlan 10,30,99,100 root secondary
   ```

   Read the priorities the macros set with `show running-config | include spanning-tree
   vlan`: they set 24576 and 28672, or lower if another switch already has a lower one.
4. **Predict, then read.** Before you look, write down for VLANs 10 and 20 the role and
   state of every port on sw1, sw2, and sw3: root port, designated port, or alternate, and
   forwarding, learning, or discarding. Then check with `show spanning-tree vlan 10` and
   `show spanning-tree vlan 20` on each. Expect sw3's root port to point at sw1 in VLAN 10
   and at sw2 in VLAN 20, with its other uplink alternate and discarding. Note the cost of
   `Po1` against a single link, and its link type (`P2p`). In the east-west variant with the
   direct link, predict which end of sw3 to sw4 is alternate.
5. **PortFast and BPDU guard** on the edge ports of sw3 (and sw4), if Lab 11.2 has not set
   them, and as a global default:

   ```text
   interface range Ethernet0/2 - 3
    spanning-tree portfast
    spanning-tree bpduguard enable
   ```

   or globally `spanning-tree portfast default` and `spanning-tree portfast bpduguard
   default`, which apply to every access port. Read `show spanning-tree interface
   Ethernet0/2 detail`.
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

   or globally with `spanning-tree loopguard default`.

**Positive test.**

- `show spanning-tree root` on every switch names sw1 as root of VLANs 10, 30, 99, and 100,
  and sw2 of VLAN 20.
- Your prediction of step 4 matches, or you can explain each difference.
- Shut sw1 `e0/3`: sw3's alternate port to sw2 becomes its root port for VLAN 10 within a
  second or two, and a continuous ping from pc1 to `172.16.10.2` loses no more than a few
  packets. Record how many. `no shutdown` again.
- `show spanning-tree interface Ethernet0/2 portfast` on sw3 says enabled, and the port goes
  straight to forwarding when pc1's link comes up.

**Negative test.** Stage each fault, read it, and undo it before the next:

1. **Root guard.** On sw3, `spanning-tree vlan 10 priority 0`. sw1 and sw2 put their ports
   to sw3 in `root-inconsistent` for VLAN 10: read `show spanning-tree inconsistentports`
   and the `%SPANTREE-2-ROOTGUARD_BLOCK` log. Remove the priority and read the ports
   recover on their own.
2. **BPDU guard.** On sw3, turn on `spanning-tree bpduguard enable` on `e1/0` in the
   east-west variant with the direct link, or temporarily on uplink `e0/1`. The BPDUs from
   the other switch put it in `err-disabled`. Read `show interfaces status err-disabled` and
   the log. Remove the line, then `shutdown` and `no shutdown`. Optionally set
   `errdisable recovery cause bpduguard` and `errdisable recovery interval 30` and watch it
   recover.
3. **Loop guard.** On sw2 `e0/3`, `spanning-tree bpdufilter enable`, so that sw2 stops
   sending BPDUs to sw3. sw3's port `e0/1`, alternate in VLAN 10, would otherwise move to
   forwarding and make a loop; loop guard puts it in `loop-inconsistent` instead. Read `show
   spanning-tree inconsistentports` and the log. Remove the filter: the port recovers.
   Optionally repeat with loop guard off on sw3, and record what the port does (on an
   emulator, a loop may not show as a storm).
4. **Without PortFast.** Remove `spanning-tree portfast` from sw3 `e0/2`, shut and unshut
   it, and time how long pc1 waits before its first ping succeeds. Put PortFast back.
5. **Wrong root.** Change sw2's VLAN 10 priority to 4096. Read the new root, sw3's new root
   port, and how the traffic path of VLAN 10 now differs from the gateway on sw1. Undo with
   `spanning-tree vlan 10 root secondary`.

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

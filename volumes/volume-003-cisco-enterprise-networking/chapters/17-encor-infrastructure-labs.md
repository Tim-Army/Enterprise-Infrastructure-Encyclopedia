# Chapter 17: ENCOR Labs — Infrastructure

## Learning Objectives

- Troubleshoot static and dynamic 802.1Q trunks and EtherChannels, and configure RSTP, MST,
  root guard, and BPDU guard.
- Compare EIGRP and OSPF on the same links, configure multi-area OSPFv2 and OSPFv3 with
  summarization and filtering, and configure eBGP between directly connected neighbors.
- Describe and observe policy-based routing.
- Interpret NTP and PTP configurations, configure NAT and PAT with a pool, and configure
  VRRPv3 as a first hop redundancy protocol.
- Describe multicast routing: RPF, PIM sparse mode, IGMP, SSM, bidirectional PIM, and MSDP.

## Theory and Architecture

Domain 3.0 of the 350-401 ENCOR v1.2 exam topics, *Infrastructure*, is 30 percent of the
exam, the largest domain. It has three objectives, Layer 2, Layer 3, and IP services, with
eleven parts, and this chapter has one lab for each part. All labs run on the lab of
[Chapter 999](999-ccna-lab-infrastructure.md) and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 17.1 | 3.1.a Troubleshoot static and dynamic 802.1q trunking protocols | Configure and troubleshoot |
| 17.2 | 3.1.b Troubleshoot static and dynamic EtherChannels | Configure and troubleshoot |
| 17.3 | 3.1.c Configure and verify common Spanning Tree Protocols (RSTP, MST) and Spanning Tree enhancements such as root guard and BPDU guard | Configure and troubleshoot |
| 17.4 | 3.2.a Compare routing concepts of EIGRP and OSPF (advanced distance vector vs. link state, load balancing, path selection, path operations, metrics, and area types) | Configure and compare |
| 17.5 | 3.2.b Configure simple OSPFv2/v3 environments, including multiple normal areas, summarization, and filtering (neighbor adjacency, point-to-point, and broadcast network types, and passive-interface) | Configure and troubleshoot |
| 17.6 | 3.2.c Configure and verify eBGP between directly connected neighbors (best path selection algorithm and neighbor relationships) | Configure and troubleshoot |
| 17.7 | 3.2.d Describe policy-based routing | Configure and observe |
| 17.8 | 3.3.a Interpret network time protocol configurations such as NTP and PTP | Observe and interpret, and a paper part |
| 17.9 | 3.3.b Configure NAT/PAT | Configure and troubleshoot |
| 17.10 | 3.3.c Configure first hop redundancy protocols, such as HSRP, VRRP | Configure and troubleshoot |
| 17.11 | 3.3.d Describe multicast protocols, such as RPF check, PIM SM, IGMP v2/v3, SSM, bidir, and MSDP | Configure and observe, and a paper part |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** or **compare** lab builds a known state and reads it. A **paper part**
answers from documentation what the lab cannot run.

### How this chapter uses the CCNA labs

The CCNA labs of Chapters 11 to 13 already build much of this domain at the CCNA depth:
trunks and an LACP EtherChannel (Lab 11.1), Rapid PVST+ and the guards (Lab 11.5),
single-area OSPF (Lab 12.3), the status of HSRP and VRRP (Lab 12.4), and PAT on r1's
uplink (Lab 13.3). The labs of this chapter reuse their blocks and add what ENCOR asks for
beyond them: DTP, PAgP and static channels, MST, EIGRP, multiple OSPF areas, eBGP,
policy-based routing, NAT with a pool, VRRPv3, and PIM. Lab 15.2 configures HSRP with
tracking, so Lab 17.10 configures VRRPv3.

### Where the labs run

- **The switching labs** (17.1 to 17.3) run on sw1, sw2, and sw3, and need no router
  changes. On CML-Free they fit with the core topology.
- **The routing labs** (17.4, 17.5, and 17.11) run on r1 and r2, over the router link
  and the transit VLAN 100, as Chapter 12 builds them with Block E.
- **The labs with a host** (17.7, 17.9, and 17.10) also use sw1, sw2, sw3, and pc1 on VLAN
  10. They fit on CML-Free with the core topology.
- **The NTP lab** (17.8) runs on r1 and r2 and reaches `ntp-201a` of the shared lab
  through `gw-201`, under the policy of Lab 999.1.
- No lab routes on the switches, so none depends on what Lab 999.2 found about the switch
  image.
- **The eBGP lab** (17.6) uses the r3 variant of Chapter 999. Without it, run its r1 and r2
  part only.
- **On Packet Tracer,** the switching labs (17.1 to 17.3), classic-mode EIGRP and OSPFv2
  (17.4, 17.5), the eBGP neighbors of Lab 17.6, and NAT (17.9) may run, with the interface
  map of Lab 999.2. Packet Tracer's command lists have no VRRP (Lab 12.4): run Lab 17.10
  with HSRP, as Lab 12.4 does, and read VRRPv3 on paper. Try Lab 17.8 as an NTP client of
  a Packet Tracer Server, and record what it accepts; PTP is a paper part. Record what it
  accepts of OSPFv3 (17.5), policy-based routing (17.7), and PIM and IGMP (17.11), and
  read what it rejects on paper.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4).
- Where a lab names them: Block A and Block B of Chapter 10; Block E, the r1 and r2 parts
  of Block F, and Block G of Chapter 12; Block O of this chapter; and `Port-channel1` from
  Lab 11.1 step 2.
- The default routes of the baseline stay in place: r1's points at `gw-201`, and r2's at
  r1 over VLAN 99. A lab that depends on them says so.
- For Lab 17.6, the r3 variant, with r3 baselined as Lab 999.3 says (console only: r3 has
  no VLAN 99 address). On CML-Free, stop a switch: the lab uses none.
- Lab 999.2's record of the image. Whether IOL-XE accepts EIGRP named mode, VRRPv3,
  `ip multicast-routing distributed`, and policy-based routing was not checked; each lab
  says what to do if a line is rejected.

## Design Considerations

- **Turn negotiation off where it is not needed.** DTP and PAgP or LACP negotiate links, and
  a negotiated link can come up in a state you did not plan. A trunk to a known switch is
  `switchport mode trunk` with `switchport nonegotiate`; a bundle uses LACP `active` on at
  least one side, never `on` against a negotiating peer.
- **MST groups VLANs into instances.** Rapid PVST+ runs one tree per VLAN; MST runs one per
  instance, and switches agree only when they share a region: the same name, revision, and
  VLAN-to-instance map. A mismatch makes a region boundary.
- **Link state against advanced distance vector.** OSPF floods link-state advertisements
  and every router in an area computes the same tree; EIGRP exchanges routes with its
  neighbors and keeps a feasible successor, a loop-free backup that it can use at once. A
  path is a feasible successor when its reported distance, the neighbor's own metric, is
  lower than the feasible distance of the current best path. OSPF balances equal-cost
  paths only; EIGRP can also balance unequal costs with `variance`. The administrative
  distance of internal EIGRP is 90, of OSPF 110.
- **Areas bound flooding.** Area 0 is the backbone, and every other area meets it at an area
  border router. Summarization at the ABR hides the detail of an area; filtering removes
  routes from a router's table or from what an ABR advertises. A distribute list on a
  router (`distribute-list prefix ... in`) keeps a route out of that router's table only,
  and the LSA stays in its database. A filter at an ABR (`area 1 filter-list prefix ...
  in` or `out`) stops the ABR from creating the summary LSA, so no router of the other area
  learns the route.
- **eBGP chooses by policy, not by cost.** BGP prefers, in order, the highest weight (local
  to a router), the highest local preference, a locally originated route, the shortest AS
  path, the lowest origin type, the lowest MED, eBGP over iBGP, and the lowest IGP metric
  to the next hop, then tie-breakers. Directly connected eBGP neighbors need no multihop
  setting.
- **Policy-based routing overrides the table for the traffic it matches.** A route map on
  the ingress interface sets a next hop for matching packets; everything else is routed
  normally, and if the set next hop is unusable, the packet is routed normally too.
- **NTP and PTP solve different problems.** NTP keeps logs and certificates within
  milliseconds over routed networks; PTP keeps clocks within microseconds or better, with
  hardware timestamps, for audio, video, and industrial networks.
- **Multicast forwards against the source.** A router accepts a multicast packet only on the
  interface it would use to reach the source (the RPF check). PIM sparse mode builds a
  shared tree from a rendezvous point (RP) and can switch to a tree from the source; SSM
  skips the RP when the receiver names the source with IGMPv3.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. The addresses
that this chapter adds are outside the address plan: `172.16.241.0/24` and
`172.16.242.0/24` with their summary `172.16.240.0/22` (Lab 17.5), and `172.16.249.0/29`
(Lab 17.9).

**Block O, static routes between the loopbacks of r1 and r2.** Several labs need r1 and r2
to reach each other's loopback over the router link, without OSPF. After Block E, on r1:

```text
ip route 172.16.255.2 255.255.255.255 172.16.0.2
```

On r2: `ip route 172.16.255.1 255.255.255.255 172.16.0.1`.

Each lab gives the rest of its configuration in its own steps.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| A link between switches stays an access port | Both ends are `dynamic auto`, or one end is `nonegotiate` against a dynamic end | `show interfaces <IF> switchport`, `show dtp interface <IF>` |
| A port-channel member is suspended or standalone | The modes do not match (LACP against PAgP, or `on` against a negotiating peer), or the members' settings differ | `show etherchannel summary`, `show lacp neighbor`, `show pagp neighbor` |
| MST switches do not agree on a root | The region name, revision, or VLAN map differs, so each switch is its own region | `show spanning-tree mst configuration`, `show spanning-tree mst` |
| A port is `root-inconsistent` or err-disabled | Root guard saw a better BPDU, or BPDU guard saw any BPDU | `show spanning-tree inconsistentports`, `show interfaces status err-disabled` |
| No EIGRP neighbor | The AS numbers differ, the interface is not in the process, or the K values differ | `show ip eigrp neighbors`, `show ip protocols` |
| An OSPF route is in the database but not in the table | A distribute list filters it, or a route with a lower distance wins | `show ip ospf database`, `show ip route`, `show ip protocols` |
| A BGP neighbor stays `Idle` or `Active` | The neighbor address or AS is wrong, or there is no route to it | `show ip bgp summary`, `show ip bgp neighbors`, the log |
| A route map's counters stay at zero | The route map is not on the ingress interface, or its ACL does not match | `show route-map`, `show ip policy` |
| No NAT translation appears | An interface lacks `ip nat inside` or `ip nat outside`, or the ACL does not match | `show ip nat translations`, `show ip nat statistics` |
| Both VRRP routers are master | They do not hear each other, or the group numbers or versions differ | `show vrrp brief`, the log |
| A multicast ping gets no reply | No PIM neighbor, no RP, or the RPF check fails | `show ip pim neighbor`, `show ip mroute`, `show ip rpf <SOURCE>` |

## Security and Best Practices

- Turn DTP off on every access port (`switchport mode access`) and on trunks to known
  switches (`switchport nonegotiate`), so that a host cannot negotiate a trunk.
- Use BPDU guard on every port to a host, and root guard on ports where the root must never
  appear.
- Authenticate routing protocols and NTP in production; these labs leave authentication out
  unless they name it.
- Filter what an eBGP peer may send and receive with prefix lists, even between your own
  autonomous systems.
- Document every route map and NAT rule with its purpose: both change forwarding in ways
  that the routing table does not show.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 02](02-catalyst-campus-switching-and-resiliency.md) for switching and FHRPs,
  [Chapter 03](03-cisco-enterprise-routing-and-path-control.md) for routing, and
  [Chapter 06](06-cisco-network-services-qos-and-application-delivery.md) for NTP, NAT, and
  multicast.
- Chapters 11 to 13, the CCNA labs that this chapter builds on, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. Which pairs of DTP modes form a trunk, and which leave an access port?
2. Which pairs of EtherChannel modes form a bundle, and what does `on` against `active` do?
3. What must three switches share to be in one MST region?
4. What does root guard do when a better BPDU arrives, and how does the port recover?
5. What is a feasible successor in EIGRP, and what condition must it meet?
6. What do the administrative distances 90 and 110 say about the same prefix learned by
   EIGRP and OSPF?
7. What does an ABR do with `area 1 range`, and what route does it install for the summary?
8. What is the difference between a distribute list on a router and a filter at an ABR?
9. Name the first five steps of the BGP best path selection, in order.
10. What does policy-based routing do with a packet that its route map does not match?
11. In `show ntp associations`, what do `*` and the stratum mean?
12. What does PTP need from the network that NTP does not?
13. Name the inside local and inside global addresses of a NAT translation, and what
    `overload` adds to a pool.
14. Which VRRP router becomes master, and does VRRP preempt by default?
15. What is the RPF check, and what happens to a packet that fails it?
16. How does SSM differ from PIM sparse mode with an RP, and which IGMP version does it
    need?

## Hands-On Lab

### Lab 17.1 — 802.1Q trunks: static and dynamic

**Goal.** Predict and prove which pairs of trunk modes form a trunk, and recognize a trunk
that did not form.

| Objective | Topic |
| --- | --- |
| 3.1.a | Troubleshoot static and dynamic 802.1q trunking protocols |

**Uses.** sw1 and sw3, from the baseline, and their link, sw1 `e0/3` to sw3 `e0/0`. sw3
keeps its management path through sw2 while this link changes, but work on sw3 from its
console in case spanning tree moves it.

**Configure.**

1. Read the link as the baseline leaves it, on both ends:

   ```text
   show interfaces Ethernet0/3 switchport
   show interfaces trunk
   show dtp interface Ethernet0/3
   ```

   On sw3 the port is `Ethernet0/0`. The baseline sets both ends to `switchport mode trunk`
   and leaves DTP on, so each end still sends DTP frames.
2. Before each test, write down the operational mode that you expect on both ends.

**Positive test.** Set the modes in pairs, on sw1 `e0/3` and sw3 `e0/0`, and read
`show interfaces <IF> switchport` (its *Operational Mode*) on both ends after each:

| sw1 | sw3 | Expected |
| --- | --- | --- |
| `switchport mode dynamic desirable` | `switchport mode dynamic auto` | Trunk |
| `switchport mode dynamic desirable` | `switchport mode dynamic desirable` | Trunk |
| `switchport mode trunk` | `switchport mode dynamic auto` | Trunk |
| `switchport mode trunk` with `switchport nonegotiate` | `switchport mode trunk` with `switchport nonegotiate` | Trunk, with no DTP frames |

**Negative test.** Undo each fault before the next. First remove `switchport nonegotiate`
from both ends: IOS does not accept a dynamic mode on a port that does not negotiate.

1. **Both passive.** Set both ends to `switchport mode dynamic auto`. Both become access
   ports in VLAN 1: neither asks for a trunk. Record `show interfaces trunk`, which no
   longer lists the link.
2. **No negotiation against a dynamic end.** Set sw1 to `switchport mode trunk` with
   `switchport nonegotiate`, and sw3 to `switchport mode dynamic auto`. sw1 trunks, sw3
   stays an access port, and the two ends disagree. sw3 drops sw1's tagged frames, so its
   VLAN 99 traffic moves to the trunk through sw2. Record what each end shows, and any
   inconsistency message of spanning tree.
3. **Native VLAN mismatch.** Put both ends back to trunks, and on sw3 set `switchport trunk
   native vlan 30`, a VLAN that the trunk carries but that management does not use. Record
   the CDP message about the native VLAN mismatch on both switches, and the spanning tree
   message (`%SPANTREE-2-RECV_PVID_ERR`) and the port it blocks as inconsistent in VLANs 30
   and 999, then put `999` back.

**Evidence.** The outputs of step 1, your predictions, the operational mode of both ends
for each pair, and the messages of the faults.

**Return to baseline.** Lab 999.4.

### Lab 17.2 — EtherChannel: static, LACP, and PAgP

**Goal.** Bundle the two links between sw1 and sw2 three ways, and recognize the mode and
setting mismatches that keep a member out.

| Objective | Topic |
| --- | --- |
| 3.1.b | Troubleshoot static and dynamic EtherChannels |

**Uses.** sw1 and sw2, continuing from Lab 11.1 step 2 (`Port-channel1` with LACP).

**Configure.**

1. Read the bundle of Lab 11.1:

   ```text
   show etherchannel summary
   show lacp neighbor
   show interfaces Port-channel1 trunk
   ```

2. Rebuild it with PAgP: on both switches, shut `e0/1` and `e0/2`, enter `no channel-group
   1` and then `channel-group 1 mode desirable` under both members, and bring them up. IOS
   does not change the protocol of a member that is still in a channel group. Read `show
   etherchannel summary` and `show pagp neighbor`. If the image refuses the new mode on a
   port-channel first made by LACP, enter `no interface Port-channel1`, make it again with
   the trunk lines of Lab 11.1 step 2, and enter the mode again.
3. Rebuild it as a static channel: the same with `channel-group 1 mode on` on both.

**Positive test.** In each of the three builds, `show etherchannel summary` shows
`Po1(SU)` with both members `(P)`, and the protocol column reads `LACP`, `PAgP`, or `-`.
`show interfaces Port-channel1 trunk` lists the VLANs of the baseline, and `show
spanning-tree vlan 99` on sw1 shows `Po1` forwarding. A ping from sw1 to sw2's VLAN 99
address, `172.16.99.12`, also succeeds, but it would through sw3 too, so the bundle is
proven by the first two outputs.

**Negative test.** First rebuild LACP (`channel-group 1 mode active` on both). Start each
fault from that build, and undo it before the next. To change a mode, shut the members,
enter `no channel-group 1` on them, then the new `channel-group 1 mode ...`, and bring them
up.

1. **LACP against PAgP.** sw1 `active`, sw2 `desirable`. No bundle forms; record the state
   of the members on both (standalone `(I)` or suspended `(s)`) and the log.
2. **Two passive ends.** sw1 and sw2 both `passive`. No bundle: neither starts LACP.
3. **Static against negotiating.** sw1 `on`, sw2 `active`. sw1 bundles its members without
   asking; sw2 hears no LACP and keeps its members individual or suspended. The two ends
   disagree, which can make a loop; the EtherChannel misconfiguration guard of spanning tree
   may err-disable the port-channel on sw1. Record what each switch shows and the log.
4. **A member that differs.** On sw2, set `e0/2` to `switchport trunk allowed vlan
   10,20,99` while `e0/1` keeps the full list. Record whether the member is suspended and
   what the log says.

**Evidence.** The outputs of step 1, `show etherchannel summary` for each build and each
fault, and the log messages.

**Return to baseline.** Lab 999.4.

### Lab 17.3 — RSTP, MST, root guard, and BPDU guard

**Goal.** Move the switches from Rapid PVST+ to MST with two instances, set a root for
each, and protect the root and the host ports.

| Objective | Topic |
| --- | --- |
| 3.1.c | Configure and verify common Spanning Tree Protocols (RSTP, MST) and Spanning Tree enhancements such as root guard and BPDU guard |

**Uses.** sw1, sw2, sw3, and pc1, continuing from Lab 11.1 step 2 (`Port-channel1`). Lab
11.5 configures Rapid PVST+ and the guards at the CCNA depth; this lab adds MST.

**Configure.**

1. Read Rapid PVST+ as it runs: `show spanning-tree summary` and `show spanning-tree vlan
   10` on each switch. Note the root of VLANs 10 and 20.
2. On sw1, sw2, and sw3, enter the same MST region, then change the mode:

   ```text
   spanning-tree mst configuration
    name LAB003
    revision 1
    instance 1 vlan 10,30,99
    instance 2 vlan 20,100
    exit
   spanning-tree mode mst
   ```

3. Make sw1 the root of instance 1 and sw2 the root of instance 2:

   ```text
   sw1: spanning-tree mst 0 priority 4096
        spanning-tree mst 1 priority 4096
        spanning-tree mst 2 priority 8192
   sw2: spanning-tree mst 0 priority 8192
        spanning-tree mst 1 priority 8192
        spanning-tree mst 2 priority 4096
   ```

   Instance 0, the CIST, holds every VLAN not mapped to an instance (1 and 999 here). Set
   its root too: left at the default, the switch with the lowest MAC address wins, which
   may be sw3, and the root guard of step 4 would then block sw3's uplinks.

4. On sw3, protect its host port:

   ```text
   interface Ethernet0/2
    spanning-tree portfast
    spanning-tree bpduguard enable
   ```

   On sw1 and sw2, put root guard on their ports to sw3 (`Ethernet0/3` on each), then
   `spanning-tree guard root`: the root must never be sw3, whichever uplink it uses.

**Positive test.** `show spanning-tree mst configuration` is the same on all three
switches. `show spanning-tree mst 1` names sw1 as the root and `show spanning-tree mst 2`
names sw2. On sw3, the port toward the root of each instance is the root port, and the
other uplink is alternate in one instance and root port in the other, so both uplinks carry
traffic. From sw1, `ping 172.16.99.13` (sw3) succeeds.

**Negative test.** Undo each fault before the next.

1. **Region mismatch.** On sw3, change `revision 1` to `revision 2`. sw3 becomes a region of
   its own: `show spanning-tree mst` on sw3 shows its uplinks, and sw1 and sw2 `e0/3`, as
   boundary ports (`Bound`). At a boundary the instances follow the CIST, so sw3 has one
   root port, `e0/0` toward sw1, and `e0/1` is alternate in every instance: the load
   sharing of the positive test is lost. Record the roles. Put `revision 1` back.
2. **Root guard.** Work on sw3 from its console: while the fault lasts, both uplinks of sw3
   are blocked in instance 1, which carries VLAN 99. On sw3, enter `spanning-tree mst 1
   priority 0`. sw3 now sends better BPDUs on both uplinks, and root guard puts sw1 `e0/3`
   and sw2 `e0/3` in the root-inconsistent state for instance 1 (on some images, for every
   instance); sw1 stays the root. Record which instances `show spanning-tree
   inconsistentports` lists on sw1 and sw2, then remove the priority on sw3 and watch the
   ports recover by themselves. Without the guard on sw2, sw2 would accept sw3 as root and
   pass it on to sw1 over `Port-channel1`.
3. **BPDU guard.** On sw1, enter `spanning-tree bpduguard enable` on `Ethernet0/3`, the port
   to sw3, which sends BPDUs. The port goes err-disabled at once: record the log and `show
   interfaces status err-disabled`. sw3 keeps its path through sw2. Remove the guard, then
   recover the port with `shutdown` and `no shutdown`.

**Evidence.** The outputs of step 1, `show spanning-tree mst configuration` and `show
spanning-tree mst` for each instance on each switch, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 17.4 — EIGRP and OSPF on the same links

**Goal.** Run EIGRP and OSPF side by side on r1 and r2, and compare how each chooses,
balances, and changes its paths.

| Objective | Topic |
| --- | --- |
| 3.2.a | Compare routing concepts of EIGRP and OSPF (advanced distance vector vs. link state, load balancing, path selection, path operations, metrics, and area types) |

**Uses.** r1 and r2, from the baseline, with Block E and the r1 and r2 parts of Block F of
Chapter 12. Two paths join them: the router link and VLAN 100 through sw1 and sw2.

**Configure.**

1. Enter Block E on r1 and r2, then the r1 and r2 parts of Block F.
2. Add EIGRP in named mode. On r1:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     eigrp router-id 172.16.255.1
     network 172.16.0.0 0.0.0.3
     network 172.16.100.0 0.0.0.255
     network 172.16.255.1 0.0.0.0
   ```

   r2: the same with router ID `172.16.255.2` and `network 172.16.255.2 0.0.0.0`. On r1
   only, make VLAN 100 the slower path, so that the two paths differ:

   ```text
   interface Ethernet0/2.100
    delay 2000
   ```

   If the image rejects named mode, use classic mode (`router eigrp 100` with the same
   `network` lines) and record it.
3. Read both protocols on r1:

   ```text
   show ip route 172.16.255.2
   show ip eigrp neighbors
   show ip eigrp topology 172.16.255.2/32
   show ip ospf neighbor
   show ip ospf database
   ```

**Positive test.** r1 has an EIGRP neighbor and an OSPF neighbor on both paths. The table
holds `172.16.255.2` as an EIGRP route (`D`, distance 90), not OSPF (110), although both
know it. `show ip eigrp topology` lists the successor and, if the other path meets the
feasibility condition, a feasible successor; if both metrics are equal, both paths are
successors. Write down both metrics and say why the second path does or does not qualify.
Read the OSPF costs of the two paths in `show ip ospf interface brief`.

**Negative test.** Change one thing at a time, predict, and check:

1. **Lose the best path.** Shut the interface of the successor path on r1. With a feasible
   successor, EIGRP installs it at once; without one, it queries its neighbor. Record how
   the route changes, then bring the interface back.
2. **Remove EIGRP.** Enter `no router eigrp LAB` on r1 (or `no router eigrp 100`). The OSPF
   route takes its place in the table. Record it, then enter step 2 again.
3. **Unequal-cost balancing.** Divide the metric of the feasible successor by that of the
   successor: the smallest whole number greater than that ratio is the smallest variance
   that installs both. Enter it
   (named mode: `variance <N>` under `topology base` of the address family) on r1, and read
   `show ip route 172.16.255.2`: both paths appear, with traffic shared in proportion to
   their metrics. OSPF cannot do this. Remove `variance`.
4. **Paper part: area types.** EIGRP has no areas. Say what an OSPF stub, totally stubby,
   and NSSA area each keeps out, and which LSA types an ABR then sends into the area.

**Evidence.** The outputs of step 3, your explanation of the feasibility condition, the
route after each fault, and your answer to the paper part.

**Return to baseline.** Lab 999.4.

### Lab 17.5 — Multi-area OSPFv2 and OSPFv3: summarization and filtering

**Goal.** Add an area behind r2, summarize it at the ABR, filter it on r1, and break the
adjacency with the network type and a passive interface.

| Objective | Topic |
| --- | --- |
| 3.2.b | Configure simple OSPFv2/v3 environments, including multiple normal areas, summarization, and filtering (neighbor adjacency, point-to-point, and broadcast network types, and passive-interface) |

**Uses.** r1 and r2, from the baseline, with Block E and the r1 and r2 parts of Block F of
Chapter 12. r2 becomes the ABR of area 1.

**Configure.**

1. Enter Block E on r1 and r2, then the r1 and r2 parts of Block F.
2. On r2, add two loopbacks in area 1:

   ```text
   interface Loopback11
    ip address 172.16.241.1 255.255.255.0
    ipv6 address fd00:db8:3:241::1/64
    ip ospf network point-to-point
    ip ospf 1 area 1
    ospfv3 network point-to-point
    ospfv3 1 ipv6 area 1
   interface Loopback12
    ip address 172.16.242.1 255.255.255.0
    ipv6 address fd00:db8:3:242::1/64
    ip ospf network point-to-point
    ip ospf 1 area 1
    ospfv3 network point-to-point
    ospfv3 1 ipv6 area 1
   ```

   The network type point-to-point makes OSPF advertise the `/24` of a loopback rather than
   a host route.
3. Read r1: `show ip route ospf`, `show ipv6 route ospf`, and `show ip ospf database
   summary`.
4. On r2, summarize area 1:

   ```text
   router ospf 1
    area 1 range 172.16.240.0 255.255.252.0
   router ospfv3 1
    address-family ipv6 unicast
     area 1 range fd00:db8:3:240::/62
   ```

5. On r1, filter the summary out of its table, then remove the filter:

   ```text
   ip prefix-list NO-AREA1 deny 172.16.240.0/22
   ip prefix-list NO-AREA1 permit 0.0.0.0/0 le 32
   router ospf 1
    distribute-list prefix NO-AREA1 in
   ```

**Positive test.**

- After step 3, r1 has `172.16.241.0/24` and `172.16.242.0/24` as `O IA` routes, and the
  two IPv6 prefixes as `OI`.
- After step 4, r1 has one `O IA` route, `172.16.240.0/22`, and one IPv6 route,
  `fd00:db8:3:240::/62`. r2 has a discard route for the summary to `Null0`.
- After step 5, `172.16.240.0/22` is gone from r1's table but still in `show ip ospf
  database summary`: a distribute list filters the table, not the database.

**Negative test.** Undo each fault before the next.

1. **Network type mismatch.** On r2, set `Ethernet0/1` to `ip ospf network broadcast`, while
   r1 keeps point-to-point. The timers still match, so the adjacency reaches `FULL`, but
   the two router LSAs describe the link differently, and SPF does not use it: the routes
   move to the path through VLAN 100. Record the neighbor state and the routes, then put
   point-to-point back.
2. **Passive interface.** On r1, enter `passive-interface Ethernet0/1` under `router ospf
   1`. The OSPFv2 neighbor on the router link goes down; the one on VLAN 100 stays, and so
   does OSPFv3 on the router link, which this command does not touch. Remove it.
3. **Area mismatch.** On r2, put `Ethernet0/1` in area 1 (`ip ospf 1 area 1`). Record the
   log message on r1 about the mismatched area, then put area 0 back.

**Evidence.** The outputs of step 3, the tables of r1 after steps 4 and 5, the database
after step 5, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 17.6 — eBGP between directly connected neighbors

**Goal.** Peer r1, r2, and r3 in three autonomous systems, read the best path to r3's
loopback, and change it with weight and AS path prepending.

| Objective | Topic |
| --- | --- |
| 3.2.c | Configure and verify eBGP between directly connected neighbors (best path selection algorithm and neighbor relationships) |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block E on r1 and r2 (its
router link and loopbacks). On CML-Free, stop a switch. Without the r3 variant, run only
the r1 and r2 peering of step 2 and the faults that do not need r3.

**Configure.**

1. Enter Block E on r1 and r2. Address the r3 links: r1 `Ethernet0/3` `172.16.0.5/30`, r2
   `Ethernet0/3` `172.16.0.9/30`, r3 `Ethernet0/1` `172.16.0.6/30` and `Ethernet0/2`
   `172.16.0.10/30`.
2. Configure BGP. On r1:

   ```text
   router bgp 65001
    bgp router-id 172.16.255.1
    bgp log-neighbor-changes
    neighbor 172.16.0.2 remote-as 65002
    neighbor 172.16.0.6 remote-as 65003
    address-family ipv4 unicast
     network 172.16.255.1 mask 255.255.255.255
     neighbor 172.16.0.2 activate
     neighbor 172.16.0.6 activate
   ```

   r2: AS 65002, router ID `172.16.255.2`, neighbors `172.16.0.1` (65001) and `172.16.0.10`
   (65003), and `network 172.16.255.2 mask 255.255.255.255`. r3: AS 65003, router ID
   `172.16.255.3`, neighbors `172.16.0.5` (65001) and `172.16.0.9` (65002), and `network
   172.16.255.3 mask 255.255.255.255`.
3. Read r1:

   ```text
   show ip bgp summary
   show ip bgp
   show ip bgp 172.16.255.3
   ```

**Positive test.** On r1, `show ip bgp summary` shows both neighbors with a prefix count,
not a state. `show ip bgp 172.16.255.3` lists two paths: directly from r3 (AS path `65003`)
and through r2 (`65002 65003`). The best path, marked `>`, is the direct one: weight and
local preference are equal, neither is local, and its AS path is shorter. `ping
172.16.255.3 source Loopback0` succeeds, because r3 learned r1's loopback the same way.

**Negative test.** Predict each result before you check it, and undo each fault before the
next.

1. **Weight.** On r1, under the address family, enter `neighbor 172.16.0.2 weight 100`, then
   `clear ip bgp * soft in`. The path through r2 is now best although its AS path is longer:
   weight comes first. Remove it.
2. **AS path prepending.** On r3, prepend to what it sends r1:

   ```text
   route-map PREPEND permit 10
    set as-path prepend 65003 65003
   router bgp 65003
    address-family ipv4 unicast
     neighbor 172.16.0.5 route-map PREPEND out
   ```

   Then `clear ip bgp 172.16.0.5 soft out`. On r1 the direct path now has the AS path `65003
   65003 65003`, and the path through r2 is best. Remove the route map from the neighbor.
3. **Wrong AS.** On r1, change the neighbor `172.16.0.2` to `remote-as 65009`. The session
   does not come up; record the notification in the log on both routers. Put 65002 back.
4. **Peering with a loopback.** On r1, add `neighbor 172.16.255.2 remote-as 65002` with no
   other setting. It stays `Idle` or `Active`: r1 reaches r2's loopback only by the BGP
   route (better than its default route, but not connected), and an eBGP session to an
   address that is not directly connected needs `ebgp-multihop` or
   `disable-connected-check` and `update-source`. Record the state, then remove the
   neighbor.

**Evidence.** The outputs of step 3, the best path and the reason for it before and after
each fault, and the log messages.

**Return to baseline.** Lab 999.4, with the r3 variant's own baseline file.

### Lab 17.7 — Policy-based routing

**Goal.** Send pc1's traffic to r2's loopback over the router link while other traffic uses
the table, and see when policy-based routing does nothing.

| Objective | Topic |
| --- | --- |
| 3.2.d | Describe policy-based routing |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block A and Block B of
Chapter 10 and Block E of Chapter 12.

**Configure.**

1. Enter Block A on r1 (the gateway of VLAN 10) and Block B on pc1, then Block E on r1 and
   r2.
2. On r1, route r2's loopback over VLAN 99, the path that the table uses:

   ```text
   ip route 172.16.255.2 255.255.255.255 172.16.99.2
   ```

   r2 answers pc1 by its default route to r1, as in the baseline.
3. On r1, send pc1's traffic over the router link instead:

   ```text
   ip access-list extended PC1-TO-R2
    permit ip host 172.16.10.100 host 172.16.255.2
   route-map PBR-PC1 permit 10
    match ip address PC1-TO-R2
    set ip next-hop 172.16.0.2
   interface Ethernet0/2.10
    ip policy route-map PBR-PC1
   ```

   If the image rejects `ip policy route-map`, record it, and read the rest of the lab as a
   paper lab.
4. On r2, count pc1's requests on each way in:

   ```text
   ip access-list extended VIA-LINK
    permit icmp host 172.16.10.100 host 172.16.255.2
    permit ip any any
   ip access-list extended VIA-V99
    permit icmp host 172.16.10.100 host 172.16.255.2
    permit ip any any
   interface Ethernet0/1
    ip access-group VIA-LINK in
   interface Ethernet0/2.99
    ip access-group VIA-V99 in
   ```

**Positive test.** From pc1, `ping -c 20 172.16.255.2`. On r1, `show route-map PBR-PC1`
counts the matches. On r2, `show access-lists` counts 20 matches on the first line of
`VIA-LINK` and none on that of `VIA-V99`: the requests came over the router link. From r1
itself, a ping to `172.16.255.2` takes VLAN 99, because the policy applies only to packets
that enter `Ethernet0/2.10`.

**Negative test.** Undo each fault before the next.

1. **No match.** Change the ACL to `host 172.16.10.101`. The route map's counters stop,
   and pc1's requests are counted in `VIA-V99` again, as the table routes them.
2. **Unusable next hop.** On r1, shut `Ethernet0/1`. Record whether pc1 still reaches
   `172.16.255.2`: policy-based routing falls back to the table when the next hop it sets is
   not reachable. Bring the interface back.
3. **Wrong interface.** Move `ip policy route-map PBR-PC1` from `Ethernet0/2.10` to
   `Ethernet0/1`. Nothing matches: a policy applies to packets as they arrive. Put it back.

**Paper part.** Give two uses of policy-based routing (a second internet link for one
group of users, or sending traffic through an inspection device), and one risk (a path that
the routing protocols do not know about, which troubleshooting may miss).

**Evidence.** `show route-map` on r1 and `show access-lists` on r2 in the positive test,
the result of each fault, and your answers.

**Return to baseline.** Lab 999.4.

### Lab 17.8 — Interpret NTP and PTP

**Goal.** Read the state of an NTP client and server, interpret an NTP configuration with
authentication and access control, and describe how PTP differs.

| Objective | Topic |
| --- | --- |
| 3.3.a | Interpret network time protocol configurations such as NTP and PTP |

**Uses.** r1 and r2, from the baseline, and `ntp-201a` (`10.200.0.47`) of the shared lab, as
Chapter 14 uses it.

**Configure.**

1. On r1, `ntp source Ethernet0/2.99` and `ntp server 10.200.0.47`: the policy of `gw-201`
   lets NTP through from VLAN 99 (Lab 999.1), not from r1's uplink address. On r2, `ntp
   server 172.16.99.1`: r2 takes its time from r1, which serves time once it is
   synchronized itself.
2. Wait some minutes, then read on both:

   ```text
   show ntp associations
   show ntp status
   show clock detail
   ```

**Positive test.** On r1, `show ntp associations` marks `10.200.0.47` with `*` (the system
peer) and gives its stratum; `show ntp status` reports r1 synchronized at one stratum
higher. On r2, the association to `172.16.99.1` is marked `*`, and r2's stratum is one
higher again. `show clock detail` names NTP as the time source. If r1 does not
synchronize, record its state: the shared lab's NTP servers may require authentication.

**Negative test.** Interpret without running. For each configuration, say whether r2
synchronizes to r1, and why:

1. r1 has `ntp access-group serve-only 10` with `access-list 10 permit 172.16.100.0
   0.0.0.255`, and r2 asks from `172.16.99.2`.
2. r2 has `ntp authenticate`, `ntp authentication-key 1 md5 <KEY>`, `ntp trusted-key 1`, and
   `ntp server 172.16.99.1 key 1`, and r1 has the same key but no `ntp authenticate`.
3. r2 has `ntp server 172.16.99.1` and `ntp server 10.200.0.48`, and both are reachable:
   which one does it choose, and what does `+` mean in `show ntp associations`?
4. r1 has `ntp master 3`, and is also synchronized to `10.200.0.47`, a stratum 2 server:
   what stratum does r1 report, and when would it use its own clock?

**Paper part: PTP.** Answer, naming your source: what the best master clock algorithm
chooses, what a boundary clock and a transparent clock each do, why PTP needs hardware
timestamps on every switch in the path, and which show command reports the PTP state on a
Catalyst 9300. IOL has no PTP, so this part is on paper.

**Evidence.** The outputs of step 2 on both routers, your interpretation of the four
configurations, and your answers on PTP.

**Return to baseline.** Lab 999.4.

### Lab 17.9 — NAT with a pool, PAT, and static NAT

**Goal.** Translate VLAN 10 to a pool of addresses toward r2, then to one address with PAT,
and publish pc1 with static NAT.

| Objective | Topic |
| --- | --- |
| 3.3.b | Configure NAT/PAT |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block A and Block B of
Chapter 10, Block E of Chapter 12, and Block O. The outside is the router link toward r2;
Lab 13.3 translates to the shared lab instead.

**Configure.**

1. Enter Block A on r1 and Block B on pc1, then Block E and Block O on r1 and r2.
2. On r2, route the pool back to r1: `ip route 172.16.249.0 255.255.255.248 172.16.0.1`.
   On r1, discard what reaches the pool without a translation, so that it never follows
   the default route to the shared lab: `ip route 172.16.249.0 255.255.255.248 Null0`.
3. On r1, translate VLAN 10 to a pool:

   ```text
   ip nat pool LAB-POOL 172.16.249.1 172.16.249.5 prefix-length 29
   ip access-list standard VLAN10
    permit 172.16.10.0 0.0.0.255
   ip nat inside source list VLAN10 pool LAB-POOL
   interface Ethernet0/2.10
    ip nat inside
   interface Ethernet0/1
    ip nat outside
   ```

**Positive test.**

1. From pc1, `ping -c 3 172.16.255.2`. On r1, `show ip nat translations` lists inside local
   `172.16.10.100` and inside global `172.16.249.1`, and `show ip nat statistics` counts
   the hit.
2. **PAT.** `clear ip nat translation *`, then change the rule to `ip nat inside source
   list VLAN10 pool LAB-POOL overload` (remove the old rule first). Ping again: the
   translation now carries a port or ICMP identifier, and many inside hosts could share
   one address.
3. **Static NAT.** `clear ip nat translation *`, then add `ip nat inside source static
   172.16.10.100 172.16.249.6`. From r2, `ping 172.16.249.6`: it reaches pc1, and the
   static entry appears in the table with no outside address. Remove it.

**Negative test.** Undo each fault before the next.

1. **No outside interface.** Remove `ip nat outside` from `Ethernet0/1`. pc1's ping leaves
   untranslated, and r2 answers `172.16.10.100` by its default route through VLAN 99.
   Record `show ip nat translations` (empty) and whether the ping succeeds. Put it back.
2. **No route back.** Remove r2's route to the pool. Translations appear on r1, but r2 sends
   its replies by its default route to r1 over VLAN 99, which is not a NAT outside
   interface, so r1 does not translate them back and drops them to `Null0`. The ping
   fails. Put the route back.
3. **Pool exhausted.** IOS does not change a pool that is in use, so first `clear ip nat
   translation *` and remove the rule (`no ip nat inside source list VLAN10 pool LAB-POOL
   overload`). Then redefine the pool with one address (`ip nat pool LAB-POOL 172.16.249.1
   172.16.249.1 prefix-length 29`) and enter the rule again without `overload`. On pc1, add
   a second address without removing the first (`ip addr add 172.16.10.101/24 dev <IF>`).
   Ping from `.100`, then at once `ping -I 172.16.10.101 172.16.255.2`: the second gets no
   translation while the first holds the only address. Record `show ip nat statistics`
   (the misses).

**Evidence.** The translations and statistics of each positive test, and the result of each
fault.

**Return to baseline.** Lab 999.4.

### Lab 17.10 — VRRPv3 with tracking, for IPv4 and IPv6

**Goal.** Make r1 and r2 a VRRPv3 pair for VLAN 10 in both address families, and compare it
with the HSRP of Lab 15.2.

| Objective | Topic |
| --- | --- |
| 3.3.c | Configure first hop redundancy protocols, such as HSRP, VRRP |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block B of Chapter 10 and
Block G of Chapter 12. Lab 15.2 configures HSRP with tracking on the same subinterfaces;
this lab is its VRRP counterpart.

**Configure.**

1. On r2, `ipv6 unicast-routing` (the baseline turns it on for r1 only).
2. On r1:

   ```text
   fhrp version vrrp v3
   track 1 interface Ethernet0/0 line-protocol
   interface Ethernet0/2.10
    encapsulation dot1Q 10
    ip address 172.16.10.4 255.255.255.0
    ipv6 address fd00:db8:3:10::4/64
    vrrp 10 address-family ipv4
     address 172.16.10.1 primary
     priority 110
     track 1 decrement 20
    vrrp 10 address-family ipv6
     address FE80::1 primary
     address fd00:db8:3:10::1/64
     priority 110
     track 1 decrement 20
   ```

   r2: `fhrp version vrrp v3`, and the same subinterface with `172.16.10.5`,
   `fd00:db8:3:10::5/64`, the same virtual addresses, and the default priority, 100, with
   no track. If the image rejects `fhrp version vrrp v3`, record it, and run the lab with
   VRRPv2 for IPv4 only (`vrrp 10 ip 172.16.10.1`, `vrrp 10 priority 110`).
3. Give pc1 its address with Block B, and an IPv6 address as Block G of Chapter 12 does,
   with the gateway `fd00:db8:3:10::1`. pc1 may also learn default routes from the router
   advertisements of r1 and r2; check with `ip -6 route` that its default goes to
   `fd00:db8:3:10::1`.
4. Read both routers: `show vrrp brief` and `show vrrp`.

**Positive test.** r1 is master and r2 backup in both families: the router with the
highest priority becomes master, and on a tie the one with the highest primary address.
From pc1, `ping 172.16.10.1` and `ping fd00:db8:3:10::1` succeed, and `ip neigh` shows the
VRRP virtual MAC addresses: `00:00:5e:00:01:0a` for IPv4 VRID 10 and `00:00:5e:00:02:0a`
for IPv6. VRRP preempts by default, unlike HSRP, so the block needs no `preempt` line.

**Negative test.** Run a continuous ping from pc1 to r2's VLAN 99 address, `172.16.99.2`,
through each fault, as in Lab 15.2, and undo each fault before the next. Work on r1 from
its console.

1. **Uplink failure.** On r1, shut `Ethernet0/0`. r1's priority drops to 90 in both
   families, and r2 becomes master. Bring it back: r1 takes over again without a
   `preempt` line.
2. **Router failure.** On sw1, shut `Ethernet0/0`, the port to r1. r2 becomes master when
   its master down interval expires (about three advertisement intervals, one second each
   by default). Count the lost replies, then bring the port back.
3. **VRID mismatch.** On r2, move the IPv4 group to VRID 11. Both routers are master for
   IPv4: each hears no peer for its own VRID. Record `show vrrp brief`, then put VRID 10
   back.

**Paper part.** Compare HSRP version 2 with VRRPv3: the standard each follows, the default
preemption, the virtual MAC addresses, the hello and hold timers, and whether the virtual
address may be a real address of a router.

**Evidence.** The outputs of step 4, the ping and `ip neigh` of the positive test, `show
vrrp brief` and the lost replies for each fault, and your comparison.

**Return to baseline.** Lab 999.4.

### Lab 17.11 — Multicast: PIM sparse mode, IGMP, and the RPF check

**Goal.** Forward a multicast ping from r1 to a receiver on r2 through a rendezvous point,
read the trees it builds, and break the RPF check.

| Objective | Topic |
| --- | --- |
| 3.3.d | Describe multicast protocols, such as RPF check, PIM SM, IGMP v2/v3, SSM, bidir, and MSDP |

**Uses.** r1 and r2, from the baseline, with Block E of Chapter 12 and Block O.

**Configure.**

1. Enter Block E and Block O on r1 and r2.
2. On both routers:

   ```text
   ip multicast-routing distributed
   ip pim rp-address 172.16.255.1
   interface Ethernet0/1
    ip pim sparse-mode
   interface Loopback0
    ip pim sparse-mode
   ```

   If the image rejects `distributed`, enter `ip multicast-routing` and record it. r1's
   loopback is the RP.
3. On r2, make its loopback join a group, as a receiver would with IGMP:

   ```text
   interface Loopback0
    ip igmp join-group 239.1.1.1
   ```

4. Read r2: `show ip igmp groups`, `show ip pim neighbor`, and `show ip mroute 239.1.1.1`.

**Positive test.** From r1, `ping 239.1.1.1 source Loopback0 repeat 5`: replies come from
`172.16.255.2`. r2's `show ip mroute 239.1.1.1` holds a `(*,G)` entry toward the RP and an
`(S,G)` entry for the source `172.16.255.1`, with `Ethernet0/1` as the incoming interface.
`show ip rpf 172.16.255.1` on r2 names `Ethernet0/1` and the static route of Block O.

**Negative test.** Undo each fault before the next.

1. **RPF failure.** From r1, send from an address that r2 reaches another way: `ping
   239.1.1.1 source Ethernet0/2.99 repeat 5`, from `172.16.99.1`. The packets come down
   the shared tree on r2's `Ethernet0/1`, but `show ip rpf 172.16.99.1` on r2 names
   `Ethernet0/2.99`, the connected route, where PIM does not run. The packets fail the RPF
   check and the ping gets no reply. Record `show ip mroute` and the RPF-failed counter of
   `show ip mroute count`.
2. **No RP.** On r2, remove `ip pim rp-address 172.16.255.1`. Record how the `(*,G)` entry
   changes and whether the ping still works. Put it back.
3. **No PIM neighbor.** On r1, remove `ip pim sparse-mode` from `Ethernet0/1`. `show ip pim
   neighbor` is empty on r2, and the ping fails. Put it back.

**Paper part.** Answer, naming your source: what IGMPv3 adds to IGMPv2 (source lists), why
SSM needs it and which range SSM uses (`232.0.0.0/8`), what bidirectional PIM changes
(traffic flows only on the shared tree), and what MSDP connects (the RPs of separate PIM
domains).

**Evidence.** The outputs of step 4, the ping and `show ip mroute` of the positive test,
the result of each fault, and your answers.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

Domain 3.0 of ENCOR is the core of the exam. The switches of the lab carry its Layer 2
labs: trunk and channel negotiation, and MST with the guards (Labs 17.1 to 17.3). r1 and r2
carry its Layer 3 labs: EIGRP beside OSPF, multiple OSPF areas, eBGP with r3, and
policy-based routing (Labs 17.4 to 17.7). They also carry its IP services: NTP, NAT with a
pool, VRRPv3, and PIM (Labs 17.8 to 17.11), with PTP and the rest of multicast on paper.

- [ ] Can predict which trunk and EtherChannel modes form a link, and fix those that do not.
- [ ] Can configure MST with two instances and use root guard and BPDU guard.
- [ ] Can compare EIGRP and OSPF by distance, metric, backup path, and balancing.
- [ ] Can configure multi-area OSPFv2 and OSPFv3 with summarization and filtering.
- [ ] Can configure eBGP and explain its best path.
- [ ] Can describe and observe policy-based routing.
- [ ] Can interpret NTP state and configuration, and describe PTP.
- [ ] Can configure NAT with a pool, PAT, and static NAT.
- [ ] Can configure VRRPv3 with tracking, and compare it with HSRP.
- [ ] Can describe PIM sparse mode, the RPF check, IGMP, SSM, bidir, and MSDP.

# Chapter 12: CCNA Labs — IP Routing

## Learning Objectives

- Read an IPv4 and an IPv6 routing table, and name the next hop of a packet from the route
  source, prefix length, administrative distance, metric, and default route.
- Configure and troubleshoot IPv4 and IPv6 static routes: default, network, host, and
  floating static routes.
- Configure single-area OSPFv2 for IPv4 and OSPFv3 for IPv6: neighbor adjacencies,
  point-to-point and broadcast networks, DR and BDR election, and the router ID.
- Read the operational status of HSRP and VRRP, and explain each change of role.

## Theory and Architecture

Domain 3.0 of the CCNA 200-301 v2.0 exam topics, *IP Routing*, is 20 percent of the exam. (In version
1.1 the domain was *IP Connectivity*.) It has four objectives, and this chapter has one lab for each. All labs run
on the CCNA lab of [Chapter 999](999-ccna-lab-infrastructure.md) and start from its
baseline, with the switching design of [Chapter 11](11-ccna-switching-and-network-access-labs.md)
added first (see *Shared prerequisites*).

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 12.1 | 3.1 Interpret a routing table to identify the next hop for a packet (routing protocol, prefix/mask, administrative distance, metric, and default route) | Observe and predict |
| 12.2 | 3.2 Troubleshoot IPv4 and IPv6 static routing: 3.2.a Default route; 3.2.b Network route; 3.2.c Host route; 3.2.d Floating static | Configure and troubleshoot |
| 12.3 | 3.3 Configure single area OSPFv2 for IPv4 and OSPFv3 for IPv6: 3.3.a Neighbor adjacencies (excluding authentication); 3.3.b Point-to-point; 3.3.c Broadcast (DR/BDR selection); 3.3.d Router ID | Configure and troubleshoot |
| 12.4 | 3.4 Interpret the operational status of First Hop Redundancy Protocols (HSRP and VRRP) | Configure, then interpret |

The kinds are those of [Chapter 10](10-ccna-network-infrastructure-and-connectivity-labs.md):
a **configure** lab proves its work with a positive test and breaks it on purpose in a
negative test, undoing each fault before the next. An **observe** lab for an objective that
asks you to interpret builds a known state, has you predict what the device will show or
do, and then compares.

### The routed design these labs build

Chapter 999 plans the routed part of the lab, and this chapter builds it:

- **The routed core.** The router link `172.16.0.0/30` (`fd00:db8:3:1::/64`), the loopbacks
  `172.16.255.1` and `172.16.255.2` as router IDs, and the transit VLAN 100
  (`172.16.100.0/24`, `fd00:db8:3:100::/64`), on which r1 (`.1`), r2 (`.2`), sw1 (`.11`),
  and sw2 (`.12`) meet. r1 and r2 reach VLAN 100 through the subinterface `e0/2.100`, as
  Chapter 999's Links table says.
- **OSPF.** One area, area 0. The router link is a point-to-point network; VLAN 100 is the
  broadcast segment with a DR and a BDR. Chapter 999 names VLAN 100 the DR/BDR segment but
  not who wins: this chapter makes r1 the DR and r2 the BDR, and the switches take no part
  in the election (priority 0). The plan gives the switches no loopback, so their router ID
  is their VLAN 100 address, `172.16.100.11` and `172.16.100.12`. r1 originates the default
  route it has toward the shared lab.
- **The gateways.** The `.1` gateway addresses of the user VLANs, which Chapters 10 and 11
  left for this chapter, are FHRP virtual addresses on sw1 and sw2: HSRP for VLAN 10 (sw1
  active) and VLAN 20 (sw2 active), and VRRP for VLAN 30 (sw1 master).
- **DHCP for VLAN 20.** r2 serves VLAN 20 from host numbers 100 to 199, and sw1 and sw2
  relay to it from their `Vlan20` SVIs at `172.16.100.2`, as Chapter 999 plans (Lab 12.4).

Once OSPF runs, r1 has routes back to the user VLANs, which Chapter 11 lacked, and r2 and sw2
reach r1 by more than VLAN 99. sw3 does not route: it keeps its default gateway on VLAN 99.

### Shared prerequisites

- The baseline of Chapter 999 (Lab 999.3), and Chapter 999's interface map for images other
  than IOL.
- Chapter 11's switching design: run Lab 11.1 steps 2 to 4 (`Port-channel1`, routing on
  sw1 and sw2 with their default route, the SVIs on VLANs 10, 20, and 30, and Blocks C and
  D on pc1 and pc2). Each lab of this chapter says what else it needs.
- Lab 999.2's record of what the switch image does. If it does not route, the switch parts
  of Labs 12.1, 12.3, and 12.4 cannot be run on that platform: record that, and run the
  router parts. If it routes but lacks `router ospfv3`, run OSPFv3 on r1 and r2 only. If it
  lacks VRRP, Lab 12.4 runs VRRP on r1 and r2 on VLAN 100 instead, as Chapter 999 says.
- A shell with root rights on the Linux nodes, as in Chapter 10.
- On CML-Free, the core topology without the east-west variant: every lab here uses r2.

## Design Considerations

- **The order of the labs.** Labs 12.1 to 12.4 follow the exam topics. Labs 12.1 to 12.3 start
  from the baseline, and Lab 12.4 can continue from Lab 12.3. Lab 12.1 reads a table that OSPF fills, so it applies Block F, which Lab
  12.3 explains; read Lab 12.3's Theory first if OSPF is new to you, or run Lab 12.3 first.
- **Static routes first, without OSPF.** Lab 12.2 runs on the routed core (Block E) with no
  dynamic routing, so that every route in the table is one you entered.
- **The switches' static default stays.** Lab 11.1 gave sw1 and sw2 `ip route 0.0.0.0
  0.0.0.0 172.16.99.1`, and the baseline gave r2 the same. With administrative distance 1 it
  beats the OSPF default (110) that r1 originates. Lab 12.1 uses this to show a route that is
  in the OSPF database but not in the routing table.
- **Costs depend on the image.** OSPF's cost is the reference bandwidth (100 Mbps by
  default) divided by the interface bandwidth. IOL Ethernet interfaces, SVIs, port-channels,
  and Cat8000v interfaces may report different bandwidths, so equal-cost paths in one image
  may not be equal in another. The labs ask you to read the costs, not to assume them. The
  bandwidth of an IOL interface was not checked.
- **FHRP on an emulator.** HSRP and VRRP need multicast hellos between sw1 and sw2 across
  `Port-channel1` and sw3. They should work on any emulator that forwards multicast; record it
  if they do not. Packet Tracer's command lists have HSRP and no VRRP; Lab 12.4 says what to do
  there.
- **IPv6 in this chapter.** Lab 999.3 turns on `ipv6 unicast-routing` on r1 only. Block E
  turns it on for r2, sw1, and sw2. When an SVI gets an IPv6 address, the switch sends
  router advertisements on it, so pc1 and pc2 may also form SLAAC addresses with a default
  route to the SVI's link-local address. That is expected; Block G adds a fixed address.

## Implementation and Automation

Commands are in the order to enter them, with the addresses of Chapter 999 and IOL
interface names. The placeholders are those of Chapter 999, and `<IF>` is a Linux node's
interface, as in Chapter 11. Blocks C and D are those of Chapter 11.

**Block E, the routed core.** r1:

```text
interface Loopback0
 ip address 172.16.255.1 255.255.255.255
 ipv6 address fd00:db8:3:ff::1/128
interface Ethernet0/1
 ip address 172.16.0.1 255.255.255.252
 ipv6 address fd00:db8:3:1::1/64
interface Ethernet0/2.100
 encapsulation dot1Q 100
 ip address 172.16.100.1 255.255.255.0
 ipv6 address fd00:db8:3:100::1/64
```

r2: `ipv6 unicast-routing` first, then the same with `172.16.255.2`, `fd00:db8:3:ff::2/128`,
`172.16.0.2`, `fd00:db8:3:1::2/64`, `172.16.100.2`, and `fd00:db8:3:100::2/64`.

sw1 (sw2 the same with `.12` in VLAN 100, `.3` and `::3` in the user VLANs):

```text
ipv6 unicast-routing
interface Vlan100
 ip address 172.16.100.11 255.255.255.0
 ipv6 address fd00:db8:3:100::11/64
 no shutdown
interface Vlan10
 ipv6 address fd00:db8:3:10::2/64
interface Vlan20
 ipv6 address fd00:db8:3:20::2/64
interface Vlan30
 ipv6 address fd00:db8:3:30::2/64
```

Check: `show ip interface brief` and `show ipv6 interface brief` on each, then from r1 `ping
172.16.0.2`, `ping 172.16.100.11`, `ping 172.16.100.12`, and `ping fd00:db8:3:100::11`.

**Block F, OSPF on all four routing devices.** r1:

```text
router ospf 1
 router-id 172.16.255.1
 passive-interface Ethernet0/2.99
 default-information originate
router ospfv3 1
 router-id 172.16.255.1
interface Loopback0
 ip ospf 1 area 0
 ospfv3 1 ipv6 area 0
interface Ethernet0/1
 ip ospf network point-to-point
 ip ospf 1 area 0
 ospfv3 network point-to-point
 ospfv3 1 ipv6 area 0
interface Ethernet0/2.99
 ip ospf 1 area 0
interface Ethernet0/2.100
 ip ospf priority 100
 ip ospf 1 area 0
 ospfv3 priority 100
 ospfv3 1 ipv6 area 0
```

r2: the same with router ID `172.16.255.2`, priority 50 on `e0/2.100`, and no
`default-information originate`.

sw1 (sw2 the same with router ID `172.16.100.12`):

```text
router ospf 1
 router-id 172.16.100.11
 passive-interface default
 no passive-interface Vlan100
router ospfv3 1
 router-id 172.16.100.11
 passive-interface default
 no passive-interface Vlan100
interface Vlan100
 ip ospf priority 0
 ip ospf 1 area 0
 ospfv3 priority 0
 ospfv3 1 ipv6 area 0
interface range Vlan10 , Vlan20 , Vlan30
 ip ospf 1 area 0
 ospfv3 1 ipv6 area 0
interface Vlan99
 ip ospf 1 area 0
```

The user VLANs and VLAN 99 are advertised but passive: no OSPF hellos go to hosts. Where an
image rejects `range` across VLAN interfaces, enter the lines on each SVI. An image that
rejects `ospfv3 1 ipv6 area 0` may take the older form, `ipv6 router ospf 1` with `router-id`
under it and `ipv6 ospf 1 area 0` on the interfaces; record which you used. An image that
rejects `ip ospf 1 area 0` on an interface takes `network` statements under `router ospf 1`,
for example `network 172.16.100.0 0.0.0.255 area 0`. Packet Tracer lists `ip ospf 1 area 0` on
an interface, but not `ospfv3`: use the older IPv6 form there, with `ipv6 ospf network
point-to-point`, `ipv6 ospf priority`, and `show ipv6 ospf neighbor`.
It lists no command that clears an OSPF process: where a lab clears one, save the
configuration and reload that device.

**Block G, IPv6 on pc1 and pc2 (Linux, as root):**

```text
ip -6 addr add fd00:db8:3:10::100/64 dev <IF>
ip -6 route replace default via fd00:db8:3:10::2
```

pc2: `fd00:db8:3:20::100/64` with `fd00:db8:3:20::2`. On Packet Tracer, use the PC's IPv6
Configuration window.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| A static route is missing from the table | Its next hop is not reachable, its exit interface is down, or a route with a lower administrative distance wins | `show ip route <PREFIX>`, `show running-config \| include ip route`, `show ip interface brief` |
| A floating static never takes over | The primary's next hop is still resolvable through another route, so the primary stays installed | `show ip route <NEXT-HOP>`, `show ip static route` where the image has it |
| Traffic goes one way only | The far end has no route back to the source | `show ip route <SOURCE>` on the far end, extended ping with a source |
| An IPv6 static route with a link-local next hop is rejected | A link-local address is unique only on its own link, so the route must name the exit interface | `show ipv6 route static` |
| No OSPF neighbor | Area, subnet, hello or dead timers, or authentication differ; the interface is passive; or the network types differ in a way that stops the hellos from matching | `show ip ospf interface`, `show ip ospf neighbor`, `debug ip ospf adj` briefly |
| A neighbor stuck in `EXSTART` or `EXCHANGE` | An MTU mismatch | `show ip ospf interface`, `show interfaces` (MTU) on both ends |
| A neighbor `FULL` but its routes missing | Network types differ (point-to-point against broadcast), so the LSAs do not agree | `show ip ospf interface`, `show ip ospf database` |
| The DR is not the router you set | The election is not preemptive: a DR stays until it fails or the process restarts | `show ip ospf neighbor`, `clear ip ospf process` |
| `%OSPF-4-DUP_RTRID_NBR` or a similar log | Two routers have the same router ID | `show ip ospf`, `show ip protocols` on each |
| Both FHRP peers are active or master | They cannot hear each other's hellos, or their group numbers, versions, or virtual addresses differ | `show standby brief`, `show vrrp brief`, the log |
| The active router does not change back | Preemption is off on the router with the higher priority | `show standby`, look for `Preemption enabled` |

## Security and Best Practices

- Make every interface toward hosts passive in OSPF (`passive-interface default` and then
  `no passive-interface` on the transit links), so that a host cannot form an adjacency or
  inject routes.
- Authenticate OSPF and the FHRPs in production. The exam topics exclude OSPF
  authentication, and these labs leave it out; HSRP and VRRP authentication are also left
  out here.
- Set the router ID by hand: a router ID taken from an interface address changes when that
  address does, and a duplicate breaks the area.
- Give a static default route a clear next hop, and document every floating static with its
  administrative distance and the route it backs up.
- Track the uplink in an FHRP, so that a gateway that has lost its path hands the role to
  its peer.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- [Chapter 999](999-ccna-lab-infrastructure.md), the CCNA lab, and
  [Chapter 03](03-cisco-enterprise-routing-and-path-control.md) for OSPF design and
  [Chapter 02](02-catalyst-campus-switching-and-resiliency.md) for HSRP and VRRP.

**Knowledge checks:**

1. A router has routes to `172.16.10.0/24` and `172.16.10.128/25`. Which does it use for
   `172.16.10.200`, and why does administrative distance not decide it?
2. What do the two numbers in `[110/21]` mean, and which one compares routes from different
   sources?
3. Give the default administrative distances of a connected route, a static route, OSPF,
   and an external EIGRP route.
4. What makes a static route floating, and what event makes it appear in the table?
5. Why does an IPv6 static route with a link-local next hop need an exit interface?
6. Name the OSPF neighbor states from `DOWN` to `FULL`, and the two states that a stuck MTU
   mismatch shows.
7. Which settings must match for two OSPF routers to become neighbors?
8. How is the OSPF router ID chosen when none is set, and when does a new one take effect?
9. Why do routers on a broadcast segment elect a DR and BDR, and why does a point-to-point
   link not need them? What does `2WAY/DROTHER` mean in `show ip ospf neighbor`?
10. Name the HSRP states and the VRRP states. Which protocol preempts by default, and what
    virtual MAC address does each use?

## Hands-On Lab

### Lab 12.1 — Read a routing table and name the next hop

**Goal.** Predict the next hop and exit interface for a set of destinations from the IPv4
and IPv6 routing tables, and explain each choice by prefix length, administrative distance,
and metric.

| Objective | Topic |
| --- | --- |
| 3.1 | Interpret a routing table to identify the next hop for a packet (routing protocol, prefix/mask, administrative distance, metric, and default route) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and pc2: the baseline, Lab 11.1 steps 2 to 4, Block E,
and Block F.

**Configure.**

1. Apply Block E, then Block F. Wait until `show ip ospf neighbor` on r1 lists r2 twice (the
   router link and VLAN 100), sw1, and sw2, all `FULL`.
2. On r1, add a static route that overlaps an OSPF route:

   ```text
   ip route 172.16.10.128 255.255.255.128 172.16.100.12
   ```

3. On r1, sw1, and r2, read the tables:

   ```text
   show ip route
   show ipv6 route
   show ip route ospf
   show ip ospf database external
   ```

   For each line, name the source code (`C`, `L`, `S`, `O`, `O*E2`), the prefix and mask, the
   administrative distance and metric in brackets, the next hop, and the exit interface.
   Read the *Gateway of last resort* line at the top.
4. **Predict, then read.** Before you look, write down for each destination the route r1
   uses, the next hop, and the exit interface. Then check each with `show ip route
   <ADDRESS>` and, for the forwarding decision, `show ip cef <ADDRESS>`:

   | Destination | From | Your prediction |
   | --- | --- | --- |
   | `172.16.10.100` (pc1) | r1 | |
   | `172.16.10.200` | r1 | |
   | `172.16.20.100` (pc2) | r1 | |
   | `172.16.255.2` (r2's loopback) | r1 | |
   | `172.16.0.2` | r1 | |
   | `10.200.0.65` | r1 | |
   | `192.0.2.1` | r1, then sw1, then r2 | |
   | `fd00:db8:3:20::100` | r1 | |

   Expect `172.16.10.100` to follow the OSPF route, possibly over two equal-cost next hops
   (sw1 and sw2), and `172.16.10.200` to follow the `/25` static route through sw2, because
   the longest match wins before administrative distance is compared. On sw1 and r2, expect
   `192.0.2.1` to use the static default to `172.16.99.1` (`S*`, distance 1), not the OSPF
   default that r1 originates (`O*E2`, distance 110). The default distances are 0 for connected, 1 for static, 90
   for internal EIGRP, 110 for OSPF, 120 for RIP, and 170 for external EIGRP.

**Positive test.**

- Every prediction of step 4 matches, or you can explain each difference from the table.
- `traceroute 172.16.10.200 source Loopback0` on r1 shows sw2's VLAN 100 address as the
  first hop; `traceroute 172.16.10.100 source Loopback0` shows sw1 or sw2.
- On r2, `show ip ospf database external` lists the default route from r1, and `show ip route
  0.0.0.0` names the static route. Remove r2's static default (`no ip route 0.0.0.0 0.0.0.0
  172.16.99.1`): the `O*E2` route takes its place. Read the new gateway of last resort, then
  put the static route back. On Packet Tracer, this needs `adm1` of Chapter 999 on r1: without
  a live uplink, r1 has no default route to originate.

**Negative test.** Change one thing, predict its effect on the table, read it, and undo it
before the next:

1. On r1, `ip route 172.16.20.0 255.255.255.0 172.16.0.2 120`. Distance 120 is above OSPF's
   110, so the route is not installed: `show ip route 172.16.20.0` still shows OSPF. Change
   it to distance 100 (`no` the first line, then `ip route 172.16.20.0 255.255.255.0
   172.16.0.2 100`): now the static route wins. Remove it.
2. On r1, `interface Ethernet0/2.100` and `ip ospf cost 100`. Predict which paths change
   (the routes to the user VLANs and to r2's loopback move to the router link where it is
   cheaper). Read the new metrics, then `no ip ospf cost 100`.
3. On r1, remove the `/25` static route of step 2. Predict the next hop of `172.16.10.200`
   again, and check it.
4. On sw1, `shutdown` on `Vlan20`. Predict and read r1's route to `172.16.20.0/24`: one
   next hop is gone. pc2 loses its gateway `.2` meanwhile, which does no harm here. `no shutdown`.

**Evidence.** The tables of step 3 with each field named, your predictions and the outputs
of step 4, the traceroute outputs, and for each change the route before and after.

**Return to baseline.** Lab 999.4.

### Lab 12.2 — Static routes: default, network, host, and floating

**Goal.** Build IPv4 and IPv6 connectivity with static routes only, and find the fault
when a static route is wrong, missing, or does not take over.

| Objective | Topic |
| --- | --- |
| 3.2 | Troubleshoot IPv4 and IPv6 static routing |
| 3.2.a | Default route |
| 3.2.b | Network route |
| 3.2.c | Host route |
| 3.2.d | Floating static |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and pc2: the baseline, Lab 11.1 steps 2 to 4, and
Block E. No OSPF.

**Configure.**

1. Apply Block E, and Block G on pc1 and pc2.
2. **Default routes.** sw1 and sw2 already have an IPv4 default route to r1 on VLAN 99 (Lab
   11.1), and r2 one from the baseline. Give r2 a new one over the router link, keeping the
   old one as a floating static. Add IPv6 default routes. r2:

   ```text
   no ip route 0.0.0.0 0.0.0.0 172.16.99.1
   ip route 0.0.0.0 0.0.0.0 172.16.0.1
   ip route 0.0.0.0 0.0.0.0 172.16.99.1 10
   ipv6 route ::/0 fd00:db8:3:1::1
   ```

   sw1 (sw2 the same):

   ```text
   ipv6 route ::/0 fd00:db8:3:100::1
   ```

3. **Network routes.** On r1, routes to the user VLANs through sw1 for VLANs 10 and 30 and
   through sw2 for VLAN 20, and the IPv6 equivalents:

   ```text
   ip route 172.16.10.0 255.255.255.0 172.16.100.11
   ip route 172.16.20.0 255.255.255.0 172.16.100.12
   ip route 172.16.30.0 255.255.255.0 172.16.100.11
   ipv6 route fd00:db8:3:10::/64 fd00:db8:3:100::11
   ipv6 route fd00:db8:3:20::/64 fd00:db8:3:100::12
   ipv6 route fd00:db8:3:30::/64 fd00:db8:3:100::11
   ```

   r2 needs the same to answer the user VLANs: enter the six lines on r2 too.
4. **Host routes.** r1 and r2 reach each other's loopback over the router link. r1:

   ```text
   ip route 172.16.255.2 255.255.255.255 172.16.0.2
   ipv6 route fd00:db8:3:ff::2/128 Ethernet0/1 fd00:db8:3:1::2
   ```

   r2: `ip route 172.16.255.1 255.255.255.255 172.16.0.1` and `ipv6 route
   fd00:db8:3:ff::1/128 Ethernet0/1 fd00:db8:3:1::1`. The IPv6 line names both the exit
   interface and the next hop: a *fully specified* route.
5. **Floating static.** On r1, a backup for VLAN 10 through r2, which r2 forwards by its own
   route of step 3:

   ```text
   ip route 172.16.10.0 255.255.255.0 172.16.0.2 10
   ipv6 route fd00:db8:3:10::/64 fd00:db8:3:1::2 10
   ```

6. Read `show ip route static`, `show ipv6 route static`, and `show running-config |
   include route` on r1 and r2.

**Positive test.**

- From pc1, `ping 172.16.255.1` and `ping fd00:db8:3:ff::1` succeed: out through sw1's
  default route, back through r1's network route.
- On r1, `ping 172.16.255.2 source Loopback0` and `ping fd00:db8:3:ff::2 source Loopback0`
  succeed by the host routes.
- On r1, `show ip route 172.16.10.0` shows the static route through `172.16.100.11` with
  distance 1; the floating route through `172.16.0.2` is not in the table.
- **Failover.** On r1, shut `Ethernet0/2.100`. The primary route's next hop is no longer
  reachable, so it leaves the table and the floating route with distance 10 takes its place:
  read `show ip route 172.16.10.0` and `traceroute 172.16.10.100 source Loopback0` (through r2
  and then sw1). If the primary route stays, read `show ip route 172.16.100.11`: some releases
  may reach the next hop through r1's default route. In that case, bring the subinterface up,
  enter `no ip route 172.16.10.0 255.255.255.0 172.16.100.11`, then the route with its exit
  interface, `ip route 172.16.10.0 255.255.255.0 Ethernet0/2.100 172.16.100.11`, and repeat.
  Keep that form for the rest of the lab. The IPv4 ping from pc1 still works; the IPv6 ping
  fails, because sw1's IPv6 default points at r1's `Ethernet0/2.100`. `no shutdown`, and the
  primary route returns.
- On r2, `show ip route 0.0.0.0` shows the default through `172.16.0.1`. Shut r2's
  `Ethernet0/1`: the floating default through `172.16.99.1` takes over. `no shutdown`.

**Negative test.** Stage each fault, find it from the symptom, and undo it before the next:

1. **Missing return route.** On r1, remove the VLAN 10 network route and its floating
   backup. From pc1, `ping 172.16.255.1` fails, though the request reaches r1: the reply
   has no way back. On r1, `ping 172.16.10.100` fails from any source. Read `show ip route
   172.16.10.100` on r1: it matches only the default route toward the shared lab. Put the
   routes back.
2. **Wrong mask.** On r1, replace the VLAN 20 route with `ip route 172.16.20.0
   255.255.255.128 172.16.100.12`. pc2 at `.100` still works; a host at `.200` would not.
   Test it with Block D at `172.16.20.200/24` on pc2. Put the `/24` back, and pc2 at `.100`.
3. **A floating route that does not float.** On sw1, shut `Vlan100`, instead of r1's
   subinterface. r1's next hop `172.16.100.11` is still in a connected subnet, so the
   primary route stays in the table and traffic to VLAN 10 is lost: read `show ip route
   172.16.10.0` and `show ip arp 172.16.100.11` (incomplete). Explain why the floating route
   did not take over, then `no shutdown`. Optionally, read how an IP SLA with `track` on the
   route would solve it (paper part; not in the exam topics).
4. **Equal distance.** Change the floating route to distance 1. Both routes are now in the
   table and r1 shares the load. Read it, then set it back to 10.
5. **Link-local next hop without an interface.** On r1, `ipv6 route fd00:db8:3:ff::2/128
   <R2-LINK-LOCAL>`, with r2's link-local address from `show ipv6 interface brief` on r2. Record
   what the router says or installs; then enter it again with `Ethernet0/1` before the
   address, and remove both.
6. **Wrong next hop.** On r2, change the IPv4 host route to r1's loopback to next hop
   `172.16.100.99`, an unused address of VLAN 100. The route is installed (the address is in
   a connected subnet), but nothing answers ARP for it. Find it from the ping failure, `show ip route 172.16.255.1`, and
   `show ip arp`. Undo.

**Evidence.** The static route outputs of step 6, the pings and traceroute outputs of the
positive test before and after each failover, and for each fault the symptom and the
output that showed the cause.

**Return to baseline.** Lab 999.4.

### Lab 12.3 — Single-area OSPFv2 and OSPFv3

**Goal.** Run OSPFv2 and OSPFv3 in area 0 across the routed core, read the adjacencies on a
point-to-point link and on a broadcast segment, control the DR election and the router ID,
and find the faults that stop an adjacency.

| Objective | Topic |
| --- | --- |
| 3.3 | Configure single area OSPFv2 for IPv4 and OSPFv3 for IPv6 |
| 3.3.a | Neighbor adjacencies (excluding authentication) |
| 3.3.b | Point-to-point |
| 3.3.c | Broadcast (DR/BDR selection) |
| 3.3.d | Router ID |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and pc2: the baseline, Lab 11.1 steps 2 to 4, and
Block E.

**Configure.**

1. Apply Block E, and Block G on pc1 and pc2.
2. **Router ID.** Before you set one, start OSPF on r2 with `router ospf 1` alone and read
   `show ip protocols`: with no `router-id`, OSPF takes the highest loopback address,
   `172.16.255.2` from Block E, or else the highest address of an interface that is up. Then
   enter `router-id 2.2.2.2` under `router ospf 1` and read whether a message appears: a
   process that has neighbors keeps its old ID until a reload or `clear ip ospf process`, and one
   without neighbors, as here, may take the new ID at once. Run `clear ip ospf process`, answer
   `yes`, and read `show ip protocols` again. Then enter Block F on r2, which sets the ID back
   to `172.16.255.2`, and clear the process again.
3. **Point-to-point.** On r1, enter Block F. r1 and r2 now form an adjacency on the router
   link. Read on both:

   ```text
   show ip ospf interface Ethernet0/1
   show ip ospf neighbor
   show ospfv3 neighbor
   ```

   The link's network type is `POINT_TO_POINT`, its neighbor state is `FULL/  -`: no DR
   and no BDR, and the hellos are every 10 seconds with a dead time of 40. Without `ip ospf
   network point-to-point`, an Ethernet link is a broadcast network and elects a DR even
   with two routers on it.
4. **Broadcast.** Enter Block F on sw1, then sw2. Watch the election on VLAN 100: read
   `show ip ospf interface Ethernet0/2.100` on r1 and `show ip ospf neighbor` on each. The
   priorities ask for r1 as DR (100), r2 as BDR (50), and sw1 and sw2 as DROTHER (0). Expect r2
   to be DR and r1 BDR at first: the election is not preemptive, and r2 was alone on the segment
   when it took the role in step 2. On r2, run `clear ip ospf process` and `clear ospfv3
   process`:
   r1 takes over as DR, and r2 comes back as BDR. Between sw1 and sw2
   the state is `2WAY/DROTHER`: two DROTHER routers exchange hellos but no database, and
   each is `FULL` only with the DR and BDR. Record what you saw before and after the clear.
5. Read the result:

   ```text
   show ip ospf neighbor
   show ip ospf interface brief
   show ip ospf database
   show ip route ospf
   show ospfv3 neighbor
   show ospfv3 database
   show ipv6 route ospf
   show ip protocols
   ```

   In the database, the router LSAs (type 1), one for each router, and the network LSA (type 2)
   that the DR of VLAN 100 originates; and r1's default route as a type 5 external LSA .

**Positive test.**

- On every device, `show ip ospf neighbor` and `show ospfv3 neighbor` show the expected
  neighbors `FULL` (and `2WAY` between sw1 and sw2).
- On r1, `show ip route ospf` lists `172.16.10.0/24`, `172.16.20.0/24`, `172.16.30.0/24`,
  and r2's loopback, and `show ipv6 route ospf` the IPv6 prefixes of the same.
- From pc1, `ping 172.16.255.2` and `ping fd00:db8:3:ff::2` succeed, and `traceroute
  172.16.255.2` from pc1 shows the path. From r2, `ping 172.16.30.10` still fails: srv3
  routes `172.16.0.0/16` through `172.16.30.1`, which nothing answers until Lab 12.4 adds VRRP.
- Shut r1's `Ethernet0/1`: after the dead interval or at once (the link goes down), r1
  reaches r2's loopback through VLAN 100. Read the new route, then `no shutdown`.

**Negative test.** Stage each fault, read the neighbor state and the log, and undo it before
the next. Turn on `debug ip ospf adj` during a fault where it helps, and `undebug all` after.

1. **Area mismatch.** On r2 `Ethernet0/1`, `ip ospf 1 area 1`. The adjacency on the router
   link drops, and r1 logs an area mismatch. Set it back to area 0.
2. **Hello timer mismatch.** On r2 `Ethernet0/1`, `ip ospf hello-interval 5`. The neighbor
   drops after the dead time; read `show ip ospf interface` on both ends. Undo with `no ip
   ospf hello-interval`.
3. **Network type mismatch.** On r2 `Ethernet0/1`, `no ip ospf network point-to-point`.
   The timers still match, so the adjacency may come up, but the two ends describe the link
   differently. Read the neighbor state, `show ip ospf database router 172.16.255.1`, and
   whether the routes over the link stay. Put the line back.
4. **MTU mismatch.** On r2 `Ethernet0/1`, `ip mtu 1400`. After `clear ip ospf process` on
   r2, the neighbor on that link sticks in `EXSTART` or `EXCHANGE`. Undo with `no ip mtu`.
5. **Passive interface.** On sw1, `passive-interface Vlan100` under `router ospf 1`. sw1
   loses all its OSPFv2 neighbors, but its networks may still be reached through sw2. Read
   what r1 now uses for VLAN 10 and VLAN 30. Undo.
6. **Duplicate router ID.** On sw2, `router-id 172.16.100.11` under `router ospf 1`, then
   `clear ip ospf process`. Read the log on sw1 and sw2 and `show ip ospf database`. Put
   `172.16.100.12` back and clear the process again.
7. **DR priority.** On sw2, `ip ospf priority 200` on `Vlan100`. Nothing changes until the
   election runs again: read `show ip ospf neighbor`, then `clear ip ospf process` on r1 and
   r2. Read who is DR now, set the priority back to 0, and clear again.
8. **Subnet mismatch.** On r2 `Ethernet0/2.100`, `ip address 172.16.100.2 255.255.255.128`,
   on the broadcast segment: hellos from the switches and r1 now carry a different mask, so
   r2 drops them and its VLAN 100 neighbors go away. Read the log, then put the /24 mask
   back. (On a point-to-point link IOS does not compare the mask, so this fault is staged on
   VLAN 100.)

**Evidence.** The router ID choice of step 2, the point-to-point and broadcast outputs of
steps 3 and 4, the database and routes of step 5, the pings, and for each fault the neighbor
state and the log.

**Return to baseline.** Lab 999.4, unless you go on to Lab 12.4, which continues from here.

### Lab 12.4 — HSRP and VRRP: read the status of the gateways

**Goal.** Put the `.1` gateways of the user VLANs on HSRP and VRRP as Chapter 999 plans,
read their status, and explain each change of role when a gateway or its uplink fails.

| Objective | Topic |
| --- | --- |
| 3.4 | Interpret the operational status of First Hop Redundancy Protocols (HSRP and VRRP) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, pc2, and srv3, continuing from Lab 12.3 (OSPF runs), or
from the baseline with Lab 11.1 steps 2 to 4, Block E, and Block F.

**States.** An HSRP group moves through Initial, Learn, Listen, Speak, and Standby to
Active; VRRP has Initialize, Backup, and Master. VRRP preempts by default; HSRP needs
`standby <GROUP> preempt`.

**Configure.**

1. **HSRP for VLANs 10 and 20.** HSRP version 2 on both switches, sw1 active in VLAN 10 and
   sw2 in VLAN 20. sw1:

   ```text
   interface Vlan10
    standby version 2
    standby 10 ip 172.16.10.1
    standby 10 priority 110
    standby 10 preempt
   interface Vlan20
    standby version 2
    standby 20 ip 172.16.20.1
    standby 20 preempt
   ```

   sw2: the same, with priority 110 on group 20 and the default, 100, on group 10.
2. **VRRP for VLAN 30.** VRRPv3, with sw1 the master. On sw1 and sw2:

   ```text
   fhrp version vrrp v3
   interface Vlan30
    vrrp 30 address-family ipv4
     address 172.16.30.1 primary
   ```

   On sw1, add `priority 110` under `vrrp 30 address-family ipv4`. If Lab 999.2 found that
   the switch image lacks VRRP, configure it on r1 and r2 on `Ethernet0/2.100` instead, with
   a virtual address you choose and record, such as `172.16.100.254`, and read the same
   outputs there.
3. **Tracking.** On sw1, lower its HSRP priority in VLAN 10 when its uplink to the routed
   core goes down:

   ```text
   track 1 interface Vlan100 line-protocol
   interface Vlan10
    standby 10 track 1 decrement 20
   ```

4. **Clients.** On pc1, Block C with `172.16.10.1` in place of `172.16.10.2`. On srv3, its
   route to `172.16.0.0/16` already points at `172.16.30.1`.
5. **DHCP for VLAN 20.** On r2, the pool that Chapter 999 plans, and on sw1 and sw2 the
   relay:

   ```text
   ! r2
   ip dhcp excluded-address 172.16.20.1 172.16.20.99
   ip dhcp excluded-address 172.16.20.200 172.16.20.255
   ip dhcp pool VLAN20
    network 172.16.20.0 255.255.255.0
    default-router 172.16.20.1
    dns-server 172.16.30.10
    domain-name ccna.lab
   ! sw1 and sw2
   interface Vlan20
    ip helper-address 172.16.100.2
   ```

   On pc2, stop using Block D: `ip -4 addr flush dev <IF>`, then `udhcpc -i <IF>` on Alpine, or
   `dhclient <IF>`. pc2 gets an address from `.100` to `.199` with gateway `172.16.20.1`.
6. Read the status on sw1 and sw2:

   ```text
   show standby brief
   show standby
   show vrrp brief
   show vrrp
   show track
   ```

   For each group, name the state, the priority, whether it preempts, the active (or
   master) and standby routers, the virtual IP address, and the virtual MAC address. HSRP
   version 2 uses `0000.0c9f.f000` to `0000.0c9f.ffff`, with the group number in the last
   three hexadecimal digits (`0000.0c9f.f00a` for group 10); version 1 uses `0000.0c07.ac`
   followed by the group number in two hexadecimal digits. VRRP uses `0000.5e00.01`
   followed by the group number in the same way (`0000.5e00.011e` for group 30).

**Positive test.**

- `show standby brief` on sw1 shows group 10 `Active` and group 20 `Standby`; on sw2 the
  reverse. `show vrrp brief` shows sw1 `Master` and sw2 `Backup` for group 30.
- On pc1, `ip neigh` shows `172.16.10.1` at `0000.0c9f.f00a` (written `00:00:0c:9f:f0:0a`).
- pc2 has a DHCP lease from r2 (`show ip dhcp binding` on r2), with `172.16.20.1` as its
  gateway, and pings `172.16.255.1`.
- **Failover.** Start a continuous ping from pc1 to `172.16.255.2`. On sw1, shut `Vlan10`:
  sw1 resigns, sw2 goes `Active` in group 10 at once, and the ping resumes. The hold
  time, 10 seconds by default, applies only when hellos stop without a resign. Record the loss. `no shutdown` on sw1: with `preempt`, sw1 takes the role back.
  Read the log (`%HSRP-5-STATECHANGE`) on both.
- **Tracking.** On sw1, shut `Vlan100`. `show standby` shows the priority at 90 and sw2
  active for group 10, though sw1's `Vlan10` is still up. `no shutdown`.
- **VRRP.** From srv3, ping `172.16.255.1`, then shut `Vlan30` on sw1: sw2 becomes `Master`
  and the ping resumes. Read `show vrrp` on sw2. `no shutdown`, and sw1 is master again,
  because VRRP preempts by default.

**Negative test.** Stage each fault, read the status, and undo it before the next:

1. **No preemption.** On sw1, `no standby 10 preempt`. Shut and unshut `Vlan10`: sw2 stays
   active, and sw1 stays standby with the higher priority. Read `show standby` on both.
   Put `standby 10 preempt` back.
2. **Mismatched virtual address.** On sw2, `standby 10 ip 172.16.10.254`. Read the log and
   `show standby` on both: each side reports a different virtual address, or one learns the
   other's. Put `172.16.10.1` back.
3. **Version mismatch.** On sw2, `standby version 1` on `Vlan10`. The two versions do not
   hear each other, so both go active: read `show standby brief` on both and pc1's ARP entry
   for `.1`. Set version 2 again.
4. **Lost hellos.** On sw1, `switchport trunk allowed vlan remove 10` on `Port-channel1`.
   VLAN 10 still reaches sw2 through sw3 unless spanning tree blocks it there; read whether
   the HSRP peers still see each other, and explain from `show spanning-tree vlan 10` on
   sw3. Undo with `switchport trunk allowed vlan add 10`.
5. **VRRP priority.** On sw2, `priority 120` under `vrrp 30 address-family ipv4`. sw2
   becomes master at once, because VRRP preempts by default. Read `show vrrp brief`, then
   remove the line.
6. **No relay.** On sw1 and sw2, remove `ip helper-address` from `Vlan20`. pc2's renewal
   (`udhcpc -i <IF>` again) gets no answer. Put the relay back.

**Packet Tracer.** Its command lists have no VRRP, on switches or routers, and no `track`
object. Use HSRP for VLAN 30 too, so that srv3 has its gateway: on `Vlan30` of sw1 and sw2,
`standby version 2`, `standby 30 ip 172.16.30.1`, and `standby 30 preempt`, with `standby 30
priority 110` on sw1. Read VRRP's states on paper. In step 3, try `standby 10 track Vlan100`
on sw1's `Vlan10` without the `track 1` line, and record it if it is rejected. Block H of
Chapter 13 uses the same changes.

**Evidence.** The outputs of step 6 with each field named, the virtual MAC on pc1, the DHCP
binding, the failover, tracking, and VRRP tests with the log lines and the loss, and for
each fault the status that showed it.

**Return to baseline.** Lab 999.4.

## Lab Verification

Complete this sign-off once Labs 12.1 to 12.4 have been run end to end on at least one
platform. Until then the labs are unverified: this chapter was written from the exam topics
and Chapter 999, and no command or lab of it has been run on a device, an emulator, or
Packet Tracer.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter covers domain 3.0 of the CCNA v2.0 exam topics with one lab for each of its
four objectives: reading a routing table, static routes, single-area OSPFv2 and OSPFv3, and
the status of HSRP and VRRP.

- [ ] Can name the next hop of a packet from a routing table, by prefix length first, then
      administrative distance, then metric.
- [ ] Can configure and troubleshoot IPv4 and IPv6 default, network, host, and floating
      static routes.
- [ ] Can configure single-area OSPFv2 and OSPFv3, set the router ID, and read the
      adjacencies on point-to-point and broadcast networks.
- [ ] Can control the DR and BDR election, and find why two routers are not neighbors.
- [ ] Can read the state, priority, preemption, and virtual addresses of HSRP and VRRP, and
      explain each change of role.

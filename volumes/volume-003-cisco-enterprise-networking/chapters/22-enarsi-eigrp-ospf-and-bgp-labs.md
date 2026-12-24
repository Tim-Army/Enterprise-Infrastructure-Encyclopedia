# Chapter 22: ENARSI Labs — EIGRP, OSPF, and BGP

## Learning Objectives

- Troubleshoot EIGRP neighbors, authentication, and both address families in named mode.
- Read EIGRP path selection: reported and feasible distance, the feasibility condition,
  successors and feasible successors, unequal-cost load balancing, stubs, and stuck in
  active.
- Troubleshoot OSPFv2 and OSPFv3 neighbors, authentication, and network types.
- Troubleshoot OSPF area types, router types, a virtual link, and path preference.
- Troubleshoot iBGP and eBGP neighbors: next hop, multihop, 4-byte and private AS numbers,
  route refresh, peer groups, states, and timers.
- Troubleshoot BGP path preference, inbound and outbound policies, a route reflector, and
  BGP for VRF-Lite.

## Theory and Architecture

Chapter 21 covered the first eight objectives of domain 1.0 of the 300-410 ENARSI v1.1
exam topics, *Layer 3 Technologies*. This chapter covers the other three, one routing
protocol each: 1.9 EIGRP, 1.10 OSPF, and 1.11 BGP. Each is a *troubleshoot* objective, so
each lab builds a working state, proves it, and then breaks it on purpose. Because the
reader configures each protocol here, the faults are planted in the open, with the
expected symptom beside each; Chapters 24 and 25, whose services were built in earlier
chapters, hand out the faults as tickets instead. All labs run on the lab of [Chapter
999](999-ccna-lab-infrastructure.md) and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 22.1 | 1.9 Troubleshoot EIGRP (classic and named mode; VRF and global): 1.9.a Address families (IPv4, IPv6); 1.9.b Neighbor relationship and authentication | Configure and troubleshoot |
| 22.2 | 1.9.c Loop-free path selections (RD, FD, FC, successor, feasible successor, stuck in active); 1.9.d Stubs; 1.9.e Load balancing (equal and unequal cost); 1.9.f Metrics | Configure and troubleshoot |
| 22.3 | 1.10 Troubleshoot OSPF (v2/v3): 1.10.a Address families (IPv4, IPv6); 1.10.b Neighbor relationship and authentication; 1.10.c Network types, area types, and router types: 1.10.c.i Point-to-point, multipoint, broadcast, nonbroadcast | Configure and troubleshoot |
| 22.4 | 1.10.c.ii Area type: backbone, normal, transit, stub, NSSA, totally stub; 1.10.c.iii Internal router, backbone router, ABR, ASBR; 1.10.c.iv Virtual link; 1.10.d Path preference | Configure and troubleshoot |
| 22.5 | 1.11 Troubleshoot BGP (Internal and External, unicast, and VRF-Lite): 1.11.a Address families (IPv4, IPv6); 1.11.b Neighbor relationship and authentication (next-hop, multihop, 4-byte AS, private AS, route refresh, synchronization, operation, peer group, states and timers) | Configure and troubleshoot |
| 22.6 | 1.11.c Path preference (attributes and best-path); 1.11.e Policies (inbound/outbound filtering, path manipulation) | Configure and troubleshoot |
| 22.7 | 1.11.d Route reflector (excluding multiple route reflectors, confederations, dynamic peer); BGP for VRF-Lite | Configure and troubleshoot |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next.

### How this chapter uses the earlier labs

Lab 17.4 compares EIGRP with OSPF, Lab 17.5 builds multi-area OSPF with summarization and
filtering, and Lab 17.6 peers r1, r2, and r3 with eBGP and changes the best path with weight
and AS path prepending. This chapter does not repeat them. It adds what ENARSI asks for
beyond them: authentication in all three protocols, the faults that keep neighbors down,
the EIGRP feasibility condition and stubs, OSPF network types, area types, and a virtual
link, and iBGP with next hops, a route reflector, policies, and VRF-Lite.

### Where the labs run

- **Labs 22.2 and 22.4 to 22.7 need the r3 variant** of Chapter 999. On CML-Free, stop a
  switch to make room for r3; none of these labs uses a switch. Without the r3 variant,
  read them as paper labs.
- **Labs 22.1 and 22.3** use r1 and r2 only, with VLAN 100 through sw1 and sw2 in Lab 22.1,
  and fit on CML-Free with the core topology.
- **On Packet Tracer,** classic-mode EIGRP and OSPFv2 run on the ISR4331; named mode,
  OSPFv3 authentication, and most of the BGP of Labs 22.5 to 22.7 do not. Use classic mode
  for Labs 22.1 and 22.2, try the OSPFv2 parts of Labs 22.3 and 22.4 and the neighbor
  steps of Lab 22.5, and read the policies of Labs 22.6 and 22.7 on paper. Record what
  Packet Tracer rejects.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), or from the baseline of
  the r3 variant for Labs 22.2 and 22.4 to 22.7, and its Return to baseline step puts the
  lab back there (Lab 999.4).
- Where a lab names them: Block E of Chapter 12, Block L of Chapter 16, and Block Q of this
  chapter.
- **Keys.** `<KEY>` stands for a lab key of your choice, the same on both ends of a link;
  `<40-HEX-KEY>` for one of exactly 40 hexadecimal digits. Keep the keys in the lab's
  password file, not in your evidence. `<PEER>` stands for the address of a BGP neighbor.
- **Named-mode EIGRP.** As in Chapter 21. If the image rejects it, use classic mode and
  record it.
- **A 4-byte AS.** Labs 22.5 and 22.6 put r3 in AS `4200000003`, a private 4-byte AS
  number, where Lab 17.6 used `65003`.
- **Log messages and debugs.** Read them on the console, or enter `terminal monitor` in the
  SSH session. Enter `undebug all` when a fault is solved.

## Design Considerations

- **EIGRP neighbors** need the same AS number, the same K values, a common subnet, and
  matching authentication. Hello and hold timers need not match: each router uses the hold
  time its neighbor sends. Named mode configures everything under one `router eigrp`, with
  an address family for IPv4 and one for IPv6, and uses wide (64-bit) metrics.
- **EIGRP path selection.** The *feasible distance* (FD) is a router's best metric to a
  prefix; the *reported distance* (RD) is a neighbor's metric to it. The best path is the
  *successor*. Another path is a *feasible successor* only if its RD is lower than the FD
  (the *feasibility condition*), which proves it loop-free. A lost successor with a
  feasible successor is replaced at once; without one, the route goes *active* and the
  router queries its neighbors. A query that is not answered in time makes the route
  *stuck in active* (SIA), and the neighbor that did not answer is reset.
- **Load balancing.** EIGRP balances over equal-cost successors by default, and over
  feasible successors whose metric is within `variance` times the FD. Only feasible
  successors qualify, whatever the variance.
- **EIGRP stubs** tell their neighbors not to query them and not to use them as transit.
  A hub and spoke design needs them; a stub in the middle of a network breaks transit.
- **OSPF neighbors** need the same area, subnet and mask, hello and dead intervals, stub
  flags, MTU (for the database exchange), authentication, and unique router IDs. The
  network type sets the timers and whether a DR is elected: broadcast and nonbroadcast
  elect one (10 and 30 second hellos), point-to-point and point-to-multipoint do not (10
  and 30 seconds); nonbroadcast needs static `neighbor` statements.
- **OSPF areas.** Area 0 is the backbone, and every other area must touch it, physically
  or through a *virtual link* across a *transit* area. A stub area takes no external LSAs;
  a totally stubby area takes no summary LSAs either, only a default; an NSSA refuses type
  5 LSAs too, but takes externals of its own as type 7 LSAs, which its ABR translates to
  type 5. A transit area cannot be a stub, because a virtual link extends the backbone,
  which carries external LSAs that a stub area must refuse.
- **OSPF path preference** is by route type before cost: intra-area, then inter-area, then
  external type 1, then external type 2. E2 keeps the cost it was redistributed with; E1
  adds the internal cost.
- **BGP neighbors** run over TCP port 179 and pass Idle, Connect, Active, OpenSent,
  OpenConfirm, and Established. iBGP between loopbacks needs `update-source`; eBGP between
  loopbacks needs `ebgp-multihop` too. An iBGP router keeps the next hop that an eBGP peer
  set, so the edge router sets `next-hop-self` or the IGP carries the link. iBGP routes are
  not passed to other iBGP peers, which is why iBGP needs a full mesh or a route reflector.
  Synchronization, which once required the IGP to know an iBGP route, is off by default.
- **BGP best path**, in order: weight, local preference, locally originated, AS path
  length, origin, MED, eBGP over iBGP, lowest IGP metric to the next hop, then tie
  breakers. Local preference travels in iBGP only; MED is compared only between paths from
  the same neighboring AS.
- **Policy changes** take effect only after the routes are sent or read again, by a soft
  reset: `clear ip bgp <PEER> soft in` asks the peer to send its routes again (route
  refresh), and `soft out` sends yours again. An inbound change waits for the reset; IOS
  may apply an outbound change by itself after a short delay.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. This chapter
adds networks outside the address plan on loopbacks: `172.16.244.0/24` and
`172.16.246.0/24` on r3, and `172.16.245.0/24` on r2 or r1, as each lab says. Lab 999.4
removes them.

**Block Q, OSPF on the router link and loopbacks.** On r1, with Block E:

```text
router ospf 1
 router-id 172.16.255.1
router ospfv3 1
 router-id 172.16.255.1
interface Loopback0
 ip ospf 1 area 0
 ospfv3 1 ipv6 area 0
interface Ethernet0/1
 ip ospf 1 area 0
 ospfv3 1 ipv6 area 0
```

r2: the same with router ID `172.16.255.2`. The router link keeps the default network type
of Ethernet, broadcast. Labs that need IPv4 only leave out the `ospfv3` lines.

Check: on r1, `show ip ospf neighbor` and `show ospfv3 neighbor` list r2 as `FULL`, and
`show ip route 172.16.255.2` gives an OSPF route.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| No EIGRP neighbor, no message | AS number differs, interface passive, or not in a `network` statement | `show eigrp address-family ipv4 interfaces`, `show running-config \| section eigrp` |
| EIGRP neighbor refused with a message | K values or authentication differ | Log (`K-value mismatch`), `debug eigrp packets` briefly |
| EIGRP neighbor flaps every few seconds | Hello interval longer than the hold time the router sends | `show eigrp address-family ipv4 neighbors` (Hold column) |
| A backup path is not used at once | It is not a feasible successor | `show eigrp address-family ipv4 topology <PREFIX>` |
| `variance` has no effect | The other path does not meet the feasibility condition | `show eigrp address-family ipv4 topology all-links` |
| No OSPF neighbor | Hello or dead interval (network type), area, mask, stub flag, authentication, or duplicate router ID | `debug ip ospf hello` and `debug ip ospf adj` briefly, `show ip ospf interface` |
| OSPF stuck in `EXSTART` or `EXCHANGE` | MTU mismatch | `show ip ospf neighbor`, `show ip interface <IF> \| include MTU` |
| An area's routes are missing elsewhere | The area does not touch area 0 and has no virtual link | `show ip ospf`, `show ip ospf virtual-links` |
| BGP neighbor stays `Active` or `Idle` | Wrong address or AS, no route to the peer, no `update-source` or `ebgp-multihop`, or a password mismatch | `show ip bgp summary`, `show ip bgp neighbors <PEER>`, the log |
| An iBGP route is not best | Next hop unreachable | `show ip bgp <PREFIX>` (`inaccessible`), `show ip route <NEXT-HOP>` |
| A policy change shows no effect | No soft reset after the change | `clear ip bgp <PEER> soft in`, `show ip bgp neighbors <PEER> routes`, `advertised-routes` on the sender |

## Security and Best Practices

- Authenticate every routing adjacency: HMAC-SHA-256 for EIGRP and OSPFv2, IPsec or a key
  chain for OSPFv3, and a TCP password (MD5) or TCP-AO for BGP.
- Keep keys out of shared evidence and out of any configuration you publish; rotate them
  with key chains that overlap in time.
- Make EIGRP spokes stubs, and limit the query range with summaries.
- Filter what you receive from and send to every eBGP peer, and never let your AS become a
  transit for two providers by accident.
- Set the maximum number of prefixes from each eBGP peer (`neighbor <PEER> maximum-prefix`).

## References and Knowledge Checks

**References:**

- Cisco, [300-410 ENARSI v1.1 exam
  topics](https://learningnetwork.cisco.com/s/enarsi-exam-topics).
- [Chapter 03](03-cisco-enterprise-routing-and-path-control.md) for routing and path
  control.
- Chapter 17 (Labs 17.4 to 17.6), Chapter 21, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. Which EIGRP mismatches prevent a neighbor without any message, and which log one?
2. Why does a router whose hello interval is longer than its hold time flap?
3. What are the FD, the RD, and the feasibility condition, and why does the condition
   prevent loops?
4. Why can a path with an RD equal to the FD not be a feasible successor?
5. What does `variance 2` do, and why does it not add a path that fails the feasibility
   condition?
6. What does an EIGRP stub stop its neighbors from doing, and what breaks if the stub is a
   transit router?
7. What makes a route stuck in active, and what does the router do then?
8. Which OSPF network types elect a DR, and what are their hello intervals?
9. Why does an MTU mismatch stop two OSPF routers in `EXSTART` or `EXCHANGE`?
10. When is a virtual link needed, and why can its transit area not be a stub?
11. What LSAs does each of a stub, a totally stubby, and a not-so-stubby area keep out?
12. In what order does OSPF prefer route types, and how do E1 and E2 costs differ?
13. Why does iBGP between loopbacks need `update-source`, and eBGP between loopbacks
    `ebgp-multihop` too?
14. What happens to an iBGP route whose next hop the router cannot reach, and two ways to
    fix it?
15. Why is local preference not sent to an eBGP peer, and when is MED compared?
16. What does a route reflector add to a reflected route, and which rule does it relax?
17. What must a VRF have before BGP can carry its routes?

## Hands-On Lab

### Lab 22.1 — EIGRP neighbors and authentication

**Goal.** Run named-mode EIGRP for IPv4 and IPv6 between r1 and r2, authenticate it, and
find the fault in each of five broken neighbors.

| Objective | Topic |
| --- | --- |
| 1.9.a | Address families (IPv4, IPv6) |
| 1.9.b | Neighbor relationship and authentication |

**Uses.** r1, r2, sw1, and sw2, from the baseline, with Block E of Chapter 12. Two paths
join r1 and r2: the router link and VLAN 100.

**Configure.**

1. Enter Block E on r1 and r2.
2. On r1, EIGRP for both address families:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     eigrp router-id 172.16.255.1
     network 172.16.0.0 0.0.0.3
     network 172.16.100.0 0.0.0.255
     network 172.16.255.1 0.0.0.0
    address-family ipv6 unicast autonomous-system 100
     eigrp router-id 172.16.255.1
   ```

   r2: the same with router ID `172.16.255.2` and `network 172.16.255.2 0.0.0.0`. The IPv6
   address family runs on every interface with an IPv6 address, without `network` lines.
3. Authenticate the router link, on r1 and r2:

   ```text
   key chain EIGRP-KEYS
    key 1
     key-string <KEY>
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     af-interface Ethernet0/1
      authentication mode md5
      authentication key-chain EIGRP-KEYS
   ```

**Positive test.**

- On r1, `show eigrp address-family ipv4 neighbors` lists r2 twice, on `Et0/1` and
  `Et0/2.100`; `show eigrp address-family ipv6 neighbors` lists r2 by its link-local
  addresses.
- `show eigrp address-family ipv4 interfaces detail Ethernet0/1` reports MD5 authentication
  with the key chain `EIGRP-KEYS`.
- `show ip route eigrp` and `show ipv6 route eigrp` hold r2's loopbacks (`D`).

**Negative test.** Make each fault on r2's router link, find it with the checks of the
Validation table, and undo it before the next. Read the neighbor on `Et0/1`: in
faults 1, 4, and 5, the one on VLAN 100 stays up.

1. **A different key.** Change r2's `key-string`. The neighbor on `Et0/1` drops when its
   hold time ends; `debug eigrp packets` on r1 reports the authentication failure. Record
   the message. Then try `authentication mode hmac-sha-256 <KEY>` on both ends instead of
   MD5, and record that the neighbor returns. To undo it, put `authentication mode md5`
   back on both ends, check that `authentication key-chain EIGRP-KEYS` is still there, and
   restore r2's `key-string`.
2. **Different K values.** Under r2's IPv4 address family, `metric weights 0 1 1 1 0 0 0`.
   Both routers log a `K-value mismatch`, and both neighbors drop, on the link and on
   VLAN 100: K values belong to the address family, not to an interface.
3. **A different AS.** On r2, remove the IPv4 address family and enter it again with AS 101
   and the `network` lines of step 2. After the removal logs the neighbors going down, no
   neighbor forms and nothing more is logged: r1 ignores hellos of another AS. To undo it,
   remove AS 101, and enter the lines of step 2 **and** the authentication of step 3 again,
   because removing the address family deleted them.
4. **Passive interface.** On r2, `af-interface Ethernet0/1`, `passive-interface`. The
   neighbor on the link drops, and r2 sends no hellos on it; the network is still
   advertised.
5. **A long hello.** On r2, `af-interface Ethernet0/1`, `hello-interval 30`. r2 still
   sends a hold time of 15 seconds, so r1 drops it between hellos, and the neighbor flaps.
   Read the uptime and the `Hold` column on r1. Add `hold-time 90` on r2, and the flapping
   stops.

**Paper part.** The labs run named mode in the global table. Write the same IPv4
configuration in classic mode (`router eigrp 100`, with the authentication commands on the
interface), and the named-mode address family for a VRF
(`address-family ipv4 unicast vrf RED autonomous-system 100`). Say which table each
neighbor of the VRF belongs to, and which `show` command lists it
(`show eigrp address-family ipv4 vrf RED neighbors`).

**Evidence.** The neighbor and interface outputs of the positive test, and for each fault
the message or output that showed it.

**Return to baseline.** Lab 999.4.

### Lab 22.2 — EIGRP path selection, load balancing, and stubs

**Goal.** Read the feasibility condition on a triangle, turn a backup path into a feasible
successor, balance over unequal paths, and break transit with a stub.

| Objective | Topic |
| --- | --- |
| 1.9.c | Loop-free path selections (RD, FD, FC, successor, feasible successor, stuck in active) |
| 1.9.d | Stubs |
| 1.9.e | Load balancing (equal and unequal cost) |
| 1.9.f | Metrics |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block E of Chapter 12 on r1
and r2.

**Configure.**

1. Enter Block E on r1 and r2. Address the r3 links: r1 `Ethernet0/3` `172.16.0.5/30`, r2
   `Ethernet0/3` `172.16.0.9/30`, r3 `Ethernet0/1` `172.16.0.6/30` and `Ethernet0/2`
   `172.16.0.10/30`. On r3, add `interface Loopback1` with `172.16.244.1/24`.
2. EIGRP on the triangle. On r1:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     eigrp router-id 172.16.255.1
     network 172.16.0.0 0.0.0.3
     network 172.16.0.4 0.0.0.3
     network 172.16.255.1 0.0.0.0
   ```

   r2: router ID `172.16.255.2`, `network 172.16.0.0 0.0.0.3`,
   `network 172.16.0.8 0.0.0.3`, and `network 172.16.255.2 0.0.0.0`. r3: router ID
   `172.16.255.3`, `network 172.16.0.4 0.0.0.3`, `network 172.16.0.8 0.0.0.3`,
   `network 172.16.255.3 0.0.0.0`, and `network 172.16.244.0 0.0.0.255`.

**Positive test.**

- On r1, `show eigrp address-family ipv4 topology 172.16.244.0/24`. The successor is r3
  (`172.16.0.6`), one hop. The path through r2 has an RD equal to r1's FD, because r2
  reaches r3 over the same kind of link: record both numbers. It is **not** a feasible
  successor: the condition needs an RD lower than the FD.
- `show eigrp address-family ipv4 topology all-links` lists the path through r2 anyway;
  `show eigrp address-family ipv4 topology` (successors and feasible successors only) does
  not.
- **Metrics.** Read the composite metric and its parts in the per-prefix output: the
  minimum bandwidth, the total delay, and, in named mode, the wide metric and the RIB
  metric that the table holds (`show ip route 172.16.244.0`). Say which of the two numbers
  the feasibility condition uses.
- **Equal cost.** `show ip route 172.16.0.8` on r1 lists two paths of equal metric to the r2
  to r3 link, one through r2 and one through r3: EIGRP balances over both by default.
- **Make a feasible successor.** On r2, `interface Ethernet0/3`, `delay 50` (tens of
  microseconds, half of the default of 100 on IOL Ethernet). r2's metric to
  `172.16.244.0/24` falls, so its RD on r1 falls below the FD: the topology table now shows
  the path through r2 as a feasible successor.
- **Unequal-cost load balancing.** On r1, under the address family, `topology base`,
  `variance 2`. `show ip route 172.16.244.0` now lists two paths, through r3 and through r2,
  with different traffic share counts.

**Negative test.** Undo each fault before the next.

1. **Variance without a feasible successor.** On r2, remove `delay 50`. r1's second route
   goes away although `variance 2` remains: only feasible successors are balanced.
2. **Lose the successor.** With `delay 50` back on r2 and `variance` removed on r1, run
   `debug eigrp fsm` on r1 and shut r1's `Ethernet0/3`. For `172.16.244.0/24`, r1 switches
   to the feasible successor at once, and the debug shows no active state. The link that
   you shut, `172.16.0.4/30`, has no feasible successor, so it does go active, and r1
   queries r2 for it. Bring the link back, remove `delay 50` on r2, and shut the link
   again: now `172.16.244.0/24` goes active too. `undebug all`, and bring the link back.
3. **A stub in the middle.** On r3, under the address family,
   `eigrp stub connected summary`. Then, on r1, shut `Ethernet0/1`, the link to r2. r1
   loses r2's loopback `172.16.255.2`: the only other way is through r3, and a stub does
   not pass on routes it learned. Read `show eigrp address-family ipv4 neighbors detail`
   on r1 for the stub flags. Bring the link back, and remove the stub.
4. **Stuck in active, on paper.** Describe how a query that one router never answers
   makes the route stuck in active after the active timer (`timers active-time`, 3 minutes
   by default), what the router logs (`%DUAL-3-SIA`), and how stubs and summaries keep
   queries from reaching that far.

**Evidence.** The topology outputs before and after the delay change, the route with two
paths, the debug lines, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 22.3 — OSPF neighbors, authentication, and network types

**Goal.** Run OSPFv2 and OSPFv3 on the router link, change its network type, authenticate
both versions, and find the fault in each of five broken adjacencies.

| Objective | Topic |
| --- | --- |
| 1.10.a | Address families (IPv4, IPv6) |
| 1.10.b | Neighbor relationship and authentication |
| 1.10.c.i | Point-to-point, multipoint, broadcast, nonbroadcast |

**Uses.** r1 and r2, from the baseline, with Block E of Chapter 12 and Block Q.

**Configure.**

1. Enter Block E and Block Q on r1 and r2, and run Block Q's check.
2. **Broadcast.** On r1, `show ip ospf interface Ethernet0/1`: network type `BROADCAST`,
   hello 10 and dead 40, and a DR and a BDR on a link of two routers.
3. **Nonbroadcast.** On r1 and r2, `interface Ethernet0/1`,
   `ip ospf network non-broadcast`. The neighbor drops and does not return: nonbroadcast
   sends no multicast hellos. On r1, `router ospf 1`, `neighbor 172.16.0.2`. The adjacency
   forms with hello 30 and dead 120, and a DR is elected; allow about two minutes, because
   the election waits for the dead interval.
4. **Point-to-multipoint.** On r1 and r2, `ip ospf network point-to-multipoint`, and remove
   the `neighbor` line. No DR is elected, hello is 30, and `show ip route ospf` on r1 holds
   a host route `172.16.0.2/32` for r2's end of the link.
5. **Point-to-point.** On r1 and r2, `ip ospf network point-to-point`, and the same for
   `ospfv3 network point-to-point`. No DR, hello 10.
6. **Authentication.** OSPFv2 with HMAC-SHA-256, on r1 and r2:

   ```text
   key chain OSPF-KEYS
    key 1
     key-string <KEY>
     cryptographic-algorithm hmac-sha-256
   interface Ethernet0/1
    ip ospf authentication key-chain OSPF-KEYS
   ```

   OSPFv3 with IPsec, on r1 and r2:

   ```text
   interface Ethernet0/1
    ospfv3 authentication ipsec spi 256 sha1 <40-HEX-KEY>
   ```

   If the image rejects either form, record it; an older form for OSPFv2 is
   `ip ospf authentication message-digest` with `ip ospf message-digest-key 1 md5 <KEY>`.

**Positive test.**

- After each of steps 3 to 5, `show ip ospf interface Ethernet0/1` and
  `show ip ospf neighbor` on r1 give the network type, the timers, the DR state, and
  `FULL`. Record a row for each type.
- After step 6, `show ip ospf interface Ethernet0/1` reports cryptographic authentication
  with the key chain, `show ospfv3 interface Ethernet0/1` reports the IPsec SPI, and both
  neighbors are `FULL`.

**Negative test.** Undo each fault before the next.

1. **Different network types.** On r2 only, `ip ospf network point-to-multipoint`. It still
   sends multicast hellos, but with hello 30 and dead 120 against r1's 10 and 40;
   `debug ip ospf hello` on r1 reports the mismatched hello parameters, and the neighbor
   drops after the dead interval. Put point-to-point back.
2. **A different key.** Change r2's `key-string`. The neighbor drops after the dead
   interval; `debug ip ospf adj` on r1 reports the authentication mismatch. Record the
   message.
3. **MTU.** On r2, `interface Ethernet0/1`, `ip mtu 1400`, then `clear ip ospf process` on
   both. The neighbor stops in `EXSTART` or `EXCHANGE`: the database descriptions carry the
   MTU, and a larger one than the interface takes is refused. `ip ospf mtu-ignore` on both
   ends lets it form, but the fix is to make the MTUs equal. Remove both.
4. **Duplicate router ID.** On r2, `router ospf 1`, `router-id 172.16.255.1`, then
   `clear ip ospf process`. r1 logs a duplicate router ID, and no adjacency forms. Put
   `172.16.255.2` back and clear the process again.
5. **OSPFv3 only.** Change the SPI or the key on r2's OSPFv3 line only.
   `show ospfv3 neighbor` loses r2 while `show ip ospf neighbor` keeps it: the two
   versions are two protocols with their own adjacencies.

**Evidence.** The table of network types, the authentication outputs, and for each fault
the message or output that showed it.

**Return to baseline.** Lab 999.4.

### Lab 22.4 — OSPF areas, router types, a virtual link, and path preference

**Goal.** Join an area that does not touch area 0 through a virtual link, read the router
types, change area 1 through stub, totally stubby, and NSSA, and compare route types.

| Objective | Topic |
| --- | --- |
| 1.10.c.ii | Area type: backbone, normal, transit, stub, NSSA, totally stub |
| 1.10.c.iii | Internal router, backbone router, ABR, ASBR |
| 1.10.c.iv | Virtual link |
| 1.10.d | Path preference |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block E of Chapter 12 and the
IPv4 part of Block Q on r1 and r2. The r1 to r3 link stays without OSPF.

**Configure, part A: areas and a virtual link.**

1. Enter Block E and the IPv4 part of Block Q on r1 and r2: area 0 on the router link and
   both loopbacks.
2. Area 1 between r2 and r3. r2: `interface Ethernet0/3` with `172.16.0.9/30` and
   `ip ospf 1 area 1`. r3:

   ```text
   interface Ethernet0/2
    ip address 172.16.0.10 255.255.255.252
    ip ospf 1 area 1
   interface Loopback0
    ip ospf 1 area 1
   router ospf 1
    router-id 172.16.255.3
   ```

3. Area 2 behind r3, which does not touch area 0. On r3:

   ```text
   interface Loopback1
    ip address 172.16.244.1 255.255.255.0
    ip ospf network point-to-point
    ip ospf 1 area 2
   ```

4. Read r1: `show ip route ospf` has no route to `172.16.244.0`. r3 does not pass area 2 on,
   because it is not attached to the backbone.
5. Add the virtual link across area 1. r2: `router ospf 1`,
   `area 1 virtual-link 172.16.255.3`. r3: `area 1 virtual-link 172.16.255.2`.

**Positive test, part A.**

- `show ip ospf virtual-links` on r2 and r3 reports the link up, with its transit area 1;
  `show ip ospf neighbor` lists the virtual neighbor.
- r1 now has `172.16.244.0/24` as `O IA`.
- **Router types.** `show ip ospf` on each router: r1 is a backbone router and an internal
  router; r2 is an area border router; r3 is an area border router too, with the virtual
  link. `show ip ospf border-routers` on r1 lists the ABRs.

**Negative test, part A.**

1. **A stub transit area.** On r2 and r3, `router ospf 1`, `area 1 stub`. Record the message
   or the state of the virtual link: a transit area cannot be a stub. Remove the lines.
2. **A wrong router ID.** On r2, `no area 1 virtual-link 172.16.255.3`, then
   `area 1 virtual-link 172.16.255.9`. The link stays down, and r1 loses
   `172.16.244.0/24`: a virtual link names the router ID of the far end, not an address.
   Remove it, and enter `172.16.255.3` again.

**Configure, part B: area types and path preference.** Remove the virtual link on r2 and
r3, and area 2 (the `Loopback1` of r3). Then:

6. Make r1 an ASBR. On r1:

   ```text
   interface Loopback1
    ip address 172.16.245.1 255.255.255.0
   route-map LO1 permit 10
    match interface Loopback1
   router ospf 1
    redistribute connected subnets route-map LO1
   ```

7. Read r3 in a **normal** area: `show ip route ospf` holds `O IA` routes of area 0 and `O
   E2 172.16.245.0/24` with metric 20. The networks of area 1 are all connected to r3, so
   it has no `O` route. `show ip ospf` on r1 now says it is an AS boundary router.

**Positive test, part B.** Change area 1 on r2 and r3 each time, and read r3's table:

- **Stub:** `area 1 stub` on both. r3 loses the `O E2` route and gains `O*IA 0.0.0.0/0`
  from r2.
- **Totally stubby:** add `area 1 stub no-summary` on r2 only. r3 loses the `O IA` routes
  too and keeps the default.
- **NSSA:** remove `area 1 stub` (with its `no-summary`) on both, then `area 1 nssa` on
  both. On r3, add `interface Loopback2` with `172.16.246.1/24`, a route map that matches
  it, and `redistribute connected subnets route-map` with it. r3 originates a type 7 LSA
  (`show ip ospf database nssa-external`); r2 translates it, and r1 has
  `O E2 172.16.246.0/24`. r3 has no default from r2 unless r2 adds
  `area 1 nssa default-information-originate`; record that it is missing, then add it.
- **Path preference.** Back in a normal area, on r1 change the redistribution to
  `metric-type 1`. r3 reads `O E1` with a metric of 20 plus its cost to r1, where `O E2`
  stayed at 20. Then put r1's `Loopback1` into OSPF area 0 as well, with
  `ip ospf 1 area 0` and `ip ospf network point-to-point`. r3 now has
  `O IA 172.16.245.0/24`, and the external route is gone from the table: an inter-area
  route beats an external one whatever the cost. Read
  `show ip ospf database external 172.16.245.0` on r3, and record whether r1 still
  originates the LSA now that `Loopback1` runs OSPF itself.

**Negative test, part B.**

1. **A stub flag on one side.** Set `area 1 stub` on r2 only. The adjacency on the r2 to r3
   link drops; `debug ip ospf hello` reports the mismatched stub flag. Make the two ends
   agree.

**Evidence.** The virtual link and router type outputs, r3's table in each area type, the
NSSA database, the route types of the path preference step, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 22.5 — BGP neighbors: iBGP, eBGP, and what keeps them down

**Goal.** Peer r1 and r2 by iBGP over their loopbacks and each with r3 by eBGP with a
password, carry IPv6 too, and find the fault in each of seven broken sessions.

| Objective | Topic |
| --- | --- |
| 1.11.a | Address families (IPv4, IPv6) |
| 1.11.b | Neighbor relationship and authentication (next-hop, multihop, 4-byte AS, private AS, route refresh, synchronization, operation, peer group, states and timers) |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block E of Chapter 12 and the
IPv4 part of Block Q on r1 and r2.

**Configure.**

1. Enter Block E and the IPv4 part of Block Q on r1 and r2: OSPF carries the loopbacks for
   iBGP. Address the r3 links as in Lab 22.2, and add r3's `Loopback1` `172.16.244.1/24`.
2. r1, in AS 65012, with a peer group for iBGP:

   ```text
   router bgp 65012
    bgp router-id 172.16.255.1
    bgp log-neighbor-changes
    neighbor IBGP peer-group
    neighbor IBGP remote-as 65012
    neighbor IBGP update-source Loopback0
    neighbor 172.16.255.2 peer-group IBGP
    neighbor 172.16.0.6 remote-as 4200000003
    neighbor 172.16.0.6 password <KEY>
    address-family ipv4 unicast
     network 172.16.255.1 mask 255.255.255.255
     neighbor IBGP next-hop-self
     neighbor 172.16.255.2 activate
     neighbor 172.16.0.6 activate
   ```

   r2: the same with router ID `172.16.255.2`, `neighbor 172.16.255.1 peer-group IBGP`,
   eBGP neighbor `172.16.0.10`, and `network 172.16.255.2 mask 255.255.255.255`.
3. r3, in AS 4200000003:

   ```text
   router bgp 4200000003
    bgp router-id 172.16.255.3
    bgp log-neighbor-changes
    neighbor 172.16.0.5 remote-as 65012
    neighbor 172.16.0.5 password <KEY>
    neighbor 172.16.0.9 remote-as 65012
    neighbor 172.16.0.9 password <KEY>
    address-family ipv4 unicast
     network 172.16.244.0 mask 255.255.255.0
     network 172.16.255.3 mask 255.255.255.255
   ```

4. IPv6 between r1 and r2, over the link. On r1:

   ```text
   router bgp 65012
    neighbor fd00:db8:3:1::2 remote-as 65012
    address-family ipv4 unicast
     no neighbor fd00:db8:3:1::2 activate
    address-family ipv6 unicast
     neighbor fd00:db8:3:1::2 activate
     network fd00:db8:3:ff::1/128
   ```

   r2: the same toward `fd00:db8:3:1::1`, with `network fd00:db8:3:ff::2/128`.

**Positive test.**

- `show ip bgp summary` on each router lists its neighbors with a prefix count, not a
  state: the session is `Established`. `show bgp ipv6 unicast summary` on r1 lists r2.
- On r1, `show ip bgp` holds `172.16.244.0/24` from r3 (`>`, best) and from r2 (`i`, next
  hop `172.16.255.2` because of `next-hop-self`).
- `show ip bgp neighbors 172.16.0.6` on r1: the state, the hold time and keepalive (180 and
  60 by default), the four-octet AS capability, and route refresh, each advertised and
  received. Record them.
- With `bgp asnotation dot` on r1, `show ip bgp` writes r3's AS as `64086.59907`; remove
  the line.
- `show ipv6 route bgp` on r1 holds `fd00:db8:3:ff::2/128`.

**Negative test.** Undo each fault before the next. For each, read the state in
`show ip bgp summary` and the log.

1. **No `update-source`.** Remove it from the peer group on r1 **and** r2, then
   `clear ip bgp *` on both. Each opens the session from its `172.16.0.x` address, which
   the other does not know as a neighbor, and the session stays `Active` or `Idle`. Put it
   back on r1 only, and the session returns: one side with the right source can open it.
   Put it back on r2 too.
2. **No `next-hop-self`.** Work on r2's console: the first step removes its management
   path. On r2, remove the baseline default route,
   `no ip route 0.0.0.0 0.0.0.0 172.16.99.1`; with it, r2 would reach any next hop. Shut
   r2's eBGP session (`neighbor 172.16.0.10 shutdown`). On r1, remove `next-hop-self`,
   then `clear ip bgp 172.16.255.2 soft out`. r2 has `172.16.244.0/24` only from r1, with
   next hop `172.16.0.6`: `show ip bgp 172.16.244.0` says `inaccessible`, and the route is
   not best. Put `next-hop-self` back with another soft reset, then
   `no neighbor 172.16.0.10 shutdown` and the default route.
3. **A different password.** Change the password on r3's neighbor `172.16.0.5`. r1 logs a
   TCP authentication failure (`%TCP-6-BADAUTH`), and the session drops when its hold time
   ends or at `clear ip bgp 172.16.0.6`. Put it back.
4. **A wrong AS.** On r1, enter `neighbor 172.16.0.6 remote-as 65003` over the old line,
   without `no` first. Check with `show running-config | section router bgp` that the
   password is still there, and enter it again if not: without it, the session fails before
   the AS is compared. r1 now expects 65003 in r3's OPEN and gets 4200000003, so r1 refuses
   it: r1 logs a notification sent and r3 one received, `2/2 (peer in wrong AS)`. Put
   `4200000003` back the same way, and check the password and address family lines again.
5. **eBGP between loopbacks.** Leave the direct session in place, and add a second one
   between the loopbacks: on r1, `neighbor 172.16.255.3 remote-as 4200000003`,
   `update-source Loopback0`, and a static route
   `ip route 172.16.255.3 255.255.255.255 172.16.0.6`; on r3, the mirror toward
   `172.16.255.1`, in AS 65012, with a route through `172.16.0.5`. The new session stays
   `Idle`: eBGP expects a neighbor on a connected network. Add
   `neighbor ... ebgp-multihop 2` on both ends, and it comes up. Remove the loopback
   session and the static routes.
6. **Timers.** On r1, `neighbor 172.16.0.6 timers 5 15`, then `clear ip bgp 172.16.0.6`.
   `show ip bgp neighbors 172.16.0.5` on r3 shows a hold time of 15: the lower hold time
   wins. Remove the line and clear again.
7. **Route refresh.** On r1, add a prefix list that denies `172.16.255.3/32` and then
   permits everything else (`permit 0.0.0.0/0 le 32`), as
   `neighbor 172.16.0.6 prefix-list ... in`. The path from r3 stays until
   `clear ip bgp 172.16.0.6 soft in`, which uses route refresh without dropping the
   session; the path from r2 stays after it. Remove the filter and refresh again.

**Paper part.** In one sentence each: what a private AS number is, and what
`neighbor <PEER> remove-private-as` does on the way to a provider; why synchronization is
off by default; and what each of the six BGP states means.

**Evidence.** The summary and neighbor outputs of the positive test, and for each fault the
state, the log line, or the output that showed it.

**Return to baseline.** Lab 999.4.

### Lab 22.6 — BGP path preference and policies

**Goal.** Change the best path inside AS 65012 with MED and local preference, filter what
r1 receives and sends, and see which settings have no effect.

| Objective | Topic |
| --- | --- |
| 1.11.c | Path preference (attributes and best-path) |
| 1.11.e | Policies (inbound/outbound filtering, path manipulation) |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with the configuration of Lab 22.5
(steps 1 to 3; IPv6 is not needed).

**Configure.**

1. Enter Lab 22.5 steps 1 to 3, and check that all three sessions are up.
2. On r1, read `show ip bgp 172.16.244.0`. Two paths, both with AS path `4200000003`: from
   r3 and from r2. The best is r3's: weight, local preference, AS path, origin, and MED are
   equal, and eBGP wins over iBGP. Write down each step of the comparison.

**Positive test.**

- **MED.** On r3, send a lower MED to r2:

  ```text
  route-map TO-R1 permit 10
   set metric 50
  route-map TO-R2 permit 10
   set metric 10
  router bgp 4200000003
   address-family ipv4 unicast
    neighbor 172.16.0.5 route-map TO-R1 out
    neighbor 172.16.0.9 route-map TO-R2 out
  ```

  Then `clear ip bgp * soft out` on r3. r1 now prefers the path through r2, MED 10 over
  50, because MED comes before eBGP over iBGP and both paths come from the same AS.
  `traceroute 172.16.244.1 source Loopback0` from r1 goes through r2.
- **Local preference.** On r1, set it for what r3 sends:

  ```text
  route-map FROM-R3 permit 10
   set local-preference 200
  router bgp 65012
   address-family ipv4 unicast
    neighbor 172.16.0.6 route-map FROM-R3 in
  ```

  Then `clear ip bgp 172.16.0.6 soft in`. r1 prefers r3's path again, and so does r2:
  `show ip bgp 172.16.244.0` on r2 gives the best path through `172.16.255.1` with local
  preference 200, because local preference travels in iBGP and comes before MED.
- **Inbound filtering.** On r1, keep r3's loopback out:

  ```text
  ip prefix-list FROM-R3-PL seq 5 deny 172.16.255.3/32
  ip prefix-list FROM-R3-PL seq 10 permit 0.0.0.0/0 le 32
  router bgp 65012
   address-family ipv4 unicast
    neighbor 172.16.0.6 prefix-list FROM-R3-PL in
  ```

  After a soft reset, r1 still has `172.16.255.3/32`, from r2: a filter on one session does
  not stop the route from arriving by another.
- **Outbound filtering.** On r3, `show ip bgp 172.16.255.2` lists two paths: from r2, and
  from r1, which passes on what it learned from r2. Keep r1 from sending anything but its
  own loopback:

  ```text
  ip prefix-list TO-R3-PL seq 5 permit 172.16.255.1/32
  router bgp 65012
   address-family ipv4 unicast
    neighbor 172.16.0.6 prefix-list TO-R3-PL out
  ```

  After `clear ip bgp 172.16.0.6 soft out`, r3 has `172.16.255.2/32` from r2 only. An AS
  path filter for `^$` would not do this: `^$` matches every route that began in AS 65012,
  r2's loopback included. It is the filter that keeps an AS from becoming a transit between
  two providers.

**Negative test.** Undo each fault before the next.

1. **No soft reset.** Change `set local-preference 200` to `300`, and read r1 without a
   reset: the old value stays until `clear ip bgp 172.16.0.6 soft in`.
2. **A prefix list without its permit.** Remove `seq 10` from `FROM-R3-PL` and reset: r1
   receives nothing from r3 (`show ip bgp summary`, `PfxRcd` 0), because a prefix list ends
   with an implicit deny. Put it back.
3. **Local preference toward eBGP.** On r1, apply a route map that sets local preference
   500 outbound to r3, and soft-reset. r3's table is unchanged: local preference is not
   sent to an eBGP peer. Remove it.
4. **MED from two ASs, on paper.** Explain why r1 would not compare MED if the two paths
   came from different neighboring ASs, and what `bgp always-compare-med` changes.

**Evidence.** `show ip bgp 172.16.244.0` on r1 and r2 after each change, the traceroutes,
the filtered tables, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 22.7 — A route reflector, and BGP for VRF-Lite

**Goal.** Make r1 the route reflector of AS 65000 for r2 and r3, read what it adds to a
reflected route, then carry the routes of a VRF in BGP between r1 and r2.

| Objective | Topic |
| --- | --- |
| 1.11.d | Route reflector (excluding multiple route reflectors, confederations, dynamic peer) |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block E of Chapter 12 and the
IPv4 part of Block Q on r1 and r2, and Block L of Chapter 16 for part B. The r2 to r3 link
stays without addresses: r2 reaches r3 only through r1.

**Configure, part A: the route reflector.**

1. Enter Block E and the IPv4 part of Block Q on r1 and r2. Bring r3 into OSPF area 0
   through r1: r1 `Ethernet0/3` `172.16.0.5/30` with `ip ospf 1 area 0`; r3 `Ethernet0/1`
   `172.16.0.6/30` and `Loopback0`, both with `ip ospf 1 area 0`, and `router ospf 1`,
   `router-id 172.16.255.3`. Add r3's `Loopback1` `172.16.244.1/24` and r2's `Loopback1`
   `172.16.245.1/24`, outside OSPF.
2. BGP in AS 65000. r1, the reflector:

   ```text
   router bgp 65000
    bgp router-id 172.16.255.1
    bgp log-neighbor-changes
    neighbor 172.16.255.2 remote-as 65000
    neighbor 172.16.255.2 update-source Loopback0
    neighbor 172.16.255.3 remote-as 65000
    neighbor 172.16.255.3 update-source Loopback0
    address-family ipv4 unicast
     neighbor 172.16.255.2 activate
     neighbor 172.16.255.2 route-reflector-client
     neighbor 172.16.255.3 activate
     neighbor 172.16.255.3 route-reflector-client
   ```

   r2: router ID `172.16.255.2`, and only the neighbor `172.16.255.1`, with
   `remote-as 65000`, `update-source Loopback0`, and `activate`, and
   `network 172.16.245.0 mask 255.255.255.0`. r3: the same with router ID `172.16.255.3`
   and `network 172.16.244.0 mask 255.255.255.0`. r2 and r3 have no session with each
   other.

**Positive test, part A.**

- On r2, `show ip bgp 172.16.244.0`: the route, with next hop `172.16.255.3` (iBGP keeps
  it), `Originator: 172.16.255.3`, and `Cluster list: 172.16.255.1`.
- `ping 172.16.244.1 source Loopback1` from r2 succeeds: r3 has `172.16.245.0/24` the same
  way.
- On r1, `show ip bgp neighbors 172.16.255.2 | include Route-Reflector` reports the client.

**Negative test, part A.**

1. **No client.** On r1, `no neighbor 172.16.255.2 route-reflector-client`, then a soft
   reset. Nothing changes: r3 is still a client, and a reflector passes a client's routes
   to clients and non-clients alike. Remove the line for r3 too, and reset: r2 and r3 lose
   each other's networks, because an iBGP route is not passed between two ordinary iBGP
   peers. Put both lines back.
2. **Next hop unreachable.** Work on r2's console. Take away its baseline default route
   (`no ip route 0.0.0.0 0.0.0.0 172.16.99.1`), which would reach any next hop, and keep
   r3's loopback out of its table:

   ```text
   ip prefix-list NO-R3 seq 5 deny 172.16.255.3/32
   ip prefix-list NO-R3 seq 10 permit 0.0.0.0/0 le 32
   router ospf 1
    distribute-list prefix NO-R3 in
   ```

   Both sessions stay up, and r2 keeps `172.16.244.0/24` in `show ip bgp`, marks it
   `inaccessible`, and does not install it. Remove the filter, and put the default route
   back.

**Configure, part B: BGP for VRF-Lite.**

3. Enter Block L on r1 and r2, then remove its static VRF routes
   (`no ip route vrf RED ...` and `no ip route vrf BLUE ...`) on both.
4. Give each VRF a route distinguisher, on r1 and r2: `vrf definition RED`, `rd 65000:201`;
   `vrf definition BLUE`, `rd 65000:202`.
5. On r1, a BGP session in each VRF:

   ```text
   router bgp 65000
    address-family ipv4 vrf RED
     neighbor 172.16.0.14 remote-as 65000
     neighbor 172.16.0.14 activate
     network 172.16.254.1 mask 255.255.255.255
    address-family ipv4 vrf BLUE
     neighbor 172.16.0.14 remote-as 65000
     neighbor 172.16.0.14 activate
     network 172.16.254.1 mask 255.255.255.255
   ```

   r2: the same toward `172.16.0.13`, with `network 172.16.254.2 mask 255.255.255.255`.

**Positive test, part B.**

- `show ip route vrf RED` and `show ip route vrf BLUE` on r1 each hold `B 172.16.254.2/32`,
  and `ping vrf RED 172.16.254.2` and `ping vrf BLUE 172.16.254.2` succeed.
- `show ip bgp vpnv4 vrf RED summary` (or the form the image offers) lists the neighbor in
  RED; the global `show ip bgp summary` does not.

**Negative test, part B.**

1. **No route distinguisher.** On r2, remove `rd` from `vrf definition BLUE` (IOS may
   require removing the BGP address family first). Then try to enter
   `address-family ipv4 vrf BLUE` again: IOS refuses it until the VRF has a route
   distinguisher. Record the message, and put the configuration back.
2. **The neighbor in the wrong table.** On r1, remove the RED session, and enter
   `neighbor 172.16.0.14 remote-as 65000` directly under `router bgp 65000` instead. The
   session stays `Active`: the global table reaches `172.16.0.14` only through r1's
   default route to `gw-201`. Remove it and put the RED session back.

**Evidence.** The reflected route with its originator and cluster list, the VRF tables, the
pings, and the result of each fault.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 22.1: EIGRP for IPv4 and IPv6 with authentication, and the five neighbor faults.
- [ ] Lab 22.2: the feasibility condition, a feasible successor, unequal-cost balancing,
  and a stub in the middle.
- [ ] Lab 22.3: four network types, OSPFv2 and OSPFv3 authentication, and the five faults.
- [ ] Lab 22.4: a virtual link, the router types, four area types, and route type
  preference.
- [ ] Lab 22.5: iBGP and eBGP with a peer group, a password, a 4-byte AS, and IPv6, and the
  seven faults.
- [ ] Lab 22.6: MED, local preference, inbound and outbound filters, and the four faults.
- [ ] Lab 22.7: a route reflector and BGP for VRF-Lite, and their faults.

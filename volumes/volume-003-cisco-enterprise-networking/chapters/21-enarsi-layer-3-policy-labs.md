# Chapter 21: ENARSI Labs — Layer 3 Policy

## Learning Objectives

- Troubleshoot administrative distance between routing protocols and routing sources.
- Troubleshoot route maps that set attributes, tag routes, and filter them.
- Troubleshoot loop prevention: filtering, tagging, split horizon, and route poisoning.
- Troubleshoot redistribution between EIGRP and OSPF at one and at two points.
- Troubleshoot manual and automatic summarization in EIGRP and OSPF.
- Configure and verify policy-based routing and VRF-Lite.
- Describe Bidirectional Forwarding Detection, and see what it changes.

## Theory and Architecture

Domain 1.0 of the 300-410 ENARSI v1.1 exam topics, *Layer 3 Technologies*, is 35 percent
of the exam. It has eleven objectives. This chapter covers the first eight, which apply to
any routing protocol; Chapter 22 covers the last three, EIGRP, OSPF, and BGP. Most of the
objectives ask you to troubleshoot, so most labs build a working state and then break it
on purpose. As in Chapter 22, the reader builds each feature here, so the faults are
planted in the open, with the expected symptom beside each, rather than handed out as
tickets as in Chapters 24 and 25. All labs run on the lab of [Chapter
999](999-ccna-lab-infrastructure.md) and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 21.1 | 1.1 Troubleshoot administrative distance (all routing protocols); 1.2 Troubleshoot route map for any routing protocol (attributes, tagging, filtering) | Configure and troubleshoot |
| 21.2 | 1.3 Troubleshoot loop prevention mechanisms (filtering, tagging, split horizon, route poisoning); 1.4 Troubleshoot redistribution between any routing protocols or routing sources | Configure and troubleshoot |
| 21.3 | 1.5 Troubleshoot manual and auto-summarization with any routing protocol | Configure and troubleshoot |
| 21.4 | 1.6 Configure and verify policy-based routing; 1.7 Configure and verify VRF-Lite | Configure and troubleshoot |
| 21.5 | 1.8 Describe Bidirectional Forwarding Detection | Observe |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** lab builds a known state and reads it.

### How this chapter uses the earlier labs

The CCNA labs of Chapter 12 run OSPF (Lab 12.3), and the ENCOR labs of Chapter 17 compare
EIGRP with OSPF (Lab 17.4), filter and summarize inside OSPF (Lab 17.5), and introduce
policy-based routing (Lab 17.7); Lab 16.2 of Chapter 16 builds VRF-Lite. The labs of this
chapter add what ENARSI asks for beyond them: routes that cross from one protocol to
another, the faults that redistribution causes, summaries of redistributed routes, and the
faults of policy-based routing and VRF-Lite.

### Where the labs run

- **Labs 21.1 to 21.3 need the r3 variant** of Chapter 999: r3 is the EIGRP side of the
  redistribution. On CML-Free, stop a switch to make room for r3, as Lab 17.6 does; the
  labs use no switch. Without the r3 variant, read Labs 21.1 to 21.3 as paper labs.
- **Lab 21.4** uses r1, r2, sw1, sw2, sw3, and pc1, as Lab 17.7 does, and **Lab 21.5** r1
  and r2 only. Both fit on CML-Free with the core topology.
- **On Packet Tracer,** EIGRP, OSPF, and redistribution run on the ISR4331, but Packet
  Tracer has no named-mode EIGRP and no BFD. Use classic mode, read Lab 21.5 as a paper
  lab, and record what Packet Tracer accepts of the route maps of Lab 21.1 and the
  policy-based routing and VRF-Lite of Lab 21.4; read what it rejects on paper.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), or from the baseline of the
  r3 variant for Labs 21.1 to 21.3, and its Return to baseline step puts the lab back there
  (Lab 999.4).
- Where a lab names them: Block A and Block B of Chapter 10, Block E of Chapter 12, Block L
  of Chapter 16, and Block P of this chapter.
- **Named-mode EIGRP.** The labs use named mode, as Lab 17.4 does. If the image rejects
  it, use classic mode (`router eigrp 100`, with the interface commands such as
  `ip summary-address eigrp 100` on the interface), and record it.
- **BFD.** Whether IOL-XE runs BFD was not checked, and the feature test of Lab 999.2 does
  not test it; step 2 of Lab 21.5 is the test. If the image rejects the `bfd` lines, read
  the rest of Lab 21.5 as a paper lab.
- **Timestamps.** Lab 21.5 compares the times of log messages; it sets
  `service timestamps log datetime msec` itself.
- **Log messages and debugs.** Read them on the console, or enter `terminal monitor` in the
  SSH session. Enter `undebug all` when a fault is solved.

## Design Considerations

- **Administrative distance decides between sources.** When two protocols offer the same
  prefix, the router installs the one with the lower distance: connected 0, static 1, EIGRP
  summary 5, eBGP 20, EIGRP internal 90, OSPF 110, IS-IS 115, RIP 120, EIGRP external 170,
  iBGP 200. Only the prefix length outranks it: the longest match always wins.
- **A seed metric.** A protocol needs a metric for the routes it receives from another.
  OSPF gives them one by default (20, or 1 for BGP routes); EIGRP gives none, so routes
  redistributed into it without `metric` or `default-metric` are not advertised, except
  connected and static routes.
- **Route maps are ordered lists.** Each sequence has `match` and `set` lines; the first
  sequence that matches decides, a sequence with no `match` matches everything, and an
  implicit `deny` ends the list. Used for redistribution, a `deny` keeps a route out.
- **A tag is a label that travels with a route.** OSPF carries it in external LSAs, EIGRP
  in external routes. Tag what you redistribute, and refuse that tag at the other boundary,
  and no route can come back into the protocol it came from.
- **Two-point redistribution is where the faults are.** With two boundary routers, a route
  can leave a protocol at one boundary and come back at the other, and the distances can
  make a boundary prefer the long way around. The fixes are tags, filters, and distances set
  per source.
- **Split horizon and poisoning.** A distance-vector protocol does not advertise a route out
  of the interface it learned it on (split horizon), and advertises a lost route with an
  infinite metric (route poisoning) so that neighbors drop it at once instead of waiting for
  it to age out.
- **Summarize where the routes enter.** A summary hides changes inside it and shrinks the
  tables, and the router that makes it installs a discard route to `Null0`, so that traffic
  to an unused part of the summary is dropped there instead of looping. OSPF summarizes
  internal routes on an ABR (`area range`) and external routes on the ASBR
  (`summary-address`).
- **Policy-based routing overrides the table for chosen packets** as they arrive on an
  interface; **VRF-Lite** gives one router several routing tables, so overlapping addresses
  can share it. Joining an interface to a VRF clears its IP settings, because its old
  address belonged to the global table.
- **BFD detects a failed path in milliseconds**, independently of the routing protocol's
  hello timers, and tells the protocols that rely on it.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. This chapter
adds four networks outside the address plan, on r3's loopbacks in Block P:
`172.16.232.0/24` to `172.16.235.0/24`, which summarize to `172.16.232.0/22`. Lab 999.4
removes them.

**Block P, OSPF between r1 and r2, and EIGRP to r3.** r1 and r2 run OSPF area 0 on their
router link and loopbacks; each runs EIGRP AS 100 on its link to r3; r3 runs only EIGRP,
with four loopbacks. r1:

```text
interface Loopback0
 ip address 172.16.255.1 255.255.255.255
interface Ethernet0/1
 ip address 172.16.0.1 255.255.255.252
 ip ospf network point-to-point
interface Ethernet0/3
 ip address 172.16.0.5 255.255.255.252
router ospf 1
 router-id 172.16.255.1
interface Loopback0
 ip ospf 1 area 0
interface Ethernet0/1
 ip ospf 1 area 0
router eigrp LAB
 address-family ipv4 unicast autonomous-system 100
  eigrp router-id 172.16.255.1
  network 172.16.0.4 0.0.0.3
```

r2: the same with `172.16.255.2` on `Loopback0`, `172.16.0.2` on `Ethernet0/1`, `172.16.0.9`
on `Ethernet0/3`, router IDs `172.16.255.2`, and `network 172.16.0.8 0.0.0.3`. r3:

```text
interface Ethernet0/1
 ip address 172.16.0.6 255.255.255.252
interface Ethernet0/2
 ip address 172.16.0.10 255.255.255.252
interface Loopback1
 ip address 172.16.232.1 255.255.255.0
interface Loopback2
 ip address 172.16.233.1 255.255.255.0
interface Loopback3
 ip address 172.16.234.1 255.255.255.0
interface Loopback4
 ip address 172.16.235.1 255.255.255.0
router eigrp LAB
 address-family ipv4 unicast autonomous-system 100
  eigrp router-id 172.16.255.3
  network 172.16.0.4 0.0.0.3
  network 172.16.0.8 0.0.0.3
  network 172.16.255.3 0.0.0.0
  network 172.16.232.0 0.0.3.255
```

Check: on r1, `show ip ospf neighbor` lists r2, `show ip eigrp neighbors` lists r3, and
`show ip route 172.16.232.0` gives an EIGRP route (`D`, distance 90) through `172.16.0.6`.
r2 is the same through `172.16.0.10`. r1 and r2 know r3's networks only from EIGRP, and r3
knows nothing of OSPF yet.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| A redistributed route is missing | The route map denies it, the prefix list does not match its length, or the source route is not in the table | `show route-map`, `show ip prefix-list`, `show ip route <PREFIX>` |
| Routes redistributed into EIGRP do not appear | No seed metric: EIGRP needs `metric` on `redistribute`, or a `default-metric` | `show ip eigrp topology <PREFIX>`, `show running-config \| section eigrp` |
| A boundary router routes the long way around | A route that came back through the other boundary has a lower distance than the direct one | `show ip route <PREFIX>`, `traceroute`, `show ip ospf database external` |
| A route flaps between two sources | Feedback between two redistribution points | `show ip route <PREFIX>` repeated, `debug ip routing` briefly |
| A summary hides a failure, or traffic to an unused address is dropped | The summary covers more than exists, and the discard route drops the rest | `show ip route <SUMMARY>`, `traceroute` |
| An OSPF summary has no effect | `area range` on a router that is not an ABR, or used for external routes | `show ip ospf`, `show ip ospf database external` |
| A policy-based route is ignored | The ACL does not match, the next hop is not on a connected network, or the policy is on the wrong interface | `show route-map`, `show ip policy`, `debug ip policy` briefly |
| A VRF interface has no address | `vrf forwarding` was entered after the address, which removes it | `show ip vrf interfaces`, `show running-config interface <IF>` |
| BFD stays down | The peer has no BFD, the timers or the protocol binding differ, or the image lacks BFD | `show bfd neighbors detail` |

## Security and Best Practices

- Redistribute through a route map every time, and match with prefix lists, so that only
  the routes you mean cross the boundary.
- Tag every route at the boundary where it enters a protocol, and deny that tag at every
  other boundary.
- Summarize at the edge of a domain, and check that the summary does not cover addresses
  that live elsewhere.
- Document every policy-based route and every VRF: both change forwarding in ways the
  routing table alone does not show.
- Authenticate the routing protocols (Chapter 22), so that no device can inject routes into
  a redistribution point.

## References and Knowledge Checks

**References:**

- Cisco, [300-410 ENARSI v1.1 exam
  topics](https://learningnetwork.cisco.com/s/enarsi-exam-topics).
- [Chapter 03](03-cisco-enterprise-routing-and-path-control.md) for routing and path
  control.
- Chapters 12 and 17 (OSPF, EIGRP, and policy-based routing), Chapter 16 (VRF-Lite), and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. A router learns `172.16.232.0/24` from EIGRP as an internal route and from OSPF as an
   E2 route. Which does it install, and why?
2. Why does a router install a `/25` from RIP over a `/24` from EIGRP for an address in
   both?
3. What happens to a route that no sequence of a redistribution route map matches?
4. What does `set tag` do, and how does another router use the tag?
5. Why does EIGRP need a seed metric for redistributed routes, and OSPF not?
6. With two redistribution points, how can a boundary router come to prefer the long path
   to a prefix, and what are two ways to fix it?
7. What do split horizon and route poisoning each prevent?
8. Why does a router that makes a summary install a route to `Null0`?
9. Where do you summarize internal OSPF routes, and where external ones?
10. When does a summary stay in the table after one of its parts is lost, and when does it
    go?
11. Why does policy-based routing on the inside interface not affect packets that the
    router itself sends?
12. Why does entering `vrf forwarding` on an interface remove its IP address?
13. What does BFD detect that the routing protocol's hellos detect more slowly, and how do
    the two work together?

## Hands-On Lab

### Lab 21.1 — Administrative distance and route maps

**Goal.** Redistribute r3's networks into OSPF through a route map that filters, tags, and
sets the metric, and change which source a router installs by changing distances.

| Objective | Topic |
| --- | --- |
| 1.1 | Troubleshoot administrative distance (all routing protocols) |
| 1.2 | Troubleshoot route map for any routing protocol (attributes, tagging, filtering) |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block P.

**Configure.**

1. Enter Block P on r1, r2, and r3, and run its check.
2. On r1 only, redistribute r3's four networks into OSPF, tagged, with a metric and type of
   their own, and nothing else:

   ```text
   ip prefix-list R3-NETS seq 5 permit 172.16.232.0/22 le 24
   route-map EIGRP-TO-OSPF permit 10
    match ip address prefix-list R3-NETS
    set tag 100
    set metric 50
    set metric-type type-1
   router ospf 1
    redistribute eigrp 100 subnets route-map EIGRP-TO-OSPF
   ```

**Positive test.**

- On r2, `show ip ospf database external` lists four LSAs, from `172.16.255.1`, each with
  `Metric Type: 1`, `Metric: 50`, and `External Route Tag: 100`. r3's loopback
  `172.16.255.3` and the links are not there: the route map denied them.
- On r2, `show ip route 172.16.232.0` still gives the EIGRP route through r3 (distance 90):
  the OSPF route (distance 110) is a candidate that loses.
- The external database is the proof that the route map worked: `show route-map` counts
  only packets of policy-based routing, so its counters stay at zero for redistribution.
- **Change the distance.** On r2, `router ospf 1`, `distance ospf external 80`. Now
  `show ip route 172.16.232.0` gives `O E1` through `172.16.0.1`, and
  `traceroute 172.16.232.1` from r2 goes through r1: a lower distance won over a shorter
  path. Remove the line; after `clear ip route *`, the EIGRP route returns.

**Negative test.** Undo each fault before the next.

1. **A prefix list that does not reach the lengths.** Change the prefix list to
   `permit 172.16.232.0/22`, without `le 24`. It now matches only a `/22`, which does not
   exist, so r2's external database is empty. Read `show ip prefix-list detail R3-NETS`:
   the hit count stays at zero.
2. **An implicit deny.** In sequence 10, replace the prefix-list match with
   `match tag 999`. No route has that tag, so nothing is redistributed; the route map's
   implicit deny refuses everything. Remove `match tag 999`, and put the prefix list back
   as the match.
3. **A `deny` in front.** Add `route-map EIGRP-TO-OSPF deny 5` with
   `match ip address prefix-list R3-NETS`. Sequence 5 matches first and refuses all four
   networks. Remove sequence 5.
4. **A static route beats both.** On r2, `ip route 172.16.232.0 255.255.255.0 Null0`. r2
   installs the static route (distance 1), and pings to `172.16.232.1` from r2 fail. Make
   it a floating static with `ip route 172.16.232.0 255.255.255.0 Null0 250`: the EIGRP
   route returns, and the static waits behind it. Remove the route.

**Evidence.** The route map, the external LSAs, the routes on r2 before and after each
distance change, the traceroutes, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 21.2 — Mutual redistribution at two points, and loop prevention

**Goal.** Redistribute in both directions on r1 and r2, find the suboptimal path that two
boundaries cause, and fix it with tags and distances.

| Objective | Topic |
| --- | --- |
| 1.3 | Troubleshoot loop prevention mechanisms (filtering, tagging, split horizon, route poisoning) |
| 1.4 | Troubleshoot redistribution between any routing protocols or routing sources |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block P.

**Configure.**

1. Enter Block P on r1, r2, and r3.
2. Make r3's networks EIGRP external routes, as they would be if r3 had learned them from
   another protocol. On r3:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     no network 172.16.232.0 0.0.3.255
     topology base
      redistribute connected
   ```

   On r1, `show ip route 172.16.232.0` now gives `D EX`, distance 170.
3. On r1 **and** r2, redistribute in both directions:

   ```text
   router ospf 1
    redistribute eigrp 100 subnets
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     topology base
      redistribute ospf 1 metric 10000 100 255 1 1500
   ```

**Positive test (the faults that two points cause).**

- On r1 and on r2, `show ip route 172.16.232.0`. One of them has `D EX` through r3; the
  other has `O E2` through the first, because the OSPF route (110) beat the EIGRP external
  route (170) there. Which router wins depends on which redistributed first; record it.
- From the router with the `O E2` route, `traceroute 172.16.232.1` goes through the other
  boundary router before it reaches r3: the long way around.
- **Feedback.** The router with the `O E2` route redistributes it from OSPF back into
  EIGRP, so r3 receives its own networks again, as external routes from that router. On
  r3, `show ip eigrp topology 172.16.232.0/24` lists the entry from it; its connected
  route still wins, but this is the start of a routing loop if r3 ever lost the network.
- Shut and bring back the `Ethernet0/3` of the router with the `D EX` route, and record
  whether the roles swap.

**Fix it.** Both fixes on both r1 and r2, in this order:

1. **Tags against feedback.** Tag what enters OSPF, and keep it from going back into EIGRP:

   ```text
   route-map EIGRP-TO-OSPF permit 10
    set tag 100
   route-map OSPF-TO-EIGRP deny 10
    match tag 100
   route-map OSPF-TO-EIGRP permit 20
   router ospf 1
    redistribute eigrp 100 subnets route-map EIGRP-TO-OSPF
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     topology base
      redistribute ospf 1 metric 10000 100 255 1 1500 route-map OSPF-TO-EIGRP
   ```

   On r3, the entry from the router with the `O E2` route is gone from
   `show ip eigrp topology 172.16.232.0/24`, while r1's and r2's loopbacks still arrive
   from OSPF. The suboptimal path remains: tags stop feedback, not a bad choice of source.
2. **Distance per source.** Make OSPF externals worse than EIGRP externals, so that each
   boundary prefers the route from r3:

   ```text
   router ospf 1
    distance ospf external 175
   ```

   After `clear ip route *`, both r1 and r2 route `172.16.232.0` through r3, and the
   traceroutes take one hop to r3.

**Negative test.** With both fixes in place, undo each fault before the next.

1. **No distance fix.** On r2, `no distance ospf external 175`, then `clear ip route *`.
   r2 now compares r1's `O E2` route (110) with r3's `D EX` route (170) and takes the
   `O E2` route and the long path again, whichever router redistributed first; the tags
   still keep r3's networks from coming back into EIGRP (check r3's topology table). Put
   the distance back.
2. **No seed metric.** On r1, remove `metric 10000 100 255 1 1500` from
   `redistribute ospf 1`. r1 stops sending OSPF routes into EIGRP: r3's
   `show ip eigrp topology 172.16.255.2/32` loses the entry from r1 and keeps the one from
   r2. Put the metric back.
3. **Split horizon.** On r1, `show ip eigrp interfaces detail Ethernet0/3`: split horizon is
   enabled. r1 does not send r3's networks back to r3 on the link it learned them on. Read
   r3's `show ip eigrp topology all-links` for `172.16.232.0/24`: no entry from r1.
4. **Poisoning.** On r1, `debug ip eigrp` (in named mode, the form the image offers, such
   as `debug eigrp address-family ipv4 100 notifications`; record which). On r3, shut
   `Loopback1`. r3 sends a query or an update for `172.16.232.0/24` with an infinite
   metric, and r1 logs the network as unreachable and drops the route at once.
   `undebug all`, and bring `Loopback1` back.

**Paper part.** Explain why both fixes are needed: the distance stops the suboptimal path,
and the tag stops routes from circling back if a link fails. Name one more method: a
distribute list or a prefix list that denies a domain's own prefixes at the other boundary.

**Evidence.** The routes and traceroutes before and after each fix, the topology tables,
the debug lines of the poisoning, and your answers.

**Return to baseline.** Lab 999.4.

### Lab 21.3 — Summarization in EIGRP and OSPF

**Goal.** Summarize r3's four networks into one route in EIGRP and in OSPF, read the
discard route, and see what a summary hides and what it drops.

| Objective | Topic |
| --- | --- |
| 1.5 | Troubleshoot manual and auto-summarization with any routing protocol |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block P.

**Configure, part A: the OSPF summary.**

1. Enter Block P on r1, r2, and r3. r1 and r2 learn r3's four networks as four `/24`
   routes.
2. On r1, the redistribution of Lab 21.1 step 2, then summarize the external routes on the
   ASBR:

   ```text
   router ospf 1
    summary-address 172.16.232.0 255.255.252.0
   ```

**Positive test, part A.**

- On r2, `show ip ospf database external` holds one LSA, `172.16.232.0` with mask
  `255.255.252.0`, where Lab 21.1 had four.
- On r1, `show ip ospf summary-address` lists the summary.
  `show ip route 172.16.232.0 255.255.252.0` may list an OSPF discard route to `Null0`,
  which IOS installs for an external summary with a high distance; record whether it is
  there.

**Negative test, part A.**

1. **The wrong OSPF command.** On r1, replace `summary-address` with
   `area 0 range 172.16.232.0 255.255.252.0`. r2 receives the four `/24` LSAs again:
   `area range` summarizes internal routes on an ABR, and r1 is neither for these routes.
   Put `summary-address` back.

**Configure, part B: the EIGRP summary.** Leave the OSPF summary of part A in place: r1
then redistributes the EIGRP `/22`, which the prefix list matches, and r2 still holds one
LSA.

3. On r3, summarize toward r1 and r2:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     af-interface Ethernet0/1
      summary-address 172.16.232.0 255.255.252.0
     af-interface Ethernet0/2
      summary-address 172.16.232.0 255.255.252.0
   ```

**Positive test, part B.**

- On r1, `show ip route 172.16.232.0 255.255.252.0 longer-prefixes` gives one EIGRP route,
  `172.16.232.0/22`, where Block P gave four `/24` routes.
- On r3, `show ip route 172.16.232.0 255.255.252.0` gives the summary to `Null0` (distance
  5), next to the four connected networks.

**Negative test, part B.** Undo each fault before the next.

1. **A summary too wide.** On r3, change both summaries to `172.16.224.0 255.255.240.0`, a
   `/20`. r1 now has a route to `172.16.236.1`, which nothing holds. From r1,
   `ping 172.16.236.1` and `traceroute 172.16.236.1`: r3 drops the packets at its `Null0`
   route and may answer with an unreachable (`U` in the ping, `!H` in the traceroute). The
   summary attracted traffic that it could not deliver. Put the `/22` back.
2. **Part of a summary lost.** On r3, shut `Loopback1`. r1 still has the `/22`, and a ping
   from r1 to `172.16.232.1` reaches r3 and dies there: the summary hid the failure. Shut
   the other three loopbacks too: the summary goes. Bring all four back.
3. **Automatic summarization.** On r3, enter `auto-summary` under `topology base` (classic
   mode: under `router eigrp 100`), and read r1's table. Every network here is in the
   classful network `172.16.0.0`, so no boundary is crossed and nothing changes; record it.
   Explain in one sentence when automatic summarization would change the table. Remove
   `auto-summary`.

**Evidence.** The tables of r1 and r3 and the external database of r2 before and after
each summary, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 21.4 — Policy-based routing and VRF-Lite: find the fault

**Goal.** Build the policy-based routing of Lab 17.7 and the VRF-Lite of Lab 16.2, prove
them, and find the fault in each of six broken versions.

| Objective | Topic |
| --- | --- |
| 1.6 | Configure and verify policy-based routing |
| 1.7 | Configure and verify VRF-Lite |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block A and Block B of
Chapter 10, Block E of Chapter 12, and Block L of Chapter 16.

**Configure.**

1. Enter Lab 17.7 steps 1 to 4: policy-based routing on r1 sends pc1's traffic to r2's
   loopback over the router link, and counters on r2 show which way it came.
2. Enter Block L on r1 and r2: two VRFs, `RED` and `BLUE`, with the same addresses on
   subinterfaces of the router link.

**Positive test.**

- The positive test of Lab 17.7: pc1's pings to `172.16.255.2` arrive on r2's `Ethernet0/1`.
- On r1, `ping vrf RED 172.16.254.2` and `ping vrf BLUE 172.16.254.2` succeed, and
  `show ip route vrf RED` and `show ip route vrf BLUE` each hold their own connected link
  and static route. `show ip route 172.16.254.2` (the global table) has no specific route,
  only r1's default route to `gw-201`.

**Negative test.** Make each fault, find it with the checks of the Validation table, and
undo it before the next.

1. **A next hop that is not connected.** Change `set ip next-hop 172.16.0.2` to
   `set ip next-hop 172.16.255.2`. The route map still counts matches, but pc1's traffic
   goes by the table: a next hop must be on a connected network. Read `debug ip policy`
   briefly. Then try `set ip next-hop recursive 172.16.255.2`, and record whether the
   image accepts it and what it does. Put `172.16.0.2` back.
2. **The router's own traffic.** From r1, `ping 172.16.255.2 source 172.16.10.1`. The
   policy does not apply: packets that r1 sends do not arrive on `Ethernet0/2.10`. Add
   `ip local policy route-map PBR-PC1` and an entry for `172.16.10.1` in `PC1-TO-R2`, and
   ping again: the second line of r2's `VIA-LINK` rises (the first
   matches only pc1). Remove both.
3. **A default next hop.** Change `set ip next-hop` to `set ip default next-hop 172.16.0.2`.
   pc1's traffic follows the table again: a default next hop applies only when the table
   has no route other than the default, and r1 has the static route of Lab 17.7 step 2.
   Put `set ip next-hop` back.
4. **The order of the commands.** On r1, remove `Ethernet0/1.201`, and enter it again with
   `ip address` before `vrf forwarding`. IOS removes the address when the interface joins
   the VRF; `show ip interface brief` shows it unassigned, and `ping vrf RED 172.16.254.2`
   fails. Enter the address again.
5. **The global table.** From r1, `ping 172.16.254.2` without `vrf`: the global table has
   only the default route, so the packets go to `gw-201`, which sends `172.16.0.0/16` back
   to r1, and the ping times out (`.....`). Record the message.
6. **A route in the wrong table.** On r1, remove
   `ip route vrf BLUE 172.16.254.2 255.255.255.255 172.16.0.14`, and enter
   `ip route 172.16.254.2 255.255.255.255 172.16.0.14` instead. BLUE loses the route. The
   global route resolves its next hop through r1's default route to `gw-201`, so it is
   installed, and traffic for `172.16.254.2` leaves for the shared lab instead of r2. Read
   `show ip route 172.16.254.2` and `show ip cef 172.16.254.2`, and record what they show.
   Put the VRF route back and remove the global one.

**Evidence.** The positive outputs, and for each fault the check that found it and the
output that showed it.

**Return to baseline.** Lab 999.4.

### Lab 21.5 — Bidirectional Forwarding Detection

**Goal.** See how long OSPF takes to notice a path that silently stops forwarding, with and
without BFD.

| Objective | Topic |
| --- | --- |
| 1.8 | Describe Bidirectional Forwarding Detection |

**Uses.** r1 and r2, from the baseline, and the console of r2.

**Configure.**

1. On r1 and r2, `service timestamps log datetime msec`, then the OSPF part of Block P for
   the router link and loopbacks (the `Loopback0`, `Ethernet0/1`, and `router ospf 1` lines;
   no `Ethernet0/3` and no EIGRP).
2. On r1 and r2, BFD on the router link, used by OSPF:

   ```text
   interface Ethernet0/1
    bfd interval 300 min_rx 300 multiplier 3
    ip ospf bfd
   ```

   If the image rejects the `bfd` lines, record it and read the rest of the lab as a paper
   lab.

**Positive test.**

- `show bfd neighbors` on r1 lists r2 as `Up`, and `show bfd neighbors detail` names OSPF as
  its client and the negotiated intervals.
- **A silent failure.** From r2's console, drop everything that arrives on the router link,
  while the link stays up:

  ```text
  ip access-list extended DROP-ALL
   deny ip any any
  interface Ethernet0/1
   ip access-group DROP-ALL in
   end
  ```

  Applying the ACL logs nothing of its own; the `%SYS-5-CONFIG_I` message that `end`
  writes on r2 is the start time. Paste the whole block at once, after
  `configure terminal`, so that `end` follows the `ip access-group` line within
  milliseconds; typed by hand, the start time is late by the time it took to type `end`.

  On r2, read the log: r2 drops r1's packets too, so BFD goes down about 900 milliseconds
  (300 times 3) after the `%SYS-5-CONFIG_I` message, and OSPF drops the neighbor at the
  same moment. Read the times on r2 only, because the clocks of r1 and r2 are not
  synchronized; r1's log shows the same two messages as a second view. Record the three
  timestamps: `%SYS-5-CONFIG_I`, `%OSPF-5-ADJCHG` (`FULL to DOWN`, with BFD named as the
  reason), and the BFD message if the image writes one. Remove the access group.

**Negative test.**

1. **Without BFD.** On r1 and r2, `no ip ospf bfd` on `Ethernet0/1`, and apply the ACL
   again as above, ending with `end`. On r2, OSPF drops the neighbor only when its dead
   interval ends, 40 seconds after the last hello on a point-to-point link. Compare the
   timestamps on r2. Remove the access group.
2. **BFD on one side only.** Enter `ip ospf bfd` on r1 alone. r1 lists r2 in
   `show bfd neighbors`, but the session never comes up: it needs both ends. OSPF stays
   `FULL`, because BFD tells its clients only when a session that was up goes down. Remove
   it.

**Paper part.** In three sentences: what BFD sends, why it is faster than lowering the
hello timers of each protocol, and which other protocols can use one BFD session (EIGRP,
BGP, HSRP, static routes).

**Evidence.** The BFD neighbor outputs, the log lines with their timestamps for each
failure, and your answers.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 21.1: a filtered, tagged redistribution, a distance change, and each fault.
- [ ] Lab 21.2: the suboptimal path of two boundaries, both fixes, split horizon, and
  poisoning.
- [ ] Lab 21.3: the EIGRP and OSPF summaries, their discard routes, and each fault.
- [ ] Lab 21.4: policy-based routing and VRF-Lite proven, and the six faults found.
- [ ] Lab 21.5: the failure time with and without BFD.

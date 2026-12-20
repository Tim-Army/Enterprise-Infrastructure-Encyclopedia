# Chapter 15: ENCOR Labs — Architecture

## Learning Objectives

- Describe two-tier, three-tier, fabric, and cloud enterprise designs, and place the lab
  of Chapter 999 among them.
- Configure HSRP with interface tracking and preemption, measure a failover, and explain
  what SSO adds that a first hop redundancy protocol cannot.
- Explain the control, data, and management planes of Catalyst SD-WAN, and its benefits
  and limits.
- Explain the control, data, and policy planes of SD-Access, and how a fabric meets a
  traditional campus.
- Interpret a QoS configuration: classification, marking, queuing, and where each applies.

## Theory and Architecture

Domain 1.0 of the 350-401 ENCOR v1.2 exam topics, *Architecture*, is 15 percent of the
exam. It has four objectives, and this chapter has one lab for each, with two for the
first, which has two parts. All labs run on the lab of
[Chapter 999](999-ccna-lab-infrastructure.md) and start from its baseline, or read it.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 15.1 | 1.1.a High-level enterprise network design such as 2-tier, 3-tier, fabric, and cloud | Observe, and a paper part |
| 15.2 | 1.1.b High availability techniques such as redundancy, FHRP, and SSO | Configure and troubleshoot, and a paper part |
| 15.3 | 1.2 Explain the working principles of the Cisco Catalyst SD-WAN solution (1.2.a control and data planes elements, 1.2.b benefits and limitations) | Paper lab |
| 15.4 | 1.3 Explain the working principles of the Cisco SD-Access solution (1.3.a control and data planes elements, 1.3.b traditional campus interoperating with SD-Access) | Paper lab |
| 15.5 | 1.4 Interpret QoS configurations | Configure and interpret |

The kinds are those of the CCNA labs. A **configure** lab sets something up, proves it with
a positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** lab reads the lab's own systems. A **paper lab** answers from
documentation when the lab has nothing to run it on: neither SD-WAN nor SD-Access fits on
CML-Free, and their controllers need licenses and resources that this lab does not assume.

### Why the gateway runs on the routers

The CCNA FHRP lab (Lab 12.4) runs HSRP on sw1 and sw2, which needs a switch image that
routes. Lab 15.2 runs HSRP on r1 and r2 instead, on subinterfaces of VLAN 10, so that it
works whatever Lab 999.2 found about the switch image, and so that a router uplink can be
tracked. r1 connects to sw1 and r2 to sw2, and both trunks carry VLAN 10, so pc1 on sw3
reaches both routers.

### How this chapter uses the CCNA labs

The CCNA labs of Chapter 12 already run an FHRP (Lab 12.4, HSRP on sw1 and sw2), and those
of Chapter 10 give pc1 its address (Block B). The labs of this chapter add what ENCOR asks
for beyond them: the design models, HSRP with tracking on the routers, the SD-WAN and
SD-Access architectures, and the reading of a QoS policy with queuing.

### Where the labs run

- **Labs 15.1, 15.2, and 15.5** run on the core topology of Chapter 999 and fit on
  CML-Free. Labs 15.2 and 15.5 also reach `gw-201` on the shared lab.
- **Labs 15.3 and 15.4** are paper labs: neither SD-WAN nor SD-Access fits on CML-Free, and
  their controllers need licenses and resources that this lab does not assume.
- **On Packet Tracer,** Lab 15.2 runs with the changes that Block K names (no `track`
  command), and there is no shared lab, so a step that reaches `gw-201` names an
  alternative. Record what Packet Tracer accepts of the queuing of Lab 15.5.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4).
- The routes of Lab 999.1 on the shared lab, for any step that reaches `10.200.0.65`
  (`gw-201`). Packet Tracer has no shared lab: such a step names a Packet Tracer
  alternative.
- A reply from `gw-201` to VLAN 10. The baseline translates no VLAN 10 address, and
  whether the policy of `gw-201` answers a ping from `172.16.10.0/24` was not checked
  (Lab 999.1 opens it for VLAN 99). If `ping 10.200.0.65` fails from pc1 while r1 forwards
  it, use r1's uplink, `10.200.0.76`, as the target of the reachability checks of Lab 15.2
  in its place, and record which target you used. Lab 15.5 always pings `10.200.0.65`: its
  counters count the requests that leave r1 whether or not a reply comes back.
- pc1's static address: Block B of Chapter 10 (`172.16.10.100/24`, gateway `172.16.10.1`).
- For the EF pings of Lab 15.5, a `ping` that sets the TOS byte. pc1 may have the busybox
  `ping`, which has no `-Q`, and the lab is isolated, so pc1 cannot install the full tools
  during the lab. Check with `ping -Q 0xb8 -c 1 172.16.10.1`; if it is rejected, the lab
  sends the EF pings from r1 instead, as its positive test says.
- For Lab 15.5, a router image that accepts MQC queuing. Whether IOL-XE does was not
  checked; step 2 of that lab is the test, and a rejected line turns the lab into a paper
  lab.

## Design Considerations

- **Tiers are roles, not boxes.** A two-tier design collapses the core into the
  distribution layer; a three-tier design adds a core when several distribution blocks must
  meet. The lab of Chapter 999 is a collapsed core: sw1 and sw2 are distribution and core,
  sw3 is access, and r1 and r2 are the edge.
- **An FHRP protects the first hop only.** HSRP and VRRP move a gateway address between
  routers. They do not keep sessions or forwarding state; SSO with NSF does that inside one
  chassis or stack with two supervisors or members. A design uses both: SSO for a
  supervisor failure, an FHRP for the loss of a whole box.
- **Track what the gateway needs.** A router that stays HSRP active after its uplink fails
  draws traffic it can only drop. Interface or object tracking lowers its priority so that
  the peer, with preemption, takes over. That pays off only when the peer has a way out of
  its own. In this lab r2 has none: its default route points at r1, so after r1's uplink
  fails, r2 is the gateway of VLAN 10 but still cannot reach the shared lab. Lab 15.2
  shows the mechanism, and its paper part asks what a real design adds.
- **QoS is end to end, and its parts are local.** Classification and marking belong near the
  source, at the trust boundary; queuing belongs where the link is congested, usually the
  WAN edge. Lab 15.5 puts marking on r1's LAN side and queuing on its uplink.
- **Overlays need an underlay.** SD-WAN and SD-Access are overlays: they depend on a routed
  underlay that this lab already has, and they add controllers that it does not.
- **The overlays have named roles.** In Catalyst SD-WAN, the SD-WAN Validator
  authenticates every component and tells a new edge where the controllers are, the SD-WAN
  Controller runs OMP and distributes routes, TLOCs, and policy, and SD-WAN Manager holds
  the configuration templates and monitoring. In SD-Access, LISP is the control plane,
  VXLAN the data plane, and the scalable group tag of a packet travels in the Group Policy
  ID field of its VXLAN header.
- **A priority queue is policed.** Traffic in the priority queue is always sent first, so
  without a limit it could starve every other class. The implicit policer of `priority
  percent` caps it while the link is congested, and drops what is above the cap; when the
  link is not congested, the class may use more.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999.
Interface names are those of IOL: translate them with the interface map of Lab 999.2.

**Block K, HSRP on r1 and r2 for VLAN 10.** r1 is active, with priority 110 and a track of
its uplink:

```text
track 1 interface Ethernet0/0 line-protocol
interface Ethernet0/2.10
 encapsulation dot1Q 10
 ip address 172.16.10.4 255.255.255.0
 standby version 2
 standby 10 ip 172.16.10.1
 standby 10 priority 110
 standby 10 preempt
 standby 10 track 1 decrement 20
```

r2 keeps the default priority, 100, and preempts too:

```text
interface Ethernet0/2.10
 encapsulation dot1Q 10
 ip address 172.16.10.5 255.255.255.0
 standby version 2
 standby 10 ip 172.16.10.1
 standby 10 preempt
```

The addresses `172.16.10.4` and `172.16.10.5` are outside the ones that the address plan
gives sw1 and sw2 on VLAN 10 (`.2` and `.3`), so this block does not clash with the
switching labs. On Packet Tracer, r1's uplink is `GigabitEthernet0/0/0` and its link to
sw1 `GigabitEthernet0/0/2`, so the subinterface is `GigabitEthernet0/0/2.10` (see the
interface map of Lab 999.2). Packet Tracer has no `track` command (Chapter 12): leave out
the `track` line, enter `standby 10 track GigabitEthernet0/0/0 20` in place of `standby 10
track 1 decrement 20`, and record whether it is accepted.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| Both routers are HSRP active | They do not hear each other: VLAN 10 is not on a trunk, or the group numbers or versions differ | `show standby brief` on both, `show interfaces trunk` on sw1 and sw2 |
| r1 does not take back the active role | `preempt` is missing on r1, or its priority with the tracked decrement is not above r2's | `show standby` on r1, `show track 1` |
| The priority does not drop when the uplink fails | The track names the wrong interface, or the decrement is too small | `show track 1`, `show standby` |
| `show policy-map interface` shows no matches | The policy is in the wrong direction, on the wrong interface, or the traffic is not marked as the class expects | `show running-config interface`, the DSCP that the host sends |
| Traffic lands in `class-default` | An earlier policy re-marked it, or the class matches another value | `show policy-map interface` on each policy along the path |

## Security and Best Practices

- Authenticate HSRP between the routers (`standby 10 authentication md5 key-string
  <SECRET>`) on a shared segment, so that a host cannot claim the gateway.
- Do not trust the markings of a host by default: re-mark at the access edge, and trust only
  phones and servers that a policy names.
- Keep the controllers of an overlay on a management network that users cannot reach.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md) for Catalyst
  SD-WAN, [Chapter 06](06-cisco-network-services-qos-and-application-delivery.md) for QoS,
  and [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md) for SD-Access.
- [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. When does a campus need a separate core layer, and what does collapsing it save?
2. HSRP priorities are 110 and 100, and the tracked decrement is 20. Which router is active
   after r1's uplink fails, and what does preemption change when it returns?
3. What does SSO keep that HSRP does not, and what hardware does it need?
4. Name the SD-WAN component that authenticates the others, the one that runs OMP, and the
   one that holds the configuration templates.
5. Which protocol is the control plane of SD-Access, which is its data plane, and where is
   the group of a packet carried?
6. How does traffic leave an SD-Access fabric for a traditional campus?
7. A host sends DSCP EF, and the ingress policy of its gateway sets DSCP AF41 on all of its
   traffic. In which egress class does the packet land?
8. Why does a priority queue have a policer, and what happens to traffic above it under
   congestion?

## Hands-On Lab

### Lab 15.1 — Enterprise design: two-tier, three-tier, fabric, and cloud

**Goal.** Name the tiers and roles of a design, and place the lab of Chapter 999 in it.

| Objective | Topic |
| --- | --- |
| 1.1.a | High-level enterprise network design such as 2-tier, 3-tier, fabric, and cloud |

**Uses.** r1, r2, sw1, sw2, and sw3, at the baseline. The lab reads them and changes
nothing.

**Configure.** Nothing. Read the lab:

1. On sw1, sw2, and sw3, read `show cdp neighbors` and `show interfaces trunk`, and draw
   the links you find.
2. On r1 and r2, read `show ip interface brief` and `show ip route`.

**Positive test.** Your drawing matches the Links table of Chapter 999. Label each device
with its tier: access (sw3), distribution and collapsed core (sw1 and sw2), and edge (r1 and
r2).

**Negative test.** Find where the lab is not redundant: name each device or link whose loss
cuts pc1 off from `gw-201`, and say what a three-tier design would add.

**Paper part.** Answer from Cisco's design guides or [Chapter 01](01-cisco-enterprise-architecture-and-ios-xe-foundations.md),
and name the source of each answer:

1. Draw the same campus as a three-tier design with two distribution blocks, and as a
   spine-and-leaf fabric. Mark where Layer 2 ends in each.
2. Say when each of the three designs fits: by the number of access switches, buildings,
   and the need for east-west traffic.
3. Place a cloud workload: where does an enterprise connect to it (internet edge, a cloud
   interconnect, or an SD-WAN cloud gateway), and what does that move out of the campus?

**Evidence.** The outputs of the two read steps, your drawing with its tiers, the list of
single points of failure, and your answers to the paper part.

**Return to baseline.** None: the lab changes nothing.

### Lab 15.2 — High availability: redundancy, HSRP with tracking, and SSO

**Goal.** Make the gateway of VLAN 10 survive the loss of a router or its uplink, measure
the failover, and tell an FHRP from SSO.

| Objective | Topic |
| --- | --- |
| 1.1.b | High availability techniques such as redundancy, FHRP, and SSO |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, and `gw-201`.

**Configure.**

1. Enter Block K on r1 and r2.
2. Give pc1 its static address with Block B of Chapter 10.
3. Read the state on both routers:

   ```text
   show standby brief
   show standby
   show track 1
   ```

**Positive test.** r1 is active and r2 standby for `172.16.10.1`, and `show track 1`
reports the uplink up. From pc1, `ping 172.16.10.1` and a ping to the reachability target
(`10.200.0.65`, or `10.200.0.76` if you used the fallback of the prerequisites) succeed,
and `ip neigh` on pc1 shows the HSRP virtual MAC address for `172.16.10.1` (version 2:
`0000.0c9f.f00a` for group 10, which Linux writes as `00:00:0c:9f:f0:0a`).

**Negative test.** Run a continuous ping from pc1 to r2's VLAN 99 address, `172.16.99.2`,
and leave it running through each fault. Whichever router is active forwards the request,
and r2 answers pc1 directly on VLAN 10, so the ping fails only while no router is active.
Shutting r1's uplink cuts the shared lab off from r1, so work on r1 from its console. Undo
each fault before the next.

1. **Uplink failure.** On r1, shut down `Ethernet0/0`. `show track 1` goes down, r1's
   priority drops to 90, and r2 preempts and becomes active. Count the lost replies. From
   pc1, the ping to the reachability target now fails although r2 is active, because r2
   reaches the shared lab only through r1. Bring the uplink back with `no shutdown`: r1
   preempts and becomes active again.
2. **Router failure.** On sw1, shut down `Ethernet0/0`, the port to r1. Shutting r1's own
   interface would make r1 send a resign message; shutting the switch port does not, so r2
   waits for its hold timer, 10 seconds by default, before it becomes active. Count the
   lost replies, then `no shutdown` on sw1.
3. **Faster timers.** On both routers, under `Ethernet0/2.10`, enter `standby 10 timers msec
   200 msec 750`, and repeat fault 2. Count the lost replies again, then remove the timers
   with `no standby 10 timers`.
4. **No preemption.** On r1, enter `no standby 10 preempt`, and repeat fault 1. When the
   uplink returns, r1 stays standby although its priority is higher. Undo with `standby 10
   preempt`.

**Paper part: SSO.** On r1, read `show redundancy`. An emulated router has one route
processor, so expect a simplex or not-supported state; record what yours shows. Then answer,
naming your source: what SSO keeps when the active supervisor fails, what NSF adds, which
platforms support it (a Catalyst 9400 or 9600 with two supervisors, a StackWise Virtual
pair), and why the HSRP timers of fault 3 should not be shorter than the time an SSO
switchover takes. Last, say what r2 would need for fault 1 to keep pc1 connected to the
shared lab: an uplink of its own, or a route that does not depend on r1.

**Evidence.** The outputs of step 3, the ping and `ip neigh` of the positive test, for each
fault the `show standby brief` of both routers and the number of lost replies, the
reachability target you used, and your answers to the paper part.

**Return to baseline.** Lab 999.4.

### Lab 15.3 — Catalyst SD-WAN: planes, components, benefits, and limits

**Goal.** Explain how Catalyst SD-WAN builds and controls its overlay, and when it is the
right choice.

| Objective | Topic |
| --- | --- |
| 1.2.a | SD-WAN control and data planes elements |
| 1.2.b | Benefits and limitations of Catalyst SD-WAN solution |

**Uses.** No lab node. A paper lab, with [Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md)
and Cisco's Catalyst SD-WAN design guide.

**Configure.** Nothing. Draw a design with two branches and a data center, each with two
transports (MPLS and internet), and these components: SD-WAN Manager, SD-WAN Controller,
SD-WAN Validator, and a WAN Edge router at each site.

**Positive test.** Answer, and mark each answer on your drawing:

1. Which component a new WAN Edge contacts first, and what it learns there.
2. Which protocol carries routes, TLOCs, and policy between the controllers and the edges,
   and which carries the data plane between edges (IPsec tunnels, with BFD over them).
3. What a TLOC is, and how the color of a transport limits which tunnels form.
4. What the management, control, orchestration, and data planes each do, and which component
   belongs to each.

**Negative test.** Say what happens to the data plane when every SD-WAN Controller is
unreachable for an hour, and when SD-WAN Manager alone is down. Then give two limits of the
solution, for example the dependency on controller reachability for new tunnels and policy,
licensing, or the need to migrate existing WAN routing.

**Evidence.** Your drawing and answers, with the source of each answer.

**Return to baseline.** None.

### Lab 15.4 — SD-Access: planes, roles, and the border with a traditional campus

**Goal.** Explain how SD-Access builds a fabric, and how a fabric and a traditional campus
exchange traffic.

| Objective | Topic |
| --- | --- |
| 1.3.a | SD-Access control and data planes elements |
| 1.3.b | Traditional campus interoperating with SD-Access |

**Uses.** No lab node. A paper lab, with [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md)
and Cisco's SD-Access design guide.

**Configure.** Nothing. Redraw the lab of Chapter 999 as a fabric site: name the edge nodes,
the control plane node, the border node, and the place of Catalyst Center and ISE.

**Positive test.** Answer, and mark each answer on your drawing:

1. Which protocol is the control plane (LISP), and what the control plane node maps: an
   endpoint identifier to a routing locator.
2. Which encapsulation is the data plane (VXLAN), and which field carries the scalable group
   tag of the packet.
3. What the policy plane does with that tag, and where the policy comes from (ISE, through
   Catalyst Center).
4. What the anycast gateway on every edge node replaces in a traditional design (an FHRP on
   two distribution switches, as in Lab 15.2).

**Negative test.** Explain how a host in the fabric reaches a server in the traditional part
of the campus, behind sw1: through a border node, which hands the virtual networks off as
VRFs over 802.1Q subinterfaces or by another method, and what is lost at that handoff (the
group tag, unless it is carried inline or by SXP).

**Evidence.** Your drawing and answers, with the source of each answer.

**Return to baseline.** None.

### Lab 15.5 — Interpret QoS: classification, marking, and queuing

**Goal.** Read a QoS configuration and predict what it does to a packet, then prove the
prediction with counters.

| Objective | Topic |
| --- | --- |
| 1.4 | Interpret QoS configurations |

**Uses.** r1, sw1, sw3, and pc1, from the baseline, and `gw-201`. sw2 carries no lab
setting, but spanning tree may send VLAN 10 through it. Block A and Block B of Chapter 10.

**Configure.**

1. Enter Block A of Chapter 10 on r1 (the gateway of VLAN 10), and Block B on pc1.
2. On r1, enter an egress policy for the uplink and an ingress marking policy for pc1:

   ```text
   class-map match-any VOICE
    match dscp ef
   class-map match-any VIDEO
    match dscp af41
   policy-map WAN-EDGE
    class VOICE
     priority percent 10
    class VIDEO
     bandwidth percent 30
    class class-default
     fair-queue
   interface Ethernet0/0
    service-policy output WAN-EDGE
   ip access-list extended PC1-HOST
    permit ip host 172.16.10.100 any
   class-map match-all PC1
    match access-group name PC1-HOST
   policy-map MARK-IN
    class PC1
     set dscp af41
   ```

   Do not attach `MARK-IN` yet. If the image rejects a line, record it, and read the rest of
   the lab as a paper lab.
3. Before each test, write down which class of `WAN-EDGE` you expect the packet to land in,
   and why.

**Positive test.** Write down the class counters of `show policy-map interface
Ethernet0/0` on r1. From pc1, send 20 pings to `gw-201` marked EF (DSCP 46, a TOS byte of
`0xb8`), then 20 unmarked:

```text
ping -c 20 -Q 0xb8 10.200.0.65
ping -c 20 10.200.0.65
```

If pc1's `ping` has no `-Q`, send only the unmarked pings from pc1, and the EF pings from
r1: `ping 10.200.0.65 repeat 20 tos 184`. Whether a router's own packets pass through its
output policy was not checked; record what the counters show.

`show policy-map interface Ethernet0/0` on r1 counts the EF set in `VOICE` and the
unmarked set in `class-default`. Read the queue lines of each class: the priority queue's
policer, the bandwidth guarantee, and the drops (none, since the link is not congested).

**Negative test.** Change one thing at a time, predict the result, and check it:

1. Attach the marking policy: `interface Ethernet0/2.10`, then `service-policy input
   MARK-IN`. Write down the class counters again, and send the unmarked pings from pc1 (and
   the EF pings too, if pc1 can mark). They now land in `VIDEO`, because the ingress policy
   re-marked every packet of pc1 before the egress policy saw it. Remove it with `no
   service-policy input MARK-IN`.
2. Attach `WAN-EDGE` in the wrong direction: replace `output` with `input` on `Ethernet0/0`.
   Record whether the image refuses it (a policy with queuing actions is egress only) and
   what message it gives. Put it back as `output`.
3. Interpret without running: given a policy whose first class matches `dscp ef af41`
   with `priority percent 30`, and a second class matching `dscp af41` with `bandwidth
   percent 20`, say which class AF41 traffic is counted in and why the second class never
   matches.

**Evidence.** The policy as entered, your predictions, `show policy-map interface
Ethernet0/0` after each test, any rejected line or message, and your answer to fault 3.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

Domain 1.0 of ENCOR asks you to explain designs and overlays and to read QoS. The lab of
Chapter 999 is a collapsed-core design whose edge routers can share a tracked HSRP gateway
(Lab 15.2) and carry a QoS policy at the WAN edge (Lab 15.5), while SD-WAN and SD-Access are
studied on paper (Labs 15.3 and 15.4) because their controllers do not fit the lab.

- [ ] Can name the tiers of a design, and place the lab in them.
- [ ] Can configure HSRP with tracking and preemption, and measure its failover.
- [ ] Can say what SSO adds to an FHRP, and what hardware it needs.
- [ ] Can name the planes and components of Catalyst SD-WAN and of SD-Access.
- [ ] Can predict the class of a packet from a QoS configuration, and prove it with
      counters.

# Chapter 23: ENARSI Labs — VPN Technologies

## Learning Objectives

- Describe MPLS operations: the roles of the routers, LDP, label switching, and the label
  switched path.
- Describe an MPLS Layer 3 VPN: VRFs, route distinguishers, route targets, MP-BGP, and the
  two labels of a packet.
- Configure and verify DMVPN with one hub: mGRE, NHRP, and spokes that the hub learns
  dynamically.
- Protect DMVPN with IKEv2 and IPsec, and find the fault when a protected spoke stays down.
- Build spoke-to-spoke tunnels, and tell DMVPN phases 1, 2, and 3 apart by their routes.

## Theory and Architecture

Domain 2.0 of the 300-410 ENARSI v1.1 exam topics, *VPN Technologies*, is 20 percent of the
exam. Two of its three objectives say *describe*, both about MPLS, so their labs are paper
labs. The third, DMVPN with a single hub, is *configure and verify*, and its three labs run
on the lab of [Chapter 999](999-ccna-lab-infrastructure.md) and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 23.1 | 2.1 Describe MPLS operations (LSR, LDP, label switching, LSP) | Paper |
| 23.2 | 2.2 Describe MPLS Layer 3 VPN | Paper |
| 23.3 | 2.3 Configure and verify DMVPN (single hub): 2.3.a GRE/mGRE; 2.3.b NHRP; 2.3.d Dynamic neighbor | Configure and troubleshoot |
| 23.4 | 2.3.c IPsec | Configure and troubleshoot |
| 23.5 | 2.3.e Spoke-to-spoke | Configure and troubleshoot |

A **configure** lab sets something up, proves it with a positive test, and breaks it on
purpose in a negative test, undoing each fault before the next. A **paper** lab gives you a
network on paper; you work out what each router does and compare it with the expected
answers.

### How this chapter uses the earlier labs

[Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md) explains where MPLS and
DMVPN fit in a WAN and shows a DMVPN phase 3 design. Lab 16.3 builds one point-to-point GRE
tunnel and protects it with IPsec, and Lab 16.2 builds VRF-Lite. This chapter goes on from
there: one multipoint tunnel in place of many point-to-point ones, NHRP to find the far
end, a key that serves every spoke, and VRFs that a provider joins with labels.

### Where the labs run

- **Labs 23.1 and 23.2** need no device.
- **Labs 23.3 to 23.5 need the r3 variant** of Chapter 999: r1 is the hub, and r2 and r3
  are the spokes. On CML-Free, stop a switch to make room for r3; the labs use no switch.
  Without the r3 variant, read them as paper labs.
- **On Packet Tracer,** there is no mGRE, NHRP, or DMVPN. Read Labs 23.3 to 23.5 as paper
  labs.

### Shared prerequisites

- Labs 23.3 to 23.5 start from the baseline of the r3 variant of Chapter 999 (Lab 999.3),
  and their Return to baseline step puts the lab back there (Lab 999.4).
- Where a lab names them: Block R and Block S of this chapter.
- **Consoles.** Work from the consoles of r2 and r3. r3 has no address on the Admin
  segment. On r1, use the console too, or enter `terminal monitor` in the SSH session:
  without it, SSH shows no log messages and no debug output.
- **DMVPN on the image.** Whether IOL-XE accepts mGRE, NHRP, and tunnel protection was not
  checked. Step 1 of Lab 23.3 and step 2 of Lab 23.4 are the tests. If the image rejects a
  line, record it, and use Cat8000v for the three routers or read the lab as a paper lab. If
  Cat8000v rejects the crypto lines as well, check the license level in `show version`: the
  crypto commands can depend on it (`license boot level`, a saved configuration, and a
  reload).
- **Keys.** `<LAB-PSK>` stands for a pre-shared key of your choice, and `<NHRP-KEY>` for an
  NHRP string of up to eight characters, each the same on all three routers. Keep them out
  of your evidence.

## Design Considerations

- **MPLS roles.** A *label edge router* (LER, the provider edge or PE in a VPN) puts labels
  on packets and takes them off. A *label switch router* (LSR, the provider or P router)
  forwards by label only. The path of a packet through them is the *label switched path*
  (LSP), and it has one direction: the way back is another LSP.
- **LDP** gives each router's label for each IGP prefix to its neighbors. LDP finds
  neighbors with hellos to `224.0.0.2` on UDP port 646, and opens a session on TCP port 646
  between the transport addresses, by default the LDP router IDs, which must therefore be
  reachable. A label is local: it means something only to the router that gave it out.
- **Label operations** are push (add), swap, and pop (remove). The last router gives out
  the *implicit null* label, 3, for its own prefixes, which asks the router before it to
  pop the label (*penultimate hop popping*), so that the last router does one lookup, not
  two.
- **The IGP decides, LDP follows.** A router uses the label from the neighbor that the IGP
  chose as next hop. A link with IGP but no LDP breaks the LSP there, although ping between
  the routers works.
- **In an MPLS Layer 3 VPN** each customer has a VRF on the PE. The *route distinguisher*
  (RD) makes customer prefixes unique, as 96-bit VPNv4 prefixes; the *route targets* (RT)
  say which VRFs export and import them. PEs exchange VPNv4 routes and a VPN label by
  MP-BGP between their loopbacks. P routers know no customer route.
- **A VPN packet has two labels.** The outer (transport) label leads to the far PE and
  comes from LDP; the inner (VPN) label tells that PE which VRF or interface it belongs to
  and comes from MP-BGP.
- **DMVPN joins three things.** *mGRE* is one tunnel interface with many far ends and no
  `tunnel destination`. *NHRP* maps a tunnel address to the real address behind it (the
  *NBMA* address): spokes register with the hub, the *next hop server* (NHS), and ask it
  for the others. A *routing protocol* runs over the tunnel. IPsec protection is optional,
  and in practice always used.
- **The hub names no spoke.** It learns each one when it registers. A new spoke needs no
  change to the hub's tunnel. (In this lab, the static underlay route is the exception;
  over the internet, a default route does that work.)
- **Phases.** In *phase 1*, all traffic goes through the hub. In *phase 2*, spokes build
  tunnels to each other, and each spoke needs the exact route of every other site with the
  far spoke as next hop. In *phase 3*, the hub may send one summary: it answers the first
  packets with an NHRP *redirect*, and the spoke installs a *shortcut* route.
- **EIGRP on the hub** needs `no split-horizon` on the tunnel, or no spoke learns the
  others' networks, unless the hub sends a summary (phase 3). It needs `no next-hop-self`
  for phase 2 only.
- **MTU.** GRE, the tunnel key, and IPsec take room in each packet. `ip mtu 1400` and
  `ip tcp adjust-mss 1360` on every tunnel interface avoid fragments. Transport mode saves
  20 bytes more: GRE already added an IP header, so IPsec need not add another.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2.

This chapter adds networks outside the address plan. Lab 999.4 removes them.

| Router | Role | Tunnel0 | NBMA address (`Loopback0`) | Site network (`Loopback1`) |
| --- | --- | --- | --- | --- |
| r1 | Hub | `172.16.253.1/24` | `172.16.255.1` | `172.16.228.1/24` |
| r2 | Spoke | `172.16.253.2/24` | `172.16.255.2` | `172.16.229.1/24` |
| r3 | Spoke | `172.16.253.3/24` | `172.16.255.3` | `172.16.230.1/24` |

**Block R, DMVPN without protection.** The underlay is the three router links, with static
routes between the loopbacks. Hub, r1:

```text
interface Loopback0
 ip address 172.16.255.1 255.255.255.255
interface Loopback1
 ip address 172.16.228.1 255.255.255.0
interface Ethernet0/1
 ip address 172.16.0.1 255.255.255.252
interface Ethernet0/3
 ip address 172.16.0.5 255.255.255.252
ip route 172.16.255.2 255.255.255.255 172.16.0.2
ip route 172.16.255.3 255.255.255.255 172.16.0.6
interface Tunnel0
 ip address 172.16.253.1 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip tcp adjust-mss 1360
 ip nhrp authentication <NHRP-KEY>
 ip nhrp network-id 100
 ip nhrp map multicast dynamic
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
router eigrp LAB
 address-family ipv4 unicast autonomous-system 100
  eigrp router-id 172.16.255.1
  network 172.16.253.0 0.0.0.255
  network 172.16.228.0 0.0.0.255
  af-interface Tunnel0
   no split-horizon
```

Spoke, r2:

```text
interface Loopback0
 ip address 172.16.255.2 255.255.255.255
interface Loopback1
 ip address 172.16.229.1 255.255.255.0
interface Ethernet0/1
 ip address 172.16.0.2 255.255.255.252
interface Ethernet0/3
 ip address 172.16.0.9 255.255.255.252
ip route 172.16.255.1 255.255.255.255 172.16.0.1
ip route 172.16.255.3 255.255.255.255 172.16.0.10
interface Tunnel0
 ip address 172.16.253.2 255.255.255.0
 no ip redirects
 ip mtu 1400
 ip tcp adjust-mss 1360
 ip nhrp authentication <NHRP-KEY>
 ip nhrp network-id 100
 ip nhrp nhs 172.16.253.1 nbma 172.16.255.1 multicast
 tunnel source Loopback0
 tunnel mode gre multipoint
 tunnel key 100
router eigrp LAB
 address-family ipv4 unicast autonomous-system 100
  eigrp router-id 172.16.255.2
  network 172.16.253.0 0.0.0.255
  network 172.16.229.0 0.0.0.255
```

Spoke, r3: `Loopback0` is in its baseline. Enter r2's `Tunnel0` with `172.16.253.3`, and
these lines:

```text
interface Loopback1
 ip address 172.16.230.1 255.255.255.0
interface Ethernet0/1
 ip address 172.16.0.6 255.255.255.252
interface Ethernet0/2
 ip address 172.16.0.10 255.255.255.252
ip route 172.16.255.1 255.255.255.255 172.16.0.5
ip route 172.16.255.2 255.255.255.255 172.16.0.9
router eigrp LAB
 address-family ipv4 unicast autonomous-system 100
  eigrp router-id 172.16.255.3
  network 172.16.253.0 0.0.0.255
  network 172.16.230.0 0.0.0.255
```

The `Loopback0` addresses and the router links stay out of EIGRP: if a spoke learned the
hub's NBMA address through the tunnel, the tunnel could route into itself (Lab 16.3,
fault 1).

Check: from each router, a ping to the other two `Loopback0` addresses with
`source Loopback0` succeeds, which proves the underlay. On r1, `show dmvpn` lists two peers
in state `UP`.

**Block S, IPsec protection of the DMVPN.** The same on all three routers, except for the
local identity, which is each router's own `Loopback0` address. r1:

```text
crypto ikev2 keyring KR-DMVPN
 peer LAB-SITES
  address 172.16.255.0 255.255.255.0
  pre-shared-key <LAB-PSK>
crypto ikev2 profile IKEV2-DMVPN
 match identity remote address 172.16.255.0 255.255.255.0
 identity local address 172.16.255.1
 authentication remote pre-share
 authentication local pre-share
 keyring local KR-DMVPN
crypto ipsec transform-set TS-DMVPN esp-aes 256 esp-sha256-hmac
 mode transport
crypto ipsec profile DMVPN-PROTECT
 set transform-set TS-DMVPN
 set ikev2-profile IKEV2-DMVPN
interface Tunnel0
 tunnel protection ipsec profile DMVPN-PROTECT
```

One keyring entry covers every site, because the hub does not know its spokes in advance.
The IKEv2 proposal and policy are the smart defaults of IOS XE, as in Lab 16.3.

## Validation and Troubleshooting

Work from the bottom up: underlay, IPsec, NHRP, routing protocol. A fault in one layer shows
as a symptom in every layer above it.

| Symptom | Likely cause | Check |
| --- | --- | --- |
| No spoke comes up | Underlay: no route to the hub's NBMA address | `ping <HUB-NBMA> source Loopback0`, `show ip route <HUB-NBMA>` |
| A protected spoke stays down | Key, identity, or transform set differs, or one side has no protection | `show crypto ikev2 sa`, `show crypto ipsec sa`, `debug crypto ikev2` briefly |
| A spoke does not register | Wrong NHS or NBMA address, tunnel key, or NHRP string | `show ip nhrp nhs detail`, `show dmvpn detail`, `debug nhrp error` briefly |
| Spokes register, but EIGRP neighbors reset | No multicast mapping on the hub or the spoke | `show ip nhrp multicast`, the log (`retry limit exceeded`) |
| Spokes reach the hub but not each other | Split horizon on the hub's tunnel | `show ip route eigrp` on a spoke |
| Spoke-to-spoke traffic stays on the hub | Next hop is the hub (phase 1), or redirect or shortcut is missing (phase 3) | `show ip route <PREFIX>`, `show ip nhrp`, `traceroute` |
| Large transfers hang, pings work | Tunnel MTU or MSS | `show ip interface Tunnel0`, a ping with `size 1400 df-bit` |
| MPLS: ping between PEs works, VPN traffic does not | The LSP is broken: LDP is missing on a link, or a PE loopback is not a `/32` | `show mpls ldp neighbor`, `show mpls forwarding-table`, `ping mpls ipv4` |
| MPLS: a site's route is missing in the far VRF | Import and export route targets do not match, or extended communities are not sent | `show ip bgp vpnv4 all`, `show vrf detail` |

## Security and Best Practices

- mGRE and NHRP encrypt nothing, and the NHRP string travels in clear text. Protect every
  DMVPN with IPsec.
- A key that serves every site is a risk: whoever has it can join as a spoke. Certificates
  give each site its own identity; if you use a shared key, limit the peer addresses and
  change the key when a router leaves.
- Filter the underlay on each router: allow only IKE (UDP 500 and 4500) and ESP to the
  NBMA address.
- Authenticate the routing protocol over the tunnel as well (Lab 22.1).
- An MPLS VPN separates customers but does not encrypt. Encrypt over it if the data or a
  rule requires it.

## References and Knowledge Checks

**References:**

- Cisco, [300-410 ENARSI v1.1 exam
  topics](https://learningnetwork.cisco.com/s/enarsi-exam-topics).
- [RFC 3031](https://www.rfc-editor.org/rfc/rfc3031) (MPLS architecture),
  [RFC 5036](https://www.rfc-editor.org/rfc/rfc5036) (LDP),
  [RFC 4364](https://www.rfc-editor.org/rfc/rfc4364) (BGP/MPLS IP VPNs), and
  [RFC 2332](https://www.rfc-editor.org/rfc/rfc2332) (NHRP).
- [Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md) for WAN designs,
  Chapter 16 for GRE, IPsec, and VRF-Lite, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. What is the difference between an LER and an LSR?
2. Which ports and which addresses does LDP use to find a neighbor and to open a session?
3. What does the implicit null label ask for, and what work does it save?
4. Why can a ping between two PEs succeed while the LSP between them is broken?
5. What does the RD do, what do the RTs do, and which one decides who receives a route?
6. Which protocol gives out each of the two labels of a VPN packet, and which router acts
   on each?
7. Why does a P router need no customer routes?
8. What does an mGRE interface lack that a point-to-point GRE interface has, and what
   replaces it?
9. What does a spoke tell the hub when it registers, and what does the hub need to know
   about a spoke in advance?
10. Why does EIGRP on the hub need `no split-horizon`, and when does it not?
11. What next hop does a spoke have for another site in phase 1, in phase 2, and in
    phase 3?
12. What do `ip nhrp redirect` and `ip nhrp shortcut` do, and where does each belong?
13. Must the NHRP network ID match between two routers? Must the tunnel key?
14. Why is transport mode enough for IPsec over GRE, and what does it save?
15. In what order do you check the layers of a DMVPN that is down?

## Hands-On Lab

### Lab 23.1 — MPLS operations: follow a packet by its labels

**Goal.** Follow a packet through four routers by its labels, and say what breaks when one
link has no LDP.

| Objective | Topic |
| --- | --- |
| 2.1 | Describe MPLS operations (LSR, LDP, label switching, LSP) |

**Uses.** No lab node. A paper lab, with the Design Considerations of this chapter.

**Configure.** Nothing. Draw this provider network, a line of four routers with a customer
router at each end. The four provider routers run OSPF, and LDP runs on the three links
between them:

```text
CE1 --- PE1 --- P1 --- P2 --- PE2 --- CE2
```

Each router has given its neighbors a label for PE2's loopback, `PE2-LO/32`:

| Router | Label it gave out for `PE2-LO/32` |
| --- | --- |
| PE1 | 400 |
| P1 | 102 |
| P2 | 203 |
| PE2 | 3 (implicit null) |

Work out, for a packet that PE1 sends to `PE2-LO`, what each router does with the label.
Then answer:

1. Which routers are LERs, and which are LSRs?
2. P1 also has PE1's label 400 for the same prefix. Why does P1 not use it?
3. What does P2 send to PE2, and why?
4. Which router chose label 102, and where does that label have a meaning?
5. Which labels does the answer from PE2 to PE1 use?

**Positive test.** Compare your work with the expected answers:

| Router | Incoming label | Action | Outgoing label |
| --- | --- | --- | --- |
| PE1 | none | Push | 102 |
| P1 | 102 | Swap | 203 |
| P2 | 203 | Pop | none |
| PE2 | none | IP lookup | none |

1. PE1 and PE2 are LERs; P1 and P2 are LSRs.
2. The IGP next hop for `PE2-LO` on P1 is P2, so P1 uses P2's label. It keeps PE1's label
   in its label information base, ready for a change of path.
3. An IP packet without a label, because PE2 gave out implicit null. This is penultimate
   hop popping: PE2 then does one IP lookup instead of a label lookup and an IP lookup.
4. P1 chose it, and it has a meaning only for packets that arrive at P1.
5. None of these: the way back is another LSP, with the labels that each router gave out
   for `PE1-LO`.

**Negative test.** On paper, make each fault, and say what a ping from PE1 to `PE2-LO` and
an MPLS VPN packet from CE1 to CE2 each do:

1. **No LDP between P1 and P2**, while OSPF still runs there. *Expected:* P1 has no label
   from its next hop, so the LSP ends at P1. The ping succeeds, forwarded by IP from P1 on.
   The VPN packet fails: under the transport label is a VPN label that only PE2 knows, so
   P1 cannot forward it.
2. **The LDP router ID of P2 is an address that OSPF does not carry.** *Expected:* the
   hellos arrive, but the TCP session to that address cannot open, on either link of P2.
   The ping succeeds, and the VPN packet fails, as in fault 1.
3. **The links between the provider routers carry packets of 1500 bytes only.**
   *Expected:* a labeled packet of full size, 1504 bytes with one label and 1508 with two,
   does not fit. Small pings work. A full-size packet with the DF bit is dropped, and a
   transfer hangs if the ICMP message about it does not reach the sender; without the DF
   bit, the router fragments the packet. The fix is a larger interface MTU at both ends of
   each link between the provider routers, at least 1508 bytes here; the MPLS MTU follows
   it by default.

Then name the command that shows each fact on IOS XE: the neighbors
(`show mpls ldp neighbor`), all labels received (`show mpls ldp bindings`), the labels in
use (`show mpls forwarding-table`), and the LSP itself (`ping mpls ipv4 <PREFIX>/32` and
`traceroute mpls ipv4 <PREFIX>/32`).

**Evidence.** Your drawing, your label table, your answers, and what you had to correct.

**Return to baseline.** None.

### Lab 23.2 — MPLS Layer 3 VPN: two customers, one provider

**Goal.** Follow a customer route and a customer packet between two sites, for two
customers that use the same addresses, and find the fault in each of four broken VPNs.

| Objective | Topic |
| --- | --- |
| 2.2 | Describe MPLS Layer 3 VPN |

**Uses.** No lab node. A paper lab, with your drawing from Lab 23.1. Lab 16.2 (VRF-Lite)
and part B of Lab 22.7 (BGP for VRF-Lite) show the VRF side on real routers.

**Configure.** Nothing. Add two customers to the drawing of Lab 23.1. Each has site 1 at PE1
and site 2 at PE2, and both use the same network, `SITE-2-NET`, at site 2:

| | Customer RED | Customer BLUE |
| --- | --- | --- |
| VRF on both PEs | `RED` | `BLUE` |
| Route distinguisher | `65000:1` | `65000:2` |
| Route target, import and export | `65000:100` | `65000:200` |
| VPN label that PE2 gave out for `SITE-2-NET` | 31 | 32 |

PE1 and PE2 are iBGP peers between their loopbacks, in the VPNv4 address family. Write down,
in order:

1. How the route of RED's `SITE-2-NET` gets from the CE at site 2 to the CE at site 1: each
   router, the protocol, and what is added or removed.
2. How a packet from RED's site 1 gets to `SITE-2-NET`: the labels after each router.
3. How PE1 keeps the two routes to `SITE-2-NET` apart, and how PE2 keeps the two packets
   apart.
4. Which of the four provider routers hold a route to `SITE-2-NET`.

**Positive test.** Compare your work with the expected answers:

1. The CE advertises the route to PE2 (eBGP, OSPF, EIGRP, or a static route on PE2). PE2
   puts it in VRF RED, makes it a VPNv4 route with RD `65000:1`, adds RT `65000:100` and
   VPN label 31, and sends it by MP-BGP to PE1 with its own loopback as next hop. PE1
   imports it into VRF RED, because RED imports `65000:100`, and advertises it to the CE as
   an ordinary IPv4 route.
2. Two labels, then one, then none:

   | After | Outer label | Inner label |
   | --- | --- | --- |
   | PE1 | 102 | 31 |
   | P1 | 203 | 31 |
   | P2 | none (popped) | 31 |
   | PE2 | none | none: PE2 sends the IP packet to RED's CE |

3. PE1 by the RD, which makes two different VPNv4 routes, and by its two VRF tables. PE2 by
   the VPN label: 31 is RED, 32 is BLUE.
4. PE1 and PE2 only. P1 and P2 know the provider's own prefixes and labels, and run no BGP.

**Negative test.** For each fault, say what the two sites of RED see, which table on which
router shows it, and whether BLUE still works:

1. **PE1 imports `65000:101` into RED.** *Expected:* RED's site 1 has no route to
   `SITE-2-NET`, because no VRF on PE1 imports `65000:100`. Site 2 still has the routes of
   site 1, because PE1 exports as before, but gets no answers. VRF RED's routing table and
   `show vrf detail` on PE1 show it. BLUE works.
2. **PE2 sends no extended communities to PE1.** *Expected:* the route targets travel as
   extended communities, so the routes reach PE1 without them, and no VRF imports them. By
   default, PE1 discards such routes on arrival. Site 1 of RED and of BLUE both lose the
   routes of site 2; site 2 keeps the routes of site 1. The VPNv4 table on PE1
   (`show ip bgp vpnv4 all`) shows it: it has no route from PE2.
3. **PE2's loopback is a `/24` in the interface configuration.** OSPF still advertises it as
   a `/32`, because of the network type loopback, while PE2 gives out its label for the
   `/24`. *Expected:* P2 has no label from PE2 for the `/32`, so the LSP ends at P2, which
   gets a VPN label it does not know. The routes are all there, and the traffic to site 2
   fails, for both customers. `show mpls forwarding-table` on P2 shows it: no outgoing label
   for the `/32`. The fix is a `/32` loopback.
4. **The same route distinguisher for RED and BLUE.** On one router, IOS XE refuses it. So
   suppose that BLUE's site 2 is on a third PE, with RD `65000:1` there. *Expected:* the two
   routes to `SITE-2-NET` are now one VPNv4 prefix with two paths. A route reflector between
   the PEs passes on only the best one, and one customer loses its route, although its route
   target is right. The VPNv4 table on the route reflector shows it.

Then say in one sentence each how VRF-Lite differs from this design, and why a customer
needs no MPLS on the CE. *Expected:* VRF-Lite has VRFs without labels or MP-BGP, so every
router on the path needs every VRF and a link or subinterface for each; and the CE sends and
receives plain IP packets, because the PE adds and removes both labels.

**Evidence.** Your drawing, the route and packet steps, the fault table, and what you had to
correct.

**Return to baseline.** None.

### Lab 23.3 — DMVPN with one hub: mGRE and NHRP

**Goal.** Build a DMVPN with r1 as hub and r2 and r3 as spokes, show that the hub learns its
spokes, and read what each of five changes does to it.

| Objective | Topic |
| --- | --- |
| 2.3.a | GRE/mGRE |
| 2.3.b | NHRP |
| 2.3.d | Dynamic neighbor |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block R.

**Configure.**

1. Enter Block R on r1, r2, and r3. If the image rejects `tunnel mode gre multipoint` or an
   `ip nhrp` line, record it, and follow the prerequisites.
2. Run Block R's check: the underlay pings first, then `show dmvpn`.
3. Read the hub:

   ```text
   show interfaces Tunnel0
   show dmvpn detail
   show ip nhrp
   show ip nhrp multicast
   show eigrp address-family ipv4 neighbors
   show running-config interface Tunnel0
   ```

**Positive test.**

- **mGRE.** `show interfaces Tunnel0` on r1 reports multi-GRE and a source, and no
  destination.
- **NHRP.** On r1, `show ip nhrp` maps `172.16.253.2` to NBMA address `172.16.255.2` and
  `172.16.253.3` to `172.16.255.3`, both *dynamic* and *registered*. On r2, `show ip nhrp`
  has one *static* entry, for the hub, and `show ip nhrp nhs` marks the hub `RE`
  (responding, expecting replies).
- **Dynamic neighbor.** No line of r1's `Tunnel0` names a spoke, and yet `show dmvpn` lists
  two peers with attribute `D`, and r1 has two EIGRP neighbors on `Tunnel0`. Each spoke has
  one EIGRP neighbor, the hub.
- **Routing.** r2 has `172.16.228.0/24` and `172.16.230.0/24`, both with next hop
  `172.16.253.1`. `ping 172.16.230.1 source Loopback1` from r2 succeeds, and
  `traceroute 172.16.230.1 source Loopback1` shows the hub, `172.16.253.1`, as first hop:
  this is phase 1 behavior.

**Negative test.** Make each change, find its effect with the checks of the Validation
table, and undo it before the next. After a change on a spoke, enter `shutdown` and
`no shutdown` on its `Tunnel0`, so that it registers again at once.

1. **A wrong hub address.** On r3, remove the `ip nhrp nhs` line, and enter it with
   `nbma 172.16.255.9`. On r1, `clear ip nhrp 172.16.253.3` removes r3's old entry. Now
   `show ip nhrp nhs` on r3 marks the hub `E` with no `R`, and `show dmvpn` on r1 lists r2
   alone, once r1's EIGRP neighbor r3 has timed out. r2 still works. Remove the wrong
   line, and put the right one back.
2. **A different tunnel key.** On r3, `tunnel key 200`, and clear r3's entry on r1 again.
   The registration never reaches NHRP on the hub: r1 has no tunnel with that key, and
   drops the packets. The symptom on r3 is the same as in fault 1, although the underlay
   ping works. Put 100 back.
3. **No multicast on the hub.** On r1, `no ip nhrp map multicast dynamic`, then restart
   `Tunnel0` on r1 and after it on both spokes. The spokes register, and
   `ping 172.16.253.1` from a spoke works, but `show ip nhrp multicast` on r1 is empty. r1
   hears the spokes' hellos and sends none that they get, so the spokes list no neighbor.
   r1 lists both at first, and resets them with `retry limit exceeded` after about a
   minute and a half. Put the line back, and restart the tunnels in the same order.
4. **Split horizon.** On r1, `split-horizon` under `af-interface Tunnel0`. r2 keeps the
   hub's network and loses `172.16.230.0/24`, because r1 does not send a route out of the
   interface it learned it on. Put `no split-horizon` back.
5. **One string that must match, and one number that need not.** On r3, change
   `ip nhrp network-id` to 200. r3 registers and works: the network ID has a meaning only
   inside one router, where it tells its NHRP domains apart. Put 100 back. Then change
   r3's `ip nhrp authentication` string, and clear r3's entry on r1: the hub refuses the
   registration, and r3 marks it `E` with no `R`. The string does not protect the data, so
   r1 still hears r3's hellos, and its neighbor r3 can come up and reset as in fault 3.
   `debug nhrp error` on r1 names the real cause. Put the string back, and enter
   `undebug all` on r1.

**Paper part.** The spokes appear on the hub without configuration. Say how BGP could do
the same for its neighbors over this tunnel
(`bgp listen range 172.16.253.0/24 peer-group SPOKES`), and what each spoke would still
have to configure. *Expected:* the hub accepts any neighbor of that range into the peer
group, which holds the remote AS. Each spoke still needs its own BGP process, the line
`neighbor 172.16.253.1 remote-as <AS>`, and its networks.

**Evidence.** The outputs of step 3, the NHRP tables and the traceroute, and for each change
the output that showed its effect. Leave the NHRP string out.

**Return to baseline.** Lab 999.4.

### Lab 23.4 — DMVPN protected with IPsec

**Goal.** Protect the DMVPN of Lab 23.3 with IKEv2 and IPsec, prove that the traffic is
encrypted, and find the fault in each of four cases where r3 stays down.

| Objective | Topic |
| --- | --- |
| 2.3.c | IPsec |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block R and Block S.

**Configure.**

1. Enter Block R on r1, r2, and r3, and run its check: prove the DMVPN works before you
   protect it.
2. Enter Block S on r1, r2, and r3, each with its own `identity local address`. If the image
   rejects a crypto line, record it, and follow the prerequisites. While only some routers
   have protection, the tunnels between them are down: that is expected. When all three have
   it, restart `Tunnel0` on r2 and r3.
3. Read r1:

   ```text
   show crypto ikev2 sa
   show crypto ipsec sa
   show crypto session
   show dmvpn detail
   ```

**Positive test.**

- `show crypto ikev2 sa` on r1 lists at least one SA in state `READY` for each spoke. No
  crypto line of r1 names either of them.
- `show crypto ipsec sa` reports `Transport` mode for each peer.
  `ping 172.16.229.1 source Loopback1 repeat 50` from r1 raises `#pkts encaps` and
  `#pkts decaps` for r2 by at least 50.
- `show dmvpn` still lists two peers `UP`, and the EIGRP neighbors and routes are those of
  Lab 23.3.
- **Room for the headers.** `ping 172.16.229.1 source Loopback1 size 1400 df-bit` from r1
  succeeds, and `size 1401 df-bit` fails: `ip mtu 1400` leaves room for GRE and IPsec
  inside a 1500-byte packet.

**Negative test.** After each fault and after each undo, enter `clear crypto session` on r3,
then restart its `Tunnel0`. Watch r2 as well: only fault 4 touches it. Undo each fault
before the next.

1. **A different key.** Change the key in `KR-DMVPN` on r3. No IKEv2 SA with r1 becomes
   `READY`, and `debug crypto ikev2` on r1 reports the authentication failure. Because NHRP
   and EIGRP run inside the protection, `show ip nhrp nhs` on r3 shows no `R`, and the EIGRP
   neighbor goes away: one fault, three symptoms.
2. **A different transform set.** On r3, enter the transform set again with
   `esp-aes 128 esp-sha256-hmac` and `mode transport`. The key and the identities are
   right, but `show crypto ipsec sa` on r3 has no ESP SA with r1, and the debug says that
   no proposal was chosen. Record whether an IKEv2 SA stays, and enter `undebug all` on r1
   and r3.
3. **Protection on one side.** On r3, remove `tunnel protection` from `Tunnel0`. r3 sends
   plain GRE, and r1 drops it, because its tunnel accepts only protected packets. Record the
   message on r1, if the image logs one (`%CRYPTO-4-RECVD_PKT_NOT_IPSEC`).
4. **An identity that does not match.** On r1, enter
   `match identity remote address 172.16.255.2 255.255.255.255` in the IKEv2 profile,
   remove the old `match` line, clear the crypto sessions on r1 too, and restart `Tunnel0`
   on r2 and r3. r2 comes back, and r3 does not: r1 has no profile for its identity. Put
   the old line back, remove the new one, clear the sessions again, and restart both
   tunnels.

**Evidence.** The outputs of step 3 before and after the pings, the two MTU pings, and for
each fault the state of IKEv2, IPsec, and NHRP on r3. Leave the key out.

**Return to baseline.** Lab 999.4.

### Lab 23.5 — Spoke-to-spoke tunnels: phases 1, 2, and 3

**Goal.** Take the DMVPN from phase 1 to phase 2 and to phase 3, and read in the routes and
the NHRP tables why traffic between the spokes leaves the hub.

| Objective | Topic |
| --- | --- |
| 2.3.e | Spoke-to-spoke |

**Uses.** r1, r2, and r3, the r3 variant of Chapter 999, with Block R. Block S is optional:
with it, the tunnels between the spokes are encrypted too, with no more configuration.

**Configure.**

1. Enter Block R on r1, r2, and r3 (and Block S, if you use it; then restart `Tunnel0` on
   r2 and r3), and run Block R's check.
2. **Phase 1.** On r2, read `show ip route 172.16.230.0`, `show ip nhrp`, and
   `traceroute 172.16.230.1 source Loopback1`, run twice. The next hop is the hub,
   `172.16.253.1`, both times.
3. **Phase 2.** On r1, let the spokes see each other as next hop:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     af-interface Tunnel0
      no next-hop-self
   ```

   Read the same three outputs on r2, and compare them with the positive test.
4. **Phase 3.** On r1, take step 3 back, send one summary, and add the redirect:

   ```text
   router eigrp LAB
    address-family ipv4 unicast autonomous-system 100
     af-interface Tunnel0
      next-hop-self
      summary-address 172.16.228.0 255.255.252.0
   interface Tunnel0
    ip nhrp redirect
   ```

   On r2 and r3, enter `ip nhrp shortcut` on `Tunnel0`. Then restart `Tunnel0` on both, wait
   until the EIGRP neighbors are back, and read the outputs again.

**Positive test.**

- **Phase 2.** r2's route to `172.16.230.0/24` has next hop `172.16.253.3`, r3 itself. The
  first traceroute may still pass the hub, while r2 asks for r3's NBMA address; the second
  reaches r3 in one hop. `show ip nhrp` on r2 now has a *dynamic* entry for `172.16.253.3`,
  and `show dmvpn` lists r3 as a peer.
- **Phase 3.** r2's EIGRP routes hold only the summary `172.16.228.0/22` through the hub.
  After the first traceroute, `show ip route 172.16.230.0` on r2 gives a more specific
  route known via `nhrp` (code `H` in `show ip route`) through `172.16.253.3`, and the
  second traceroute reaches r3 in one hop.
- **What each phase needs.** Write a row for each phase: the route that r2 has for r3's
  site, its next hop, and where r2 gets r3's NBMA address. *Expected:*

  | Phase | r2's route | Next hop | r3's NBMA address |
  | --- | --- | --- | --- |
  | 1 | The `/24` | The hub | Not needed |
  | 2 | The `/24` | r3 | From an NHRP resolution request, which goes through the hub |
  | 3 | The `/22`, then an NHRP `/24` | The hub, then r3 | From the same kind of request, which the hub's redirect starts |

- **The hub is out of the path.** Read `show interfaces Tunnel0 | include packets` on r1,
  enter `ping 172.16.230.1 source Loopback1 repeat 200` on r2, and read r1 again: the
  counters do not rise by 200.

**Negative test.** In phase 3. After each change, restart `Tunnel0` on r2 and r3, enter
`clear ip nhrp` on both, so that no old shortcut is left, wait for the EIGRP neighbors,
and run the traceroute on r2 twice. Undo each fault before the next.

1. **No redirect.** On r1, `no ip nhrp redirect`. Every traceroute passes the hub: nothing
   tells r2 that there is a better way. The ping still succeeds, so only the path shows
   the fault.
2. **No shortcut.** On r2, `no ip nhrp shortcut`. r2's traffic stays on the hub, while r3
   may still build its own shortcut to r2: record both directions.
3. **Phase 2 with a summary.** On r1, remove the redirect, and enter `no next-hop-self` with
   the summary in place. r2 has only the summary, whose next hop is the hub, because the hub
   originates it: phase 2 cannot use a summary. Put `next-hop-self` and the redirect back.
4. **Spokes that cannot reach each other.** On r3, send r2's NBMA address nowhere: remove
   the static route to `172.16.255.2`, and enter
   `ip route 172.16.255.2 255.255.255.255 Null0`. The hub still reaches both spokes, and
   both stay registered. Record whether the ping from r2 to r3's site fails or stays on
   the hub, and what `show ip nhrp` on each spoke shows. Explain it: a tunnel between
   spokes needs an underlay path between them, which a firewall or NAT at a site can
   block. Remove the `Null0` route, and put the route through `172.16.0.9` back.

**Evidence.** The table of phases, the routes, NHRP tables, and traceroutes of each phase,
the hub's counters, and the result of each fault.

**Return to baseline.** Lab 999.4.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 23.1: the label of each router, and the three faults.
- [ ] Lab 23.2: a VPN route and a VPN packet between two sites, and the four faults.
- [ ] Lab 23.3: one hub and two spokes that register, and the five changes.
- [ ] Lab 23.4: the DMVPN protected with IPsec, and the four faults that keep r3 down.
- [ ] Lab 23.5: the routes of phases 1, 2, and 3, and the four faults.

# Chapter 16: ENCOR Labs — Virtualization

## Learning Objectives

- Describe type 1 and type 2 hypervisors, virtual machines, and virtual switching, and
  place the emulator that runs the lab of Chapter 999 among them.
- Configure VRF-lite on r1 and r2 with the same addresses in two VRFs, and prove that the
  VRFs are kept apart.
- Configure a GRE tunnel between r1 and r2, protect it with IPsec, and recognize recursive
  routing and a failed IKE negotiation.
- Describe how LISP separates the identity of an endpoint from its location, and how VXLAN
  carries Layer 2 segments over a routed network.

## Theory and Architecture

Domain 2.0 of the 350-401 ENCOR v1.2 exam topics, *Virtualization*, is 10 percent of the
exam. It has three objectives. This chapter has one lab for each of the first and the
third, and two for the second, which has two parts. All labs run on the lab of
[Chapter 999](999-ccna-lab-infrastructure.md) and start from its baseline, or read it.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 16.1 | 2.1 Describe device virtualization technologies (2.1.a Hypervisor type 1 and 2, 2.1.b Virtual machine, 2.1.c Virtual switching) | Observe, and a paper part |
| 16.2 | 2.2 Configure and verify data path virtualization technologies (2.2.a VRF) | Configure and troubleshoot |
| 16.3 | 2.2 Configure and verify data path virtualization technologies (2.2.b GRE and IPsec tunneling) | Configure and troubleshoot |
| 16.4 | 2.3 Describe network virtualization concepts (2.3.a LISP, 2.3.b VXLAN) | Paper lab |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** lab reads the lab's own systems. A **paper lab** answers from
documentation when the lab has nothing to run it on.

### Why the labs use the router link

Labs 16.2 and 16.3 run between r1 and r2 over their direct link, r1 `e0/1` to r2 `e0/1`,
which the baseline leaves up with no address. The labs give it addresses of their own, so
they need no switch, and they fit on CML-Free with the core topology.

### How this chapter uses the CCNA labs

The CCNA labs of Chapter 10 describe hypervisors, virtual machines, and containers (Lab
10.2), and those of Chapter 13 build IPsec VPNs (Lab 13.5). The labs of this chapter add
what ENCOR asks for beyond them: virtual switching, VRF-lite, a GRE tunnel protected with
IPsec, and the LISP and VXLAN concepts of the fabric.

### Where the labs run

- **Labs 16.2 and 16.3** run between r1 and r2 on the core topology of Chapter 999 and fit
  on CML-Free.
- **Lab 16.1** reads the emulator server `emu-003`, or the documentation of the emulator
  that you use; **Lab 16.4** is a paper lab.
- **On Packet Tracer,** an ISR4331 may accept the VRF and GRE lines; record which it
  rejects, and read the rest as a paper lab. Its command lists have no IKEv2: protect the
  tunnel of Lab 16.3 with an IKEv1 crypto map, as the Packet Tracer note of Lab 13.5 does,
  or read that part on paper.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4).
- For Lab 16.3, a router image that accepts IKEv2 and IPsec. Whether IOL-XE does was not
  checked, and the feature test of Lab 999.2 does not test it; step 4 of Lab 16.3 is the
  test. If the image rejects the crypto lines, run the IPsec part on Cat8000v for r1 and r2,
  or read it as a paper lab, and record which you did.
- For Lab 16.1, access to the emulator server, `emu-003`, or to the documentation of the
  emulator that you use.

## Design Considerations

- **A VRF is a separate routing table, not a separate box.** Each VRF has its own routes
  and its own interfaces, so the same subnet can exist in two VRFs. An interface address
  belongs to the table of its VRF, so moving the interface to another VRF clears it.
  VRF-lite carries several VRFs over one link with one subinterface for each; MPLS VPN
  carries them across a provider network with labels. Neither encrypts anything.
- **A tunnel adds a header and a hop.** GRE wraps a packet in a new IPv4 header and a GRE
  header, 24 bytes in all, so the IP MTU of a GRE tunnel over a 1500-byte link is 1476. To
  the routing table the tunnel is one hop, whatever the path under it.
- **Never route the tunnel destination through the tunnel.** If the best route to the
  tunnel destination points into the tunnel itself, the router detects recursive routing
  and takes the tunnel down. Learn the destination from the underlay only.
- **GRE carries, IPsec protects.** GRE can carry multicast and routing protocols but has no
  encryption; IPsec encrypts but, on its own, carries only unicast IP. GRE inside IPsec,
  with tunnel protection on the tunnel interface, gives both.
- **A hypervisor is where the virtual switch lives.** A virtual machine's interfaces end on
  a virtual switch inside the host (a Linux bridge, Open vSwitch, or a vendor switch), and
  that switch reaches the physical network through the host's own interfaces.
- **Overlays separate who from where.** LISP maps an endpoint identifier (EID) to a routing
  locator (RLOC), so a host keeps its address when it moves. VXLAN carries a Layer 2 segment
  in UDP across a routed underlay, with a 24-bit segment identifier, the VNI, for up to
  about 16 million segments where 802.1Q has 4094 VLANs.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Interface names are those of IOL:
translate them with the interface map of Lab 999.2. The addresses of these blocks are
outside the address plan of Chapter 999, except for the router link `172.16.0.0/30` and
the loopbacks `172.16.255.1` and `172.16.255.2`, which the plan gives to the routing labs.

**Block L, VRF-lite on r1.** Two VRFs, `RED` and `BLUE`, each with a subinterface of the
router link and a loopback, and both with the same addresses:

```text
vrf definition RED
 address-family ipv4
vrf definition BLUE
 address-family ipv4
interface Ethernet0/1.201
 encapsulation dot1Q 201
 vrf forwarding RED
 ip address 172.16.0.13 255.255.255.252
interface Ethernet0/1.202
 encapsulation dot1Q 202
 vrf forwarding BLUE
 ip address 172.16.0.13 255.255.255.252
interface Loopback201
 vrf forwarding RED
 ip address 172.16.254.1 255.255.255.255
interface Loopback202
 vrf forwarding BLUE
 ip address 172.16.254.1 255.255.255.255
ip route vrf RED 172.16.254.2 255.255.255.255 172.16.0.14
ip route vrf BLUE 172.16.254.2 255.255.255.255 172.16.0.14
```

r2 has the same lines with `172.16.0.14` on both subinterfaces, `172.16.254.2` on both
loopbacks, and routes to `172.16.254.1` through `172.16.0.13`.

**Block M, GRE between r1 and r2.** The underlay is the router link and the loopbacks; the
tunnel runs between the loopbacks and carries a second loopback on each router. On r1:

```text
interface Ethernet0/1
 ip address 172.16.0.1 255.255.255.252
interface Loopback0
 ip address 172.16.255.1 255.255.255.255
ip route 172.16.255.2 255.255.255.255 172.16.0.2
interface Loopback1
 ip address 172.16.251.1 255.255.255.255
interface Tunnel0
 ip address 172.16.252.1 255.255.255.252
 tunnel source Loopback0
 tunnel destination 172.16.255.2
ip route 172.16.251.2 255.255.255.255 172.16.252.2
```

r2 mirrors it: `172.16.0.2` on `Ethernet0/1`, `172.16.255.2` on `Loopback0` with a route to
`172.16.255.1` through `172.16.0.1`, `172.16.251.2` on `Loopback1`, `172.16.252.2` on
`Tunnel0` with destination `172.16.255.1`, and a route to `172.16.251.1` through
`172.16.252.1`.

**Block N, IPsec protection of Tunnel0, on r1.** IKEv2 with a pre-shared key. Choose the
key for your lab and do not write it in the evidence; `<LAB-PSK>` stands for it:

```text
crypto ikev2 keyring KR-R2
 peer R2
  address 172.16.255.2
  pre-shared-key <LAB-PSK>
crypto ikev2 profile IKEV2-R2
 match identity remote address 172.16.255.2 255.255.255.255
 identity local address 172.16.255.1
 authentication remote pre-share
 authentication local pre-share
 keyring local KR-R2
crypto ipsec profile GRE-PROTECT
 set ikev2-profile IKEV2-R2
interface Tunnel0
 tunnel protection ipsec profile GRE-PROTECT
```

r2 mirrors it with the same object names (`KR-R2`, `IKEV2-R2`, and the peer name `R2` stay
as they are, so the faults name the same objects on both routers), with `172.16.255.1` as
the peer and remote identity, `172.16.255.2` as its local identity, and the same key. The
IKEv2 proposal and policy are the smart defaults of IOS XE, so the block names none.

On Packet Tracer, r1's router link is `GigabitEthernet0/0/1` (see the interface map of Lab
999.2). Packet Tracer may accept VRF and GRE lines on an ISR4331; record which lines it
rejects, and read the rest as a paper lab.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| An interface lost its address after `vrf forwarding` | Entering `vrf forwarding` removes the IPv4 address of the interface | Enter `vrf forwarding` first, then the address; `show running-config interface` |
| `ping 172.16.254.2` fails although the VRF route exists | The ping ran in the global table | `ping vrf RED 172.16.254.2`, `show ip route vrf RED` |
| The tunnel flaps with a recursive routing message | The route to the tunnel destination points into the tunnel | `show ip route 172.16.255.2`, the log |
| The tunnel is up but nothing crosses it | No route into the tunnel, or a wrong destination on one side | `show interfaces Tunnel0`, `show ip route 172.16.251.2` |
| No IKEv2 SA forms | The keys, the identities, or the peer addresses differ | `show crypto ikev2 sa`, `debug crypto ikev2` for a short time |
| IPsec SAs form but counters stay at zero | Traffic does not use the tunnel | `show crypto ipsec sa`, `show ip route` |

## Security and Best Practices

- A VRF separates routing, not trust: traffic between VRFs still needs a firewall or a
  policy where they meet.
- Keep pre-shared keys out of shared files and evidence; prefer certificates for more than
  a few peers.
- Use IKEv2 and current algorithms; the smart defaults of IOS XE are a starting point, not a
  policy.
- Lower the TCP MSS on a tunnel (`ip tcp adjust-mss`) so that hosts do not depend on
  fragmentation.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 04](04-enterprise-wan-internet-edge-and-catalyst-sd-wan.md) for tunnels and
  VPNs, and [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md) for LISP
  and VXLAN in SD-Access.
- [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. What runs under a type 1 hypervisor, and what runs under a type 2? Give an example of
   each.
2. Where does a virtual machine's network interface end, and how does its traffic reach the
   physical network?
3. Two VRFs on one router have the same subnet. Why is there no conflict, and what does a
   ping need to name to test one of them?
4. Why does `vrf forwarding` remove the address of an interface?
5. What is the IP MTU of a GRE tunnel over a 1500-byte Ethernet link, and why?
6. What makes a GRE tunnel go down with a recursive routing message?
7. What does GRE add that IPsec alone lacks, and what does IPsec add to GRE?
8. What does LISP map to what, and what does that let a host do?
9. What does VXLAN carry, in what, and how many segments can its identifier name?

## Hands-On Lab

### Lab 16.1 — Device virtualization: hypervisors, virtual machines, and virtual switching

**Goal.** Tell the two types of hypervisor apart, and trace how a virtual machine's traffic
leaves its host, using the emulator that runs the lab.

| Objective | Topic |
| --- | --- |
| 2.1.a | Hypervisor type 1 and 2 |
| 2.1.b | Virtual machine |
| 2.1.c | Virtual switching |

**Uses.** r1 at the baseline, and the emulator server `emu-003` or the documentation of
your emulator. The lab reads them and changes nothing.

**Configure.** Nothing. Read the lab:

1. On r1, read `show version` and `show platform` (if the image accepts it; record it if
   not), and note what the router says about the
   hardware it runs on.
2. On the emulator, find out what runs r1: a virtual machine, a container, or a process on
   the host. Note how you found out (the node definition, the emulator's documentation, or
   the process list of the host).
3. Find where r1's uplink, `e0/0`, meets the Admin segment: the external connector, cloud,
   or bridge of Chapter 999, and the host interface behind it.

**Positive test.** Draw the path of a packet from r1 `e0/0` to `gw-201`, through every
virtual and physical switch on the way, and label each one. Say whether your emulator runs
on a type 1 hypervisor (on the hardware, such as ESXi or KVM on a Linux host) or a type 2
hypervisor (an application on a desktop operating system, such as VMware Workstation or
VirtualBox), and whether it nests one inside the other.

**Negative test.** Answer without running: if the virtual switch between r1 and the Admin
segment stopped forwarding, what would r1 see on `e0/0` (the line protocol may stay up),
and which test of Lab 999.1 would fail first?

**Paper part.** Answer, naming your source:

1. What a virtual machine has that a container does not (its own kernel), and what that
   costs in memory and start time.
2. Why Cat8000v runs as a virtual machine and IOL as a process, and what each needs from
   the host.
3. What a virtual switch does that a physical switch also does (learning, forwarding,
   VLAN tags), and what it usually lacks (spanning tree toward the physical network).

**Evidence.** The outputs of step 1, how you found out what runs r1, your drawing with its
labels, and your answers.

**Return to baseline.** None: the lab changes nothing.

### Lab 16.2 — VRF-lite: two routing tables on one router

**Goal.** Run two VRFs with the same addresses between r1 and r2, and prove that neither
sees the other or the global table.

| Objective | Topic |
| --- | --- |
| 2.2.a | VRF |

**Uses.** r1 and r2, from the baseline, and their router link `e0/1`.

**Configure.**

1. Enter Block L on r1, and its mirror on r2.
2. Read the result on both routers:

   ```text
   show vrf
   show ip route vrf RED
   show ip route vrf BLUE
   show ip interface brief
   ```

**Positive test.** `show vrf` lists `RED` and `BLUE` with their interfaces. Each VRF's
table holds its connected subnet, its loopback, and its static route, and the global table
holds none of them. From r1, `ping vrf RED 172.16.254.2 source Loopback201` and `ping vrf
BLUE 172.16.254.2 source Loopback202` succeed, and `show ip interface brief` lists
`172.16.0.13` twice without a complaint.

**Negative test.** Undo each fault before the next.

1. **The global table.** From r1, `ping 172.16.254.2` with no VRF. It fails: the global
   table has no route of its own to it, so the default route of the baseline sends it
   toward `gw-201`, which routes `172.16.0.0/16` back to r1 (the shared-lab route of Lab
   999.1). `show ip route 172.16.254.2`
   shows the default route, not the VRF route.
2. **Order of commands.** On r1, under `Ethernet0/1.201`, enter `vrf forwarding BLUE`.
   Record the message: IOS XE removes the IPv4 address when the VRF of an interface
   changes. Read `show ip vrf interfaces`, then put it back: `vrf forwarding RED` and the
   address again.
3. **A missing VRF route.** On r1, remove the static route of `BLUE` (`no ip route vrf
   BLUE 172.16.254.2 255.255.255.255 172.16.0.14`). `ping vrf BLUE 172.16.254.2` now fails
   while `ping vrf RED 172.16.254.2` still succeeds: a route in one VRF does nothing for
   another. Put the `BLUE` route back.
4. **Mismatched tags.** On r2, change `Ethernet0/1.202` to `encapsulation dot1Q 203`. The
   `BLUE` ping fails: r1 tags `BLUE` 202 and r2 now listens on 203. Put 202 back, then
   check with `show ip vrf interfaces` that the subinterface kept its VRF and address, and
   enter them again if not.

**Evidence.** The outputs of step 2, the pings of the positive test, the message of fault
2, and the result of each fault.

**Return to baseline.** Lab 999.4.

### Lab 16.3 — GRE and IPsec: a protected tunnel between r1 and r2

**Goal.** Build a GRE tunnel between r1 and r2, protect it with IPsec, and see the two
classic faults: recursive routing and a failed IKE negotiation.

| Objective | Topic |
| --- | --- |
| 2.2.b | GRE and IPsec tunneling |

**Uses.** r1 and r2, from the baseline, and their router link `e0/1`.

**Configure.**

1. Enter Block M on r1, and its mirror on r2.
2. Read the tunnel on both routers:

   ```text
   show interfaces Tunnel0
   show ip route 172.16.251.2
   ```

3. Prove the tunnel works without IPsec (the positive test, part 1).
4. Enter Block N on r1, and its mirror on r2. If the image rejects a crypto line, record
   it, and follow the prerequisites: Cat8000v or a paper lab for the rest.
5. Read the protection on both routers:

   ```text
   show crypto ikev2 sa
   show crypto ipsec sa
   show crypto session
   ```

**Positive test.**

1. Without IPsec: `Tunnel0` is up/up, `show interfaces Tunnel0` reports GRE/IP with the
   loopbacks as source and destination, and `ping 172.16.251.2 source Loopback1` from r1
   succeeds. `show ip interface Tunnel0` gives an IP MTU of 1476 bytes. `traceroute
   172.16.251.2 source Loopback1` shows one hop, `172.16.252.2`.
2. With IPsec: `show crypto ikev2 sa` shows one SA in state `READY`, and after the ping
   again, the `#pkts encaps` and `#pkts decaps` counters of `show crypto ipsec sa` grow.
   Read the IP MTU of `Tunnel0` again and record it: tunnel protection adds the IPsec
   overhead, so expect a smaller value.

**Negative test.** Undo each fault before the next.

The default routes of the baseline would carry a misrouted tunnel packet out to the shared
lab: r1's points at `gw-201`, and r2's at r1. Faults 1 and 3 remove the default route of the
router they change first, and put it back last.

1. **Recursive routing.** Remove protection first (`no tunnel protection ipsec profile
   GRE-PROTECT` on both). On r1, remove the default route (`no ip route 0.0.0.0 0.0.0.0
   10.200.0.65`), then enter `ip route 172.16.255.2 255.255.255.255 Tunnel0
   10`, then remove the underlay route `ip route 172.16.255.2 255.255.255.255 172.16.0.2`.
   The tunnel's destination now routes through the tunnel itself: record the recursive
   routing message (`%TUN-5-RECURDOWN`) in the log and the state of `Tunnel0`: with no
   other route to `172.16.255.2`, the tunnel stays down. Put the underlay route back,
   remove the tunnel route, and put the default route back. Then put protection back on
   both.
2. **Wrong key.** On r2, change the key of `KR-R2` to another value, and clear the session
   (`clear crypto session`). The IKEv2 SA does not form, the ping fails, and `Tunnel0` may
   still show up/up, because GRE has no keepalive by default. Record what `show crypto
   ikev2 sa` and the log show, then put the right key back.
3. **Wrong destination.** Work on r2 from its console, or SSH to r1 and from there to
   `172.16.99.2`: without its default route, r2 cannot answer an SSH session from the
   Admin segment. On r2, remove the default route (`no ip route 0.0.0.0 0.0.0.0
   172.16.99.1`), then change the tunnel destination to `172.16.255.9`. `Tunnel0` on r2
   goes down: it has no route to that destination. On r1 it stays up/up, as in fault 2.
   The IPsec SA does not form, because r2's GRE flow now goes to another address (the
   IKEv2 SA may or may not), and the ping fails. Record both tunnel states, `show crypto
   ikev2 sa`, and `show crypto ipsec sa`, then put the destination and the default route
   back.

**Evidence.** The outputs of steps 2 and 5, the pings and the traceroute of the positive
test, the IP MTU before and after protection, any rejected crypto line, and for each fault
the log message and the tunnel state. Leave the key out.

**Return to baseline.** Lab 999.4.

### Lab 16.4 — LISP and VXLAN: identity, location, and Layer 2 over Layer 3

**Goal.** Explain how LISP and VXLAN virtualize the network, and where each appears in a
Cisco design.

| Objective | Topic |
| --- | --- |
| 2.3.a | LISP |
| 2.3.b | VXLAN |

**Uses.** No lab node. A paper lab, with [Chapter 09](09-catalyst-center-sd-access-assurance-and-operations.md)
and Cisco's documentation of LISP and VXLAN.

**Configure.** Nothing. Redraw the lab of Chapter 999 with sw1, sw2, and sw3 as LISP sites:
mark the endpoint identifiers (the addresses of pc1, pc2, and srv3), the routing locators
(a loopback of each switch), and a map server and map resolver.

**Positive test.** Answer, and mark each answer on your drawing:

1. What an ingress tunnel router does when pc1 sends to pc2 and it has no mapping: the map
   request, the map reply, and the cache.
2. What the map server stores, and who registers with it.
3. What changes when pc1 moves from sw3 to sw2: its EID stays, its RLOC changes, and who
   learns of it.
4. What a VXLAN header holds (the 24-bit VNI and flags), what carries it (UDP, port 4789),
   and what the outer headers address (the tunnel endpoints, VTEPs).
5. How a VTEP learns where a remote MAC address lives: flood and learn, or a control plane
   such as BGP EVPN or, in SD-Access, LISP.

**Negative test.** Say what a VXLAN overlay needs from the underlay MTU (the outer headers
add 50 bytes), and what a host sees if the underlay cannot carry it. Then say why VLAN 10 of
this lab could not stretch across a routed core without an overlay.

**Evidence.** Your drawing and answers, with the source of each answer.

**Return to baseline.** None.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

Domain 2.0 of ENCOR asks you to describe device and network virtualization and to build
data path virtualization. The emulator that runs the lab is itself the example of device
virtualization (Lab 16.1). r1 and r2 carry two VRFs with the same addresses over one link
(Lab 16.2) and a GRE tunnel protected by IPsec (Lab 16.3), and LISP and VXLAN are studied
on paper (Lab 16.4).

- [ ] Can tell a type 1 hypervisor from a type 2, and a virtual machine from a container.
- [ ] Can trace a virtual machine's traffic through its virtual switch.
- [ ] Can configure VRF-lite and test each VRF on its own.
- [ ] Can configure GRE with IPsec protection, and recognize recursive routing and a failed
      IKE negotiation.
- [ ] Can explain what LISP maps and what VXLAN carries.

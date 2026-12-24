# Chapter 10: CCNA Labs — Network Infrastructure and Connectivity

## Learning Objectives

- Diagnose interface and cable faults from interface status, counters, and logs.
- Describe hypervisors, virtual machines, and containers by inspecting the lab's own
  emulator server.
- Troubleshoot IPv4 addressing and subnetting, and IPv6 addressing with modified EUI-64.
- Describe the wireless principles the exam names: band and channel, RF, security
  protocols, and interference.
- Troubleshoot wired and wireless client connectivity on Linux, Windows, and macOS.
- Troubleshoot an IOS DHCPv4 server, a relay, and a client.

## Theory and Architecture

Domain 1.0 of the CCNA 200-301 v2.0 exam topics, *Network Infrastructure and
Connectivity*, is 25 percent of the exam. It has seven objectives, and this chapter has one
lab for each. All labs run on the CCNA lab of [Chapter 999](999-ccna-lab-infrastructure.md)
and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 10.1 | 1.1 Diagnose interface and cable (copper and fiber) issues such as collisions, errors, mismatched duplex, speed, distance, interface, signal levels, pin out, and cable types | Configure and troubleshoot (logical faults), and a paper part |
| 10.2 | 1.2 Describe the role and function of hypervisors, virtual machines, and containers | Observe |
| 10.3 | 1.3 Troubleshoot IPv4 address configuration, assignment, and subnetting (public and private) | Configure and troubleshoot |
| 10.4 | 1.4 Troubleshoot IPv6 address configuration, assignment, and prefix sizing (unicast and modified EUI 64) | Configure and troubleshoot |
| 10.5 | 1.5 Describe wireless principles | Observe, or a paper lab |
| 10.6 | 1.6 Troubleshoot wired and wireless client connectivity (IP configuration, network reachability, and wireless security parameters on Windows, MacOS, and Linux) | Troubleshoot |
| 10.7 | 1.7 Troubleshoot DHCPv4 client, server, and relay on IOS devices | Configure and troubleshoot |

A **configure** lab sets something up, proves it with a positive test, and breaks it on
purpose in a negative test, undoing each fault before the next. An **observe** lab, for an
objective that asks you to describe, reads the lab's own systems and records what it finds.
A **paper lab** reads captured outputs when the platform has no device to run on.

### Why the routed parts run on the routers

Labs 10.3 to 10.7 need a gateway for VLAN 10. In the final design that is HSRP on sw1 and
sw2 (Chapter 12, objective 3.4). Whether a switch image routes is something Lab 999.2 has
you test, and it may not, so these labs give r1 a temporary subinterface, `e0/2.10`, as the gateway of VLAN
10. The trunk from sw1 to r1 already carries VLAN 10. Lab 10.6 adds `e0/2.30` in the same
way, so that pc1 can reach the DNS server, srv3. A reset to the baseline removes them.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), unless its Uses line says it
  continues from the lab before it. The Return to baseline step of each lab puts the lab
  there (Lab 999.4); if you skipped it, reset first.
- The routes of Lab 999.1 on the shared lab, for any step that reaches `10.200.0.65` or
  uses your own computer on the shared lab. Packet Tracer has no shared lab: each such step
  gives a Packet Tracer alternative.
- For Labs 10.5 and 10.6, a platform for the wireless topology (Chapter 999, *The wireless
  topology*). Packet Tracer is the first choice.
- A shell with root rights on the Linux nodes. On images where you log on as an ordinary
  user, such as the CML Desktop node, put `sudo` before the commands that change settings.
- pc2 runs Alpine, and the CML Desktop node is probably Alpine-based too (not checked). They
  may have the busybox versions of `ip` and `ping`: if an option is rejected, install the
  full tools (`apk add iproute2 iputils`). Their DHCP client is busybox `udhcpc`.

## Design Considerations

- **Emulators have no cables.** An emulator has no physical layer, so Lab 10.1 stages the
  faults an emulator can show (an administratively down port, a mode mismatch, a native
  VLAN mismatch, an error-disabled port, and duplex and speed where the image accepts them)
  and reads the counters. Whether an IOL interface accepts `speed` and `duplex`, and how
  the far end of a shut IOL link reports its state, was not checked; record what yours does.
- **Describe objectives use what is at hand.** `emu-003` is a hypervisor guest that itself
  runs virtual machines or containers, which makes it the subject of Lab 10.2.
- **Wireless depends on the platform.** Cisco's pages disagree on whether CML has access
  point and wireless client images (Chapter 999). Lab 10.5 runs on Packet Tracer, on CML
  where your release has those nodes or you have a physical access point, and is a paper lab
  otherwise. None of its controller steps was checked against the documentation of a
  platform.
- **Windows and macOS clients are your own.** pc1 and pc2 are Linux. For Lab 10.6, run the
  Windows and macOS commands on your own computer or a VM you supply, connected to the
  shared lab, and record which you used.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999.
Interface names are those of IOL: translate them with the interface map of Lab 999.2. The
placeholders are those of Chapter 999, and on a Linux node `<IF>` is its interface, read with
`ip link` (often `eth0`).

Two blocks recur. The labs refer to them by name.

**Block A, r1 gateway for VLAN 10:**

```text
interface Ethernet0/2.10
 encapsulation dot1Q 10
 ip address 172.16.10.1 255.255.255.0
```

**Block B, pc1 static address (Linux, as root):**

```text
ip -4 addr flush dev <IF>
ip addr add 172.16.10.100/24 dev <IF>
ip route replace default via 172.16.10.1
```

To give pc1 another address in a fault, run Block B with that address and prefix length
in the second line. Stop any DHCP client on pc1 first, or it can replace the static
address: `pkill udhcpc` on Alpine, `dhclient -r <IF>` with dhclient, or `dhcpcd -k <IF>` with
dhcpcd. If NetworkManager manages `<IF>` (`nmcli dev status` shows it as connected), run
`nmcli dev set <IF> managed no` first. On Packet Tracer, set the same values in the PC's IP
Configuration window.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| `administratively down` | The port is shut down | `show interfaces status`, `show running-config interface` |
| `down/down` on one end only | The other end is shut, or the link is not connected in the topology | `show interfaces` on both ends, the link in the emulator |
| `err-disabled` | A protection, such as BPDU guard, shut the port | `show interfaces status err-disabled`, the log |
| A trunk is missing from `show interfaces trunk` | One end is an access port | `show interfaces switchport` on both ends |
| `%CDP-4-NATIVE_VLAN_MISMATCH` or `%SPANTREE-2-RECV_PVID_ERR` | The native VLAN differs between the ends | `show interfaces trunk` on both ends, `show spanning-tree inconsistentports` |
| `%SPANTREE-7-RECV_1Q_NON_TRUNK` | An access port receives the 802.1Q BPDUs of a trunk | `show interfaces switchport` on both ends, `show spanning-tree inconsistentports` |
| Ping to the gateway fails from a host | Wrong mask, wrong gateway, or wrong VLAN | The host's address and route, `ip neigh`, `show vlan brief` |
| No IPv6 address from SLAAC on a host | No router advertisement on the link, or the host ignores them | `show ipv6 interface` on the router, `accept_ra` and `autoconf` on the host |
| No DHCP lease | No relay, no route back to the relay, or an exhausted pool | `show ip dhcp binding`, `show ip dhcp pool`, `show ip dhcp server statistics` |

## Security and Best Practices

- Leave unused ports shut down and in an unused VLAN; Chapter 11 does this with the
  edge-port labs.
- A DHCP server that answers on a VLAN it should not is a risk; Chapter 13 adds DHCP
  snooping.
- Use WPA3 where clients support it; Lab 10.5 compares it with WPA2.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- [Chapter 999](999-ccna-lab-infrastructure.md), the CCNA lab.

**Knowledge checks:**

1. One end of a link shows `administratively down/down`. Which end holds the fault, and which
   command clears it?
2. What is the usable host range of `172.16.10.128/25`, and why can `172.16.10.200/25` not use
   `172.16.10.1` as its gateway?
3. Derive the modified EUI-64 interface ID of the MAC address `aabb.cc00.0110`.
4. Why does a relay need a route back from the DHCP server?
5. Which 2.4 GHz channels do not overlap, and why does that matter?
6. What is the difference between a type 1 and a type 2 hypervisor?
7. Which Windows command shows the authentication type and cipher of a Wi-Fi connection?
8. What is the longest twisted-pair copper run that Ethernet allows, and which kind of fiber
   suits a 10 km link?

## Hands-On Lab

### Lab 10.1 — Interface and cable issues: status, counters, mismatches, and err-disabled

**Goal.** Read the state of an interface from its status and counters, and find the cause
of a link that does not come up or does not carry traffic.

| Objective | Topic |
| --- | --- |
| 1.1 | Diagnose interface and cable (copper and fiber) issues such as collisions, errors, mismatched duplex, speed, distance, interface, signal levels, pin out, and cable types |

**Uses.** sw1, sw2, and sw3, at the baseline.

**Configure.**

1. On sw3, shut down `Ethernet0/1`, the link to sw2, so that the link from sw1 is sw3's only
   path. Otherwise sw3 stays reachable through sw2 and the faults below do not show.
2. On sw1, record the healthy state of the sw1 to sw3 link. Read the status pair (line status and
   protocol status), the speed and duplex, and whether they were negotiated:

   ```text
   show interfaces Ethernet0/3
   show interfaces status
   show interfaces trunk
   show interfaces counters errors
   ```

   If the image rejects `show interfaces counters errors`, read the error lines of `show
   interfaces Ethernet0/3` instead.
3. Clear the counters on sw1 so the later faults stand out: `clear counters Ethernet0/3`,
   and press Enter to confirm.

**Positive test.** The link is `up/up` on both ends, `show interfaces trunk` lists it on both
switches, and the error counters (input errors, CRC, collisions, late collisions) stay at
zero while you ping sw3 from sw1 (`ping 172.16.99.13 repeat 100`).

**Negative test.** Stage each fault on sw3's `Ethernet0/0`, read it, and undo it before the
next. Work on sw3 from its console: while a fault is staged, sw3 cannot be reached over the
network. In faults 1 to 4, the ping from sw1 to `172.16.99.13` fails; in fault 5, record any
loss. Faults 2 and 3 are trunk faults, which Chapter 11 covers in depth (objective 2.1);
here they are read as interface symptoms.

1. `shutdown`. sw3 shows the port `administratively down/down`. On a real link sw1 shows
   `down/down`; an emulator may keep sw1's end up. Record what yours shows. Undo with `no
   shutdown`.
2. `switchport mode access`. The link stays up. sw1 still lists `Ethernet0/3` as a trunk,
   because it is set to `switchport mode trunk`, but sw3 no longer does, and VLAN 99 no
   longer crosses the link. Expect a CDP native VLAN mismatch (999 against 1) and
   `%SPANTREE-7-RECV_1Q_NON_TRUNK`, with sw3's port blocked as type inconsistent in `show
   spanning-tree inconsistentports`; record the messages you get. Undo with `switchport mode
   trunk`.
3. `switchport trunk native vlan 99`. Read the CDP native VLAN mismatch message and the
   spanning-tree message on both switches, and `show spanning-tree inconsistentports`. Undo
   with `switchport trunk native vlan 999`.
4. `spanning-tree bpduguard enable`. The BPDUs from sw1 put the port in `err-disabled`. If
   `show spanning-tree root` on sw3 says that sw3 itself is the root, sw1 sends none on this
   link: enter the command on sw1's `Ethernet0/3` instead. Read
   `show interfaces status err-disabled` and the log. Undo with `no spanning-tree
   bpduguard enable`, then `shutdown` and `no shutdown`.
5. `speed 10`, then `duplex half`. If the image accepts them, read the duplex and speed
   lines of `show interfaces` on both ends, any `%CDP-4-DUPLEX_MISMATCH` message, and any
   change to the collision counters. Undo with `speed auto` and `duplex auto` (or `no speed`
   and `no duplex`). If the image rejects them, record that the emulator cannot show this
   fault, and record the symptoms of a duplex mismatch (late collisions on the half-duplex
   end, CRC errors and runts on the full-duplex end) instead.

**Paper part: cables and signal levels.** An emulator has no cables, so answer these from
vendor documents or your own hardware, and name the source of each fact:

1. Copper: the cable categories, the 100 m limit of a twisted-pair run, the T568A and T568B
   pin outs, a straight-through against a crossover cable, and what Auto-MDIX does.
2. Fiber: multimode against single-mode, the reach of each, and common optic types (for
   example 1000BASE-SX and 1000BASE-LX).
3. Signal levels: what `show interfaces transceiver detail` reports, the receive and
   transmit power in dBm against the alarm and warning thresholds. If you have a switch with
   an optic, capture it.

Then name the cause of each of these faults: a receive power below the low alarm threshold;
no link between two switches with Auto-MDIX off and a straight-through cable; late
collisions on one end and CRC errors on the other; and a 150 m copper run that links but
takes errors.

**Evidence.** The output of step 2, the ping and counters of the positive test, for each
fault of the negative test the status line of both ends, the log messages, the counters, and
the ping result, with a note of any command the image rejected, and your answers to the
paper part.

**Return to baseline.** Lab 999.4.

### Lab 10.2 — Hypervisors, virtual machines, and containers

**Goal.** Describe the layers of virtualization by finding each one in the lab.

| Objective | Topic |
| --- | --- |
| 1.2 | Describe the role and function of hypervisors, virtual machines, and containers |

**Uses.** `emu-003` and the hypervisor that runs it. On Packet Tracer, a paper lab.

**Observe.** This lab configures nothing. Open a shell on `emu-003`: on CML, the terminal of
its Cockpit web console (port 9090, with the system administrator account set at install),
or its console; on the others, SSH. The commands of step 2 may need `sudo`. If you run CML on
bare metal, `emu-003` is the physical host and there is no hypervisor layer below it; record
that instead of step 1.

1. Name the hypervisor that runs `emu-003` and say whether it is type 1 (bare metal) or
   type 2 (hosted on an operating system).
2. On `emu-003`, find how the lab nodes run. On a Linux host, `ps -ef` and, where present,
   `virsh list --all` (KVM virtual machines) and `docker ps` (containers). On containerlab,
   `containerlab inspect --all`. On CML, the node list of the GUI and the node type of each
   node. Record which nodes are virtual machines and which are containers or processes.
3. For one virtual machine node and one container node, record its memory, its CPUs, and
   whether it boots its own kernel. If the platform has no container nodes (CML-Free may
   not), an IOL node, which runs as a process on the host, stands in for the container.
4. Find the virtual switching: how the hypervisor connects `emu-003` to the Admin network
   (a virtual switch or port group), and how `emu-003` connects the lab nodes to each other
   (Linux bridges, `ip link show type bridge`, or the platform's own).

**Positive test.** Your record places each layer: the physical host, the hypervisor,
`emu-003` as a virtual machine, and the lab nodes as virtual machines, containers, or
processes inside it, with nested virtualization where a virtual machine runs inside
`emu-003`, and the virtual switches between them.

**Negative test.** Stop pc2 and show that only it stops: the other nodes and `emu-003` keep
running. Compare the isolation of a virtual machine (its own kernel) with that of a container
(a shared kernel), from your step 3. Where the platform has a container node, run `uname -r`
in it and on `emu-003`: they match, because a container shares the host's kernel, while a
virtual machine node reports its own.

**Evidence.** The outputs of steps 2 and 4, your record of steps 1 and 3, the node states
before and after you stop pc2, and a sketch of the layers.

**Return to baseline.** Start pc2 again. On CML, Stop keeps a node's state and only Wipe
erases it; if the platform erased pc2, run Lab 999.4.

### Lab 10.3 — IPv4 addressing and subnetting

**Goal.** Address a host and its gateway, subnet a block, and find the fault when the mask,
the address, or the gateway is wrong.

| Objective | Topic |
| --- | --- |
| 1.3 | Troubleshoot IPv4 address configuration, assignment, and subnetting (public and private) |

**Uses.** r1, sw1, sw2, sw3, and pc1. sw2 carries no lab setting, but spanning tree may send
the traffic through it.

**Configure.**

1. On r1, Block A.
2. On pc1, Block B.
3. Work out on paper, before any test:
   - The private ranges of RFC 1918 (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), and
     which of them the lab uses.
   - Whether each of `10.200.0.65`, `172.16.10.100`, `172.32.0.1`, and `8.8.8.8` is private
     or public, and why a private address needs NAT (Chapter 13) to reach the internet.
   - How pc1 gets its address in this lab (static, Block B) and in Lab 10.7 (DHCP), and
     what each method needs on the host and on the network.
   - The network, broadcast, and host range of `172.16.10.0/24`, `172.16.10.128/25`, and
     `172.16.10.96/27`, and which of them contains `172.16.10.100` and `172.16.10.200`.
   - A VLSM plan that splits `172.16.40.0/24` into subnets for 100, 50, and 20 hosts and
     two point-to-point links, largest first, with no overlap.

**Positive test.** From pc1, `ping 172.16.10.1` succeeds, and on r1 `show ip interface brief`
shows `Ethernet0/2.10` up with `172.16.10.1`, and `show ip arp` lists `172.16.10.100`.

**Negative test.** Faults 1 to 3 are on pc1 (Block B with the address shown) and fault 4 is
on r1. Predict each result from your step 3, test, and restore Block B before the next. The
results below are those of Linux; a Packet Tracer PC may accept or refuse differently, so
record what it does:

1. Address `172.16.10.200/25`, gateway `172.16.10.1`: Linux refuses the default route,
   because `172.16.10.1` is not in `172.16.10.128/25`, and pc1 cannot reach r1.
2. Address `172.16.10.100/27`: its subnet is `172.16.10.96/27` (`.97` to `.126`), so
   `172.16.10.1` is not on the link. Linux refuses the default route through it, and a ping
   to it fails with *Network is unreachable*.
3. Address `172.16.10.255/24`, the broadcast address of the subnet. Linux accepts it, but
   the ping to r1 fails. Record `ip neigh` on pc1 and `show ip arp` on r1 to see where it
   stops: r1 is not expected to accept the broadcast address as a host.
4. On r1, change the mask of `Ethernet0/2.10` to `255.255.255.128`: pc1 at `.100/24` still
   reaches r1. Then run Block B on pc1 with `172.16.10.200/24`. pc1 sees `172.16.10.1` on its
   link, but r1 sees `.200` outside its `/25` and does not answer its ARP request, so the
   ping fails. Read `ip neigh` on pc1 and `show ip arp` on r1, explain the result from the
   two masks, then restore `255.255.255.0` and Block B.

**Evidence.** Your worksheet of step 3, the outputs of the positive test, for faults 1 to 3
pc1's address, route, and neighbors (`ip addr`, `ip route`, `ip neigh`) with the ping result
and your prediction, and for faults 3 and 4, r1's `show ip arp` and `show ip interface
brief`.

**Return to baseline.** Lab 999.4.

### Lab 10.4 — IPv6 addressing and modified EUI-64

**Goal.** Give an interface an IPv6 address by modified EUI-64, check it by hand, classify
IPv6 address types, and find the fault when a host gets no address from SLAAC.

| Objective | Topic |
| --- | --- |
| 1.4 | Troubleshoot IPv6 address configuration, assignment, and prefix sizing (unicast and modified EUI 64) |

**Uses.** r1, sw1, sw2, sw3, and pc1. On Packet Tracer, set pc1's IPv6 Configuration to
Automatic in place of step 5, read it with `ipv6config`, and in negative test 3 set the
address as static. Packet Tracer builds the interface ID by EUI-64 only.

**Configure.**

1. On r1, Block A, then (r1 has `ipv6 unicast-routing` from the baseline):

   ```text
   interface Ethernet0/2.10
    ipv6 address fd00:db8:3:10::/64 eui-64
   ```

2. Read the result with `show ipv6 interface Ethernet0/2.10` and the MAC address with
   `show interfaces Ethernet0/2`. IOS lists the `fd00:` address under *Global unicast
   address(es)*, though it is a unique local address (step 4).
3. Work out the modified EUI-64 interface ID by hand: split the 48-bit MAC address in half,
   insert `fffe` between the halves, and invert the universal/local bit, which is the
   second-lowest bit of the first byte (value `0x02`). For `aabb.cc00.0110`: `aabbcc` and
   `000110` become `aabb:ccff:fe00:0110`, and `aa` becomes `a8`, so the interface ID is
   `a8bb:ccff:fe00:110`. Do the same for r1's MAC address, and compare it with the
   `fd00:` address and the link-local address that r1 shows.
4. Classify every address in `show ipv6 interface Ethernet0/2.10`: unique local (`fc00::/7`;
   RFC 4193 asks for a random 40-bit Global ID, which the lab's `fd00:db8:3` is not),
   link-local (`fe80::/10`), and the multicast groups (`ff02::1`, `ff02::2`, and the
   solicited-node group `ff02::1:ff..`). With EUI-64 the two addresses share their last 24
   bits, so one solicited-node group serves both. Add global unicast (`2000::/3`) and
   anycast to your notes, with what each is for. Objective 1.4 names unicast addresses; the
   multicast and anycast types support this step and are not named in it.
5. On pc1, let the kernel take router advertisements and build an address from them: `sysctl -w
   net.ipv6.conf.<IF>.accept_ra=1` (or `2` if forwarding is on for that interface) and `sysctl
   -w net.ipv6.conf.<IF>.autoconf=1`. Bring the interface down and up (`ip link set <IF> down`,
   then `ip link set <IF> up`). That removes pc1's IPv4 default route, and a network manager
   may remove the address too, so run Block B afterward. Its `-4` keeps the IPv6 addresses. If
   NetworkManager or systemd-networkd manages the interface, it may override these settings;
   set IPv6 to automatic in it instead.
6. On paper:
   - Prefix sizing: a `/48` for a site, a `/56` for a small site, a `/64` for every LAN
     (SLAAC and EUI-64 need it), and a `/127` for a point-to-point link (RFC 6164). How many
     `/64` subnets fit in a `/56` and in a `/48`?
   - Assignment: static, SLAAC, stateless DHCPv6 (an address by SLAAC, and other settings
     such as the DNS server by DHCPv6), and stateful DHCPv6, and which flag of a router
     advertisement (M or O) selects each DHCPv6 method.

**Positive test.** r1 shows a `fd00:db8:3:10:` address ending in your hand-derived interface
ID, and pc1 shows an address in `fd00:db8:3:10::/64` from SLAAC (`ip -6 addr`) and a default
route through r1's link-local address (`ip -6 route`). Linux may build its interface ID by a
stable-privacy method instead of EUI-64; record which it used. From pc1, `ping -6` r1's
`fd00:` address succeeds.

**Negative test.** Stage each fault, then undo it:

1. On r1, `ipv6 nd ra suppress all` on `Ethernet0/2.10`. Restart pc1's interface: it gets
   no SLAAC address and no default route. Remove the command. Packet Tracer may not accept
   the `all` keyword; try `ipv6 nd ra suppress`. Without `all`, a router still answers a
   router solicitation, so a PC may still get an address: record that.
2. On r1, try `ipv6 address fd00:db8:3:12::/80 eui-64`, a prefix that does not overlap the
   `/64` already on the interface, so that a refusal is about the length. Record whether IOS
   rejects it or what address it builds, and why EUI-64 needs a 64-bit prefix. Remove it.
3. On pc1, stop SLAAC and remove what it learned: `sysctl -w net.ipv6.conf.<IF>.accept_ra=0`,
   `ip -6 addr flush dev <IF> scope global`, and `ip -6 route del default`. Add
   `fd00:db8:3:11::100/64` by hand and ping r1's `fd00:` address (from Configure step 2)
   from it: `ping -6 -I fd00:db8:3:11::100 <R1-ULA>`, where `<R1-ULA>` is that address. The
   ping fails. Record the error and `ip -6 route get <R1-ULA>`: *Network is unreachable*
   means pc1 has no route; if a route to `fd00:db8:3:10::/64` survived the flush, the
   request leaves, and the failure is that r1 has no route back to `fd00:db8:3:11::/64`.

**Evidence.** `show ipv6 interface Ethernet0/2.10`, your EUI-64 worksheet, address-type
notes, and the answers of step 6, pc1's `ip -6 addr` and `ip -6 route` in each state, and the results of the negative
tests.

**Return to baseline.** Lab 999.4.

### Lab 10.5 — Wireless principles

**Goal.** Describe bands and channels, RF, security protocols, and interference with the
evidence of a controller, an access point, and a client, or of captured outputs.

| Objective | Topic |
| --- | --- |
| 1.5.a | Band and channel selection |
| 1.5.b | RF characteristics |
| 1.5.c | Security protocols |
| 1.5.d | Cause of interference |

**Uses.** The wireless topology of Chapter 999: r1, sw1, sw3, pc1, the controller, one access
point, and `wc1`. On Packet Tracer, a WLC, a lightweight access point with its power adapter
plugged in, and a laptop with a wireless module as `wc1`. On CML, the 9800-CL, with access
point and wireless client nodes if your release has them, or a physical access point and
client. The 9800-CL is on the supplemental image ISO and needs 4 vCPUs and 8 GB of memory for
the local mode this lab uses; whether CML-Free accepts it was not checked. If none of these
is available, a paper lab: this volume supplies no captured outputs, so read the sample
outputs in Cisco's configuration guides for the 9800 and for AireOS controllers.

**Configure.** The commands for the 9800-CL follow Cisco's [minimum bootstrap
guide](https://www.cisco.com/c/en/us/support/docs/wireless/catalyst-9800-series-wireless-controllers/217368-cooking-recipe-minimum-bootstrap-cli-co.html).
No step was run; record the path you took.

1. From the baseline, stop r2, sw2, and pc2. On r1, Block A, and DHCP pools for VLAN 99 (the
   access point) and VLAN 10 (`wc1`). The VLAN 10 pool starts at `.110`, so that a lease
   never takes pc1's static `.100` in Lab 10.6:

   ```text
   ip dhcp excluded-address 172.16.99.1 172.16.99.99
   ip dhcp excluded-address 172.16.10.1 172.16.10.109
   ip dhcp pool VLAN99
    network 172.16.99.0 255.255.255.0
    default-router 172.16.99.1
   ip dhcp pool VLAN10
    network 172.16.10.0 255.255.255.0
    default-router 172.16.10.1
   ```

2. Stop sw1 and sw3 first if the platform does not allow link changes on running nodes.
   Delete the link from sw1 `e0/2` to sw2 `e0/2` and the link from sw3 `e0/3` to pc2.
   Connect the controller to sw1 `e0/2` and the access point to sw3 `e0/3`. With a physical
   access point on CML, leave out the access point's link and sw3's lines (step 3). On sw1:

   ```text
   interface Ethernet0/2
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,99
    no shutdown
   ```

   On Packet Tracer, use `switchport trunk native vlan 99` on this port instead: its
   controller's management interface takes an IP configuration only, with no VLAN, so expect
   its traffic to be untagged.

   On sw3:

   ```text
   interface Ethernet0/3
    switchport access vlan 99
   ```

3. On the controller, give the wireless management interface `172.16.99.20/24` on VLAN 99
   with the gateway `172.16.99.1`, and map the clients to VLAN 10:
   - **Catalyst 9800-CL.** Connect sw1 to its wireless port, normally `GigabitEthernet2`
     (`GigabitEthernet1` is for device management). Answer `no` to the setup dialog, and enter,
     with the country of your access point:

     ```text
     vlan 10
      name Users
     vlan 99
      name Mgmt
     interface GigabitEthernet2
      switchport mode trunk
      switchport trunk native vlan 999
      switchport trunk allowed vlan 10,99
      no shutdown
     interface Vlan99
      ip address 172.16.99.20 255.255.255.0
      no shutdown
     ip route 0.0.0.0 0.0.0.0 172.16.99.1
     wireless management interface Vlan99
     wireless country US
     ```

     An access point joins a 9800-CL only if the controller has a certificate. In privileged
     EXEC mode, make a self-signed one, and check it with `show wireless management trustpoint`:

     ```text
     wireless config vwlc-ssc key-size 2048 signature-algo sha256 password 0 <PASSWORD>
     ```

     The clients need no interface on VLAN 10: in step 5 a policy profile maps the WLAN to VLAN
     10, and a policy tag on the access point joins the WLAN to that profile. r1 answers the
     clients' DHCP over the trunk.
   - **Packet Tracer WLC (AireOS style).** Use a 2504 or 3504 controller and a 3702i access
     point. Set the management address in the controller's Config tab, put pc1 on Block B, and
     open the controller's address in pc1's Web Browser. Add a dynamic interface on VLAN 10 at
     `172.16.10.20/24` with the gateway and the primary DHCP server `172.16.10.1`.

   The access point gets an address from r1's VLAN 99 pool and should find the controller by
   broadcast on the same subnet. If it does not join, add DHCP option 43 with the controller's
   address to r1's VLAN 99 pool, `option 43 hex f104ac106314` (type `f1`, length 4, then
   `172.16.99.20`), and restart the access point. Packet Tracer takes only the form `option 43
   ip 172.16.99.20`.

   With a physical access point on CML, the access point is on the bridged Admin network,
   not on sw3. Give it the static address `10.200.0.77/28`, the gateway `10.200.0.76` (r1,
   which routes to VLAN 99 directly), and the controller address `172.16.99.20`. The gateway
   `10.200.0.65` would send its CAPWAP traffic (UDP 5246 and 5247) through gw-201 and back
   out the same segment to r1, which a firewall may drop. None of this was checked.
4. Record the access point's band and channel for 2.4 GHz and 5 GHz, and 6 GHz if it has
   it, from the controller's access point view.
5. Create a WLAN mapped to VLAN 10 (on the 9800-CL, through the policy profile and tag of
   step 3) with WPA2-Personal, and join `wc1` to it: it associates, authenticates, and gets an
   address from r1's VLAN 10 pool. Record the SSID, the security
   type, the client's band and channel, and its address. On the 9800-CL, with a passphrase
   `<WLAN-PSK>` that you generate and the Ethernet MAC address of the access point:

   ```text
   wlan CCNA 1 CCNA-LAB
    security wpa psk set-key ascii 0 <WLAN-PSK>
    no security wpa akm dot1x
    security wpa akm psk
    no shutdown
   wireless profile policy CCNA-VLAN10
    vlan 10
    no shutdown
   wireless tag policy CCNA-TAG
    wlan CCNA policy CCNA-VLAN10
   ap <AP-MAC>
    policy-tag CCNA-TAG
   ```

   A policy profile is shut down until you enter its `no shutdown`.
6. Change the WLAN to WPA3-Personal (SAE), or WPA2/WPA3 transition mode if `wc1` does not
   support WPA3, and join `wc1` again. Record the setting for protected management frames
   (PMF). Expect PMF required for WPA3-Personal, optional in transition mode, and optional or
   off for WPA2. If the platform offers no WPA3, SAE, or PMF setting (Packet Tracer's help
   lists nothing newer than WPA2), record that, and cover this step on paper in step 7.
7. On paper:
   - The nonoverlapping 2.4 GHz channels in the United States (1, 6, and 11), and why.
   - How 5 GHz channel width trades channels for throughput.
   - That 6 GHz needs WPA3 or OWE, and uses preferred scanning channels.
   - WPA2 and WPA3 Enterprise with 802.1X (including the WPA3 192-bit mode), open networks
     with OWE, and what PMF protects.
   - What RSSI, SNR, and dBm mean, with a reading from the client if the platform gives one.
   - RF characteristics: absorption, reflection, refraction, and scattering; free-space path
     loss; that 3 dB doubles or halves the power and 10 dB multiplies or divides it by ten;
     and SNR as the signal minus the noise floor. For example, an RSSI of -67 dBm over a
     noise floor of -92 dBm gives an SNR of 25 dB.

**Positive test.** `wc1` joins with each security type the platform offers and gets an
address from `172.16.10.110` up, and your record shows its band, channel, and security type
each time.

**Negative test.** Join `wc1` with a wrong passphrase: it is refused; record whether the
controller logs it. Then set the access point's 2.4 GHz radio by hand to channel 1, record
the controller's view, set it to channel 3, which overlaps channels 1 and 6, and record what
the controller reports. If the platform does not offer channel 3, record that. A single
access point has no neighbor to interfere with, so the platform may show no change. In that
case, do this on paper: three access points in one room on channels 1, 3, and 6, and a
fourth on channel 1 in the next room. Name each co-channel and adjacent-channel overlap, its
effect, and a channel plan that removes it. Then list the other causes of interference
(microwave ovens, Bluetooth, cordless phones) and the band each affects.

**Evidence.** The controller's access point and client views, the WLAN settings, the leases
of `wc1`, the refused join, and your notes of step 7, with a note of what the platform could
not show.

**Return to baseline.** Keep the wireless topology for Lab 10.6, then reset with Lab 999.4,
which also restores the links that step 2 changed. On Packet Tracer, keep the file open for
Lab 10.6, then close it without saving.

### Lab 10.6 — Client connectivity on Linux, Windows, and macOS

**Goal.** Read a client's address, mask, gateway, DNS server, and wireless state on each
operating system, and find the fault when a client cannot connect.

| Objective | Topic |
| --- | --- |
| 1.6 | Troubleshoot wired and wireless client connectivity (IP configuration, network reachability, and wireless security parameters on Windows, MacOS, and Linux) |

**Uses.** r1, sw1, sw3, pc1, and srv3; your own Windows or macOS computer, or a VM, on the
shared lab; and `wc1`. If you ran Lab 10.5 and kept its topology, continue from it (r1
already has Block A); otherwise start from the baseline and leave out the wireless parts.

**Configure.**

1. On r1, Block A if it is not there yet, and a temporary gateway for VLAN 30, so that pc1
   reaches srv3:

   ```text
   interface Ethernet0/2.30
    encapsulation dot1Q 30
    ip address 172.16.30.1 255.255.255.0
   ```

2. On srv3, check the zone `ccna.lab` that the baseline serves (Lab 999.3, step 5):
   `dig @127.0.0.1 r1.ccna.lab` answers `172.16.10.1`. If a reset erased it, run srv3's
   script of Lab 999.3 again. On Packet Tracer, the Server's DNS service holds the record.
3. On pc1, Block B, and set the DNS server to `172.16.30.10`: on Alpine and the CML Desktop
   node, `echo 'nameserver 172.16.30.10' > /etc/resolv.conf` (a DHCP client may overwrite
   the file, which is one reason Block B stops it); with systemd-resolved, `resolvectl dns
   <IF> 172.16.30.10`.
4. Read the client's settings on each operating system:

   | Setting | Linux (pc1) | Windows | macOS |
   | --- | --- | --- | --- |
   | Address and mask | `ip addr` | `ipconfig /all`, `Get-NetIPConfiguration` | `ifconfig`, `ipconfig getifaddr en0`, or `networksetup -getinfo <SERVICE>` |
   | Default gateway | `ip route` | `ipconfig /all`, `route print` | `netstat -rn` |
   | DNS server | `/etc/resolv.conf`, or `resolvectl status` | `ipconfig /all` | `scutil --dns` |
   | Resolve a name | `nslookup`, `dig` | `nslookup`, `Resolve-DnsName` | `nslookup`, `dig` |
   | Reach a host | `ping`, `traceroute` | `ping`, `tracert`, `Test-NetConnection -TraceRoute` | `ping`, `traceroute` |

   `<SERVICE>` is the name of the network service, from `networksetup
   -listallnetworkservices`; quote a name with a space, such as `"Wi-Fi"`. For a wireless
   client, read its wireless state and security parameters too: on Linux, `iw dev <IF> link`
   and `nmcli -f SSID,SECURITY dev wifi`; on Windows, `netsh wlan show interfaces` (the
   Authentication and Cipher lines); on macOS, the Wi-Fi menu with the Option key, or `sudo
   wdutil info`. On Packet Tracer, the laptop's IP Configuration and wireless windows.

**Positive test.** pc1 pings `172.16.10.1` and `10.200.0.65` (through r1's default route and
the return route of Lab 999.1; if gw-201 is a FortiGate, it must allow ping from
`172.16.0.0/16`), `nslookup r1.ccna.lab 172.16.30.10` answers `172.16.10.1`, and `ping
r1.ccna.lab` resolves and answers. Your Windows or macOS client pings `10.200.0.76`. `wc1`, if
present, pings `172.16.10.1`. On Packet Tracer, `10.200.0.65` is `adm1`, which also stands in
for the Windows client.

**Negative test.** Stage each fault, find it with the commands of step 4, and undo it before
the next:

1. On pc1, Block B with the gateway `172.16.10.254`: `ping 172.16.10.1` still works, but
   nothing beyond the subnet answers. `traceroute 10.200.0.65` shows no hop, or `!H` on the
   first, and `ip neigh` shows `172.16.10.254` as `FAILED` or `INCOMPLETE`.
2. pc1 moved to VLAN 20 (on sw3, `switchport access vlan 20` on `Ethernet0/2`): the address
   is right but nothing answers. `show vlan brief` on sw3 shows the cause.
3. On pc1, DNS server `172.16.30.99`: `r1.ccna.lab` does not resolve, though `ping
   172.16.10.1` by address works.
4. Wireless, if present: `wc1` with the wrong SSID or passphrase does not associate. Then
   have `wc1` forget the network, run `clear ip dhcp binding *` on r1, remove r1's VLAN 10
   pool (`no ip dhcp pool VLAN10`), and join `wc1` again with the right SSID and passphrase:
   it associates but gets no IPv4 lease, and shows no IPv4 address or an IPv4 link-local
   (APIPA) address in `169.254.0.0/16`. Read each state with the wireless commands of step 4,
   and put the pool back with the `ip dhcp pool VLAN10` lines of Lab 10.5 step 1.
5. On a Windows or macOS VM (not your own computer), set a static address on the Admin
   segment with a wrong default gateway, such as `10.200.0.70`. `ping 10.200.0.76` still
   works, but `ping 172.16.10.1` fails. Find it with `ipconfig /all` and `route print`
   (Windows) or `netstat -rn` (macOS), and restore the setting.
6. Wireless, if the platform offers WPA3: set the WLAN to WPA3-Personal only (SAE, with PMF
   required), and join `wc1` with a profile that offers WPA2 only. It does not join. Read the
   security type and cipher on the client with the commands of step 4 and on the controller,
   then set the WLAN back.

**Evidence.** The table of step 4 filled in with each client's output, the answer of `dig`, and
for each fault the client output that showed it.

**Return to baseline.** Lab 999.4. If you changed any setting on your own computer, undo it.

### Lab 10.7 — DHCPv4 server, relay, and client on IOS

**Goal.** Serve addresses from r2, relay them through r1, take an address as an IOS client,
and find the fault when a client gets none.

| Objective | Topic |
| --- | --- |
| 1.7 | Troubleshoot DHCPv4 client, server, and relay on IOS devices |

**Uses.** r1, r2, sw1, sw3, and pc1. In this lab r1 relays to r2 over the router link; once
the switching labs add the SVIs, sw1 and sw2 relay to `172.16.100.2` instead. On Packet
Tracer, where a DHCP statistics, conflict, or debug command is missing, watch the DHCP
packets in Simulation mode instead, and renew sw3 with `shutdown` and `no shutdown` on its
SVI.

**Configure.**

1. Address the router link and give r2 a route back to VLAN 10. On r1:

   ```text
   interface Ethernet0/1
    ip address 172.16.0.1 255.255.255.252
   ```

   On r2:

   ```text
   interface Ethernet0/1
    ip address 172.16.0.2 255.255.255.252
   ip route 172.16.10.0 255.255.255.0 172.16.0.1
   ```

2. On r2, the pool for VLAN 10, host numbers 100 to 199:

   ```text
   ip dhcp excluded-address 172.16.10.1 172.16.10.99
   ip dhcp excluded-address 172.16.10.200 172.16.10.254
   ip dhcp pool VLAN10
    network 172.16.10.0 255.255.255.0
    default-router 172.16.10.1
    dns-server 172.16.30.10
    domain-name ccna.lab
   ```

   The DNS server it hands out is not reachable in this lab, which tests addressing only.
3. On r1, Block A, and the relay:

   ```text
   interface Ethernet0/2.10
    ip helper-address 172.16.0.2
   ```

4. On pc1, take an address by DHCP with the client of its image: `udhcpc -i <IF>` on Alpine,
   `dhclient <IF>` where isc-dhcp-client is installed, `dhcpcd <IF>` on Ubuntu 24.04, or the
   network settings of a desktop image. To release it: `kill -USR2 $(pidof udhcpc)`, then
   `pkill udhcpc`; `dhclient -r <IF>`; or `dhcpcd -k <IF>`.
5. On sw3, make an SVI on VLAN 10 an IOS DHCP client:

   ```text
   interface Vlan10
    ip address dhcp
    no shutdown
   ```

   To release and renew it later, `release dhcp Vlan10` and `renew dhcp Vlan10` in privileged
   EXEC mode. If a renew stalls after the bindings are cleared, `shutdown` and `no shutdown` on
   the SVI send a new DISCOVER. sw3 may also learn a default route from the lease: record
   whether it replaces `ip default-gateway`, and check that SSH to `172.16.99.13` from
   `admin-201` still works. That path crosses r1, so it needs sw3's default route. On Packet
   Tracer, check it from `adm1`.

**Positive test.** pc1 and sw3 each get an address from `172.16.10.100` to `172.16.10.199`
with the gateway `172.16.10.1`. On r2, `show ip dhcp binding` lists both (sw3 by a client
identifier rather than its bare MAC address), and `show ip dhcp pool` counts them. On sw3,
`show ip interface brief` shows the leased address on `Vlan10`.

**Negative test.** Before each fault, clear the counters on r2 (`clear ip dhcp server
statistics`). Stage the fault, release and renew the client, find the cause, and undo the
fault before the next:

1. On r1, remove `ip helper-address`: no lease, and `show ip dhcp server statistics` on r2
   shows no new DISCOVER. Put the helper back.
2. On r2, remove the route to `172.16.10.0/24` and the baseline default route to
   `172.16.99.1`, which would otherwise carry the offer: r2 receives the relayed discover,
   but its offer never reaches r1. Read the statistics and `debug ip dhcp server packet`
   (turn it off with `undebug all`). Put both routes back.
3. On r2, `ip dhcp excluded-address 172.16.10.100 172.16.10.199`, then `clear ip dhcp
   binding *` and renew: no address is left to give. Remove that exclusion.
4. A conflict. Release pc1's lease, `clear ip dhcp binding *`, and leave only one address,
   `172.16.10.150`, in the pool:

   ```text
   ip dhcp excluded-address 172.16.10.100 172.16.10.149
   ip dhcp excluded-address 172.16.10.151 172.16.10.199
   ```

   Give pc1 the static address `172.16.10.150` (Block B with that address), and renew sw3.
   r2 pings `.150` before it offers it, gets a reply, and marks a conflict: sw3 gets no
   address. Read `show ip dhcp conflict`. Remove the two exclusions, `clear ip dhcp
   conflict *`, return pc1 to DHCP, and renew sw3: both get addresses again. Packet Tracer's
   DHCP server may not ping before it offers; if sw3 gets `.150` there, record that this
   fault cannot be shown on Packet Tracer.

**Evidence.** The configuration of steps 1 to 3, the bindings and pool, the leases on pc1
and sw3, and for each fault the output that showed it.

**Return to baseline.** Lab 999.4.

## Lab Verification

Complete this sign-off once Labs 10.1 to 10.7 have been run end to end on at least one
platform. Until then the labs are unverified: this chapter was written from the exam topics
and Chapter 999, and no lab of it has been run.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter covers domain 1.0 of the CCNA v2.0 exam topics with one lab for each of its
seven objectives: interface faults, virtualization, IPv4 and IPv6 addressing, wireless
principles, client connectivity, and DHCP.

- [ ] Can read an interface's status and error counters and name the fault.
- [ ] Can name copper and fiber cable types, pin outs, and their reach.
- [ ] Can place the hypervisor, virtual machines, containers, and virtual switches of the lab.
- [ ] Can subnet an IPv4 block with VLSM and find a wrong mask or gateway.
- [ ] Can derive a modified EUI-64 interface ID by hand and classify IPv6 addresses.
- [ ] Can describe bands and channels, RF, security protocols, and interference.
- [ ] Can read client settings on Linux, Windows, and macOS.
- [ ] Can build and troubleshoot an IOS DHCP server, relay, and client.

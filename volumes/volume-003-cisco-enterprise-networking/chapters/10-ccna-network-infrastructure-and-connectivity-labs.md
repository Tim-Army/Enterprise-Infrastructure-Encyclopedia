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
| 10.1 | 1.1 Diagnose interface and cable issues | Configure and troubleshoot (logical faults) |
| 10.2 | 1.2 Describe hypervisors, virtual machines, and containers | Observe |
| 10.3 | 1.3 Troubleshoot IPv4 addressing and subnetting | Configure and troubleshoot |
| 10.4 | 1.4 Troubleshoot IPv6 addressing, including modified EUI-64 | Configure and troubleshoot |
| 10.5 | 1.5 Describe wireless principles | Observe, or a paper lab |
| 10.6 | 1.6 Troubleshoot wired and wireless client connectivity | Troubleshoot |
| 10.7 | 1.7 Troubleshoot DHCPv4 client, server, and relay on IOS | Configure and troubleshoot |

A **configure** lab sets something up, proves it with a positive test, and breaks it on
purpose in a negative test, putting each fault right before the next. An **observe** lab,
for an objective that asks you to describe, reads the lab's own systems and records what it
finds. A **paper lab** reads captured outputs when the platform has no device to run on.

### Why the routed parts run on the routers

Labs 10.3, 10.4, 10.6, and 10.7 need a gateway for VLAN 10. In the final design that is
HSRP on sw1 and sw2 (Chapter 11). Whether a switch image routes is something Lab 999.2
has you test, and it may not, so these labs give r1 a temporary subinterface, `e0/2.10`, as
the gateway of VLAN 10. The trunk from sw1 to r1 already carries VLAN 10. Lab 10.6 adds
`e0/2.30` in the same way, so that pc1 can reach the DNS server, srv3. Every lab returns to
the baseline, which removes them.

### Shared prerequisites

- The baseline of Chapter 999 (Lab 999.3), and a reset to it (Lab 999.4) before each lab.
- The routes of Lab 999.1 on the shared lab, for any step that reaches `10.200.0.65` or
  uses your own computer on the shared lab. Packet Tracer has no shared lab: each such step
  gives a Packet Tracer alternative.
- For Labs 10.5 and 10.6, the wireless topology if your platform has a controller and an
  access point.

## Design Considerations

- **Emulators have no cables.** An emulator has no physical layer, so Lab 10.1 stages the
  faults an emulator can show (an administratively down port, a mode mismatch, a native
  VLAN mismatch, an error-disabled port, and duplex and speed where the image accepts them)
  and reads the counters. Whether an IOL interface accepts `speed` and `duplex`, and how
  the far end of a shut IOL link reports its state, was not checked; record what yours does.
- **Describe objectives use what is at hand.** `emu-003` is a hypervisor guest that itself
  runs virtual machines or containers, which makes it the subject of Lab 10.2.
- **Wireless needs the wireless topology or Packet Tracer.** Lab 10.5 builds the wireless
  topology of Chapter 999 if your platform has a controller and an access point, and is a
  paper lab otherwise. None of its controller steps was checked against the documentation
  of a platform.
- **Windows and macOS clients are your own.** pc1 and pc2 are Linux. For Lab 10.6, run the
  Windows and macOS commands on your own computer or a VM you supply, connected to the
  shared lab, and record which you used.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999.
Interface names are those of IOL: translate them with the interface map of Lab 999.2. The
placeholders are those of Chapter 999. On pc1, `<IF>` is its interface, read with `ip link`
(often `eth0`).

Two blocks recur. The labs refer to them by name.

**Block A, r1 gateway for VLAN 10:**

```text
interface Ethernet0/2.10
 encapsulation dot1Q 10
 ip address 172.16.10.1 255.255.255.0
```

**Block B, pc1 static address (Linux, as root):**

```text
ip addr flush dev <IF>
ip addr add 172.16.10.100/24 dev <IF>
ip route add default via 172.16.10.1
```

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| `administratively down` | The port is shut down | `show interfaces status`, `show running-config interface` |
| `down/down` on one end only | The other end is shut, or the link is not connected in the topology | `show interfaces` on both ends, the link in the emulator |
| `err-disabled` | A protection, such as BPDU guard, shut the port | `show interfaces status err-disabled`, the log |
| A trunk is missing from `show interfaces trunk` | One end is an access port | `show interfaces switchport` on both ends |
| `%CDP-4-NATIVE_VLAN_MISMATCH` or `%SPANTREE-2-RECV_PVID_ERR` | The native VLAN differs between the ends | `show interfaces trunk` on both ends, `show spanning-tree inconsistentports` |
| Ping to the gateway fails from a host | Wrong mask, wrong gateway, or wrong VLAN | The host's address and route, `show vlan brief` |
| No IPv6 global address on a host | No router advertisement on the link, or the host ignores them | `show ipv6 interface` on the router, `accept_ra` on the host |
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

1. A port shows `up/down`. Name two causes on a real cable plant and one in an emulator.
2. What is the usable host range of `172.16.10.128/25`, and why can `172.16.10.200/25` not use
   `172.16.10.1` as its gateway?
3. Derive the modified EUI-64 interface ID of the MAC address `aabb.cc00.0110`.
4. Why does a relay need a route back from the DHCP server?
5. Which 2.4 GHz channels do not overlap, and why does that matter?

## Hands-On Lab

### Lab 10.1 — Interface and cable issues: status, counters, mismatches, and err-disabled

**Goal.** Read the state of an interface from its status and counters, and find the cause
of a link that does not come up or does not carry traffic.

| Objective | Topic |
| --- | --- |
| 1.1 | Diagnose interface and cable issues |

**Uses.** sw1, sw2, and sw3, at the baseline.

**Configure.**

1. On sw3, shut down `Ethernet0/1`, the link to sw2, so that the link from sw1 is sw3's only
   path. Otherwise sw3 stays reachable through sw2 and the faults below do not show.
2. Record the healthy state of the sw1 to sw3 link. Read the status pair (line status and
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

**Negative test.** Stage each fault, read it, then put it right before the next:

1. On sw3, `interface Ethernet0/0`, `shutdown`. sw3 shows it `administratively down/down`.
   On a real link sw1 shows `down/down`; an emulator may keep sw1's end up. Record what yours
   shows, and that the ping fails. Restore with `no shutdown`.
2. On sw3, make `Ethernet0/0` an access port (`switchport mode access`). The link stays up.
   sw1 still lists `Ethernet0/3` as a trunk, because it is set to `switchport mode trunk`,
   but sw3 no longer does, and the ping fails because VLAN 99 no longer crosses the link.
   Restore with `switchport mode trunk`.
3. On sw3, `switchport trunk native vlan 99` on `Ethernet0/0`. Read the CDP native VLAN
   mismatch message and the spanning-tree message on both switches, and `show spanning-tree
   inconsistentports`. Restore `switchport trunk native vlan 999`.
4. On sw3, `spanning-tree bpduguard enable` on `Ethernet0/0`. The BPDUs from sw1 put the
   port in `err-disabled`. Read `show interfaces status err-disabled` and the log. Recover
   with `no spanning-tree bpduguard enable`, then `shutdown` and `no shutdown`.
5. On sw3, try `duplex half` on `Ethernet0/0`, and `speed 10`. If the image accepts them,
   read the duplex and speed lines of `show interfaces` on both ends, any
   `%CDP-4-DUPLEX_MISMATCH` message, and any change to the collision counters. If it rejects
   them, record that the emulator cannot show this fault, and record the symptoms of a
   duplex mismatch (late collisions on the half-duplex end, CRC errors and runts on the
   full-duplex end) instead.

**Evidence.** The output of step 2, and for each fault of the negative test, the status line
of both ends, the log messages, and the counters, with a note of any command the image
rejected.

**Return to baseline.** Lab 999.4.

### Lab 10.2 — Hypervisors, virtual machines, and containers

**Goal.** Describe the layers of virtualization by finding each one in the lab.

| Objective | Topic |
| --- | --- |
| 1.2 | Describe hypervisors, virtual machines, and containers |

**Uses.** `emu-003` and the hypervisor that runs it. On Packet Tracer, a paper lab.

**Observe.** This lab configures nothing.

1. Name the hypervisor that runs `emu-003` and say whether it is type 1 (bare metal) or
   type 2 (hosted on an operating system).
2. On `emu-003`, find how the lab nodes run. On a Linux host, `ps -ef` and, where present,
   `virsh list --all` (KVM virtual machines) and `docker ps` (containers). On containerlab,
   `containerlab inspect --all`. On CML, the node list of the GUI and the node type of each
   node. Record which nodes are virtual machines and which are containers or processes.
3. For one virtual machine node and one container node, record its memory, its CPUs, and
   whether it boots its own kernel.
4. Find the virtual switching: how the hypervisor connects `emu-003` to the Admin network
   (a virtual switch or port group), and how `emu-003` connects the lab nodes to each other
   (Linux bridges, `ip link show type bridge`, or the platform's own).

**Positive test.** Your record places each layer: the physical host, the hypervisor,
`emu-003` as a virtual machine, and the lab nodes as virtual machines, containers, or
processes inside it, with nested virtualization where a virtual machine runs inside
`emu-003`, and the virtual switches between them.

**Negative test.** Stop one node and show that only it stops: the other nodes and `emu-003`
keep running. Compare the isolation of a virtual machine (its own kernel) with that of a
container (a shared kernel), from your step 3.

**Evidence.** The outputs of steps 2 and 4 and your record of steps 1 and 3, with a sketch of
the layers.

**Return to baseline.** Start the stopped node again.

### Lab 10.3 — IPv4 addressing and subnetting

**Goal.** Address a host and its gateway, subnet a block, and find the fault when the mask,
the address, or the gateway is wrong.

| Objective | Topic |
| --- | --- |
| 1.3 | Troubleshoot IPv4 addressing and subnetting |

**Uses.** r1, sw1, sw3, and pc1.

**Configure.**

1. On r1, Block A.
2. On pc1, Block B.
3. Work out on paper, before any test:
   - The private ranges of RFC 1918 (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`), and
     which of them the lab uses.
   - The network, broadcast, and host range of `172.16.10.0/24`, `172.16.10.128/25`, and
     `172.16.10.96/27`, and which of them contains `172.16.10.100` and `172.16.10.200`.
   - A VLSM plan that splits `172.16.40.0/24` into subnets for 100, 50, and 20 hosts and
     two point-to-point links, largest first, with no overlap.

**Positive test.** From pc1, `ping 172.16.10.1` succeeds, and on r1 `show ip interface brief`
shows `Ethernet0/2.10` up with `172.16.10.1`, and `show ip arp` lists `172.16.10.100`.

**Negative test.** Stage each fault on pc1, predict the result from your step 3, test, and
put Block B back before the next:

1. Address `172.16.10.200/25`, gateway `172.16.10.1`: Linux refuses the default route,
   because `172.16.10.1` is not in `172.16.10.128/25`, and pc1 cannot reach r1.
2. Address `172.16.10.100/27`: its subnet is `172.16.10.96/27` (`.97` to `.126`), so
   `172.16.10.1` is not on the link. Linux refuses the default route through it, and a ping
   to it fails with *Network is unreachable*.
3. Address `172.16.10.255/24`: the broadcast address of the subnet. Linux accepts it, but
   r1 does not answer a ping from it, because a reply to a broadcast source is not sent.
4. On r1, change the mask of `Ethernet0/2.10` to `255.255.255.128`: pc1 at `.100/24` still
   reaches r1, but a host at `.200/24` would not get answers back. Explain why from the two
   masks, then restore `255.255.255.0`.

**Evidence.** Your worksheet of step 3, the outputs of the positive test, and for each fault
the pc1 address and route (`ip addr`, `ip route`), the ping result, and your prediction.

**Return to baseline.** Lab 999.4.

### Lab 10.4 — IPv6 addressing and modified EUI-64

**Goal.** Give an interface an IPv6 address by modified EUI-64, check it by hand, classify
IPv6 address types, and find the fault when a host gets no global address.

| Objective | Topic |
| --- | --- |
| 1.4 | Troubleshoot IPv6 addressing, including modified EUI-64 |

**Uses.** r1, sw1, sw3, and pc1.

**Configure.**

1. On r1, Block A, then (r1 has `ipv6 unicast-routing` from the baseline):

   ```text
   interface Ethernet0/2.10
    ipv6 address fd00:db8:3:10::/64 eui-64
   ```

2. Read the result with `show ipv6 interface Ethernet0/2.10` and the MAC address with
   `show interfaces Ethernet0/2`.
3. Work out the modified EUI-64 interface ID by hand: split the MAC in half, insert `fffe`,
   and invert the seventh bit of the first byte. Compare it with the global address and the
   link-local address that r1 shows.
4. Classify every address in `show ipv6 interface Ethernet0/2.10`: unique local (`fc00::/7`),
   link-local (`fe80::/10`), and the multicast groups (`ff02::1`, `ff02::2`, and the
   solicited-node groups `ff02::1:ff..`). Add global unicast (`2000::/3`) and anycast to
   your notes, with what each is for.
5. On pc1, let the kernel take router advertisements: `sysctl -w
   net.ipv6.conf.<IF>.accept_ra=1`, or `2` if forwarding is on for that interface. Bring the
   interface down and up.

**Positive test.** r1 shows a global address `fd00:db8:3:10:` followed by your hand-derived
interface ID, and pc1 shows an address in `fd00:db8:3:10::/64` from SLAAC (`ip -6 addr`) and
a default route through r1's link-local address (`ip -6 route`). Linux may build its
interface ID by a stable-privacy method instead of EUI-64; record which it used. From pc1,
`ping -6` r1's global address succeeds.

**Negative test.** Stage each fault, then put it right:

1. On r1, `ipv6 nd ra suppress all` on `Ethernet0/2.10`. Restart pc1's interface: it gets
   no SLAAC address and no default route. Remove the command.
2. On r1, try `ipv6 address fd00:db8:3:10::/80 eui-64`. Record whether IOS rejects it or
   what address it builds, and why EUI-64 needs a 64-bit prefix. Remove it.
3. On pc1, stop SLAAC and remove what it learned: `sysctl -w net.ipv6.conf.<IF>.accept_ra=0`,
   `ip -6 addr flush dev <IF> scope global`, and `ip -6 route del default`. Add
   `fd00:db8:3:11::100/64` by hand and ping r1's global address from it (`ping -6 -I
   fd00:db8:3:11::100 <R1_GLOBAL>`, where `<R1_GLOBAL>` is r1's address from step 2): it
   fails, because the address is in the wrong prefix and pc1 has no route.

**Evidence.** `show ipv6 interface Ethernet0/2.10`, your EUI-64 worksheet and address-type
notes, pc1's `ip -6 addr` and `ip -6 route` in each state, and the results of the negative
tests.

**Return to baseline.** Lab 999.4.

### Lab 10.5 — Wireless principles

**Goal.** Describe bands and channels, RF, security protocols, and interference with the
evidence of a controller and an access point, or of captured outputs.

| Objective | Topic |
| --- | --- |
| 1.5 a | Band and channel |
| 1.5 b | RF |
| 1.5 c | Security protocols |
| 1.5 d | Interference |

**Uses.** The wireless topology of Chapter 999 (r1, sw1, sw3, the WLC, an access point, and
`wc1`), or Packet Tracer's controller, access point, and a wireless PC. If neither is
available, a paper lab with captured outputs of a controller.

**Configure.** None of these steps was checked against the documentation of a platform; use
its GUI and setup wizard, and record the path you took.

1. Build the wireless topology from the baseline: delete or stop r2 and sw2, add the WLC on
   sw1 `e0/2` and the access point on sw3 `e0/3` (in place of pc2), and add `wc1`. Make sw1
   `e0/2` a trunk that allows VLANs 10 and 99, and sw3 `e0/3` an access port in VLAN 99. Give
   the WLC's management interface `172.16.99.20/24` with the gateway `172.16.99.1`, and an
   interface for VLAN 10. Give the access point an address on VLAN 99 from a pool on r1:

   ```text
   ip dhcp excluded-address 172.16.99.1 172.16.99.99
   ip dhcp pool VLAN99
    network 172.16.99.0 255.255.255.0
    default-router 172.16.99.1
   ```

   The access point finds the WLC by broadcast on the same subnet.
2. Record the access point's band and channel for 2.4 GHz and 5 GHz, and 6 GHz if it has
   it, from the controller's access point view.
3. Create a WLAN mapped to VLAN 10 with WPA2-Personal and join `wc1` to it. Record the SSID,
   the security type, and the client's band and channel.
4. Change the WLAN to WPA3-Personal (SAE), or WPA2/WPA3 transition mode if `wc1` does not
   support WPA3, and join `wc1` again. Record whether protected management frames (PMF)
   are required, optional, or off.
5. On paper:
   - The nonoverlapping 2.4 GHz channels in the United States (1, 6, and 11), and why.
   - How 5 GHz channel width trades channels for throughput.
   - That 6 GHz needs WPA3 or OWE, and uses preferred scanning channels.
   - WPA2 and WPA3 Enterprise with 802.1X, open networks with OWE, and what PMF protects.
   - What RSSI, SNR, and dBm mean, with a reading from the client if the platform gives one.

**Positive test.** The client joins with each security type, and your record shows its band,
channel, and security type each time.

**Negative test.** Join `wc1` with a wrong passphrase: it is refused, and the controller logs
it. Then set the access point to a channel that overlaps a neighbor's (for example channel
3 next to channel 1) where the platform allows it, and record what changes. If the platform
shows no change, list from your notes the sources of interference (other access points on
overlapping channels, microwave ovens, Bluetooth, cordless phones) and what each affects.

**Evidence.** The controller's access point and client views, the WLAN settings, the refused
join, and your notes of step 5, with a note of what the platform could not show.

**Return to baseline.** Keep the wireless topology for Lab 10.6, then reset with Lab 999.4.
On Packet Tracer, keep the file open for Lab 10.6, then close it without saving.

### Lab 10.6 — Client connectivity on Linux, Windows, and macOS

**Goal.** Read a client's address, mask, gateway, DNS server, and wireless state on each
operating system, and find the fault when a client cannot connect.

| Objective | Topic |
| --- | --- |
| 1.6 | Troubleshoot wired and wireless client connectivity |

**Uses.** r1, sw1, sw3, pc1, and srv3; your own Windows or macOS computer, or a VM, on the
shared lab; and `wc1` from Lab 10.5 for the wireless part, if your platform has it.

**Configure.**

1. On r1, Block A, and a temporary gateway for VLAN 30, so that pc1 reaches srv3:

   ```text
   interface Ethernet0/2.30
    encapsulation dot1Q 30
    ip address 172.16.30.1 255.255.255.0
   ```

2. On srv3, serve the zone `ccna.lab` with an A record `r1.ccna.lab` for `172.16.10.1`.
   On a Debian or Ubuntu image, add to `/etc/bind/named.conf.local`:

   ```text
   zone "ccna.lab" { type master; file "/etc/bind/db.ccna.lab"; };
   ```

   and write `/etc/bind/db.ccna.lab`:

   ```text
   $TTL 300
   @   IN SOA srv3.ccna.lab. admin.ccna.lab. ( 1 3600 600 86400 300 )
       IN NS  srv3.ccna.lab.
   srv3 IN A  172.16.30.10
   r1  IN A  172.16.10.1
   ```

   Check it with `named-checkzone ccna.lab /etc/bind/db.ccna.lab`, and restart BIND.
   Chapter 13 extends this zone for the DNS lab.
3. On pc1, Block B, and set the DNS server to `172.16.30.10` in `/etc/resolv.conf`.
4. Read the client's settings on each operating system:

   | Setting | Linux (pc1) | Windows | macOS |
   | --- | --- | --- | --- |
   | Address and mask | `ip addr` | `ipconfig /all` | `ifconfig`, or `networksetup -getinfo <SERVICE>` |
   | Default gateway | `ip route` | `ipconfig /all`, `route print` | `netstat -rn` |
   | DNS server | `resolvectl status` or `/etc/resolv.conf` | `ipconfig /all` | `scutil --dns` |
   | Wireless state | `iw dev <IF> link` or `nmcli dev wifi` | `netsh wlan show interfaces` | The Wi-Fi menu with the Option key, or `wdutil info` |
   | Reach a host | `ping`, `traceroute` | `ping`, `tracert`, `Test-NetConnection` | `ping`, `traceroute` |

   `<SERVICE>` is the name of the network service, from `networksetup -listallnetworkservices`.

**Positive test.** pc1 pings `172.16.10.1` and `10.200.0.65` (through r1's default route and
the return route of Lab 999.1), and `ping r1.ccna.lab` resolves and answers. Your Windows or
macOS client pings `10.200.0.76`. On Packet Tracer, which has no shared lab, pc1 pings
`172.16.99.1` instead, and a Packet Tracer PC stands in for the Windows client.

**Negative test.** Stage each fault on pc1, find it with the commands of step 4, and put it
right before the next:

1. Gateway `172.16.10.254`: the gateway does not answer, and `traceroute 10.200.0.65` shows no
   answer from any hop (asterisks from the first hop on), though `ping 172.16.10.1` still
   works.
2. pc1 moved to VLAN 20 (on sw3, `switchport access vlan 20` on `Ethernet0/2`): the address
   is right but nothing answers. `show vlan brief` on sw3 shows the cause.
3. DNS server `172.16.30.99`: `r1.ccna.lab` does not resolve, though `ping 172.16.10.1` by
   address works.
4. Wireless, if available: `wc1` with the wrong SSID or passphrase does not associate, and
   with the right ones but no DHCP for VLAN 10 it has a link-local address only. Read each
   state with the wireless commands of step 4.

**Evidence.** The table of step 4 filled in with each client's output, the `named-checkzone`
result, and for each fault the client output that showed it.

**Return to baseline.** Lab 999.4, and remove any address you set on your own computer.

### Lab 10.7 — DHCPv4 server, relay, and client on IOS

**Goal.** Serve addresses from r2, relay them through r1, take an address as an IOS client,
and find the fault when a client gets none.

| Objective | Topic |
| --- | --- |
| 1.7 | Troubleshoot DHCPv4 client, server, and relay on IOS |

**Uses.** r1, r2, sw1, sw3, and pc1. In this lab r1 relays to r2 over the router link; once
the switching labs add the SVIs, sw1 and sw2 relay to `172.16.100.2` instead.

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

3. On r1, Block A, and the relay:

   ```text
   interface Ethernet0/2.10
    ip helper-address 172.16.0.2
   ```

4. On pc1, take an address by DHCP with the client of its image (`dhclient <IF>`, `udhcpc -i
   <IF>`, or the network settings of a desktop image).
5. On sw3, make an SVI on VLAN 10 an IOS DHCP client:

   ```text
   interface Vlan10
    ip address dhcp
    no shutdown
   ```

   To release and renew it later, `release dhcp Vlan10` and `renew dhcp Vlan10` in
   privileged EXEC mode, or `shutdown` and `no shutdown` on the SVI. sw3 may also learn a
   default route from the lease; record whether it replaces `ip default-gateway`.

**Positive test.** pc1 and sw3 each get an address from `172.16.10.100` to `172.16.10.199`
with the gateway `172.16.10.1`. On r2, `show ip dhcp binding` lists both (sw3 by a client
identifier rather than its bare MAC address), and `show ip dhcp pool` counts them. On sw3,
`show ip interface brief` shows the leased address on `Vlan10`.

**Negative test.** Before each fault, clear the counters on r2 (`clear ip dhcp server
statistics`). Stage the fault, release and renew the client, find the cause, and put it
right before the next:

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
   address. Read `show ip dhcp conflict`. Remove the two exclusions and `clear ip dhcp
   conflict *`.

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
- [ ] Can place the hypervisor, virtual machines, containers, and virtual switches of the lab.
- [ ] Can subnet an IPv4 block with VLSM and find a wrong mask or gateway.
- [ ] Can derive a modified EUI-64 interface ID by hand and classify IPv6 addresses.
- [ ] Can describe bands and channels, RF, security protocols, and interference.
- [ ] Can read client settings on Linux, Windows, and macOS.
- [ ] Can build and troubleshoot an IOS DHCP server, relay, and client.

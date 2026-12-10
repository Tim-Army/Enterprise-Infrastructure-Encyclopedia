# Chapter 06: Router SRG Requirement Labs

## Learning Objectives

- Prove each Router SRG requirement in the crosswalk on the Chapter 999 lab, with a positive and a negative test, or confirm and document why FortiSwitch cannot meet it.
- Configure interface hygiene, ACL information-flow control and drop logging, perimeter filtering, and control-plane protection on FortiSwitchOS.
- Authenticate OSPF and VRRP, and protect BGP sessions and routes with keys, TTL security, prefix lists, AS-path checks, and maximum prefixes.
- Separate routing domains with VRFs and limit PIM-SSM to the interfaces that need it.
- Document the router requirements that belong to roles FortiSwitch cannot take: MPLS, provider edge, rendezvous point, and MSDP.
- Keep the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Router SRG applies to a device that routes packets between networks. A FortiSwitch with the Advanced Features License routes IPv4 and IPv6, runs OSPF, BGP, RIP, IS-IS, VRRP, PIM-SSM, VRFs, and VXLAN, so the Router SRG applies to it wherever it routes. It is the largest family in the crosswalk (92 requirements) and the one where FortiSwitch meets the least: 46 requirements have a setting or a procedure behind them, and 46 describe features that FortiSwitchOS does not have, such as MPLS, VPLS, a rendezvous point, and MSDP.

The first ten labs prove the 46 requirements FortiSwitch can meet. The last six are gap labs for the other 46: each one proves that the setting is absent, applies the nearest compensating control where one exists, and records the disposition so an assessor can see what was tested.

All labs use the routed links and peers from [Chapter 999](999-shared-lab-infrastructure.md): L1 to L5, `rtr-peer-1` (AS 65202), `rtr-peer-2` (AS 65203), and the loopbacks. The Advanced Features License must be installed on both switches.

### Requirements and labs

The crosswalk lists 92 distinct Router SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 6.1 | 7 | Requirement lab: Interface and IPv6 hygiene |
| 6.2 | 4 | Requirement lab: ACL information-flow control and logging of dropped packets |
| 6.3 | 11 | Requirement lab: Perimeter filtering: default deny, bogons, source validation, and management traffic |
| 6.4 | 2 | Requirement lab: Control-plane protection and QoS |
| 6.5 | 2 | Requirement lab: Routing protocol and gateway redundancy authentication |
| 6.6 | 12 | Requirement lab: BGP session and route protection |
| 6.7 | 1 | Requirement lab: VRF separation |
| 6.8 | 3 | Requirement lab: Multicast routing: PIM interfaces, neighbor filters, and boundaries |
| 6.9 | 2 | Requirement lab: Hashed routing authentication with key lifetimes of 180 days or less |
| 6.10 | 2 | Requirement lab: Turn off call-home and drop fragmented ICMP |
| 6.11 | 7 | Gap lab: Gaps: ICMP and ARP behavior, auxiliary port, forwarding architecture, and IP options |
| 6.12 | 7 | Gap lab: Gaps: IPv6 extension-header filtering |
| 6.13 | 5 | Gap lab: Gaps: MPLS, LDP, and RSVP-TE |
| 6.14 | 13 | Gap lab: Gaps: provider-edge L3VPN, L2VPN, VPLS, and provider QoS roles |
| 6.15 | 8 | Gap lab: Gaps: rendezvous-point and designated-router multicast controls |
| 6.16 | 6 | Gap lab: Gaps: MSDP |

A **requirement lab** configures the FortiSwitch setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiSwitch cannot meet (alignment *Not supported* or *Not applicable* in the crosswalk): it proves the setting is absent, applies the nearest compensating control, and records the disposition and residual risk.

## Design Considerations

- **Use the peers to attack.** The router requirements are about what a neighbor can do to the switch. `rtr-peer-1` and `rtr-peer-2` announce bad routes, send forged packets, and exceed limits, so each negative test comes from a peer.
- **One protocol at a time.** Enable only the routing protocol a lab tests and remove it afterward, so a failed test is not mixed with another protocol.
- **Pick the switch that supports the feature.** uRPF is not supported on the FS-648F-FPOE, so the source-validation tests run on the FS-2048F.
- **Generate keys per lab.** Routing keys come from Chapter 999's rule: one key per lab, never reused.
- **Gap labs prove absence.** A requirement that FortiSwitch cannot meet is shown by the missing CLI branch and the missing Feature Matrix entry, not by assertion.
- **Name the disposition.** Each gap lab ends with a recorded disposition: Does Not Meet with a mitigation, or Not Applicable with the reason.

## Implementation and Automation

Each lab lists commands in the order to enter them. Commands come from the crosswalk workbook (FortiSwitchOS 7.6.7 syntax) with lab values substituted: the loopbacks of the Hosts table of Chapter 999 (a /32 each, in `10.200.0.208/28`), peer links L1 to L5 from Chapter 999, and AS numbers 65201 to 65203. Where the workbook row reads "See ... Worksheet", the lab says to use the worksheet's ACL or interface rows for that ID.

On the peers, use FRR (`vtysh`) or a FortiGate-VM to announce test prefixes. Save evidence in `evidence/<lab>/<date>/` on `admin-201`.

## Validation and Troubleshooting

Before each lab, confirm the links: `execute ping 10.200.0.161` for L1 and the same for the others. After each lab, remove the routing configuration and restore the baseline.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A BGP session stays Idle | The peer address, AS, or key differs, or the link is down | Check `get router info bgp summary` and the link |
| A rejected prefix still appears | The prefix list is not bound inbound on the neighbor | Bind it with `prefix-list-in` and reset the session softly |
| The OSPF adjacency never forms | Authentication keys differ or the keys have expired | Match the key ID and key, and check the key lifetimes |
| uRPF command is rejected | The model does not support it | Use the FS-2048F |
| PIM shows no neighbor | PIM is not enabled on both ends, or the link is not up | Enable PIM-SSM on both interfaces |

## Security and Best Practices

- Keep the lab routing separate from any production network, and never announce lab prefixes outward.
- Use strong, unique keys for each protocol and delete them after the lab.
- Start every gap lab by capturing the evidence of absence, before you apply a mitigation.
- Record which switch and release produced each result.
- Treat a negative test that fails to block as a finding.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortiswitch-feature-version-and-srg-map.md), [Chapter 02](02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md), and [Chapter 03](03-cisco-nx-os-switch-and-fortiswitch-stig-crosswalk.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the routed links, peers, and baseline.
- Router SRG (DISA, V5R2 as compared with a third-party mirror; confirm against DISA's own file).
- FortiSwitchOS 7.6.7 CLI Reference and Administration Guide (Fortinet Document Library).
- [Volume CLXXII, Chapter 31](../../volume-172-disa-srgs-and-stigs/chapters/31-cisco-products-stigs-and-srg-mapping.md) for the Cisco router STIGs.

**Knowledge checks:**

1. Why do the BGP negative tests come from the peers and not from the switch?
2. What does TTL security (GTSM) protect a BGP session from?
3. Why does the uRPF test run on the FS-2048F?
4. How does a gap lab prove that a setting is absent?
5. What is the difference between a Does Not Meet and a Not Applicable disposition?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 (Labs 999.1 to 999.6) including the routed links L1 to L5 and both routing peers, the Advanced Features License on both switches, and the `baseline-201` snapshot. On the peers: FRR with `vtysh`, `scapy`, and `tcpdump`. **Cost:** none beyond the Chapter 999 lab.

![Shared lab network from Chapter 999. Two FortiSwitches, sw-648f-1 and sw-2048f-1, are joined by routed link L5 and each has an 802.1Q trunk to a hypervisor that hosts the gateway, service hosts, certificate authority, DHCP server, administrator workstation, and two routing peers. Routed links L1 to L4 join each switch to each peer, an out-of-band management network joins the switch management ports to the gateway, and test endpoints connect directly to the switches.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-999-shared-lab-topology.svg)

### Lab 6.1 — Interface and IPv6 hygiene

**Goal.** Show that unused Layer 3 interfaces are down, ICMP redirects and directed broadcasts are not used, IPv6 advertisements carry a safe hop limit, site-local addresses are absent, zero-touch provisioning is off, and LLDP is off on external ports.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000019-RTR-000007` | III | Disable inactive Layer 3 interfaces | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000362-RTR-000115` | II | Disable ICMP redirect messages on external interfaces | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p242 |
| `SRG-NET-000362-RTR-000112` | III | Disable IP directed broadcast on all interfaces | Partial | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000512-RTR-000012` | III | Advertise a hop limit of at least 32 in IPv6 router advertisements | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000512-RTR-000013` | II | Do not use IPv6 site-local unicast addresses | By procedure | — p— |
| `SRG-NET-000362-RTR-000109` | II | Disable zero-touch deployment features on an operational network | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p230 |
| `SRG-NET-000364-RTR-000111` | III | Perimeter: disable LLDP on external interfaces | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p157 |

**Uses.** `sw-648f-1` with a routed link (L1) to `rtr-peer-1`, `admin-201`, and a capture on the peer.

**Configure.**

1. Shut down a Layer 3 interface that has no neighbor.

   ```text
   config system interface
       edit <UNUSED_L3_INTERFACE>
           set status down
   end
   ```

2. Turn off ICMP redirects on the external interface.

   ```text
   config system interface
       edit <EXTERNAL_INTERFACE>
           set icmp-redirect disable
   end
   ```

3. Block directed broadcasts with an ingress ACL.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <PORT_EP1>
           config classifier
               set dst-ip-prefix <SUBNET_BROADCAST_IP> <HOST_MASK>
           end
           config action
               set drop enable
           end
   end
   ```

4. Set the IPv6 router-advertisement hop limit to at least 32 on the interface.

   ```text
   config system interface
       edit <INTERFACE>
           config ipv6
               set ip6-address <IPV6_ADDRESS>/<PREFIX_LENGTH> set ip6-send-adv enable
               set ip6-hop-limit 64
           end
   end
   ```

5. Turn off zero-touch provisioning features.

   ```text
   config system flan-cloud
       set status disable
   end
   config switch auto-network
       set status disable
   end
   ```

6. Turn off LLDP on the external port.

   ```text
   config switch physical-port
       edit <EXTERNAL_PORT>
           set lldp-status disable
   end
   ```

7. For site-local addresses (`SRG-NET-000512-RTR-000013`, by procedure): list every IPv6 address on the switch with `get system interface` and confirm none is in `fec0::/10`. The lab plan uses only `fd00:db8:201::/112`.

**Positive test.** The unused interface is down. `tcpdump` on `rtr-peer-1` shows no LLDP frames from the external port. Advertised IPv6 router advertisements, if sent, carry hop limit 32 or more. No address in `fec0::/10` is configured.

**Negative test.** Send a packet to the directed-broadcast address of the lab subnet from `rtr-peer-1`: the ACL drops it and the counter increments. Send a packet that would normally trigger a redirect: no redirect is sent. Attempt to re-enable the unused interface by sending traffic to it: no neighbor comes up.

**Evidence.** The interface and ACL configuration, the capture files on the peer, and the address list.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.2 — ACL information-flow control and logging of dropped packets

**Goal.** Show that an ACL controls what may flow through the router, and that every packet the ACL drops is counted and recorded with where and from whom.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000018-RTR-000001` | II | Enforce approved information flow control on routed traffic | Same requirement | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p101 |
| `SRG-NET-000078-RTR-000001` | III | Log all packets dropped by interface ACLs | Partial | FortiSwitchOS 7.6.7 CLI Reference p105 |
| `SRG-NET-000076-RTR-000001` | II | Record where each dropped-packet event occurred | Partial | FortiSwitchOS 7.6.7 CLI Reference p105 |
| `SRG-NET-000077-RTR-000001` | II | Record the source of each dropped-packet event | Partial | FortiSwitchOS 7.6.7 CLI Reference p105 |

**Uses.** `sw-648f-1`, a sender on segment 7 (`attacker-201`), a destination on segment 2, `syslog-201a`.

**Configure.**

1. Create an ingress ACL that permits the approved flow and drops the rest, with counting on.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <PORT_EP1>
           config classifier
               set src-ip-prefix <IP> <MASK>
           end
           config action
               set drop enable
           end
   end
   ```

2. Count and log the drops.

   ```text
   config switch acl ingress
       edit <ID>
           config action
               set drop enable
               set count enable
           end
   end
   get switch acl counters ingress
   ```

3. Add `set count enable` to the drop action so the record names the ingress port (where) and read the source address from the counters and a capture (who). The FortiSwitch ACL counter holds the packet count, so use a mirror port or the syslog message for the packet details (`SRG-NET-000076-RTR-000001` and `SRG-NET-000077-RTR-000001`).

**Positive test.** Send the approved flow: it passes and the permit counter increments.

**Negative test.** Send a denied flow: it is dropped, the drop counter increments, and the log or capture records the ingress port and the source address. Remove the drop count and repeat: the counter stays at zero, which proves the setting makes the record.

**Evidence.** The ACL configuration, the counters before and after, and the capture or log with the source and port.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.3 — Perimeter filtering: default deny, bogons, source validation, and management traffic

**Goal.** Show that the external interface denies by default, allows only authorized flows, drops bogon and spoofed sources, blocks outbound management traffic, suppresses IPv6 advertisements outward, and that management uses only the management interface.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000202-RTR-000001` | I | Perimeter: deny traffic by default and allow by exception | Partial | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000019-RTR-000002` | II | Perimeter: control traffic between interconnected networks by policy | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000364-RTR-000109` | II | Perimeter: route inbound traffic only from authorized sources to authorized destinations | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000364-RTR-000110` | II | Perimeter: block inbound packets with bogon source addresses | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000205-RTR-000014` | I | Perimeter: drop outbound packets with illegitimate source addresses (egress filter or uRPF) | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000205-RTR-000003` | II | Perimeter: filter traffic into the enclave as DoD Instruction 8551.01 requires | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p111 |
| `SRG-NET-000205-RTR-000004` | II | Perimeter: filter ingress traffic inbound on the external interface | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000205-RTR-000005` | II | Perimeter: filter egress traffic inbound on the internal interface | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000364-RTR-000113` | II | Perimeter: block all outbound management traffic | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p111 |
| `SRG-NET-000512-RTR-000014` | II | Perimeter: suppress IPv6 router advertisements on external interfaces | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p171; FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000205-RTR-000012` | II | Permit management traffic only through the out-of-band management interface | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p244 |

**Uses.** `sw-2048f-1` with L3 to `rtr-peer-2` as the external side (uRPF is not supported on the FS-648F-FPOE), `attacker-201` on segment 7, `admin-201`. Workbook prerequisites: P9, P10 (P9 A switch model series that supports the feature; P10 A management interface with an address: the management port or a management SVI on a dedicated VLAN).

**Configure.**

1. Deny by default on the external interface and permit by exception.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <EXTERNAL_PORT>
           config action
               set drop enable
           end
   end
   ```

2. Control traffic between interconnected networks by policy.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix <SOURCE> <MASK>
               set dst-ip-prefix <DESTINATION> <MASK>
           end
           config action
               set drop enable
           end
   end
   ```

3. Accept inbound traffic only from authorized sources to authorized destinations.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix <SOURCE> <MASK>
               set dst-ip-prefix <DESTINATION> <MASK>
               set service <SERVICE>
           end
   end
   ```

4. Drop bogon sources. DISA's Cisco IOS-XE Router STIG (CISC-RT-000270, RTR V3R5) gives these IPv4 prefixes as the current bogons in its check and fix text:

   | # | Prefix | Mask | Range |
   | --- | --- | --- | --- |
   | 1 | `0.0.0.0` | `255.0.0.0` | 0.0.0.0/8 |
   | 2 | `10.0.0.0` | `255.0.0.0` | 10.0.0.0/8 |
   | 3 | `100.64.0.0` | `255.192.0.0` | 100.64.0.0/10 |
   | 4 | `127.0.0.0` | `255.0.0.0` | 127.0.0.0/8 |
   | 5 | `169.254.0.0` | `255.255.0.0` | 169.254.0.0/16 |
   | 6 | `172.16.0.0` | `255.240.0.0` | 172.16.0.0/12 |
   | 7 | `192.0.0.0` | `255.255.255.0` | 192.0.0.0/24 |
   | 8 | `192.0.2.0` | `255.255.255.0` | 192.0.2.0/24 |
   | 9 | `192.168.0.0` | `255.255.0.0` | 192.168.0.0/16 |
   | 10 | `198.18.0.0` | `255.254.0.0` | 198.18.0.0/15 |
   | 11 | `198.51.100.0` | `255.255.255.0` | 198.51.100.0/24 |
   | 12 | `203.0.113.0` | `255.255.255.0` | 203.0.113.0/24 |
   | 13 | `224.0.0.0` | `224.0.0.0` | 224.0.0.0/3 |
   | 14 | `240.0.0.0` | `240.0.0.0` | 240.0.0.0/4 |

   The STIG's discussion also counts as bogons the ranges that IANA or a regional Internet registry has not allocated, so the list changes over time: keep it current from IANA's special-purpose and unallocated registries. (Row 13 as DISA writes it, `224.0.0.0 31.255.255.255`, already covers row 14.) Put one ACL policy per prefix on the external port. **In this lab, leave out row 2, `10.0.0.0/8`:** every lab address, including the external peer `rtr-peer-2` and its prefixes, is inside `10.200.0.0/16`, so that row would drop the authorized traffic of the positive test. On a real perimeter, keep all fourteen rows.

   ```text
   config switch acl ingress
       edit 101
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 0.0.0.0 255.0.0.0
           end
           config action
               set drop enable
           end
       next
       edit 102
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 100.64.0.0 255.192.0.0
           end
           config action
               set drop enable
           end
       next
       edit 103
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 127.0.0.0 255.0.0.0
           end
           config action
               set drop enable
           end
       next
       edit 104
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 169.254.0.0 255.255.0.0
           end
           config action
               set drop enable
           end
       next
       edit 105
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 172.16.0.0 255.240.0.0
           end
           config action
               set drop enable
           end
       next
       edit 106
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 192.0.0.0 255.255.255.0
           end
           config action
               set drop enable
           end
       next
       edit 107
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 192.0.2.0 255.255.255.0
           end
           config action
               set drop enable
           end
       next
       edit 108
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 192.168.0.0 255.255.0.0
           end
           config action
               set drop enable
           end
       next
       edit 109
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 198.18.0.0 255.254.0.0
           end
           config action
               set drop enable
           end
       next
       edit 110
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 198.51.100.0 255.255.255.0
           end
           config action
               set drop enable
           end
       next
       edit 111
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 203.0.113.0 255.255.255.0
           end
           config action
               set drop enable
           end
       next
       edit 112
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 224.0.0.0 224.0.0.0
           end
           config action
               set drop enable
           end
       next
       edit 113
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix 240.0.0.0 240.0.0.0
           end
           config action
               set drop enable
           end
       next
   end
   ```

5. Filter ingress traffic to the enclave by service.

   ```text
   config switch acl service custom
       edit <SERVICE>
           set protocol TCP/UDP/SCTP
           set tcp-portrange <PORT_EP1>
   end
   config switch acl ingress
       edit <ID>
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set service <SERVICE>
           end
   end
   ```

6. Filter inbound traffic on the external interface.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <EXTERNAL_PORT>
           config classifier
               set src-ip-prefix <SOURCE> <MASK>
           end
           config action
               set drop enable
           end
   end
   ```

7. Check the source address on the internal interface (strict) to drop spoofed egress traffic.

   ```text
   config system interface
       edit <INTERNAL_INTERFACE>
           set src-check strict
   end
   ```

8. For the rows that read "See ... Worksheet" in the workbook (outbound management, IPv6 router advertisements, and management only on the out-of-band interface), apply the ACL or interface setting named in the workbook's worksheet rows for those IDs and confirm with the tests below. For outbound management traffic, DISA's example for CISC-RT-000390 denies TACACS+ (TCP 49), SSH (TCP 22), SNMP (UDP 161), SNMP traps (UDP 162), and syslog (UDP 514) outbound on the external interface, permits the approved services, and denies the rest.

**Positive test.** An authorized flow from the external peer to a segment 2 service passes. SSH to the management SVI works only from `admin-201` over segment 4 or the out-of-band port.

**Negative test.** From `rtr-peer-2`, send packets with source addresses `100.64.0.1`, `192.168.1.1`, and `127.0.0.1`: each is dropped. (`10.0.0.1` is not a test here, because the lab keeps `10.0.0.0/8` off the list.) From `attacker-201`, send a packet with a spoofed source outside segment 7: the source check drops it. Try SSH to the switch from the external side and from a user VLAN: refused. Try a management connection leaving the switch toward the external side: blocked. Capture on the external link: no IPv6 router advertisements leave.

**Evidence.** The ACL and interface configuration, counters for each dropped class, and the captures.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.4 — Control-plane protection and QoS

**Goal.** Show that the router limits control-plane resource use, and that a QoS policy keeps a flood from starving priority traffic.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-RTR-000110` | I | Protect the control plane against denial-of-service attacks | Partial | FortiSwitchOS 7.6.7 CLI Reference p69; FortiSwitchOS 7.6.7 CLI Reference p69, 174 |
| `SRG-NET-000193-RTR-000112` | II | Enforce a QoS policy that limits packet-flooding denial-of-service attacks | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p168 |

**Uses.** `sw-648f-1`, `rtr-peer-1` as an OSPF neighbor sending many routes, a traffic generator, and `flow-201`. Workbook prerequisites: P8, P9 (P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature).

**Configure.**

1. Limit the OSPF database so an overflow cannot exhaust memory.

   ```text
   config router ospf
       set database-overflow enable
       set database-overflow-max-external-lsa <LSAS>
   end
   ```

2. Apply a weighted QoS policy on the uplink. DISA's example for CISC-RT-000780 puts flood-prone traffic in a Scavenger class that matches DSCP CS1 (decimal 8) and gives it 5 percent of the bandwidth, with 10 percent for the default class and the rest for the classes that matter. Map DSCP CS1 to the lowest queue and give that queue the smallest weight in the policy.

   ```text
   config switch qos qos-policy
       edit <POLICY>
           set schedule weighted
   end
   config switch interface
       edit <PORT_TRUNK>
           set qos-policy <POLICY>
   end
   ```

**Positive test.** The OSPF neighbor comes up with a normal number of routes. Priority traffic keeps its throughput while bulk traffic is also sent.

**Negative test.** Inject more routes than the overflow limit from the peer: the switch enters the overflow state, logs it, and stays responsive (check CPU with `get system performance status`). Without the QoS policy, flood bulk traffic and show priority traffic degrading; with it, show priority traffic preserved.

**Evidence.** The OSPF overflow log, CPU readings, and throughput results with and without the policy.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.5 — Routing protocol and gateway redundancy authentication

**Goal.** Show that routing neighbors and VRRP peers must authenticate, and that keys have lifetimes.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000168-RTR-000078` | II | Authenticate routing protocols with FIPS 198-1 algorithms and keys with lifetimes of no more than 180 days | Partial | FortiSwitchOS 7.6.7 CLI Reference p35; FortiSwitchOS 7.6.7 CLI Reference p37 |
| `SRG-NET-000230-RTR-000001` | II | The router must be configured to implement message authentication for all control plane protocols. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p244 |

**Uses.** `sw-648f-1`, `sw-2048f-1`, `rtr-peer-1`, `ntp-201a` (P5) for key lifetimes, Advanced Features License (P8). Workbook prerequisites: P5, P8, P9, P11 (P5 Authoritative NTP servers and their authentication keys; P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature; P11 Routing protocol configured with its neighbors).

**Configure.**

1. Authenticate OSPF with keys that have lifetimes, on L5. DISA's Cisco IOS-XE Router STIG (CISC-RT-000050) asks for a FIPS 198-1 algorithm such as `hmac-sha256` and keys with a lifetime of no more than 180 days, so set `<START>` and `<END>` at most 180 days apart, as in Lab 6.9 step 3. FortiSwitchOS OSPF offers MD5 here, not HMAC-SHA-256, which is why this row is rated Partial.

   ```text
   config router ospf
       config interface
           edit <INTERFACE>
               set authentication md5
               config md5-keys
                   edit 1
                       set key <KEY>
               end
       end
   end
   config router key-chain
       edit lab-keys
           config key
               edit 1
                   set key-string <KEY>
                   set accept-lifetime <START> <END>
                   set send-lifetime <START> <END>
           end
   end
   ```

2. Configure the VRRP group with its authentication-related settings on the segment 4 interface.

   ```text
   config system interface
       edit <INTERFACE>
           config vrrp
               edit <VRID>
                   set vrip <IP>
                   set priority <PRIORITY>
           end
   end
   ```

**Positive test.** The OSPF adjacency forms with matching keys. `get router info ospf neighbor` shows Full. The VRRP backup sees the master.

**Negative test.** Change the key on one end: the adjacency drops and the log names the authentication failure. Let a key expire (set its stop time in the past): the adjacency drops. Note that VRRP authentication on FortiSwitchOS may be limited to the VRRP version in use; record exactly what the switch supports for `SRG-NET-000230-RTR-000001`.

**Evidence.** Neighbor state before and after each change, and the authentication-failure log lines.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.6 — BGP session and route protection

**Goal.** Show that BGP sessions use a loopback source, TTL security, and a unique key per peer, and that the switch rejects bogon, own-AS, wrongly originated, too-specific, and too-many prefixes and advertises only what it should.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-RTR-000124` | III | BGP: enable the Generalized TTL Security Mechanism (GTSM) | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p35 |
| `SRG-NET-000230-RTR-000002` | II | BGP: use a unique key for each autonomous system peered with | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p37 |
| `SRG-NET-000018-RTR-000002` | II | BGP: reject inbound advertisements of bogon prefixes | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p37; FortiSwitchOS 7.6.7 CLI Reference p83 |
| `SRG-NET-000018-RTR-000003` | II | BGP: reject inbound advertisements of the local AS's own prefixes | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p83 |
| `SRG-NET-000018-RTR-000004` | II | BGP: reject advertisements from a CE for prefixes not allocated to that customer | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p35 |
| `SRG-NET-000018-RTR-000005` | II | BGP: advertise only customer and local AS prefixes | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p83 |
| `SRG-NET-000205-RTR-000006` | II | BGP: do not advertise IP core prefixes | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p83 |
| `SRG-NET-000018-RTR-000006` | III | BGP: reject routes whose AS_PATH does not start with the peer's AS | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p36 |
| `SRG-NET-000018-RTR-000010` | III | BGP: reject CE routes whose originating AS does not belong to that customer | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p33 |
| `SRG-NET-000362-RTR-000117` | II | BGP: limit the number of prefixes accepted from each peer | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p35 |
| `SRG-NET-000362-RTR-000118` | III | BGP: accept no inbound prefixes longer than /24 | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p83 |
| `SRG-NET-000512-RTR-000001` | III | BGP: source iBGP sessions from a loopback address | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p243 |

**Uses.** `sw-648f-1` (AS 65201), `rtr-peer-1` (AS 65202), `rtr-peer-2` (AS 65203), the Advanced Features License (P8), loopbacks from Chapter 999. Workbook prerequisites: P8, P9, P11 (P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature; P11 Routing protocol configured with its neighbors).

**Configure.**

1. Source iBGP from the loopback.

   ```text
   config system interface
       edit <LOOPBACK>
           set type loopback
           set ip <LOOPBACK_IP> <HOST_MASK>
   end
   config router bgp
       config neighbor
           edit <IBGP_PEER>
               set update-source <LOOPBACK>
       end
   end
   ```

2. Enable TTL security and a unique key for the eBGP peer.

   ```text
   config router bgp
       config neighbor
           edit <EBGP_PEER>
               set ebgp-ttl-security-hops 1
       end
   end
   ```

3. Set the unique key.

   ```text
   config router bgp
       config neighbor
           edit <EBGP_PEER>
               set password <UNIQUE_KEY>
       end
   end
   ```

4. Reject bogon and own-AS prefixes with a prefix list. DISA's Cisco IOS-XE Router STIG (CISC-RT-000490, RTR V3R5) gives its own list of current bogon prefixes for BGP, which differs from the ACL list of Lab 6.3 step 4: it has `192.88.99.0/24` and not `192.0.0.0/24`, and `224.0.0.0/4` in place of `224.0.0.0/3`. Its full list is `0.0.0.0/8`, `10.0.0.0/8`, `100.64.0.0/10`, `127.0.0.0/8`, `169.254.0.0/16`, `172.16.0.0/12`, `192.0.2.0/24`, `192.88.99.0/24`, `192.168.0.0/16`, `198.18.0.0/15`, `198.51.100.0/24`, `203.0.113.0/24`, `224.0.0.0/4`, and `240.0.0.0/4` (listed twice in the STIG), each with `le 32`, and it ends with `permit 0.0.0.0/0 ge 8`, because a prefix list denies what no rule permits. Keep the list current, as for Lab 6.3. **In this lab, leave out `10.0.0.0/8`:** the peers advertise prefixes inside `10.200.0.0/16`, which that rule would reject; on a real edge, keep it. Rules 1 to 13 are the bogon denies. Rule 20 rejects the switch's own prefix and rule 21 a prefix that is not allocated, for the tests of step 11; `<LOCAL_AS_PREFIX>` is a prefix the switch originates, and `<UNALLOCATED_PREFIX>` is one you pick from IANA's unallocated space or, in the lab, any prefix outside the plan. Rule 100 is DISA's final permit; step 10 narrows it to /24.

   ```text
   config router prefix-list
       edit PREFIX_FILTER
           config rule
               edit 1
                   set action deny
                   set prefix 0.0.0.0 255.0.0.0
                   set le 32
               next
               edit 2
                   set action deny
                   set prefix 100.64.0.0 255.192.0.0
                   set le 32
               next
               edit 3
                   set action deny
                   set prefix 127.0.0.0 255.0.0.0
                   set le 32
               next
               edit 4
                   set action deny
                   set prefix 169.254.0.0 255.255.0.0
                   set le 32
               next
               edit 5
                   set action deny
                   set prefix 172.16.0.0 255.240.0.0
                   set le 32
               next
               edit 6
                   set action deny
                   set prefix 192.0.2.0 255.255.255.0
                   set le 32
               next
               edit 7
                   set action deny
                   set prefix 192.88.99.0 255.255.255.0
                   set le 32
               next
               edit 8
                   set action deny
                   set prefix 192.168.0.0 255.255.0.0
                   set le 32
               next
               edit 9
                   set action deny
                   set prefix 198.18.0.0 255.254.0.0
                   set le 32
               next
               edit 10
                   set action deny
                   set prefix 198.51.100.0 255.255.255.0
                   set le 32
               next
               edit 11
                   set action deny
                   set prefix 203.0.113.0 255.255.255.0
                   set le 32
               next
               edit 12
                   set action deny
                   set prefix 224.0.0.0 240.0.0.0
                   set le 32
               next
               edit 13
                   set action deny
                   set prefix 240.0.0.0 240.0.0.0
                   set le 32
               next
               edit 20
                   set action deny
                   set prefix <LOCAL_AS_PREFIX> <MASK>
                   set le 32
               next
               edit 21
                   set action deny
                   set prefix <UNALLOCATED_PREFIX> <MASK>
                   set le 32
               next
               edit 100
                   set action permit
                   set prefix 0.0.0.0 0.0.0.0
                   set ge 8
                   set le 32
               next
           end
   end
   config router bgp
       config neighbor
           edit <EBGP_PEER>
               set prefix-list-in PREFIX_FILTER
       end
   end
   ```

5. Reject prefixes not allocated to the customer edge peer.

   ```text
   config router bgp
       config neighbor
           edit <CE_PEER>
               set prefix-list-in <CUSTOMER_PREFIX_LIST>
       end
   end
   ```

6. Advertise only customer and local prefixes, and never the core.

   ```text
   config router prefix-list
       edit CE_PREFIX_ADVERTISEMENTS
           config rule
               edit 1
                   set action permit
                   set prefix <CUSTOMER_PREFIX> <MASK>
                   set le 32
           end
   end
   config router bgp
       config neighbor
           edit <CE_PEER>
               set prefix-list-out CE_PREFIX_ADVERTISEMENTS
       end
   end
   ```

7. Require the first AS in the path to be the peer's.

   ```text
   config router bgp
       config neighbor
           edit <EBGP_PEER>
               set enforce-first-as enable
       end
   end
   ```

8. Reject routes whose origin AS is not the customer's.

   ```text
   config router aspath-list
       edit <ASPATH_LIST>
           config rule
               edit 1
                   set action permit
                   set regexp <CUSTOMER_ASN_REGEX>
           end
   end
   config router bgp
       config neighbor
           edit <CE_PEER>
               set filter-list-in <ASPATH_LIST>
       end
   end
   ```

9. Limit the prefixes accepted from each peer.

   ```text
   config router bgp
       config neighbor
           edit <EBGP_PEER>
               set maximum-prefix <MAXIMUM>
       end
   end
   ```

10. Reject prefixes longer than /24: narrow rule 100, the final permit of step 4, to /24. Leave rules 1 to 21 alone; they are the denies.

    ```text
    config router prefix-list
        edit PREFIX_FILTER
            config rule
                edit 100
                    set le 24
            end
    end
    ```

    Then run `show router prefix-list PREFIX_FILTER` and confirm that rule 100 still has `ge 8` and `le 24`; this was not checked on a unit, and a prefix of `0.0.0.0 0.0.0.0` may display as `any`.

11. On the peers (FRR), announce the test prefixes: a bogon (`192.168.99.0/24`), the switch's own prefix, an unallocated prefix, a /25, and enough valid prefixes of /24 or shorter to exceed the maximum (prefixes that PREFIX_FILTER rejects may not count toward it). For example on `rtr-peer-1`: `router bgp 65202`, `neighbor 10.200.0.160 remote-as 65201`, `address-family ipv4 unicast`, `network 192.168.99.0/24`.

**Positive test.** The eBGP session comes up with the same key on both ends, and `get router info bgp summary` shows Established. Allowed customer prefixes are installed. Only customer and local prefixes are advertised to the peer.

**Negative test.** Announce each bad prefix class from the peer and show it rejected: `get router info bgp neighbors <PEER> received-routes` lacks it. Change the key on one end: the session drops. Send BGP from a host more than one hop away (TTL below 254): the session is refused. Exceed the maximum prefix count: the session is torn down and logged. Prepend a wrong first AS: the route is rejected.

**Evidence.** `get router info bgp summary` and received-routes before and after each test, and the session logs.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.7 — VRF separation

**Goal.** Show that interfaces bound to different VRFs cannot reach each other without an explicit route.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000512-RTR-000005` | I | PE: bind each VRF to the right interfaces to keep L3VPNs separate | Partial | FortiSwitchOS 7.6.7 CLI Reference p69; FortiSwitchOS 7.6.7 CLI Reference p99 |

**Uses.** `sw-2048f-1`, the Advanced Features License (P8), two test hosts in different VRFs. Workbook prerequisites: P8, P9 (P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature).

**Configure.**

1. Create the VRF and bind the interface to it.

   ```text
   config router vrf
       edit <VRF>
           set vrfid <ID>
   end
   config system interface
       edit <INTERFACE>
           set vrf <VRF>
   end
   ```

**Positive test.** Hosts in the same VRF reach each other.

**Negative test.** A host in one VRF cannot reach a host in the other (no route and no leak). Adding an explicit route leak allows it, which proves the separation was the cause.

**Evidence.** `get router info routing-table all` for each VRF and the failed and successful pings.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.8 — Multicast routing: PIM interfaces, neighbor filters, and boundaries

**Goal.** Show that PIM runs only on interfaces that need it, that PIM neighbors are filtered, and that administratively scoped multicast stops at a boundary.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000019-RTR-000003` | II | Multicast: disable PIM on interfaces that do not need multicast routing | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p67 |
| `SRG-NET-000019-RTR-000004` | II | Multicast: bind a PIM neighbor filter to PIM interfaces | Partial | FortiSwitchOS 7.6.7 CLI Reference p67 |
| `SRG-NET-000019-RTR-000005` | III | Multicast edge: set boundaries for administratively scoped multicast | Partial | FortiSwitchOS 7.6.7 CLI Reference p104 |

**Uses.** `sw-648f-1`, `rtr-peer-1`, `mcast-src-201` on segment 12, and a receiver. PIM-SSM only; the Advanced Features License (P8). Workbook prerequisites: P8, P9 (P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature).

**Configure.**

1. Enable PIM-SSM on the interface that needs it and nowhere else.

   ```text
   config router multicast
       config interface
           edit <INTERFACE>
               set pim-mode ssm-mode
       end
   end
   ```

2. Bind a PIM neighbor filter to the PIM interface.

   ```text
   config router multicast
       config interface
           edit <INTERFACE>
               set pim-mode ssm-mode
       end
   end
   ```

3. Block administratively scoped multicast at the boundary with an ACL. The range is `239.0.0.0/8`, as in DISA's example for CISC-RT-000810.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <BOUNDARY_PORT>
           config classifier
               set dst-ip-prefix 239.0.0.0 255.0.0.0
           end
           config action
               set drop enable
           end
   end
   ```

**Positive test.** An SSM join from the receiver builds the tree and the stream arrives.

**Negative test.** A PIM hello from an unfiltered neighbor on a non-PIM interface is ignored. A stream to an administratively scoped group (`239.0.0.0/8`) does not cross the boundary.

**Evidence.** `get router info multicast pim` output and the receiver's capture.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.9 — Hashed routing authentication with key lifetimes of 180 days or less

**Goal.** Show that OSPF and BGP use hashed (MD5) authentication, never plain text, and that keys carry lifetimes of 180 days or less where the protocol supports them.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000168-RTR-000077` | II | Use hashed (MD5) rather than plain-text routing protocol authentication | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p70 |
| `SRG-NET-000230-RTR-000003` | II | Use routing protocol keys with lifetimes of no more than 180 days | Partial | FortiSwitchOS 7.6.7 CLI Reference p66 |

**Uses.** `sw-648f-1`, `sw-2048f-1` (OSPF on L5), `rtr-peer-1` (BGP on L1), `ntp-201a` (P5), Advanced Features License (P8). Workbook prerequisites: P5, P8, P9, P11 (P5 Authoritative NTP servers and their authentication keys; P8 FortiSwitch Advanced Features license; P9 A switch model series that supports the feature; P11 Routing protocol configured with its neighbors).

Lifetimes are partial on FortiSwitchOS: key chains with send and accept lifetimes serve RIP and IS-IS, while OSPF MD5 keys and BGP passwords have no lifetime. The lab sets the lifetime where it is available and, for OSPF and BGP, adds a rotation by procedure that you record with its date.

**Configure.**

1. Authenticate OSPF with MD5 on L5 (`10.200.0.168/31` to `10.200.0.169/31`).

   ```text
   config router ospf
       config interface
           edit l5-ospf
               set interface vlan2005
               set authentication md5
               config md5-keys
                   edit 1
                       set key <KEY_1>
                   next
               end
           next
       end
   end
   ```

2. Authenticate the BGP session to `rtr-peer-1` (AS 65202) with a TCP MD5 password.

   ```text
   config router bgp
       set as 65201
       config neighbor
           edit 10.200.0.161
               set remote-as 65202
               set password <KEY_2>
           next
       end
   end
   ```

3. Create the key chain with a lifetime of 180 days (15 552 000 seconds) or less, for the protocols that use one.

   ```text
   config router key-chain
       edit lab-keys
           config key
               edit 1
                   set key-string <KEY>
                   set accept-lifetime <START> <END>
                   set send-lifetime <START> <END>
           end
   end
   ```

4. For OSPF and BGP, write the rotation in the lab notes: new key, date, and the date the next rotation is due, no more than 180 days away.

**Positive test.** `get router info ospf neighbor` shows Full and `get router info bgp summary` shows Established. `get router info ospf interface` shows MD5 authentication.

**Negative test.** Set a different key on `rtr-peer-1` for each protocol: the OSPF adjacency and the BGP session drop and the log names the authentication failure. Set the OSPF interface to `authentication none` on one end only: the adjacency does not form. Set the key-chain accept lifetime in the past and confirm the key is rejected.

**Evidence.** The two neighbor tables before and after each change, the interface authentication line, the key-chain lifetimes, and the written rotation record.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.10 — Turn off call-home and drop fragmented ICMP

**Goal.** Show that the switch does not call home to the vendor, and that fragmented ICMP packets addressed to it are dropped.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000131-RTR-000083` | II | Disable any feature that calls home to the vendor | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p230 |
| `SRG-NET-000205-RTR-000002` | II | Drop fragmented ICMP packets destined to the switch | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p173 |

**Uses.** `sw-648f-1`, `gw-201` with a packet capture, `attacker-201` with `hping3`.

The fragmented-ICMP check drops all ICMP fragments on models that support it, not only those addressed to the switch. Record that difference from the Cisco rule.

**Configure.**

1. Disable the FortiEdge Cloud (FortiLAN Cloud) connection.

   ```text
   config system flan-cloud
       set status disable
   end
   ```

2. Turn on the fragmented-ICMP hardware check.

   ```text
   config switch security-feature
       set icmp-frag enable
   end
   ```

**Positive test.** `get system flan-cloud-mgr connection-info` shows no connection and `get system flan-cloud` shows the setting disabled, and a 10-minute capture on the switch's uplink at `gw-201` shows no connection to a vendor address.

**Negative test.** Enable the cloud setting briefly: the capture shows the connection attempt, which proves the capture would have seen a call home. Turn it off again. From `attacker-201`, `hping3 --icmp -f 10.200.0.91 -c 50`: the switch drops the fragments and its counter rises, then disable the check and confirm the fragments arrive.

**Evidence.** The cloud setting, both captures, and the drop counters with the check on and off.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 6.11 — Gaps: ICMP and ARP behavior, auxiliary port, forwarding architecture, and IP options

**Goal.** Confirm that FortiSwitchOS has no setting for these Cisco-specific behaviors, observe the behavior, and record the compensating control and residual risk.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-RTR-000111` | II | Disable gratuitous ARP on external interfaces | Not supported | FortiSwitchOS-7.6.7-Administration_Guide—Standalone_Mode.pdf p53 |
| `SRG-NET-000362-RTR-000113` | II | Disable ICMP unreachable messages on external interfaces | Not supported | — p235 |
| `SRG-NET-000362-RTR-000114` | II | Disable ICMP mask reply messages on external interfaces | Not supported | — p235 |
| `SRG-NET-000019-RTR-000001` | III | Disable the auxiliary port | Not applicable | — p— |
| `SRG-NET-000512-RTR-000100` | II | Enable Cisco Express Forwarding | Not applicable | — p— |
| `SRG-NET-000205-RTR-000015` | II | Perimeter: block all packets with IP options | Not supported | FortiSwitchOS-7.6.7_CLI_Reference.pdf p105 |
| `SRG-NET-000364-RTR-000112` | II | Perimeter: disable proxy ARP on external interfaces | Not applicable | FortiSwitchOS-7.6.7_CLI_Reference.pdf p231 -237 |

**Uses.** `sw-648f-1`, `rtr-peer-1` as a probe source.

**Configure.**

1. Confirm the absence. In the CLI, run `config system interface`, `edit <INTERFACE>`, `set ?` and `config switch acl ingress`, `edit 1`, `config classifier`, `set ?`, and search for gratuitous ARP, ICMP unreachable, ICMP mask reply, proxy ARP, and IP options. Compare with the 7.6.7 CLI Reference and keep the output.

   ```text
   config system interface
       edit <INTERFACE>
           set ?
       end
   config switch acl ingress
       edit 1
           config classifier
               set ?
           end
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

2. Observe each behavior: send a probe that triggers an ICMP unreachable, an ICMP mask request, and an ARP request for the router's address, and capture the replies on `rtr-peer-1`.

3. Apply the nearest control: place an upstream ingress ACL that drops the probe traffic before it reaches the switch, and note that the console port is the only out-of-band port (there is no auxiliary port, so `SRG-NET-000019-RTR-000001` does not apply as written).

**Positive test.** With the upstream ACL, the probes never reach the switch and no replies are seen.

**Negative test.** Without the ACL, the switch answers the probes, which proves the behavior cannot be switched off on the device. IP options packets pass the switch's ACL classifier, which cannot match them.

**Evidence.** The CLI help output, the captures, and the disposition record: Does Not Meet on the switch, with the upstream control as mitigation.

**Return to baseline.** Remove the upstream ACL and restore the baseline.

### Lab 6.12 — Gaps: IPv6 extension-header filtering

**Goal.** Confirm that FortiSwitchOS ACLs cannot match IPv6 extension headers, show the traffic passing, and record the mitigation.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000364-RTR-000200` | II | Perimeter: drop IPv6 packets with an undetermined transport | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000201` | II | Perimeter: drop IPv6 packets with a Routing Header type 0, 1, or 3 to 255 | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000202` | II | Perimeter: drop IPv6 Hop-by-Hop headers with invalid option types | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000203` | II | Perimeter: drop IPv6 Destination Option headers with invalid option types | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000204` | II | Perimeter: drop IPv6 extension headers with the Endpoint Identification option | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000205` | II | Perimeter: drop IPv6 Destination Option headers with the NSAP address option | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |
| `SRG-NET-000364-RTR-000206` | II | Perimeter: drop IPv6 Hop-by-Hop or Destination Option headers with undefined option types | Not supported | FortiOS-7.6.7-CLI_Reference.pdf p515 |

**Uses.** `sw-2048f-1`, a Linux host with `scapy` on segment 7 and a receiver on segment 2.

**Configure.**

1. Confirm the absence. In the ACL classifier, run `set ?` and look for IPv6 extension-header or routing-header fields; compare with the CLI Reference and keep the output.

   ```text
   config switch acl ingress
       edit 1
           config classifier
               set ?
           end
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

2. From the host, send IPv6 packets with a Routing Header type 0, a Hop-by-Hop header with an invalid option, a Destination Options header with an invalid option, and a packet with an undetermined upper-layer protocol, using `scapy`.

3. Apply the mitigation: drop IPv6 extension-header abuse on the device that supports it, such as the upstream firewall or router, or filter at the host.

**Positive test.** With the upstream filter, each crafted packet is dropped before the receiver.

**Negative test.** Without it, the packets reach the receiver, which proves the switch's ACL cannot stop them.

**Evidence.** The help output, the `scapy` commands, receiver captures, and the disposition record.

**Return to baseline.** Restore the baseline.

### Lab 6.13 — Gaps: MPLS, LDP, and RSVP-TE

**Goal.** Confirm that FortiSwitchOS has no MPLS, LDP, or RSVP-TE, and record why these requirements are not applicable to the product.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000512-RTR-000002` | III | MPLS: source LDP sessions from a loopback address | Not supported | FortiSwitchOS-7.6.7_CLI_Reference.pdf p29 |
| `SRG-NET-000512-RTR-000003` | III | MPLS: synchronize the IGP with LDP | Not supported | FortiSwitchOS-7.6.7_CLI_Reference.pdf p29 |
| `SRG-NET-000193-RTR-000001` | III | MPLS: pace RSVP-TE messages | Not supported | FortiSwitchOS-7.6.7_CLI_Reference.pdf p29 |
| `SRG-NET-000512-RTR-000004` | II | MPLS: disable TTL propagation | Not supported | FortiSwitchOS-7.6.7_CLI_Reference.pdf p29 |
| `SRG-NET-000343-RTR-000001` | II | PE: authenticate targeted LDP sessions for L2VPN with a FIPS-approved MAC | Not supported | — p29 |

**Uses.** `sw-648f-1`.

**Configure.**

1. Confirm the absence. Run `config router ?` and search for `mpls`, `ldp`, and `rsvp`. Compare with the CLI Reference and the Feature Matrix and keep the output.

   ```text
   config router ?
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

**Positive test.** `config router ?` lists no MPLS, LDP, or RSVP-TE branch, and the Feature Matrix lists none.

**Negative test.** Try `config router ldp` and `config router mpls`: the CLI rejects them.

**Evidence.** The CLI output and the Feature Matrix page, with the disposition record (not applicable: the product has no MPLS).

**Return to baseline.** Restore the baseline.

### Lab 6.14 — Gaps: provider-edge L3VPN, L2VPN, VPLS, and provider QoS roles

**Goal.** Confirm that FortiSwitch cannot take the provider-edge or provider-core role these requirements describe, apply the nearest per-port controls where the same intent exists, and record the disposition.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000512-RTR-000006` | I | PE: give each VRF the right route targets | Not supported | — p29 |
| `SRG-NET-000512-RTR-000007` | II | PE: give each VRF the right route distinguisher | Not supported | — p29 |
| `SRG-NET-000512-RTR-000008` | I | PE: set the right VC ID for each VPWS attachment circuit | Not supported | — p29 |
| `SRG-NET-000512-RTR-000009` | I | PE: define VPLS attachment circuits with a unique VPN ID per customer VLAN | Not supported | — p29 |
| `SRG-NET-000512-RTR-000010` | III | PE: enforce split horizon for all pseudowires in a VPLS bridge domain | Not supported | — p29 |
| `SRG-NET-000193-RTR-000002` | II | PE: set storm control thresholds on VPLS CE-facing interfaces | Not supported | — p29 |
| `SRG-NET-000362-RTR-000119` | III | PE: run IGMP or MLD snooping in each VPLS bridge domain | Not supported | — p29 |
| `SRG-NET-000192-RTR-000002` | II | PE: limit the MAC addresses learned in each VPLS bridge domain | Not supported | — p29 |
| `SRG-NET-000205-RTR-000007` | I | PE: block traffic destined to the IP core infrastructure | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-NET-000205-RTR-000008` | II | PE: enable loose uRPF on CE-facing interfaces | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p243 |
| `SRG-NET-000205-RTR-000016` | II | PE: drop or ignore all packets with IP options | Not applicable | — p— |
| `SRG-NET-000193-RTR-000113` | III | PE: enforce a QoS policy that favors mission-critical traffic | Not applicable | — p168, 541-543 |
| `SRG-NET-000193-RTR-000114` | III | P (MPLS core): enforce a QoS policy that favors mission-critical traffic | Not applicable | — p— |

**Uses.** `sw-2048f-1`, a traffic generator, and the BGP EVPN VXLAN configuration from Lab 6.6 for the route-target comparison.

**Configure.**

1. Confirm the absence. Run `config router ?`, `config switch ?`, and search for `vpls`, `vpws`, `l3vpn`, and `pseudowire`. Note that route targets and route distinguishers exist only under BGP EVPN VXLAN. Keep the output.

   ```text
   config router ?
   config switch ?
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

2. For the intents that have an equivalent control on other roles, apply them on the lab edge: an ingress ACL that drops traffic to core prefixes, loose source checking on an edge interface, and per-port MAC learning limits. For VPLS storm control, DISA's example (CISC-RT-000700) sets `storm-control broadcast cir 12000000` on a CE-facing gigabit interface, inside an acceptable range of 10 000 000 to 1 000 000 000 bits per second (100 000 000 to 10 000 000 000 on ten gigabit); the nearest FortiSwitch control is the per-port storm control of Lab 4.4, which counts packets per second, not bits.

   ```text
   config switch acl ingress
       edit <ID>
           set ingress-interface <EDGE_PORT>
           config classifier
               set dst-ip-prefix <CORE_PREFIX> <MASK>
           end
           config action
               set drop enable
           end
   end
   ```

3. Apply a QoS policy to favor mission-critical traffic, using the QoS sample in the workbook. As in Lab 6.4 step 2, DISA's example (CISC-RT-000780) keeps a Scavenger class, DSCP CS1, at 5 percent.

**Positive test.** The edge ACL drops traffic to the core prefix, loose source checking passes a valid source, and the QoS policy keeps critical traffic ahead of bulk.

**Negative test.** `config router vpls` and similar commands are rejected. Traffic to a core prefix is dropped only because of the edge ACL, which proves the control is not part of a provider-edge function.

**Evidence.** The CLI output, the ACL and QoS results, and the disposition record (not applicable: the switch cannot be a provider edge or core).

**Return to baseline.** Restore the baseline.

### Lab 6.15 — Gaps: rendezvous-point and designated-router multicast controls

**Goal.** Confirm that FortiSwitchOS runs PIM-SSM only, with no rendezvous point, and has no IGMP/MLD join or source filter or per-interface state limit; apply SSM and snooping controls and record the residual gap.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-RTR-000120` | III | RP: limit the multicast forwarding cache (PIM and MSDP source-active state) | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000019-RTR-000013` | III | RP: filter PIM Register messages for unwanted groups and sources | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000019-RTR-000014` | III | RP: filter PIM Join messages for unwanted groups | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000362-RTR-000121` | II | RP: rate-limit PIM Register messages | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000364-RTR-000114` | III | DR: let hosts join only approved multicast groups (IGMP and MLD report filter) | Not supported | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000364-RTR-000115` | II | DR: let hosts join groups only from approved sources | Not supported | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000362-RTR-000122` | II | DR: limit the multicast route states created by IGMP and MLD reports | Not supported | FortiSwitchOS 7.6.7 CLI Reference p66 |
| `SRG-NET-000362-RTR-000123` | II | DR: set the SPT threshold to infinity where Any Source Multicast is used | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p66 |

**Uses.** `sw-648f-1`, `mcast-src-201`, a receiver, `attacker-201` as a rogue receiver.

**Configure.**

1. Confirm the absence. Run `config router multicast`, then `set ?`, and `config router multicast`, `config pim-sm-global`, `set ?`, and search for rendezvous point and register settings. Keep the output.

   ```text
   config router multicast
       set ?
   end
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

2. Use PIM-SSM so no rendezvous point or register messages exist, and enable IGMP and MLD snooping on the receiver VLAN.

**Positive test.** An SSM join for an approved source and group builds the tree. Snooping limits the stream to the receiving port.

**Negative test.** From `attacker-201`, send IGMP reports for many unapproved groups: the switch accepts them (there is no per-interface limit or filter), which is the residual gap. Record it and the upstream control that limits it.

**Evidence.** The help output, the multicast state table, and the disposition record.

**Return to baseline.** Restore the baseline.

### Lab 6.16 — Gaps: MSDP

**Goal.** Confirm that FortiSwitchOS does not run MSDP and record why the MSDP requirements are not applicable.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000364-RTR-000116` | II | MSDP: accept MSDP packets only from known peers | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-NET-000343-RTR-000002` | II | MSDP: authenticate all received MSDP packets | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-NET-000018-RTR-000007` | III | MSDP: filter received source-active messages for unwanted groups and sources | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-NET-000018-RTR-000008` | III | MSDP: filter source-active messages sent to external peers | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-NET-000018-RTR-000009` | III | MSDP: limit source-active messages accepted from each peer | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-NET-000512-RTR-000011` | III | MSDP: source MSDP traffic from a loopback address | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p29 |

**Uses.** `sw-648f-1`.

**Configure.**

1. Confirm the absence. Run `config router ?` and search for `msdp`. Compare with the CLI Reference and keep the output.

   ```text
   config router ?
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

**Positive test.** `config router ?` lists no MSDP branch.

**Negative test.** `config router msdp` is rejected, and TCP port 639 does not answer on the switch.

**Evidence.** The CLI output, a port scan of TCP 639, and the disposition record (not applicable: no MSDP).

**Return to baseline.** Restore the baseline.

## Lab Verification

Complete this sign-off once Labs 6.1 to 6.16 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from the workbook's CLI-checked syntax and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiSwitch RTR Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FSW-RT-000160 — SRG-NET-000019-RTR-000007

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000007 |
| Rule ID | SV-FSW-NET-000019-RTR-000007r1 |
| STIG ID | FSW-RT-000160 |
| SRG ID | SRG-NET-000019-RTR-000007 |
| Severity | CAT III |
| Legacy IDs | SV-207112, V-207112 |
| Classification | Unclassified |

**Rule Title:** Disable inactive Layer 3 interfaces

**Discussion:**

An inactive interface is rarely monitored or controlled and may expose a network to an undetected attack on that interface. Unauthorized personnel with access to the communication facility could gain access to a router by connecting to a configured interface that is not in use.

If an interface is no longer used, the configuration must be deleted and the interface disabled. For sub-interfaces, delete sub-interfaces that are on inactive interfaces and delete sub-interfaces that are themselves inactive. If the sub-interface is no longer necessary for authorized communications, it must be deleted.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000540 — SRG-NET-000362-RTR-000115

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000115 |
| Rule ID | SV-FSW-NET-000362-RTR-000115r1 |
| STIG ID | FSW-RT-000540 |
| SRG ID | SRG-NET-000362-RTR-000115 |
| Severity | CAT II |
| Legacy IDs | SV-207155, V-207155 |
| Classification | Unclassified |

**Rule Title:** Disable ICMP redirect messages on external interfaces

**Discussion:**

The ICMP supports IP traffic by relaying information about paths, routes, and network conditions. Routers automatically send ICMP messages under a wide variety of conditions. Redirect ICMP messages are commonly used by attackers for network mapping and diagnosis.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000510 — SRG-NET-000362-RTR-000112

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000112 |
| Rule ID | SV-FSW-NET-000362-RTR-000112r1 |
| STIG ID | FSW-RT-000510 |
| SRG ID | SRG-NET-000362-RTR-000112 |
| Severity | CAT III |
| Legacy IDs | SV-207152, V-207152 |
| Classification | Unclassified |

**Rule Title:** Disable IP directed broadcast on all interfaces

**Discussion:**

An IP directed broadcast is a datagram sent to the broadcast address of a subnet that is not directly attached to the sending machine. The directed broadcast is routed through the network as a unicast packet until it arrives at the target subnet, where it is converted into a link-layer broadcast. Because of the nature of the IP addressing architecture, only the last router in the chain, which is connected directly to the target subnet, can conclusively identify a directed broadcast.

IP directed broadcasts are used in the extremely common and popular smurf, or denial-of-service (DoS), attacks. In a smurf attack, the attacker sends Internet Control Message Protocol (ICMP) echo requests from a falsified source address to a directed broadcast address, causing all the hosts on the target subnet to send replies to the falsified source. By sending a continuous stream of such requests, the attacker can create a much larger stream of replies, which can completely inundate the host whose address is being falsified. This service should be disabled on all interfaces when not needed to prevent smurf and DoS attacks.

Directed broadcast can be enabled on internal facing interfaces to support services such as Wake-On-LAN. Case scenario may also include support for legacy applications where the content server and the clients do not support multicast. The content servers send streaming data using UDP broadcast. Used in conjunction with the IP multicast helper-map feature, broadcast data can be sent across a multicast topology. The broadcast streams are converted to multicast and vice versa at the first-hop routers and last-hop routers before entering and leaving the multicast transit area respectively. The last-hop router must convert the multicast to broadcast. Hence, this interface must be configured to forward a broadcast packet (i.e., a directed broadcast address is converted to the all nodes broadcast address).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000890 — SRG-NET-000512-RTR-000012

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000012 |
| Rule ID | SV-FSW-NET-000512-RTR-000012r1 |
| STIG ID | FSW-RT-000890 |
| SRG ID | SRG-NET-000512-RTR-000012 |
| Severity | CAT III |
| Legacy IDs | SV-220144, V-220144 |
| Classification | Unclassified |

**Rule Title:** Advertise a hop limit of at least 32 in IPv6 router advertisements

**Discussion:**

The Neighbor Discovery protocol allows a hop limit value to be advertised by routers in a Router Advertisement message being used by hosts instead of the standardized default value. If a very small value was configured and advertised to hosts on the LAN segment, communications would fail due to the hop limit reaching zero before the packets sent by a host reached its destination.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000900 — SRG-NET-000512-RTR-000013

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000013 |
| Rule ID | SV-FSW-NET-000512-RTR-000013r1 |
| STIG ID | FSW-RT-000900 |
| SRG ID | SRG-NET-000512-RTR-000013 |
| Severity | CAT II |
| Legacy IDs | SV-220145, V-220145 |
| Classification | Unclassified |

**Rule Title:** Do not use IPv6 site-local unicast addresses

**Discussion:**

As currently defined, site local addresses are ambiguous and can be present in multiple sites. The address itself does not contain any indication of the site to which it belongs. The use of site-local addresses has the potential to adversely affect network security through leaks, ambiguity, and potential misrouting as documented in section 2 of RFC3879. RFC3879 formally deprecates the IPv6 site-local unicast prefix FEC0::/10 as defined in RFC3513.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000480 — SRG-NET-000362-RTR-000109

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000109 |
| Rule ID | SV-FSW-NET-000362-RTR-000109r1 |
| STIG ID | FSW-RT-000480 |
| SRG ID | SRG-NET-000362-RTR-000109 |
| Severity | CAT II |
| Legacy IDs | SV-207149, V-207149 |
| Classification | Unclassified |

**Rule Title:** Disable zero-touch deployment features on an operational network

**Discussion:**

Network devices that are configured via a zero-touch deployment or auto-loading feature can have their startup configuration or image pushed to the device for installation via TFTP or Remote Copy (rcp). Loading an image or configuration file from the network is taking a security risk because the file could be intercepted by an attacker who could corrupt the file, resulting in a denial of service.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000650 — SRG-NET-000364-RTR-000111

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000111 |
| Rule ID | SV-FSW-NET-000364-RTR-000111r1 |
| STIG ID | FSW-RT-000650 |
| SRG ID | SRG-NET-000364-RTR-000111 |
| Severity | CAT III |
| Legacy IDs | SV-207165, V-207165 |
| Classification | Unclassified |

**Rule Title:** Perimeter: disable LLDP on external interfaces

**Discussion:**

LLDPs are primarily used to obtain protocol addresses of neighboring devices and discover platform capabilities of those devices. Use of SNMP with the LLDP Management Information Base (MIB) allows network management applications to learn the device type and the SNMP agent address of neighboring devices, thereby enabling the application to send SNMP queries to those devices. LLDPs are also media- and protocol-independent as they run over the data link layer; therefore, two systems that support different network-layer protocols can still learn about each other. Allowing LLDP messages to reach external network nodes is dangerous as it provides an attacker a method to obtain information of the network infrastructure that can be useful to plan an attack.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.1](#lab-61--interface-and-ipv6-hygiene).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000010 — SRG-NET-000018-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000001 |
| Rule ID | SV-FSW-NET-000018-RTR-000001r1 |
| STIG ID | FSW-RT-000010 |
| SRG ID | SRG-NET-000018-RTR-000001 |
| Severity | CAT II |
| Legacy IDs | SV-207097, V-207097 |
| Classification | Unclassified |

**Rule Title:** Enforce approved information flow control on routed traffic

**Discussion:**

Information flow control regulates where information is allowed to travel within a network and between interconnected networks. The flow of all network traffic must be monitored and controlled so it does not introduce any unacceptable risk to the network infrastructure or data. Information flow control policies and enforcement mechanisms are commonly employed by organizations to control the flow of information between designated sources and destinations (e.g., networks, individuals, and devices) within information systems.

Enforcement occurs, for example, in boundary protection devices (e.g., gateways, routers, guards, encrypted tunnels, and firewalls) that employ rule sets or establish configuration settings that restrict information system services, provide a packet filtering capability based on header information, or provide a message filtering capability based on message content (e.g., implementing key word searches or using document characteristics).

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000210 — SRG-NET-000078-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000078-RTR-000001 |
| Rule ID | SV-FSW-NET-000078-RTR-000001r1 |
| STIG ID | FSW-RT-000210 |
| SRG ID | SRG-NET-000078-RTR-000001 |
| Severity | CAT III |
| Legacy IDs | SV-207122, V-207122 |
| Classification | Unclassified |

**Rule Title:** Log all packets dropped by interface ACLs

**Discussion:**

Auditing and logging are key components of any security architecture. It is essential for security personnel to know what is being done or attempted to be done, and by whom, to compile an accurate risk assessment. Auditing the actions on network devices provides a means to recreate an attack or identify a configuration mistake on the device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets).

**CCIs:**

**CCI-000134**: Ensure that audit records containing information that establishes the outcome of the event.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 e

### FSW-RT-000190 — SRG-NET-000076-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000076-RTR-000001 |
| Rule ID | SV-FSW-NET-000076-RTR-000001r1 |
| STIG ID | FSW-RT-000190 |
| SRG ID | SRG-NET-000076-RTR-000001 |
| Severity | CAT II |
| Legacy IDs | SV-207120, V-207120 |
| Classification | Unclassified |

**Rule Title:** Record where each dropped-packet event occurred

**Discussion:**

Without establishing where events occurred, it is impossible to establish, correlate, and investigate the events leading up to an outage or attack.

In order to compile an accurate risk assessment and provide forensic analysis, it is essential for security personnel to know where events occurred, such as router components, modules, device identifiers, node names, and functionality.

Associating information about where the event occurred within the network provides a means of investigating an attack, recognizing resource utilization or capacity thresholds, or identifying an improperly configured router.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets).

**CCIs:**

**CCI-000132**: Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 c

### FSW-RT-000200 — SRG-NET-000077-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000077-RTR-000001 |
| Rule ID | SV-FSW-NET-000077-RTR-000001r1 |
| STIG ID | FSW-RT-000200 |
| SRG ID | SRG-NET-000077-RTR-000001 |
| Severity | CAT II |
| Legacy IDs | SV-207121, V-207121 |
| Classification | Unclassified |

**Rule Title:** Record the source of each dropped-packet event

**Discussion:**

Without establishing the source of the event, it is impossible to establish, correlate, and investigate the events leading up to an outage or attack.

In order to compile an accurate risk assessment and provide forensic analysis, security personnel need to know the source of the event.

In addition to logging where events occur within the network, the audit records must also identify sources of events such as IP addresses, processes, and node or device names.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.2](#lab-62--acl-information-flow-control-and-logging-of-dropped-packets).

**CCIs:**

**CCI-000133**: Ensure that audit records containing information that establishes the source of the event.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 d

### FSW-RT-000310 — SRG-NET-000202-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000202-RTR-000001 |
| Rule ID | SV-FSW-NET-000202-RTR-000001r1 |
| STIG ID | FSW-RT-000310 |
| SRG ID | SRG-NET-000202-RTR-000001 |
| Severity | CAT I |
| Legacy IDs | SV-207132, V-207132 |
| Classification | Unclassified |

**Rule Title:** Perimeter: deny traffic by default and allow by exception

**Discussion:**

A deny-all, permit-by-exception network communications traffic policy ensures only connections that are essential and approved are allowed.

This requirement applies to both inbound and outbound network communications traffic. All inbound and outbound traffic must be denied by default. Firewalls and perimeter routers should only allow traffic through that is explicitly permitted. The initial defense for the internal network is to block any traffic at the perimeter attempting to make a connection to a host residing on the internal network. In addition, allowing unknown or undesirable outbound traffic by the firewall or router will establish a state that will permit the return of this undesirable traffic inbound.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001109**: Deny network communications traffic by default and allow network communications traffic by exception at managed interfaces; and/or for organization-defined systems.

- NIST SP 800-53 :: SC-7 (5)
- NIST SP 800-53A :: SC-7 (5).1 (i) (ii)
- NIST SP 800-53 Revision 4 :: SC-7 (5)
- NIST SP 800-53 Revision 5 :: SC-7 (5)

### FSW-RT-000120 — SRG-NET-000019-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000002 |
| Rule ID | SV-FSW-NET-000019-RTR-000002r1 |
| STIG ID | FSW-RT-000120 |
| SRG ID | SRG-NET-000019-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207108, V-207108 |
| Classification | Unclassified |

**Rule Title:** Perimeter: control traffic between interconnected networks by policy

**Discussion:**

Information flow control regulates authorized information to travel within a network and between interconnected networks. Controlling the flow of network traffic is critical so it does not introduce any unacceptable risk to the network infrastructure or data. An example of a flow control restriction is blocking outside traffic claiming to be from within the organization. For most routers, internal information flow control is a product of system design.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000630 — SRG-NET-000364-RTR-000109

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000109 |
| Rule ID | SV-FSW-NET-000364-RTR-000109r1 |
| STIG ID | FSW-RT-000630 |
| SRG ID | SRG-NET-000364-RTR-000109 |
| Severity | CAT II |
| Legacy IDs | SV-207163, V-207163 |
| Classification | Unclassified |

**Rule Title:** Perimeter: route inbound traffic only from authorized sources to authorized destinations

**Discussion:**

Unrestricted traffic may contain malicious traffic that poses a threat to an enclave or to other connected networks. Additionally, unrestricted traffic may transit a network, which uses bandwidth and other resources.

Traffic can be restricted directly by an access control list (ACL), which is a firewall function, or by Policy Routing. Policy Routing is a technique used to make routing decisions based on a number of different criteria other than just the destination network, including source or destination network, source or destination address, source or destination port, protocol, packet size, and packet classification. This overrides the router's normal routing procedures used to control the specific paths of network traffic. It is normally used for traffic engineering but can also be used to meet security requirements; for example, traffic that is not allowed can be routed to the Null0 or discard interface. Policy Routing can also be used to control which prefixes appear in the routing table.

This requirement is intended to allow network administrators the flexibility to use whatever technique is most effective.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000640 — SRG-NET-000364-RTR-000110

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000110 |
| Rule ID | SV-FSW-NET-000364-RTR-000110r1 |
| STIG ID | FSW-RT-000640 |
| SRG ID | SRG-NET-000364-RTR-000110 |
| Severity | CAT II |
| Legacy IDs | SV-207164, V-207164 |
| Classification | Unclassified |

**Rule Title:** Perimeter: block inbound packets with bogon source addresses

**Discussion:**

Bogons include IP packets on the public Internet that contain addresses that are not in any range allocated or delegated by the Internet Assigned Numbers Authority (IANA) or a delegated regional Internet registry (RIR) and allowed for public Internet use. Bogons also include multicast, IETF reserved, and special purpose address space as defined in RFC 6890.
Security of the Internet's routing system relies on the ability to authenticate an assertion of unique control of an address block. Measures to authenticate such assertions rely on the validation the address block forms as part of an existing allocated address block, and must be a trustable and unique reference in the IANA address registries. The intended use of a Bogon address would only be for the purpose of address spoofing in denial-of-service attacks. Hence, it is imperative that IP packets with a source Bogon address are blocked at the network’s perimeter.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000400 — SRG-NET-000205-RTR-000014

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000014 |
| Rule ID | SV-FSW-NET-000205-RTR-000014r1 |
| STIG ID | FSW-RT-000400 |
| SRG ID | SRG-NET-000205-RTR-000014 |
| Severity | CAT I |
| Legacy IDs | SV-216979, V-216979 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop outbound packets with illegitimate source addresses (egress filter or uRPF)

**Discussion:**

A compromised host in an enclave can be used by a malicious platform to launch cyber attacks on third parties. This is a common practice in "botnets", which are a collection of compromised computers using malware to attack other computers or networks. DDoS attacks frequently leverage IP source address spoofing to send packets to multiple hosts that in turn will then send return traffic to the hosts with the IP addresses that were forged. This can generate significant amounts of traffic. Therefore, protection measures to counteract IP source address spoofing must be taken. When uRPF is enabled in strict mode, the packet must be received on the interface that the device would use to forward the return packet; thereby mitigating IP source address spoofing.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000330 — SRG-NET-000205-RTR-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000003 |
| Rule ID | SV-FSW-NET-000205-RTR-000003r1 |
| STIG ID | FSW-RT-000330 |
| SRG ID | SRG-NET-000205-RTR-000003 |
| Severity | CAT II |
| Legacy IDs | SV-207135, V-207135 |
| Classification | Unclassified |

**Rule Title:** Perimeter: filter traffic into the enclave as DoD Instruction 8551.01 requires

**Discussion:**

Vulnerability assessments must be reviewed by the System Administrator, and protocols must be approved by the Information Assurance (IA) staff before entering the enclave.

Access control lists (ACLs) are the first line of defense in a layered security approach. They permit authorized packets and deny unauthorized packets based on port or service type. They enhance the posture of the network by not allowing packets to reach a potential target within the security domain. The lists provided are highly susceptible ports and services that should be blocked or limited as much as possible without adversely affecting customer requirements. Auditing packets attempting to penetrate the network but that are stopped by an ACL will allow network administrators to broaden their protective ring and more tightly define the scope of operation.

If the perimeter is in a Deny-by-Default posture and what is allowed through the filter is in accordance with DoD Instruction 8551.1, and if the permit rule is explicitly defined with explicit ports and protocols allowed, then all requirements related to PPS being blocked would be satisfied.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000340 — SRG-NET-000205-RTR-000004

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000004 |
| Rule ID | SV-FSW-NET-000205-RTR-000004r1 |
| STIG ID | FSW-RT-000340 |
| SRG ID | SRG-NET-000205-RTR-000004 |
| Severity | CAT II |
| Legacy IDs | SV-207136, V-207136 |
| Classification | Unclassified |

**Rule Title:** Perimeter: filter ingress traffic inbound on the external interface

**Discussion:**

Access lists are used to separate data traffic into that which it will route (permitted packets) and that which it will not route (denied packets). Secure configuration of routers makes use of access lists for restricting access to services on the router itself as well as for filtering traffic passing through the router.

Inbound versus Outbound: It should be noted that some operating systems default access lists are applied to the outbound queue. The more secure solution is to apply the access list to the inbound queue for three reasons:

- The router can protect itself before damage is inflicted.
- The input port is still known and can be filtered upon.
- It is more efficient to filter packets before routing them.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000350 — SRG-NET-000205-RTR-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000005 |
| Rule ID | SV-FSW-NET-000205-RTR-000005r1 |
| STIG ID | FSW-RT-000350 |
| SRG ID | SRG-NET-000205-RTR-000005 |
| Severity | CAT II |
| Legacy IDs | SV-207137, V-207137 |
| Classification | Unclassified |

**Rule Title:** Perimeter: filter egress traffic inbound on the internal interface

**Discussion:**

Access lists are used to separate data traffic into that which it will route (permitted packets) and that which it will not route (denied packets). Secure configuration of routers makes use of access lists for restricting access to services on the router itself as well as for filtering traffic passing through the router.

Inbound versus Outbound: It should be noted that some operating systems default access lists are applied to the outbound queue. The more secure solution is to apply the access list to the inbound queue for three reasons:

- The router can protect itself before damage is inflicted.
- The input port is still known and can be filtered upon.
- It is more efficient to filter packets before routing them.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000670 — SRG-NET-000364-RTR-000113

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000113 |
| Rule ID | SV-FSW-NET-000364-RTR-000113r1 |
| STIG ID | FSW-RT-000670 |
| SRG ID | SRG-NET-000364-RTR-000113 |
| Severity | CAT II |
| Legacy IDs | SV-207167, V-207167 |
| Classification | Unclassified |

**Rule Title:** Perimeter: block all outbound management traffic

**Discussion:**

For in-band management, the management network must have its own subnet in order to enforce control and access boundaries provided by Layer 3 network nodes, such as routers and firewalls. Management traffic between the managed network elements and the management network is routed via the same links and nodes as that used for production or operational traffic. Safeguards must be implemented to ensure that the management traffic does not leak past the perimeter of the managed network.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000910 — SRG-NET-000512-RTR-000014

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000014 |
| Rule ID | SV-FSW-NET-000512-RTR-000014r1 |
| STIG ID | FSW-RT-000910 |
| SRG ID | SRG-NET-000512-RTR-000014 |
| Severity | CAT II |
| Legacy IDs | SV-220146, V-220146 |
| Classification | Unclassified |

**Rule Title:** Perimeter: suppress IPv6 router advertisements on external interfaces

**Discussion:**

Many of the known attacks in stateless autoconfiguration are defined in RFC 3756 were present in IPv4 ARP attacks. To mitigate these vulnerabilities, links that have no hosts connected such as the interface connecting to external gateways must be configured to suppress router advertisements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000390 — SRG-NET-000205-RTR-000012

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000012 |
| Rule ID | SV-FSW-NET-000205-RTR-000012r1 |
| STIG ID | FSW-RT-000390 |
| SRG ID | SRG-NET-000205-RTR-000012 |
| Severity | CAT II |
| Legacy IDs | SV-207144, V-207144 |
| Classification | Unclassified |

**Rule Title:** Permit management traffic only through the out-of-band management interface

**Discussion:**

The OOBM access switch will connect to the management interface of the managed network elements. The management interface can be a true OOBM interface or a standard interface functioning as the management interface. In either case, the management interface of the managed network element will be directly connected to the OOBM network.

An OOBM interface does not forward transit traffic, thereby providing complete separation of production and management traffic. Since all management traffic is immediately forwarded into the management network, it is not exposed to possible tampering. The separation also ensures that congestion or failures in the managed network do not affect the management of the device. If the device does not have an OOBM port, the interface functioning as the management interface must be configured so that management traffic does not leak into the managed network and that production traffic does not leak into the management network.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.3](#lab-63--perimeter-filtering-default-deny-bogons-source-validation-and-management-traffic).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000490 — SRG-NET-000362-RTR-000110

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000110 |
| Rule ID | SV-FSW-NET-000362-RTR-000110r1 |
| STIG ID | FSW-RT-000490 |
| SRG ID | SRG-NET-000362-RTR-000110 |
| Severity | CAT I |
| Legacy IDs | SV-207150, V-207150 |
| Classification | Unclassified |

**Rule Title:** Protect the control plane against denial-of-service attacks

**Discussion:**

The Route Processor (RP) is critical to all network operations because it is the component used to build all forwarding paths for the data plane via control plane processes. It is also instrumental with ongoing network management functions that keep the routers and links available for providing network services. Any disruption to the RP or the control and management planes can result in mission-critical network outages.

A DoS attack targeting the RP can result in excessive CPU and memory utilization. To maintain network stability and RP security, the router must be able to handle specific control plane and management plane traffic that is destined to the RP. In the past, one method of filtering was to use ingress filters on forwarding interfaces to filter both forwarding path and receiving path traffic. However, this method does not scale well as the number of interfaces grows and the size of the ingress filters grows. Control plane policing increases the security of routers and multilayer switches by protecting the RP from unnecessary or malicious traffic. Filtering and rate limiting the traffic flow of control plane packets can be implemented to protect routers against reconnaissance and DoS attacks, allowing the control plane to maintain packet forwarding and protocol states despite an attack or heavy load on the router or multilayer switch.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.4](#lab-64--control-plane-protection-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.4](#lab-64--control-plane-protection-and-qos).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000280 — SRG-NET-000193-RTR-000112

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-RTR-000112 |
| Rule ID | SV-FSW-NET-000193-RTR-000112r1 |
| STIG ID | FSW-RT-000280 |
| SRG ID | SRG-NET-000193-RTR-000112 |
| Severity | CAT II |
| Legacy IDs | SV-207129, V-207129 |
| Classification | Unclassified |

**Rule Title:** Enforce a QoS policy that limits packet-flooding denial-of-service attacks

**Discussion:**

DoS is a condition when a resource is not available for legitimate users. Packet flooding distributed denial-of-service (DDoS) attacks are referred to as volumetric attacks and have the objective of overloading a network or circuit to deny or seriously degrade performance, which denies access to the services that normally traverse the network or circuit. Volumetric attacks have become relatively easy to launch using readily available tools such as Low Orbit Ion Cannon or botnets.

Measures to mitigate the effects of a successful volumetric attack must be taken to ensure that sufficient capacity is available for mission-critical traffic. Managing capacity may include, for example, establishing selected network usage priorities or quotas and enforcing them using rate limiting, Quality of Service (QoS), or other resource reservation control methods. These measures may also mitigate the effects of sudden decreases in network capacity that are the result of accidental or intentional physical damage to telecommunications facilities (such as cable cuts or weather-related outages).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.4](#lab-64--control-plane-protection-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.4](#lab-64--control-plane-protection-and-qos).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-RT-000240 — SRG-NET-000168-RTR-000078

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000168-RTR-000078 |
| Rule ID | SV-FSW-NET-000168-RTR-000078r1 |
| STIG ID | FSW-RT-000240 |
| SRG ID | SRG-NET-000168-RTR-000078 |
| Severity | CAT II |
| Legacy IDs | SV-207125, V-207125 |
| Classification | Unclassified |

**Rule Title:** Authenticate routing protocols with FIPS 198-1 algorithms and keys with lifetimes of no more than 180 days

**Discussion:**

A rogue router could send a fictitious routing update to convince a site's perimeter router to send traffic to an incorrect or even a rogue destination. This diverted traffic could be analyzed to learn confidential information about the site's network or used to disrupt the network's ability to communicate with other networks. This is known as a "traffic attraction attack" and is prevented by configuring neighbor router authentication for routing updates. However, using clear-text authentication provides little benefit since an attacker can intercept traffic and view the authentication key. This would allow the attacker to use the authentication key in an attack.

Since MD5 is vulnerable to "birthday" attacks and may be compromised, routing protocol authentication must use FIPS 198-1 validated algorithms and modules to encrypt the authentication key. This requirement applies to all IPv4 and IPv6 protocols that are used to exchange routing or packet forwarding information; this includes all Interior Gateway Protocols (such as OSPF, EIGRP, and IS-IS) and Exterior Gateway Protocols (such as BGP), MPLS-related protocols (such as LDP), and multicast-related protocols.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.5](#lab-65--routing-protocol-and-gateway-redundancy-authentication). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.5](#lab-65--routing-protocol-and-gateway-redundancy-authentication).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

### FSW-RT-000430 — SRG-NET-000230-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000230-RTR-000001 |
| Rule ID | SV-FSW-NET-000230-RTR-000001r1 |
| STIG ID | FSW-RT-000430 |
| SRG ID | SRG-NET-000230-RTR-000001 |
| Severity | CAT II |
| Legacy IDs | SV-216982, V-216982 |
| Classification | Unclassified |

**Rule Title:** The router must be configured to implement message authentication for all control plane protocols.

**Discussion:**

A rogue router could send a fictitious routing update to convince a site's perimeter router to send traffic to an incorrect or even a rogue destination. This diverted traffic could be analyzed to learn confidential information about the site's network or used to disrupt the network's ability to communicate with other networks. This is known as a "traffic attraction attack" and is prevented by configuring neighbor router authentication for routing updates.

This requirement applies to all IPv4 and IPv6 protocols that are used to exchange routing or packet forwarding information. This includes BGP, RIP, OSPF, EIGRP, IS-IS and LDP.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.5](#lab-65--routing-protocol-and-gateway-redundancy-authentication). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.5](#lab-65--routing-protocol-and-gateway-redundancy-authentication).

**CCIs:**

**CCI-001184**: Protect the authenticity of communications sessions.

- NIST SP 800-53 :: SC-23
- NIST SP 800-53A :: SC-23.1
- NIST SP 800-53 Revision 4 :: SC-23
- NIST SP 800-53 Revision 5 :: SC-23

### FSW-RT-000620 — SRG-NET-000362-RTR-000124

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000124 |
| Rule ID | SV-FSW-NET-000362-RTR-000124r1 |
| STIG ID | FSW-RT-000620 |
| SRG ID | SRG-NET-000362-RTR-000124 |
| Severity | CAT III |
| Legacy IDs | SV-216985, V-216985 |
| Classification | Unclassified |

**Rule Title:** BGP: enable the Generalized TTL Security Mechanism (GTSM)

**Discussion:**

GTSM is designed to protect a router's IP-based control plane from DoS attacks. Many attacks focused on CPU load and line-card overload can be prevented by implementing GTSM on all Exterior Border Gateway Protocol speaking routers.

GTSM is based on the fact that the vast majority of control plane peering is established between adjacent routers; that is, the Exterior Border Gateway Protocol peers are either between connecting interfaces or between loopback interfaces. Since TTL spoofing is considered nearly impossible, a mechanism based on an expected TTL value provides a simple and reasonably robust defense from infrastructure attacks based on forged control plane traffic.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000440 — SRG-NET-000230-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000230-RTR-000002 |
| Rule ID | SV-FSW-NET-000230-RTR-000002r1 |
| STIG ID | FSW-RT-000440 |
| SRG ID | SRG-NET-000230-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-216983, V-216983 |
| Classification | Unclassified |

**Rule Title:** BGP: use a unique key for each autonomous system peered with

**Discussion:**

If the same keys are used between eBGP neighbors, the chance of a hacker compromising any of the BGP sessions increases. It is possible that a malicious user exists in one autonomous system who would know the key used for the eBGP session. This user would then be able to hijack BGP sessions with other trusted neighbors.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001184**: Protect the authenticity of communications sessions.

- NIST SP 800-53 :: SC-23
- NIST SP 800-53A :: SC-23.1
- NIST SP 800-53 Revision 4 :: SC-23
- NIST SP 800-53 Revision 5 :: SC-23

### FSW-RT-000020 — SRG-NET-000018-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000002 |
| Rule ID | SV-FSW-NET-000018-RTR-000002r1 |
| STIG ID | FSW-RT-000020 |
| SRG ID | SRG-NET-000018-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207098, V-207098 |
| Classification | Unclassified |

**Rule Title:** BGP: reject inbound advertisements of bogon prefixes

**Discussion:**

Accepting route advertisements for Bogon prefixes can result in the local autonomous system (AS) becoming a transit for malicious traffic as it will in turn advertise these prefixes to neighbor autonomous systems.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000030 — SRG-NET-000018-RTR-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000003 |
| Rule ID | SV-FSW-NET-000018-RTR-000003r1 |
| STIG ID | FSW-RT-000030 |
| SRG ID | SRG-NET-000018-RTR-000003 |
| Severity | CAT II |
| Legacy IDs | SV-207099, V-207099 |
| Classification | Unclassified |

**Rule Title:** BGP: reject inbound advertisements of the local AS's own prefixes

**Discussion:**

Accepting route advertisements belonging to the local AS can result in traffic looping or being black holed, or at a minimum using a non-optimized path.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000040 — SRG-NET-000018-RTR-000004

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000004 |
| Rule ID | SV-FSW-NET-000018-RTR-000004r1 |
| STIG ID | FSW-RT-000040 |
| SRG ID | SRG-NET-000018-RTR-000004 |
| Severity | CAT II |
| Legacy IDs | SV-207100, V-207100 |
| Classification | Unclassified |

**Rule Title:** BGP: reject advertisements from a CE for prefixes not allocated to that customer

**Discussion:**

As a best practice, a service provider should only accept customer prefixes that have been assigned to that customer and any peering autonomous systems. A multi-homed customer with BGP speaking routers connected to the Internet or other external networks could be breached and used to launch a prefix de-aggregation attack. Without ingress route filtering of customers, the effectiveness of such an attack could impact the entire IP core and its customers.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000050 — SRG-NET-000018-RTR-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000005 |
| Rule ID | SV-FSW-NET-000018-RTR-000005r1 |
| STIG ID | FSW-RT-000050 |
| SRG ID | SRG-NET-000018-RTR-000005 |
| Severity | CAT II |
| Legacy IDs | SV-207101, V-207101 |
| Classification | Unclassified |

**Rule Title:** BGP: advertise only customer and local AS prefixes

**Discussion:**

Advertisement of routes by an autonomous system for networks that do not belong to any of its customers pulls traffic away from the authorized network. This causes a denial of service (DoS) on the network that allocated the block of addresses and may cause a DoS on the network that is inadvertently advertising it as the originator. It is also possible that a misconfigured or compromised router within the GIG IP core could redistribute IGP routes into BGP, thereby leaking internal routes.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000360 — SRG-NET-000205-RTR-000006

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000006 |
| Rule ID | SV-FSW-NET-000205-RTR-000006r1 |
| STIG ID | FSW-RT-000360 |
| SRG ID | SRG-NET-000205-RTR-000006 |
| Severity | CAT II |
| Legacy IDs | SV-207138, V-207138 |
| Classification | Unclassified |

**Rule Title:** BGP: do not advertise IP core prefixes

**Discussion:**

Outbound route advertisements belonging to the core can result in traffic either looping or being black holed, or at a minimum, using a non-optimized path.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000060 — SRG-NET-000018-RTR-000006

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000006 |
| Rule ID | SV-FSW-NET-000018-RTR-000006r1 |
| STIG ID | FSW-RT-000060 |
| SRG ID | SRG-NET-000018-RTR-000006 |
| Severity | CAT III |
| Legacy IDs | SV-207102, V-207102 |
| Classification | Unclassified |

**Rule Title:** BGP: reject routes whose AS_PATH does not start with the peer's AS

**Discussion:**

Verifying the path a route has traversed will ensure the IP core is not used as a transit network for unauthorized or possibly even Internet traffic. All autonomous system boundary routers (ASBRs) must ensure updates received from eBGP peers list their AS number as the first AS in the AS_PATH attribute.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000100 — SRG-NET-000018-RTR-000010

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000010 |
| Rule ID | SV-FSW-NET-000018-RTR-000010r1 |
| STIG ID | FSW-RT-000100 |
| SRG ID | SRG-NET-000018-RTR-000010 |
| Severity | CAT III |
| Legacy IDs | SV-207106, V-207106 |
| Classification | Unclassified |

**Rule Title:** BGP: reject CE routes whose originating AS does not belong to that customer

**Discussion:**

Verifying the path a route has traversed will ensure that the local AS is not used as a transit network for unauthorized traffic. To ensure that the local AS does not carry any prefixes that do not belong to any customers, all PE routers must be configured to reject routes with an originating AS other than that belonging to the customer.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000550 — SRG-NET-000362-RTR-000117

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000117 |
| Rule ID | SV-FSW-NET-000362-RTR-000117r1 |
| STIG ID | FSW-RT-000550 |
| SRG ID | SRG-NET-000362-RTR-000117 |
| Severity | CAT II |
| Legacy IDs | SV-207156, V-207156 |
| Classification | Unclassified |

**Rule Title:** BGP: limit the number of prefixes accepted from each peer

**Discussion:**

The effects of prefix de-aggregation can degrade router performance due to the size of routing tables and also result in black-holing legitimate traffic. Initiated by an attacker or a misconfigured router, prefix de-aggregation occurs when the announcement of a large prefix is fragmented into a collection of smaller prefix announcements.

In 1997, misconfigured routers in the Florida Internet Exchange network (AS7007) de-aggregated every prefix in their routing table and started advertising the first /24 block of each of these prefixes as their own. Faced with this additional burden, the internal routers became overloaded and crashed repeatedly. This caused prefixes advertised by these routers to disappear from routing tables and reappear when the routers came back online. As the routers came back after crashing, they were flooded with the routing table information by their neighbors. The flood of information would again overwhelm the routers and cause them to crash. This process of route flapping served to destabilize not only the surrounding network but also the entire Internet. Routers trying to reach those addresses would choose the smaller, more specific /24 blocks first. This caused backbone networks throughout North America and Europe to crash.

Maximum prefix limits on peer connections combined with aggressive prefix-size filtering of customers' reachability advertisements will effectively mitigate the de-aggregation risk. BGP maximum prefix must be used on all eBGP routers to limit the number of prefixes that it should receive from a particular neighbor, whether customer or peering AS. Consider each neighbor and how many routes they should be advertising and set a threshold slightly higher than the number expected.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000560 — SRG-NET-000362-RTR-000118

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000118 |
| Rule ID | SV-FSW-NET-000362-RTR-000118r1 |
| STIG ID | FSW-RT-000560 |
| SRG ID | SRG-NET-000362-RTR-000118 |
| Severity | CAT III |
| Legacy IDs | SV-207157, V-207157 |
| Classification | Unclassified |

**Rule Title:** BGP: accept no inbound prefixes longer than /24

**Discussion:**

The effects of prefix de-aggregation can degrade router performance due to the size of routing tables and also result in black-holing legitimate traffic. Initiated by an attacker or a misconfigured router, prefix de-aggregation occurs when the announcement of a large prefix is fragmented into a collection of smaller prefix announcements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000780 — SRG-NET-000512-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000001 |
| Rule ID | SV-FSW-NET-000512-RTR-000001r1 |
| STIG ID | FSW-RT-000780 |
| SRG ID | SRG-NET-000512-RTR-000001 |
| Severity | CAT III |
| Legacy IDs | SV-207172, V-207172 |
| Classification | Unclassified |

**Rule Title:** BGP: source iBGP sessions from a loopback address

**Discussion:**

Using a loopback address as the source address offers a multitude of uses for security, access, management, and scalability of the BGP routers. It is easier to construct appropriate ingress filters for router management plane traffic destined to the network management subnet since the source addresses will be from the range used for loopback interfaces instead of a larger range of addresses used for physical interfaces. Log information recorded by authentication and syslog servers will record the router’s loopback address instead of the numerous physical interface addresses.

When the loopback address is used as the source for eBGP peering, the BGP session will be harder to hijack since the source address to be used is not known globally—making it more difficult for a hacker to spoof an eBGP neighbor. By using traceroute, a hacker can easily determine the addresses for an eBGP speaker when the IP address of an external interface is used as the source address. The routers within the iBGP domain should also use loopback addresses as the source address when establishing BGP sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.6](#lab-66--bgp-session-and-route-protection). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.6](#lab-66--bgp-session-and-route-protection).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000820 — SRG-NET-000512-RTR-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000005 |
| Rule ID | SV-FSW-NET-000512-RTR-000005r1 |
| STIG ID | FSW-RT-000820 |
| SRG ID | SRG-NET-000512-RTR-000005 |
| Severity | CAT I |
| Legacy IDs | SV-207176, V-207176 |
| Classification | Unclassified |

**Rule Title:** PE: bind each VRF to the right interfaces to keep L3VPNs separate

**Discussion:**

The primary security model for an MPLS L3VPN infrastructure is traffic separation. The service provider must guarantee the customer that traffic from one VPN does not leak into another VPN or into the core, and that core traffic must not leak into any VPN. Hence, it is imperative that each CE-facing interface can only be associated to one VRF—that alone is the fundamental framework for traffic separation.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.7](#lab-67--vrf-separation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.7](#lab-67--vrf-separation).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000130 — SRG-NET-000019-RTR-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000003 |
| Rule ID | SV-FSW-NET-000019-RTR-000003r1 |
| STIG ID | FSW-RT-000130 |
| SRG ID | SRG-NET-000019-RTR-000003 |
| Severity | CAT II |
| Legacy IDs | SV-207109, V-207109 |
| Classification | Unclassified |

**Rule Title:** Multicast: disable PIM on interfaces that do not need multicast routing

**Discussion:**

If multicast traffic is forwarded beyond the intended boundary, it is possible that it can be intercepted by unauthorized or unintended personnel. Limiting where, within the network, a given multicast group's data is permitted to flow is an important first step in improving multicast security.

A scope zone is an instance of a connected region of a given scope. Zones of the same scope cannot overlap while zones of a smaller scope will fit completely within a zone of a larger scope. For example, Admin-local scope is smaller than Site-local scope, so the administratively configured boundary fits within the bounds of a site. According to RFC 4007 IPv6 Scoped Address Architecture (section 5), scope zones are also required to be "convex from a routing perspective"; that is, packets routed within a zone must not pass through any links that are outside of the zone. This requirement forces each zone to be one contiguous island rather than a series of separate islands.

As stated in the DOD IPv6 IA Guidance for MO3, "One should be able to identify all interfaces of a zone by drawing a closed loop on their network diagram, engulfing some routers and passing through some routers to include only some of their interfaces." Therefore, it is imperative that the network engineers have documented their multicast topology and thereby knows which interfaces are enabled for multicast. Once this is done, the zones can be scoped as required.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000140 — SRG-NET-000019-RTR-000004

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000004 |
| Rule ID | SV-FSW-NET-000019-RTR-000004r1 |
| STIG ID | FSW-RT-000140 |
| SRG ID | SRG-NET-000019-RTR-000004 |
| Severity | CAT II |
| Legacy IDs | SV-207110, V-207110 |
| Classification | Unclassified |

**Rule Title:** Multicast: bind a PIM neighbor filter to PIM interfaces

**Discussion:**

PIM is a routing protocol used to build multicast distribution trees for forwarding multicast traffic across the network infrastructure. PIM traffic must be limited to only known PIM neighbors by configuring and binding a PIM neighbor filter to those interfaces that have PIM enabled. If a PIM neighbor filter is not applied to those interfaces that have PIM enabled, unauthorized routers can join the PIM domain, discover and use the rendezvous points, and also advertise their rendezvous points into the domain. This can result in a denial of service by traffic flooding or result in the unauthorized transfer of data.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000150 — SRG-NET-000019-RTR-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000005 |
| Rule ID | SV-FSW-NET-000019-RTR-000005r1 |
| STIG ID | FSW-RT-000150 |
| SRG ID | SRG-NET-000019-RTR-000005 |
| Severity | CAT III |
| Legacy IDs | SV-207111, V-207111 |
| Classification | Unclassified |

**Rule Title:** Multicast edge: set boundaries for administratively scoped multicast

**Discussion:**

If multicast traffic is forwarded beyond the intended boundary, it is possible that it can be intercepted by unauthorized or unintended personnel.

Administrative scoped multicast addresses are locally assigned and are to be used exclusively by the enterprise network or enclave. Administrative scoped multicast traffic must not cross the enclave perimeter in either direction. Restricting multicast traffic makes it more difficult for a malicious user to access sensitive traffic.

Admin-Local scope is encouraged for any multicast traffic within a network intended for network management, as well as for control plane traffic that must reach beyond link-local destinations.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.8](#lab-68--multicast-routing-pim-interfaces-neighbor-filters-and-boundaries).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000230 — SRG-NET-000168-RTR-000077

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000168-RTR-000077 |
| Rule ID | SV-FSW-NET-000168-RTR-000077r1 |
| STIG ID | FSW-RT-000230 |
| SRG ID | SRG-NET-000168-RTR-000077 |
| Severity | CAT II |
| Legacy IDs | SV-207124, V-207124 |
| Classification | Unclassified |

**Rule Title:** Use hashed (MD5) rather than plain-text routing protocol authentication

**Discussion:**

A rogue router could send a fictitious routing update to convince a site's perimeter router to send traffic to an incorrect or even a rogue destination. This diverted traffic could be analyzed to learn confidential information about the site's network or used to disrupt the network's ability to communicate with other networks. This is known as a "traffic attraction attack" and is prevented by configuring neighbor router authentication for routing updates. However, using clear-text authentication provides little benefit since an attacker can intercept traffic and view the authentication key. This would allow the attacker to use the authentication key in an attack.

This requirement applies to all IPv4 and IPv6 protocols that are used to exchange routing or packet forwarding information; this includes all Interior Gateway Protocols (such as OSPF, EIGRP, and IS-IS) and Exterior Gateway Protocols (such as BGP), MPLS-related protocols (such as LDP), and multicast-related protocols.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.9](#lab-69--hashed-routing-authentication-with-key-lifetimes-of-180-days-or-less). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.9](#lab-69--hashed-routing-authentication-with-key-lifetimes-of-180-days-or-less).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

### FSW-RT-000450 — SRG-NET-000230-RTR-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000230-RTR-000003 |
| Rule ID | SV-FSW-NET-000230-RTR-000003r1 |
| STIG ID | FSW-RT-000450 |
| SRG ID | SRG-NET-000230-RTR-000003 |
| Severity | CAT II |
| Legacy IDs | SV-216984, V-216984 |
| Classification | Unclassified |

**Rule Title:** Use routing protocol keys with lifetimes of no more than 180 days

**Discussion:**

If the keys used for routing protocol authentication are guessed, the malicious user could create havoc within the network by advertising incorrect routes and redirecting traffic. Some routing protocols allow the use of key chains for authentication. A key chain is a set of keys that is used in succession, with each having a lifetime of no more than 180 days. Changing the keys frequently reduces the risk of them eventually being guessed.

Keys cannot be used during time periods for which they are not activated. If a time period occurs during which no key is activated, neighbor authentication cannot occur, and therefore routing updates will fail. Therefore, ensure that for a given key chain, key activation times overlap to avoid any period of time during which no key is activated.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.9](#lab-69--hashed-routing-authentication-with-key-lifetimes-of-180-days-or-less). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.9](#lab-69--hashed-routing-authentication-with-key-lifetimes-of-180-days-or-less).

**CCIs:**

**CCI-001184**: Protect the authenticity of communications sessions.

- NIST SP 800-53 :: SC-23
- NIST SP 800-53A :: SC-23.1
- NIST SP 800-53 Revision 4 :: SC-23
- NIST SP 800-53 Revision 5 :: SC-23

### FSW-RT-000220 — SRG-NET-000131-RTR-000083

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000131-RTR-000083 |
| Rule ID | SV-FSW-NET-000131-RTR-000083r1 |
| STIG ID | FSW-RT-000220 |
| SRG ID | SRG-NET-000131-RTR-000083 |
| Severity | CAT II |
| Legacy IDs | SV-216978, V-216978 |
| Classification | Unclassified |

**Rule Title:** Disable any feature that calls home to the vendor

**Discussion:**

Call home services will routinely send data such as configuration and diagnostic information to the vendor for routine or emergency analysis and troubleshooting. There is a risk that transmission of sensitive data sent to unauthorized persons could result in data loss or downtime due to an attack.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.10](#lab-610--turn-off-call-home-and-drop-fragmented-icmp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.10](#lab-610--turn-off-call-home-and-drop-fragmented-icmp).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000320 — SRG-NET-000205-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000002 |
| Rule ID | SV-FSW-NET-000205-RTR-000002r1 |
| STIG ID | FSW-RT-000320 |
| SRG ID | SRG-NET-000205-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207134, V-207134 |
| Classification | Unclassified |

**Rule Title:** Drop fragmented ICMP packets destined to the switch

**Discussion:**

Fragmented ICMP packets can be generated by hackers for DoS attacks such as Ping O' Death and Teardrop. It is imperative that all fragmented ICMP packets are dropped.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.10](#lab-610--turn-off-call-home-and-drop-fragmented-icmp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.10](#lab-610--turn-off-call-home-and-drop-fragmented-icmp).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000500 — SRG-NET-000362-RTR-000111

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000111 |
| Rule ID | SV-FSW-NET-000362-RTR-000111r1 |
| STIG ID | FSW-RT-000500 |
| SRG ID | SRG-NET-000362-RTR-000111 |
| Severity | CAT II |
| Legacy IDs | SV-207151, V-207151 |
| Classification | Unclassified |

**Rule Title:** Disable gratuitous ARP on external interfaces

**Discussion:**

A gratuitous ARP is an ARP broadcast in which the source and destination MAC addresses are the same. It is used to inform the network about a host IP address. A spoofed gratuitous ARP message can cause network mapping information to be stored incorrectly, causing network malfunction.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000520 — SRG-NET-000362-RTR-000113

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000113 |
| Rule ID | SV-FSW-NET-000362-RTR-000113r1 |
| STIG ID | FSW-RT-000520 |
| SRG ID | SRG-NET-000362-RTR-000113 |
| Severity | CAT II |
| Legacy IDs | SV-207153, V-207153 |
| Classification | Unclassified |

**Rule Title:** Disable ICMP unreachable messages on external interfaces

**Discussion:**

The ICMP supports IP traffic by relaying information about paths, routes, and network conditions. Routers automatically send ICMP messages under a wide variety of conditions. Host unreachable ICMP messages are commonly used by attackers for network mapping and diagnosis.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000530 — SRG-NET-000362-RTR-000114

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000114 |
| Rule ID | SV-FSW-NET-000362-RTR-000114r1 |
| STIG ID | FSW-RT-000530 |
| SRG ID | SRG-NET-000362-RTR-000114 |
| Severity | CAT II |
| Legacy IDs | SV-207154, V-207154 |
| Classification | Unclassified |

**Rule Title:** Disable ICMP mask reply messages on external interfaces

**Discussion:**

The ICMP supports IP traffic by relaying information about paths, routes, and network conditions. Routers automatically send ICMP messages under a wide variety of conditions. Mask Reply ICMP messages are commonly used by attackers for network mapping and diagnosis.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000110 — SRG-NET-000019-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000001 |
| Rule ID | SV-FSW-NET-000019-RTR-000001r1 |
| STIG ID | FSW-RT-000110 |
| SRG ID | SRG-NET-000019-RTR-000001 |
| Severity | CAT III |
| Legacy IDs | SV-207107, V-207107 |
| Classification | Unclassified |

**Rule Title:** Disable the auxiliary port

**Discussion:**

The use of POTS lines to modems connecting to network devices provides clear text of authentication traffic over commercial circuits that could be captured and used to compromise the network. Additional war dial attacks on the device could degrade the device and the production network.

Secured modem devices must be able to authenticate users and must negotiate a key exchange before full encryption takes place. The modem will provide full encryption capability (Triple DES) or stronger. The technician who manages these devices will be authenticated using a key fob and granted access to the appropriate maintenance port; thus, the technician will gain access to the managed device (router, switch, etc.). The token provides a method of strong (two-factor) user authentication. The token works in conjunction with a server to generate one-time user passwords that will change values at second intervals. The user must know a personal identification number (PIN) and possess the token to be allowed access to the device.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000920 — SRG-NET-000512-RTR-000100

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000100 |
| Rule ID | SV-FSW-NET-000512-RTR-000100r1 |
| STIG ID | FSW-RT-000920 |
| SRG ID | SRG-NET-000512-RTR-000100 |
| Severity | CAT II |
| Legacy IDs | SV-216506, V-216506 |
| Classification | Unclassified |

**Rule Title:** Enable Cisco Express Forwarding

**Discussion:**

Configuring the network device to implement organization-wide security implementation guides and security checklists ensures compliance with federal standards and establishes a common security baseline across DoD that reflects the most restrictive security posture consistent with operational requirements.

Configuration settings are the set of parameters that can be changed that affect the security posture and/or functionality of the network device. Security-related parameters are those parameters impacting the security state of the network device, including the parameters required to satisfy other security control requirements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000410 — SRG-NET-000205-RTR-000015

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000015 |
| Rule ID | SV-FSW-NET-000205-RTR-000015r1 |
| STIG ID | FSW-RT-000410 |
| SRG ID | SRG-NET-000205-RTR-000015 |
| Severity | CAT II |
| Legacy IDs | SV-216980, V-216980 |
| Classification | Unclassified |

**Rule Title:** Perimeter: block all packets with IP options

**Discussion:**

Packets with IP options are not fast switched and henceforth must be punted to the router processor. Hackers who initiate denial-of-service (DoS) attacks on routers commonly send large streams of packets with IP options. Dropping the packets with IP options reduces the load of IP options packets on the router. The end result is a reduction in the effects of the DoS attack on the router and on downstream routers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000660 — SRG-NET-000364-RTR-000112

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000112 |
| Rule ID | SV-FSW-NET-000364-RTR-000112r1 |
| STIG ID | FSW-RT-000660 |
| SRG ID | SRG-NET-000364-RTR-000112 |
| Severity | CAT II |
| Legacy IDs | SV-207166, V-207166 |
| Classification | Unclassified |

**Rule Title:** Perimeter: disable proxy ARP on external interfaces

**Discussion:**

When Proxy ARP is enabled on a Cisco router, it allows that router to extend the network (at Layer 2) across multiple interfaces (LAN segments). Because proxy ARP allows hosts from different LAN segments to look like they are on the same segment, proxy ARP is only safe when used between trusted LAN segments. Attackers can leverage the trusting nature of proxy ARP by spoofing a trusted host and then intercepting packets. Proxy ARP should always be disabled on router interfaces that do not require it, unless the router is being used as a LAN bridge.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.11](#lab-611--gaps-icmp-and-arp-behavior-auxiliary-port-forwarding-architecture-and-ip-options).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000710 — SRG-NET-000364-RTR-000200

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000200 |
| Rule ID | SV-FSW-NET-000364-RTR-000200r1 |
| STIG ID | FSW-RT-000710 |
| SRG ID | SRG-NET-000364-RTR-000200 |
| Severity | CAT II |
| Legacy IDs | SV-220147, V-220147 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 packets with an undetermined transport

**Discussion:**

One of the fragmentation weaknesses known in IPv6 is the undetermined transport packet. This packet contains an undetermined protocol due to fragmentation. Depending on the length of the IPv6 extension header chain, the initial fragment may not contain the layer four port information of the packet.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000720 — SRG-NET-000364-RTR-000201

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000201 |
| Rule ID | SV-FSW-NET-000364-RTR-000201r1 |
| STIG ID | FSW-RT-000720 |
| SRG ID | SRG-NET-000364-RTR-000201 |
| Severity | CAT II |
| Legacy IDs | SV-220148, V-220148 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 packets with a Routing Header type 0, 1, or 3 to 255

**Discussion:**

The routing header can be used maliciously to send a packet through a path where less robust security is in place, rather than through the presumably preferred path of routing protocols. Use of the routing extension header has few legitimate uses other than as implemented by Mobile IPv6.

The Type 0 Routing Header (RFC 5095) is dangerous because it allows attackers to spoof source addresses and obtain traffic in response, rather than the real owner of the address. Secondly, a packet with an allowed destination address could be sent through a Firewall using the Routing Header functionality, only to bounce to a different node once inside. The Type 1 Routing Header is defined by a specification called "Nimrod Routing", a discontinued project funded by DARPA. Assuming that most implementations will not recognize the Type 1 Routing Header, it must be dropped. The Type 3–255 Routing Header values in the routing type field are currently undefined and should be dropped inbound and outbound.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000730 — SRG-NET-000364-RTR-000202

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000202 |
| Rule ID | SV-FSW-NET-000364-RTR-000202r1 |
| STIG ID | FSW-RT-000730 |
| SRG ID | SRG-NET-000364-RTR-000202 |
| Severity | CAT II |
| Legacy IDs | SV-220149, V-220149 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 Hop-by-Hop headers with invalid option types

**Discussion:**

These options are intended to be for the Destination Options header only. The optional and extensible natures of the IPv6 extension headers require higher scrutiny since many implementations do not always drop packets with headers that it cannot recognize and hence could cause a Denial-of-Service on the target device. In addition, the type, length, value (TLV) formatting provides the ability for headers to be very large.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000740 — SRG-NET-000364-RTR-000203

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000203 |
| Rule ID | SV-FSW-NET-000364-RTR-000203r1 |
| STIG ID | FSW-RT-000740 |
| SRG ID | SRG-NET-000364-RTR-000203 |
| Severity | CAT II |
| Legacy IDs | SV-220150, V-220150 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 Destination Option headers with invalid option types

**Discussion:**

These options are intended to be for the Hop-by-Hop header only. The optional and extensible natures of the IPv6 extension headers require higher scrutiny since many implementations do not always drop packets with headers that it cannot recognize. Hence, this could cause a Denial-of-Service on the target device. In addition, the type, length, value (TLV) formatting provides the ability for headers to be very large.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000750 — SRG-NET-000364-RTR-000204

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000204 |
| Rule ID | SV-FSW-NET-000364-RTR-000204r1 |
| STIG ID | FSW-RT-000750 |
| SRG ID | SRG-NET-000364-RTR-000204 |
| Severity | CAT II |
| Legacy IDs | SV-220151, V-220151 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 extension headers with the Endpoint Identification option

**Discussion:**

The optional and extensible natures of the IPv6 extension headers require higher scrutiny since many implementations do not always drop packets with headers that it cannot recognize, and hence could cause a Denial-of-Service on the target device. In addition, the type, length, value (TLV) formatting provides the ability for headers to be very large. This option type is associated with the Nimrod Routing system and has no defining RFC document.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000760 — SRG-NET-000364-RTR-000205

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000205 |
| Rule ID | SV-FSW-NET-000364-RTR-000205r1 |
| STIG ID | FSW-RT-000760 |
| SRG ID | SRG-NET-000364-RTR-000205 |
| Severity | CAT II |
| Legacy IDs | SV-220152, V-220152 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 Destination Option headers with the NSAP address option

**Discussion:**

The optional and extensible natures of the IPv6 extension headers require higher scrutiny since many implementations do not always drop packets with headers that it cannot recognize, and hence could cause a Denial-of-Service on the target device. In addition, the type, length, value (TLV) formatting provides the ability for headers to be very large. This option type from RFC 1888 (OSI NSAPs and IPv6) has been deprecated by RFC 4048.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000770 — SRG-NET-000364-RTR-000206

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000206 |
| Rule ID | SV-FSW-NET-000364-RTR-000206r1 |
| STIG ID | FSW-RT-000770 |
| SRG ID | SRG-NET-000364-RTR-000206 |
| Severity | CAT II |
| Legacy IDs | SV-220153, V-220153 |
| Classification | Unclassified |

**Rule Title:** Perimeter: drop IPv6 Hop-by-Hop or Destination Option headers with undefined option types

**Discussion:**

The optional and extensible natures of the IPv6 extension headers require higher scrutiny since many implementations do not always drop packets with headers that it cannot recognize, and hence could cause a Denial-of-Service on the target device. In addition, the type, length, value (TLV) formatting provides the ability for headers to be very large.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.12](#lab-612--gaps-ipv6-extension-header-filtering).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000790 — SRG-NET-000512-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000002 |
| Rule ID | SV-FSW-NET-000512-RTR-000002r1 |
| STIG ID | FSW-RT-000790 |
| SRG ID | SRG-NET-000512-RTR-000002 |
| Severity | CAT III |
| Legacy IDs | SV-207173, V-207173 |
| Classification | Unclassified |

**Rule Title:** MPLS: source LDP sessions from a loopback address

**Discussion:**

Using a loopback address as the source address offers a multitude of uses for security, access, management, and scalability of backbone routers. It is easier to construct appropriate ingress filters for router management plane traffic destined to the network management subnet since the source addresses will be from the range used for loopback interfaces instead of from a larger range of addresses used for physical interfaces. Log information recorded by authentication and syslog servers will record the router's loopback address instead of the numerous physical interface addresses.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000800 — SRG-NET-000512-RTR-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000003 |
| Rule ID | SV-FSW-NET-000512-RTR-000003r1 |
| STIG ID | FSW-RT-000800 |
| SRG ID | SRG-NET-000512-RTR-000003 |
| Severity | CAT III |
| Legacy IDs | SV-207174, V-207174 |
| Classification | Unclassified |

**Rule Title:** MPLS: synchronize the IGP with LDP

**Discussion:**

Packet loss can occur when an IGP adjacency is established and the router begins forwarding packets using the new adjacency before the LDP label exchange completes between the peers on that link. Packet loss can also occur if an LDP session closes and the router continues to forward traffic using the link associated with the LDP peer rather than an alternate pathway with a fully synchronized LDP session. The MPLS LDP-IGP Synchronization feature provides a means to synchronize LDP with OSPF or IS-IS to minimize MPLS packet loss. When an IGP adjacency is established on a link but LDP-IGP synchronization is not yet achieved or is lost, the IGP will advertise the max-metric on that link.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000260 — SRG-NET-000193-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-RTR-000001 |
| Rule ID | SV-FSW-NET-000193-RTR-000001r1 |
| STIG ID | FSW-RT-000260 |
| SRG ID | SRG-NET-000193-RTR-000001 |
| Severity | CAT III |
| Legacy IDs | SV-207127, V-207127 |
| Classification | Unclassified |

**Rule Title:** MPLS: pace RSVP-TE messages

**Discussion:**

RSVP-TE can be used to perform constraint-based routing when building LSP tunnels within the network core that will support QoS and traffic engineering requirements. RSVP-TE is also used to enable MPLS Fast Reroute, a network restoration mechanism that will reroute traffic onto a backup LSP in case of a node or link failure along the primary path. When there is a disruption in the MPLS core, such as a link flap or router reboot, the result is a significant amount of RSVP signaling, such as "PathErr" and "ResvErr" messages that need to be sent for every LSP using that link.

When RSVP messages are sent out, they are sent either hop by hop or with the router alert bit set in the IP header. This means that every router along the path must examine the packet to determine if additional processing is required for these RSVP messages. If there is enough signaling traffic in the network, it is possible for an interface to receive more packets for its input queue than it can hold, resulting in dropped RSVP messages and hence slower RSVP convergence. Increasing the size of the interface input queue can help prevent dropping packets; however, there is still the risk of having a burst of signaling traffic that can fill the queue. Solutions to mitigate this risk are RSVP message pacing or refresh reduction to control the rate at which RSVP messages are sent. RSVP refresh reduction includes the following features: RSVP message bundling, RSVP Message ID to reduce message processing overhead, Reliable delivery of RSVP messages using Message ID,  and summary refresh to reduce the amount of information transmitted every refresh interval.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-RT-000810 — SRG-NET-000512-RTR-000004

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000004 |
| Rule ID | SV-FSW-NET-000512-RTR-000004r1 |
| STIG ID | FSW-RT-000810 |
| SRG ID | SRG-NET-000512-RTR-000004 |
| Severity | CAT II |
| Legacy IDs | SV-207175, V-207175 |
| Classification | Unclassified |

**Rule Title:** MPLS: disable TTL propagation

**Discussion:**

The head end of the label-switched path (LSP), the label edge router (LER) will decrement the IP packet's time-to-live (TTL) value by one and then copy the value to the MPLS TTL field. At each label-switched router (LSR) hop, the MPLS TTL value is decremented by one. The MPLS router that pops the label (either the penultimate LSR or the egress LER) will copy the packet's MPLS TTL value to the IP TTL field and decrement it by one.

This TTL propagation is the default behavior. Because the MPLS TTL is propagated from the IP TTL, a traceroute will list every hop in the path, be it routed or label switched, thereby exposing core nodes. With TTL propagation disabled, LER decrements the IP packet's TTL value by one and then places a value of 255 in the packet's MPLS TTL field, which is then decremented by one as the packet passes through each LSR in the MPLS core. Because the MPLS TTL never drops to zero, none of the LSP hops triggers an ICMP TTL exceeded message and consequently, these hops are not recorded in a traceroute. Hence, nodes within the MPLS core cannot be discovered by an attacker.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000460 — SRG-NET-000343-RTR-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000343-RTR-000001 |
| Rule ID | SV-FSW-NET-000343-RTR-000001r1 |
| STIG ID | FSW-RT-000460 |
| SRG ID | SRG-NET-000343-RTR-000001 |
| Severity | CAT II |
| Legacy IDs | SV-207147, V-207147 |
| Classification | Unclassified |

**Rule Title:** PE: authenticate targeted LDP sessions for L2VPN with a FIPS-approved MAC

**Discussion:**

LDP provides the signaling required for setting up and tearing down pseudowires (virtual circuits used to transport Layer 2 frames) across an MPLS IP core network. Using a targeted LDP session, each PE router advertises a virtual circuit label mapping that is used as part of the label stack imposed on the frames by the ingress PE router during packet forwarding. Authentication provides protection against spoofed TCP segments that can be introduced into the LDP sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.13](#lab-613--gaps-mpls-ldp-and-rsvp-te).

**CCIs:**

**CCI-001958**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-RT-000830 — SRG-NET-000512-RTR-000006

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000006 |
| Rule ID | SV-FSW-NET-000512-RTR-000006r1 |
| STIG ID | FSW-RT-000830 |
| SRG ID | SRG-NET-000512-RTR-000006 |
| Severity | CAT I |
| Legacy IDs | SV-207177, V-207177 |
| Classification | Unclassified |

**Rule Title:** PE: give each VRF the right route targets

**Discussion:**

The primary security model for an MPLS L3VPN as well as a VRF-lite infrastructure is traffic separation. Each interface can only be associated to one VRF, which is the fundamental framework for traffic separation. Forwarding decisions are made based on the routing table belonging to the VRF. Control of what routes are imported into or exported from a VRF is based on the RT. It is critical that traffic does not leak from one COI tenant or L3VPN to another; hence, it is imperative that the correct RT is configured for each VRF.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000840 — SRG-NET-000512-RTR-000007

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000007 |
| Rule ID | SV-FSW-NET-000512-RTR-000007r1 |
| STIG ID | FSW-RT-000840 |
| SRG ID | SRG-NET-000512-RTR-000007 |
| Severity | CAT II |
| Legacy IDs | SV-207178, V-207178 |
| Classification | Unclassified |

**Rule Title:** PE: give each VRF the right route distinguisher

**Discussion:**

An RD provides uniqueness to the customer address spaces within the MPLS L3VPN infrastructure. The concept of the VPN-IPv4 and VPN-IPv6 address families consists of the RD prepended before the IP address. Hence, if the same IP prefix is used in several different L3VPNs, it is possible for BGP to carry several completely different routes for that prefix, one for each VPN.

Since VPN-IPv4 addresses and IPv4 addresses are different address families, BGP never treats them as comparable addresses. The purpose of the RD is to create distinct routes for common IPv4 address prefixes. On any given PE router, a single RD can define a VRF in which the entire address space may be used independently, regardless of the makeup of other VPN address spaces. Hence, it is imperative that a unique RD is assigned to each L3VPN and that the proper RD is configured for each VRF.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000850 — SRG-NET-000512-RTR-000008

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000008 |
| Rule ID | SV-FSW-NET-000512-RTR-000008r1 |
| STIG ID | FSW-RT-000850 |
| SRG ID | SRG-NET-000512-RTR-000008 |
| Severity | CAT I |
| Legacy IDs | SV-207179, V-207179 |
| Classification | Unclassified |

**Rule Title:** PE: set the right VC ID for each VPWS attachment circuit

**Discussion:**

VPWS is an L2VPN technology that provides a virtual circuit between two PE routers to forward Layer 2 frames between two customer-edge routers or switches through an MPLS-enabled IP core. The ingress PE router (virtual circuit head-end) encapsulates Ethernet frames inside MPLS packets using label stacking and forwards them across the MPLS network to the egress PE router (virtual circuit tail-end). During a virtual circuit setup, the PE routers exchange VC label bindings for the specified VC ID. The VC ID specifies a pseudowire associated with an ingress and egress PE router and the customer-facing attachment circuits.

To guarantee that all frames are forwarded onto the correct pseudowire and to the correct customer and attachment circuits, it is imperative that the correct VC ID is configured for each attachment circuit.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000860 — SRG-NET-000512-RTR-000009

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000009 |
| Rule ID | SV-FSW-NET-000512-RTR-000009r1 |
| STIG ID | FSW-RT-000860 |
| SRG ID | SRG-NET-000512-RTR-000009 |
| Severity | CAT I |
| Legacy IDs | SV-207180, V-207180 |
| Classification | Unclassified |

**Rule Title:** PE: define VPLS attachment circuits with a unique VPN ID per customer VLAN

**Discussion:**

VPLS defines an architecture that delivers Ethernet multipoint services over an MPLS network. Customer Layer 2 frames are forwarded across the MPLS core via pseudowires using IEEE 802.1q Ethernet bridging principles. A pseudowire is a virtual bidirectional connection between two attachment circuits (virtual connections between PE and CE routers). A pseudowire contains two unidirectional label-switched paths (LSP) between two PE routers. Each MAC virtual forwarding table instance (VFI) is interconnected using pseudowires provisioned for the bridge domain, thereby maintaining privacy and logical separation between each VPLS bridge domain.

The VFI specifies the pseudowires associated with connecting PE routers and the customer-facing attachment circuits belonging to a given VLAN. Resembling a Layer 2 switch, the VFI is responsible for learning MAC addresses and providing loop-free forwarding of customer traffic to the appropriate end nodes. Each VPLS domain is identified by a globally unique VPN ID; hence, VFIs of the same VPLS domain must be configured with the same VPN ID on all participating PE routers. To guarantee traffic separation for all customer VLANs and that all packets are forwarded to the correct destination, it is imperative that the correct attachment circuits are associated with the appropriate VFI and that each VFI is associated to the unique VPN ID assigned to the customer VLAN.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000870 — SRG-NET-000512-RTR-000010

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000010 |
| Rule ID | SV-FSW-NET-000512-RTR-000010r1 |
| STIG ID | FSW-RT-000870 |
| SRG ID | SRG-NET-000512-RTR-000010 |
| Severity | CAT III |
| Legacy IDs | SV-207181, V-207181 |
| Classification | Unclassified |

**Rule Title:** PE: enforce split horizon for all pseudowires in a VPLS bridge domain

**Discussion:**

A virtual forwarding instance (VFI) must be created on each participating PE router for each customer VLAN using VPLS for carrier Ethernet services. The VFI specifies the VPN ID of a VPLS domain, the addresses of other PE routers in the domain, and the type of tunnel signaling and encapsulation mechanism for each peer PE router. The set of VFIs formed by the interconnection of the emulated VCs is called a VPLS instance, which forms the logic bridge over the MPLS core network.

The PE routers use the VFI with a unique VPN ID to establish a full mesh of emulated virtual circuits or pseudowires to all the other PE routers in the VPLS instance. The full-mesh configuration allows the PE router to maintain a single broadcast domain. With a full-mesh configuration, signaling and packet replication requirements for each provisioned virtual circuit on a PE can be high. To avoid the problem of a packet looping in the provider core, thereby adding more overhead, the PE devices must enforce a split-horizon principle for the emulated virtual circuits; that is, if a packet is received on an emulated virtual circuit, it is not forwarded on any other virtual circuit.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-RT-000270 — SRG-NET-000193-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-RTR-000002 |
| Rule ID | SV-FSW-NET-000193-RTR-000002r1 |
| STIG ID | FSW-RT-000270 |
| SRG ID | SRG-NET-000193-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207128, V-207128 |
| Classification | Unclassified |

**Rule Title:** PE: set storm control thresholds on VPLS CE-facing interfaces

**Discussion:**

A traffic storm occurs when packets flood a VPLS bridge, creating excessive traffic and degrading network performance. Traffic storm control prevents VPLS bridge disruption by suppressing traffic when the number of packets reaches configured threshold levels. Traffic storm control monitors incoming traffic levels on a port and drops traffic when the number of packets reaches the configured threshold level during any one-second interval.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-RT-000570 — SRG-NET-000362-RTR-000119

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000119 |
| Rule ID | SV-FSW-NET-000362-RTR-000119r1 |
| STIG ID | FSW-RT-000570 |
| SRG ID | SRG-NET-000362-RTR-000119 |
| Severity | CAT III |
| Legacy IDs | SV-207158, V-207158 |
| Classification | Unclassified |

**Rule Title:** PE: run IGMP or MLD snooping in each VPLS bridge domain

**Discussion:**

IGMP snooping provides a way to constrain multicast traffic at Layer 2. By monitoring the IGMP membership reports sent by hosts within the bridge domain, the snooping application can set up Layer 2 multicast forwarding tables to deliver traffic only to ports with at least one interested member within the VPLS bridge, thereby significantly reducing the volume of multicast traffic that would otherwise flood an entire VPLS bridge domain. The IGMP snooping operation applies to both access circuits and pseudowires within a VPLS bridge domain.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000250 — SRG-NET-000192-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000192-RTR-000002 |
| Rule ID | SV-FSW-NET-000192-RTR-000002r1 |
| STIG ID | FSW-RT-000250 |
| SRG ID | SRG-NET-000192-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207126, V-207126 |
| Classification | Unclassified |

**Rule Title:** PE: limit the MAC addresses learned in each VPLS bridge domain

**Discussion:**

VPLS defines an architecture that delivers Ethernet multipoint services over an MPLS network. Customer Layer 2 frames are forwarded across the MPLS core via pseudowires using IEEE 802.1q Ethernet bridging principles. A pseudowire is a virtual bidirectional connection between two attachment circuits (virtual connections between PE and CE routers). A pseudowire contains two unidirectional label-switched paths (LSP). Each MAC forwarding table instance is interconnected using domain-specific LSPs, thereby maintaining privacy and logical separation between each VPLS domain.

When a frame arrives on a bridge port (pseudowire or attachment circuit) and the source MAC address is unknown to the receiving PE router, the source MAC address is associated with the pseudowire or attachment circuit and the forwarding table is updated accordingly. Frames are forwarded to the appropriate pseudowire or attachment circuit according to the forwarding table entry for the destination MAC address. Ethernet frames sent to broadcast and unknown destination addresses must be flooded out to all interfaces for the bridge domain; hence, a PE router must replicate packets across both attachment circuits and pseudowires.

A malicious attacker residing in a customer network could launch a source MAC address spoofing attack by flooding packets to a valid unicast destination, each with a different MAC source address. The PE router receiving this traffic would try to learn every new MAC address and would quickly run out of space for the VFI forwarding table. Older, valid MAC addresses would be removed from the table, and traffic sent to them would have to be flooded until the storm threshold limit is reached. Hence, it is essential that a limit is established to control the number of MAC addresses that will be learned and recorded into the forwarding table for each bridge domain.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001094**: Restrict the ability of individuals to launch organization-defined denial of service attacks against other systems.

- NIST SP 800-53 :: SC-5 (1)
- NIST SP 800-53A :: SC-5 (1).1
- NIST SP 800-53 Revision 4 :: SC-5 (1)
- NIST SP 800-53 Revision 5 :: SC-5 (1)

### FSW-RT-000370 — SRG-NET-000205-RTR-000007

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000007 |
| Rule ID | SV-FSW-NET-000205-RTR-000007r1 |
| STIG ID | FSW-RT-000370 |
| SRG ID | SRG-NET-000205-RTR-000007 |
| Severity | CAT I |
| Legacy IDs | SV-207139, V-207139 |
| Classification | Unclassified |

**Rule Title:** PE: block traffic destined to the IP core infrastructure

**Discussion:**

IP/MPLS networks providing VPN and transit services must provide, at the least, the same level of protection against denial-of-service (DoS) attacks and intrusions as Layer 2 networks. Although the IP core network elements are hidden, security should never rely entirely on obscurity.

IP addresses can be guessed. Core network elements must not be accessible from any external host. Protecting the core from any attack is vital for the integrity and privacy of customer traffic as well as the availability of transit services. A compromise of the IP core can result in an outage or, at a minimum, non-optimized forwarding of customer traffic. Protecting the core from an outside attack also prevents attackers from using the core to attack any customer. Hence, it is imperative that all routers at the edge deny traffic destined to any address belonging to the IP core infrastructure.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000380 — SRG-NET-000205-RTR-000008

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000008 |
| Rule ID | SV-FSW-NET-000205-RTR-000008r1 |
| STIG ID | FSW-RT-000380 |
| SRG ID | SRG-NET-000205-RTR-000008 |
| Severity | CAT II |
| Legacy IDs | SV-207140, V-207140 |
| Classification | Unclassified |

**Rule Title:** PE: enable loose uRPF on CE-facing interfaces

**Discussion:**

The uRPF feature is a defense against spoofing and denial-of-service (DoS) attacks by verifying if the source address of any ingress packet is reachable. To mitigate attacks that rely on forged source addresses, all provider edge routers must enable uRPF loose mode to guarantee that all packets received from a CE router contain source addresses that are in the route table.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000420 — SRG-NET-000205-RTR-000016

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000205-RTR-000016 |
| Rule ID | SV-FSW-NET-000205-RTR-000016r1 |
| STIG ID | FSW-RT-000420 |
| SRG ID | SRG-NET-000205-RTR-000016 |
| Severity | CAT II |
| Legacy IDs | SV-216981, V-216981 |
| Classification | Unclassified |

**Rule Title:** PE: drop or ignore all packets with IP options

**Discussion:**

Packets with IP options are not fast switched and therefore must be punted to the router processor. Hackers who initiate denial-of-service (DoS) attacks on routers commonly send large streams of packets with IP options. Dropping the packets with IP options reduces the load of IP options packets on the router. The end result is a reduction in the effects of the DoS attack on the router and on downstream routers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001097**: Monitor and control communications at the external managed interfaces to the system and at key managed interfaces within the system.

- NIST SP 800-53 :: SC-7 a
- NIST SP 800-53A :: SC-7.1 (iii)
- NIST SP 800-53 Revision 4 :: SC-7 a
- NIST SP 800-53 Revision 5 :: SC-7 a

### FSW-RT-000290 — SRG-NET-000193-RTR-000113

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-RTR-000113 |
| Rule ID | SV-FSW-NET-000193-RTR-000113r1 |
| STIG ID | FSW-RT-000290 |
| SRG ID | SRG-NET-000193-RTR-000113 |
| Severity | CAT III |
| Legacy IDs | SV-207130, V-207130 |
| Classification | Unclassified |

**Rule Title:** PE: enforce a QoS policy that favors mission-critical traffic

**Discussion:**

Different applications have unique requirements and toleration levels for delay, jitter, bandwidth, packet loss, and availability. To manage the multitude of applications and services, a network requires a QoS framework to differentiate traffic and provide a method to manage network congestion. The Differentiated Services Model (DiffServ) is based on per-hop behavior by categorizing traffic into different classes and enabling each node to enforce a forwarding treatment to each packet as dictated by a policy.

Packet markings such as IP Precedence and its successor, Differentiated Services Code Points (DSCP), were defined along with specific per-hop behaviors for key traffic types to enable a scalable QoS solution. DiffServ QoS categorizes network traffic, prioritizes it according to its relative importance, and provides priority treatment based on the classification. It is imperative that end-to-end QoS is implemented within the IP core network to provide preferred treatment for mission-critical applications.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-RT-000300 — SRG-NET-000193-RTR-000114

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-RTR-000114 |
| Rule ID | SV-FSW-NET-000193-RTR-000114r1 |
| STIG ID | FSW-RT-000300 |
| SRG ID | SRG-NET-000193-RTR-000114 |
| Severity | CAT III |
| Legacy IDs | SV-207131, V-207131 |
| Classification | Unclassified |

**Rule Title:** P (MPLS core): enforce a QoS policy that favors mission-critical traffic

**Discussion:**

Different applications have unique requirements and toleration levels for delay, jitter, bandwidth, packet loss, and availability. To manage the multitude of applications and services, a network requires a QoS framework to differentiate traffic and provide a method to manage network congestion. The Differentiated Services Model (DiffServ) is based on per-hop behavior by categorizing traffic into different classes and enabling each node to enforce a forwarding treatment to each packet as dictated by a policy.

Packet markings such as IP Precedence and its successor, Differentiated Services Code Points (DSCP), were defined along with specific per-hop behaviors for key traffic types to enable a scalable QoS solution. DiffServ QoS categorizes network traffic, prioritizes it according to its relative importance, and provides priority treatment based on the classification. It is imperative that end-to-end QoS is implemented within the IP core network to provide preferred treatment for mission-critical applications.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.14](#lab-614--gaps-provider-edge-l3vpn-l2vpn-vpls-and-provider-qos-roles).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-RT-000580 — SRG-NET-000362-RTR-000120

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000120 |
| Rule ID | SV-FSW-NET-000362-RTR-000120r1 |
| STIG ID | FSW-RT-000580 |
| SRG ID | SRG-NET-000362-RTR-000120 |
| Severity | CAT III |
| Legacy IDs | SV-207159, V-207159 |
| Classification | Unclassified |

**Rule Title:** RP: limit the multicast forwarding cache (PIM and MSDP source-active state)

**Discussion:**

MSDP peering between networks enables sharing of multicast source information. Enclaves with an existing multicast topology using PIM-SM can configure their RP routers to peer with MSDP routers. As a first step of defense against a denial-of-service (DoS) attack, all RP routers must limit the multicast forwarding cache to ensure that router resources are not saturated managing an overwhelming number of PIM and MSDP source-active entries.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000170 — SRG-NET-000019-RTR-000013

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000013 |
| Rule ID | SV-FSW-NET-000019-RTR-000013r1 |
| STIG ID | FSW-RT-000170 |
| SRG ID | SRG-NET-000019-RTR-000013 |
| Severity | CAT III |
| Legacy IDs | SV-207118, V-207118 |
| Classification | Unclassified |

**Rule Title:** RP: filter PIM Register messages for unwanted groups and sources

**Discussion:**

Real-time multicast traffic can entail multiple large flows of data. An attacker can flood a network segment with multicast packets, over-using the available bandwidth and thereby creating a denial-of-service (DoS) condition. Hence, it is imperative that register messages are accepted only for authorized multicast groups and sources.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000180 — SRG-NET-000019-RTR-000014

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000019-RTR-000014 |
| Rule ID | SV-FSW-NET-000019-RTR-000014r1 |
| STIG ID | FSW-RT-000180 |
| SRG ID | SRG-NET-000019-RTR-000014 |
| Severity | CAT III |
| Legacy IDs | SV-207119, V-207119 |
| Classification | Unclassified |

**Rule Title:** RP: filter PIM Join messages for unwanted groups

**Discussion:**

Real-time multicast traffic can entail multiple large flows of data. An attacker can flood a network segment with multicast packets, over-using the available bandwidth and thereby creating a denial-of-service (DoS) condition. Hence, it is imperative that join messages are only accepted for authorized multicast groups.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-001414**: Enforce approved authorizations for controlling the flow of information between connected systems based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000590 — SRG-NET-000362-RTR-000121

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000121 |
| Rule ID | SV-FSW-NET-000362-RTR-000121r1 |
| STIG ID | FSW-RT-000590 |
| SRG ID | SRG-NET-000362-RTR-000121 |
| Severity | CAT II |
| Legacy IDs | SV-207160, V-207160 |
| Classification | Unclassified |

**Rule Title:** RP: rate-limit PIM Register messages

**Discussion:**

When a new source starts transmitting in a PIM Sparse Mode network, the DR will encapsulate the multicast packets into register messages and forward them to the RP using unicast. This process can be taxing on the CPU for both the DR and the RP if the source is running at a high data rate and there are many new sources starting at the same time. This scenario can potentially occur immediately after a network failover. The rate limit for the number of register messages should be set to a relatively low value based on the known number of multicast sources within the multicast domain.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000680 — SRG-NET-000364-RTR-000114

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000114 |
| Rule ID | SV-FSW-NET-000364-RTR-000114r1 |
| STIG ID | FSW-RT-000680 |
| SRG ID | SRG-NET-000364-RTR-000114 |
| Severity | CAT III |
| Legacy IDs | SV-207168, V-207168 |
| Classification | Unclassified |

**Rule Title:** DR: let hosts join only approved multicast groups (IGMP and MLD report filter)

**Discussion:**

Real-time multicast traffic can entail multiple large flows of data. Large unicast flows tend to be fairly isolated (i.e., someone doing a file download here or there), whereas multicast can have broader impact on bandwidth consumption, resulting in extreme network congestion. Hence, it is imperative that there is multicast admission control to restrict which multicast groups hosts are allowed to join via IGMP or MLD.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000690 — SRG-NET-000364-RTR-000115

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000115 |
| Rule ID | SV-FSW-NET-000364-RTR-000115r1 |
| STIG ID | FSW-RT-000690 |
| SRG ID | SRG-NET-000364-RTR-000115 |
| Severity | CAT II |
| Legacy IDs | SV-207169, V-207169 |
| Classification | Unclassified |

**Rule Title:** DR: let hosts join groups only from approved sources

**Discussion:**

Real-time multicast traffic can entail multiple large flows of data. Large unicast flows tend to be fairly isolated (i.e., someone doing a file download here or there), whereas multicast can have broader impact on bandwidth consumption, resulting in extreme network congestion. Hence, it is imperative that there is multicast admission control to restrict which multicast groups hosts are allowed to join via IGMP or MLD.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000600 — SRG-NET-000362-RTR-000122

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000122 |
| Rule ID | SV-FSW-NET-000362-RTR-000122r1 |
| STIG ID | FSW-RT-000600 |
| SRG ID | SRG-NET-000362-RTR-000122 |
| Severity | CAT II |
| Legacy IDs | SV-207161, V-207161 |
| Classification | Unclassified |

**Rule Title:** DR: limit the multicast route states created by IGMP and MLD reports

**Discussion:**

The current multicast paradigm can let any host join any multicast group at any time by sending an IGMP or MLD membership report to the DR. In a Protocol Independent Multicast (PIM) Sparse Mode network, the DR will send a PIM Join message for the group to the RP. Without any form of admission control, this can pose a security risk to the entire multicast domain - specifically the multicast routers along the shared tree from the DR to the RP that must maintain the mroute state information for each group join request. Hence, it is imperative that the DR is configured to limit the number of mroute state information that must be maintained to mitigate the risk of IGMP or MLD flooding.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000610 — SRG-NET-000362-RTR-000123

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-RTR-000123 |
| Rule ID | SV-FSW-NET-000362-RTR-000123r1 |
| STIG ID | FSW-RT-000610 |
| SRG ID | SRG-NET-000362-RTR-000123 |
| Severity | CAT II |
| Legacy IDs | SV-207162, V-207162 |
| Classification | Unclassified |

**Rule Title:** DR: set the SPT threshold to infinity where Any Source Multicast is used

**Discussion:**

ASM can have many sources for the same groups (many-to-many). For many receivers, the path via the RP may not be ideal compared with the shortest path from the source to the receiver. By default, the last-hop router will initiate a switch from the shared tree to a source-specific SPT to obtain lower latencies. This is accomplished by the last-hop router sending an (S, G) Protocol Independent Multicast (PIM) Join toward S (the source).

When the last-hop router begins to receive traffic for the group from the source via the SPT, it will send a PIM Prune message to the RP for the (S, G). The RP will then send a Prune message toward the source. The SPT switchover becomes a scaling issue for large multicast topologies that have many receivers and many sources for many groups because (S, G) entries require more memory than (*, G). Hence, it is imperative to minimize the amount of (S, G) state to be maintained by increasing the threshold that determines when the SPT switchover occurs.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.15](#lab-615--gaps-rendezvous-point-and-designated-router-multicast-controls).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-RT-000700 — SRG-NET-000364-RTR-000116

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000364-RTR-000116 |
| Rule ID | SV-FSW-NET-000364-RTR-000116r1 |
| STIG ID | FSW-RT-000700 |
| SRG ID | SRG-NET-000364-RTR-000116 |
| Severity | CAT II |
| Legacy IDs | SV-207170, V-207170 |
| Classification | Unclassified |

**Rule Title:** MSDP: accept MSDP packets only from known peers

**Discussion:**

MSDP peering with customer network routers presents additional risks to the DISN Core, whether from a rogue or misconfigured MSDP-enabled router. To guard against an attack from malicious MSDP traffic, the receive path or interface filter for all MSDP-enabled RP routers must be configured to only accept MSDP packets from known MSDP peers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-002403**: Only allow incoming communications from organization-defined authorized sources routed to organization-defined authorized destinations.

- NIST SP 800-53 Revision 4 :: SC-7 (11)
- NIST SP 800-53 Revision 5 :: SC-7 (11)

### FSW-RT-000470 — SRG-NET-000343-RTR-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000343-RTR-000002 |
| Rule ID | SV-FSW-NET-000343-RTR-000002r1 |
| STIG ID | FSW-RT-000470 |
| SRG ID | SRG-NET-000343-RTR-000002 |
| Severity | CAT II |
| Legacy IDs | SV-207148, V-207148 |
| Classification | Unclassified |

**Rule Title:** MSDP: authenticate all received MSDP packets

**Discussion:**

MSDP peering with customer network routers presents additional risks to the core, whether from a rogue or misconfigured MSDP-enabled router. MSDP password authentication is used to validate each segment sent on the TCP connection between MSDP peers, protecting the MSDP session against the threat of spoofed packets being injected into the TCP connection stream.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-001958**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-RT-000070 — SRG-NET-000018-RTR-000007

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000007 |
| Rule ID | SV-FSW-NET-000018-RTR-000007r1 |
| STIG ID | FSW-RT-000070 |
| SRG ID | SRG-NET-000018-RTR-000007 |
| Severity | CAT III |
| Legacy IDs | SV-207103, V-207103 |
| Classification | Unclassified |

**Rule Title:** MSDP: filter received source-active messages for unwanted groups and sources

**Discussion:**

The interoperability of BGP extensions for interdomain multicast routing and MSDP enables seamless connectivity of multicast domains between autonomous systems. MP-BGP advertises the unicast prefixes of the multicast sources used by Protocol Independent Multicast (PIM) routers to perform RPF checks and build multicast distribution trees. MSDP is a mechanism used to connect multiple PIM sparse-mode domains, allowing RPs from different domains to share information about active sources. When RPs in peering multicast domains hear about active sources, they can pass on that information to their local receivers, thereby allowing multicast data to be forwarded between the domains. Configuring an import policy to block multicast advertisements for reserved, martian, single-source multicast, and any other undesirable multicast groups, as well as any source-group (S, G) states with Bogon source addresses, would assist in avoiding unwanted multicast traffic from traversing the core.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000080 — SRG-NET-000018-RTR-000008

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000008 |
| Rule ID | SV-FSW-NET-000018-RTR-000008r1 |
| STIG ID | FSW-RT-000080 |
| SRG ID | SRG-NET-000018-RTR-000008 |
| Severity | CAT III |
| Legacy IDs | SV-207104, V-207104 |
| Classification | Unclassified |

**Rule Title:** MSDP: filter source-active messages sent to external peers

**Discussion:**

To avoid global visibility of local information, there are a number of source-group (S, G) states in a PIM-SM domain that must not be leaked to another domain, such as multicast sources with private address, administratively scoped multicast addresses, and the auto-RP groups (224.0.1.39 and 224.0.1.40).

Allowing a multicast distribution tree, local to the core, to extend beyond its boundary could enable local multicast traffic to leak into other autonomous systems and customer networks.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000090 — SRG-NET-000018-RTR-000009

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000018-RTR-000009 |
| Rule ID | SV-FSW-NET-000018-RTR-000009r1 |
| STIG ID | FSW-RT-000090 |
| SRG ID | SRG-NET-000018-RTR-000009 |
| Severity | CAT III |
| Legacy IDs | SV-207105, V-207105 |
| Classification | Unclassified |

**Rule Title:** MSDP: limit source-active messages accepted from each peer

**Discussion:**

To reduce any risk of a denial-of-service (DoS) attack from a rogue or misconfigured MSDP router, the router must be configured to limit the number of source-active messages it accepts from each peer.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-RT-000880 — SRG-NET-000512-RTR-000011

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-RTR-000011 |
| Rule ID | SV-FSW-NET-000512-RTR-000011r1 |
| STIG ID | FSW-RT-000880 |
| SRG ID | SRG-NET-000512-RTR-000011 |
| Severity | CAT III |
| Legacy IDs | SV-207182, V-207182 |
| Classification | Unclassified |

**Rule Title:** MSDP: source MSDP traffic from a loopback address

**Discussion:**

Using a loopback address as the source address offers a multitude of uses for security, access, management, and scalability of MSDP routers. It is easier to construct appropriate ingress filters for router management plane traffic destined to the network management subnet since the source addresses will be from the range used for loopback interfaces instead of a larger range of addresses used for physical interfaces. Log information recorded by authentication and syslog servers will record the router’s loopback address instead of the numerous physical interface addresses.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 6.16](#lab-616--gaps-msdp). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 6.16](#lab-616--gaps-msdp).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the 46 Router SRG requirements that FortiSwitch can meet and documents the 46 it cannot, in ten requirement labs and six gap labs. Each lab ends with evidence and a return to the baseline.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has captured the evidence of absence for each gap lab.
- [ ] Has recorded a disposition for every gap requirement.
- [ ] Knows which switch each feature needs.

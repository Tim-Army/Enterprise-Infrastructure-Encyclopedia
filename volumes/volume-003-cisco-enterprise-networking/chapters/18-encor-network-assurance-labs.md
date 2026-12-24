# Chapter 18: ENCOR Labs — Network Assurance

## Learning Objectives

- Diagnose network problems with debugs, conditional debugs, traceroute, ping, SNMP, and
  syslog.
- Configure and verify Flexible NetFlow, and read its cache and its exports.
- Configure local SPAN, RSPAN, and ERSPAN, and prove what each session copies.
- Configure and verify IP SLA operations, and use one to track a static route.
- Describe how Cisco Catalyst Center applies configuration, monitors, and manages a network
  with traditional and AI-powered workflows.
- Configure and verify NETCONF and RESTCONF on an IOS XE router.

## Theory and Architecture

Domain 4.0 of the 350-401 ENCOR v1.2 exam topics, *Network Assurance*, is 10 percent of the
exam. It has six objectives, and this chapter has one lab for each. All labs run on the lab
of [Chapter 999](999-ccna-lab-infrastructure.md) and start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 18.1 | 4.1 Diagnose network problems using tools such as debugs, conditional debugs, traceroute, ping, SNMP, and syslog | Troubleshoot |
| 18.2 | 4.2 Configure and verify Flexible NetFlow | Configure and troubleshoot |
| 18.3 | 4.3 Configure SPAN/RSPAN/ERSPAN | Configure and troubleshoot |
| 18.4 | 4.4 Configure and verify IPSLA | Configure and troubleshoot |
| 18.5 | 4.5 Describe how Cisco Catalyst Center (formerly Cisco DNA Center) is used to apply network configuration, monitoring, and management using traditional and AI-powered workflows | Paper |
| 18.6 | 4.6 Configure and verify NETCONF and RESTCONF | Configure and troubleshoot |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. A **troubleshoot** lab starts from faults and finds them with the tools that the
objective names. A **paper** lab answers from documentation what the lab cannot run.

### How this chapter uses the CCNA labs

The CCNA labs of Chapter 14 already set up SNMPv3 on r1 with `nms-201` as the manager (Lab
14.4) and syslog to `syslog-201a` (Lab 14.6). Lab 18.1 enters their steps again and uses
them to diagnose faults. Lab 14.3 compares management approaches and Lab 14.5 runs Ansible;
Lab 18.6 adds the model-driven interfaces, NETCONF and RESTCONF, that ENCOR asks for.

### Where the labs run

- **The router labs** (18.1, 18.2, 18.4, and 18.6) run on r1, and Labs 18.1, 18.2, and
  18.4 on r2 too. Labs 18.1 and 18.2 also use sw1, sw3, and pc1, for traffic on VLAN 10,
  and sw2, which carries VLAN 99 between r1 and r2; Lab 18.4 uses sw1 and sw2 for the same
  reason.
  They fit on CML-Free with the core topology.
- **The SPAN lab** (18.3) runs on sw1 and sw3 with pc1 and pc2, and on r1 for ERSPAN. It
  fits on CML-Free with the core topology, with pc2 running.
- **The collectors are on the Admin segment.** r1's uplink `e0/0` (`10.200.0.76`) is on
  the same segment as `admin-201` (`10.200.0.74`), so the NetFlow exports, the ERSPAN
  copies, and the NETCONF and RESTCONF sessions between them do not cross the policy of
  `gw-201`. SNMP, syslog, and NTP between r1 and `svc-201a` pass `gw-201`: the policy of
  Volume CCI accepts everything from the Admin segment, and Lab 999.1 lets `nms-201` poll
  r1.
- **The Catalyst Center lab** (18.5) is on paper; the lab has no Catalyst Center.
- **On Packet Tracer,** Labs 18.2, 18.3 (its RSPAN and ERSPAN parts), and 18.6 cannot
  run: Packet Tracer has no link to `admin-201` and lacks those features, as far as this
  chapter knows. Record them as not run. The ping, traceroute, and debug parts of Lab 18.1,
  local SPAN, and IP SLA may run; record what it accepts. Its SNMP has communities only
  (Lab 14.4), so the SNMPv3 and trap parts of Lab 18.1 do not run there.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4).
- Where a lab names them: Block A and Block B of Chapter 10 (r1 as the gateway of VLAN 10,
  and pc1 at `172.16.10.100`), and Block E of Chapter 12 (the routed core, with the router
  link `172.16.0.0/30`).
- The default routes of the baseline stay in place: r1's points at `gw-201`, and r2's at
  r1 over VLAN 99. Lab 18.4 replaces r2's with a tracked one.
- Lab 999.2's record of the image. Step 5 of Lab 999.2 tests whether the router image
  accepts NETCONF and RESTCONF, a Flexible NetFlow record, an ERSPAN source session, and IP
  SLA. Labs 18.2, 18.3 (its ERSPAN part), 18.4, and 18.6 need them on r1, and Lab 18.4 also
  on r2. If the image rejected a feature, run that lab with Cat8000v as r1, as Chapter 999
  says, or record it as not run on this platform. Whether IOL-L2 accepts RSPAN was not
  checked; Lab 18.3 says what to do if it does not.
- On `admin-201`: `tcpdump`, `curl`, and an SSH client. Wireshark, if you have it, decodes
  NetFlow v9 and ERSPAN; it is not required.

## Design Considerations

- **Ask the cheapest tool first.** `ping` proves that a path works both ways, `traceroute`
  shows where it stops, the routing table and the interface counters say why, and a debug
  shows what the router does with each packet. A debug costs CPU on the router, so it comes
  last, is narrowed by a condition or an ACL, and is turned off at once (`undebug all`).
- **Logging goes to the buffer, not the console.** Debug output on a console at 9600 baud
  can stall a busy router. Send it to the buffer (`logging buffered ... debugging`) and read
  it with `show logging`, or to an SSH session with `terminal monitor`.
- **Debugs see only what the CPU handles.** `debug ip packet` shows packets that the router
  sends, receives, or switches in software; packets that CEF switches in transit do not
  appear. Ping the router itself, or a packet that the router must handle, to see output.
- **SNMP polls, syslog and traps report.** A poll finds a fault at the next poll; a trap
  or a syslog message reports it when it happens, without an acknowledgment. Use both.
- **NetFlow counts conversations, not packets.** A flow record names the key fields that
  make two packets one flow (`match`) and the counters it keeps (`collect`). An exporter
  sends the records of a monitor to a collector; the monitor is applied to an interface in
  one direction. NetFlow v9 and IPFIX send templates first, so a collector understands any
  record.
- **SPAN copies, it does not forward.** A destination port of a local SPAN session sends the
  copies and nothing else: it stops being a normal port. RSPAN carries the copies to another
  switch in a VLAN of their own; ERSPAN carries them to any IP address in GRE. Each copy
  uses bandwidth, and a SPAN session can drop copies when the destination is busier than its
  port.
- **IP SLA measures from the router.** An operation sends probes on a schedule and keeps
  their results; `track` turns the result into an up or down state that a static route, an
  FHRP, or EEM can follow. Timed operations such as `udp-jitter` need an `ip sla responder`
  at the far end.
- **Catalyst Center works by intent.** You describe the design and the policy; it turns them
  into device configuration, provisions it, and then checks with assurance that the network
  does what you asked.
- **NETCONF and RESTCONF read and write YANG models.** NETCONF runs over SSH (TCP port 830)
  and encodes in XML; it has a candidate datastore on platforms that support one, and locks.
  RESTCONF runs over HTTPS (TCP port 443) and maps the same models to URLs and HTTP
  methods, in XML or JSON: `GET` reads, `PATCH` merges, `PUT` replaces, `POST` creates, and
  `DELETE` removes. Both need `aaa new-model` and a user with privilege 15 on IOS XE.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. This chapter
adds one VLAN, `901`, the RSPAN VLAN of Lab 18.3, and no addresses. Lab 18.3 uses
`10.200.0.73`, an address that no host holds, as a wrong destination. The collector port of
Lab 18.2 is UDP `2055`, and the ERSPAN session ID of Lab 18.3 is `10`.

The labs that type a password never put it on a command line: `curl -u '<ADMIN>'` asks for
it, and the SSH client asks for it. `<ADMIN>` is the administrator of Lab 999.3 step 2.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| A debug prints nothing | The traffic is switched by CEF, the condition does not match, or the output goes only to the buffer | `show debugging`, `show debug condition`, `show logging` |
| An SSH session shows no debug output | `terminal monitor` is off, or `logging monitor` is below `debugging` | `show logging`, `terminal monitor` |
| `traceroute` shows `*` at every hop after one | A router or firewall drops the probes or the ICMP replies, or the return route is missing | `show ip route` on the hop after the last reply, the ACLs on the path |
| SNMP queries time out | The ACL of the group or the policy of `gw-201` blocks the manager, or the user or its keys differ | `show snmp group`, `show snmp user`, `nft list ruleset` on `gw-201` |
| The NetFlow cache stays empty | The monitor is not on the interface, or on the other direction | `show flow interface`, `show flow monitor <NAME> cache` |
| The cache fills but the collector gets nothing | The exporter's destination, port, or source is wrong | `show flow exporter <NAME> statistics`, `tcpdump` on the collector |
| A SPAN destination shows no copies | The session is down, the source has no traffic in the direction copied, or the RSPAN VLAN is not on the trunk | `show monitor session <N> detail`, `show interfaces trunk` |
| An IP SLA operation says `Timeout` or `No connection` | No route to the target, no responder for a timed operation, or an ACL drops the probe | `show ip sla statistics <N>`, `show ip sla responder` on the target |
| A tracked static route stays in the table after the path fails | The route has no `track`, or the operation tests a target that still answers | `show track`, `show ip route static` |
| RESTCONF answers `401` | The user or password is wrong, or AAA authorization does not give privilege 15 | `show running-config \| section aaa`, `show users` |
| NETCONF closes the session at once | `netconf-yang` is not running yet, or the client's hello is not valid | `show netconf-yang status`, `show netconf-yang sessions` |

## Security and Best Practices

- Use SNMPv3 at `authPriv`, with an ACL on the group, and never a community of v1 or v2c
  outside a lab.
- Send syslog over TLS where the server supports it, as Volume CCI does; Lab 18.1 sends
  plain UDP to the CCNA file of `syslog-201a`.
- Copies from SPAN, RSPAN, and ERSPAN carry everything their sources carry, including
  passwords that a protocol sends in clear text. Keep their destinations on management
  networks, and remove a session when it is no longer needed.
- Restrict NETCONF and RESTCONF to the management network with an ACL, use a certificate
  that clients can check in production (this lab uses the router's self-signed one, so
  `curl` needs `-k`), and give the automation account only the rights it needs.
- Turn every debug off when you are done, and leave none in a configuration.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam
  topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 06](06-cisco-network-services-qos-and-application-delivery.md) for NetFlow and
  IP SLA, [Chapter 08](08-ios-xe-programmability-and-network-automation.md) for NETCONF,
  RESTCONF, and YANG, and [Chapter
  09](09-catalyst-center-sd-access-assurance-and-operations.md) for Catalyst Center and
  assurance.
- Chapter 14, the CCNA labs that this chapter builds on, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. Why can `debug ip packet` show a ping to the router but not a ping through it?
2. What does `debug condition interface` do, and how do you see the conditions that are set?
3. What do `!X` and `!H` in a Linux `traceroute` mean, and which router sent them?
4. What is the difference between an SNMP poll and a trap, and which finds a fault sooner?
5. What are the key fields and the non-key fields of a Flexible NetFlow record?
6. Which three objects does Flexible NetFlow need, and which of them goes on the interface?
7. What happens to a port that becomes the destination of a SPAN session?
8. How do RSPAN and ERSPAN carry their copies, and what must each have on the path?
9. Which IP SLA operations need a responder, and why?
10. How does a static route with `track` behave when the tracked object goes down, and what
    takes its place?
11. Name the four workflows of Catalyst Center, and say what assurance adds after
    provisioning.
12. On which transport and port does NETCONF run, and which does RESTCONF use?
13. Which HTTP methods does RESTCONF use to read, to merge, and to replace?
14. Why must `/` in an interface name be written `%2F` in a RESTCONF URL?

## Hands-On Lab

### Lab 18.1 — Diagnose network problems

**Goal.** Find three faults with the tools that objective 4.1 names, in the order of the
cost of each, and record what each tool showed.

| Objective | Topic |
| --- | --- |
| 4.1 | Diagnose network problems using tools such as debugs, conditional debugs, traceroute, ping, SNMP, and syslog |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, `nms-201` and `syslog-201a` (on `svc-201a`), and
`ntp-201a` (the time of the log lines, from Lab 14.6), from the baseline, with Block A,
Block B, and Block E. A second person who sets the faults makes the lab a real diagnosis;
alone, set each fault, then diagnose it as if you had not.

**Configure.**

1. On r1, Block A and the r1 part of Block E; on r2, the r2 part of Block E; on pc1, Block
   B.
2. On r1, enter Lab 14.4 steps 1 and 5 (SNMPv3 with `nms-201` as the manager, and link
   traps); on `svc-201a`, step 4 (the trap receiver), with r1's engine ID from step 2. On
   r1, also the r1 part of Lab 14.6 step 1 (NTP from `ntp-201a`, and syslog to
   `syslog-201a` from `Ethernet0/0`). On `svc-201a`, follow the trap log and the CCNA
   syslog file as Labs 14.4 and 14.6 do.
3. On r1, send debug output to the buffer only, so that it cannot flood the console:

   ```text
   logging buffered 65536 debugging
   logging console warnings
   ```

**Positive test.** Before any fault, record the healthy state, from pc1 and from r1:

- `ping -c 3 172.16.99.2` and `traceroute -n -I 172.16.99.2` from pc1: two hops,
  `172.16.10.1` and `172.16.99.2`.
- `ping 172.16.0.2` and `show ip interface brief` on r1.
- An SNMP walk of `ifOperStatus` from `svc-201a`, as Lab 14.4 step 3 does.
- **A conditional debug.** On r1:

  ```text
  access-list 101 permit icmp host 172.16.10.100 any
  debug condition interface Ethernet0/2.10
  debug ip packet 101 detail
  debug ip icmp
  ```

  From pc1, `ping -c 3 172.16.10.1` and `ping -c 3 172.16.99.2`. Read `show logging`: the
  pings to r1's own address appear, with the input interface and the ICMP type; the pings
  that r1 forwards to r2 may not, because CEF switches them. Read `show debugging` and
  `show debug condition`, then enter `undebug all`. Keep the condition and access list 101
  for the faults. `debug ip packet` takes a numbered ACL only.

**Negative test.** Set one fault, find it with the tools in this order: ping, traceroute,
the tables and counters, SNMP and syslog, and a debug last. Record which tool found it, then
undo it before the next.

1. **An ACL drops the traffic.** On r1, enter `debug ip icmp` again, then:

   ```text
   ip access-list extended FAULT-1
    deny icmp host 172.16.10.100 host 172.16.99.2 log
    permit ip any any
   interface Ethernet0/2.10
    ip access-group FAULT-1 in
   ```

   pc1's ping to `172.16.99.2` fails, and `traceroute -n -I` shows `!X` on at least one
   probe (communication administratively prohibited) from `172.16.10.1`, the router that
   dropped it. The log of r1 and the CCNA file of `syslog-201a` show
   `%SEC-6-IPACCESSLOGDP` with the source and destination. `-I` sends ICMP probes: Linux
   `traceroute` sends UDP by default, which this ACL lets through;
   `show ip access-lists FAULT-1` counts the matches. With `debug ip icmp`, r1 logs the
   unreachable that it sends. IOS limits unreachables to one each 500 ms, so other probes
   may show `*`. If pc1's `traceroute` rejects `-I`, record it and rely on the ping and
   the ACL counters. Remove the access group and the ACL.
2. **A link goes down.** On r1, `shutdown` on `Ethernet0/1`. `ping 172.16.0.2` fails, and
   the trap log of `nms-201` and the syslog file show the link down, without a poll. Walk
   `ifOperStatus` from `svc-201a`: `Ethernet0/1` is `2`. `no shutdown`.
3. **A route to nowhere.** On r1, `ip route 172.16.99.2 255.255.255.255 Null0`. pc1's ping
   to `172.16.99.2` fails, and `traceroute` stops at `172.16.10.1` with `!H` (host
   unreachable) on at least one probe. `show ip route 172.16.99.2` on r1 shows the static
   route that wins over the connected network, because it is more specific. Remove it.

**Evidence.** The healthy outputs, the debug output from the buffer, and for each fault the
tool that found it and its output, with the syslog lines and the trap.

**Return to baseline.** On r1, `undebug all` and `no debug condition all`. On `svc-201a`,
stop following the logs (`Ctrl+C`), and follow the Return to baseline of Lab 14.4 there:
`unset AUTH PRIV`, stop `snmptrapd.socket` and `snmptrapd.service`, remove the two lines
from `/etc/snmp/snmptrapd.conf` and the saved `usmUser` line from
`/var/lib/snmp/snmptrapd.conf`, and start both again. The
syslog setup is that of Lab 999.1 and stays. Then Lab 999.4.

### Lab 18.2 — Flexible NetFlow

**Goal.** Build a Flexible NetFlow record, exporter, and monitor on r1, read the flows in
its cache, and prove that the exports reach a collector.

| Objective | Topic |
| --- | --- |
| 4.2 | Configure and verify Flexible NetFlow |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and `admin-201`, from the baseline, with Block A and
Block B. r2 only answers the pings; sw2 carries VLAN 99 to it. r1 needs Flexible NetFlow
(Lab 999.2 step 5).

**Configure.**

1. On r1, Block A; on pc1, Block B.
2. On r1, the record, the exporter, and the monitor. The key fields (`match`) make a flow;
   the non-key fields (`collect`) are what the record counts:

   ```text
   flow record FR-LAB
    match ipv4 source address
    match ipv4 destination address
    match ipv4 protocol
    match transport source-port
    match transport destination-port
    match interface input
    collect counter bytes long
    collect counter packets long
    collect timestamp absolute first
    collect timestamp absolute last
   flow exporter FE-ADMIN
    destination 10.200.0.74
    source Ethernet0/0
    transport udp 2055
    export-protocol netflow-v9
   flow monitor FM-LAB
    record FR-LAB
    exporter FE-ADMIN
    cache timeout active 60
    cache timeout inactive 15
   interface Ethernet0/2.10
    ip flow monitor FM-LAB input
   ```

3. On `admin-201`, as root, in the evidence folder of this lab
   (`evidence/18.2/<date>/`), find the interface that holds `10.200.0.74` with
   `ip -br addr | grep 10.200.0.74`, and watch for exports on it:

   ```text
   tcpdump -n -i <IF> --print -w netflow.pcap udp port 2055
   ```

   `--print` shows each packet as it arrives while `-w` saves it for the evidence. If
   `tcpdump` cannot write the file there, capture to `/tmp/netflow.pcap` and copy it.

**Positive test.**

- From pc1, `ping -c 20 172.16.99.2`, and, if pc1 has `ssh`, `ssh 172.16.99.2` (cancel at
  the password prompt) for a TCP flow.
- On r1, `show flow monitor FM-LAB cache format table` lists a flow for each
  conversation, with its source, destination, protocol, ports (for ICMP, the type and
  code), and counters. `show flow interface Ethernet0/2.10` names the monitor and its
  direction, and `show flow exporter FE-ADMIN statistics` counts the packets sent.
- Within the inactive timeout after the traffic stops, `tcpdump` on `admin-201` shows UDP
  packets from `10.200.0.76` to port 2055. The first ones carry the template; Wireshark
  decodes the records in the saved file.

**Negative test.** Undo each fault before the next.

1. **The monitor on the wrong direction.** Replace `input` with `output` on
   `Ethernet0/2.10`, clear the cache with `clear flow monitor FM-LAB cache`, and ping again
   from pc1 to `172.16.99.2`. Only the replies, which leave r1 on this interface, appear,
   and `match interface input` now names `Ethernet0/2.99`. Put `input` back.
2. **No monitor on the interface.** Remove `ip flow monitor FM-LAB input`. The cache stops
   growing while pc1 pings; record `show flow interface`. Put it back.
3. **The exporter sends to the wrong port.** Change the exporter to `transport udp 2056`.
   `show flow exporter FE-ADMIN statistics` still counts packets sent, but `tcpdump` for
   port 2055 sees nothing: the router cannot know that no collector listens. Put `2055`
   back.

**Evidence.** The cache, the interface and exporter outputs, `netflow.pcap` from
`admin-201`, and the outputs of the faults.

**Return to baseline.** Stop `tcpdump` on `admin-201` (`Ctrl+C`), then Lab 999.4.

### Lab 18.3 — SPAN, RSPAN, and ERSPAN

**Goal.** Copy traffic to an analyzer with each of the three kinds of session, and prove
what each copies.

| Objective | Topic |
| --- | --- |
| 4.3 | Configure SPAN/RSPAN/ERSPAN |

**Uses.** sw1, sw3, pc1, pc2, r1, and `admin-201`, from the baseline, with Block A and Block
B. pc2 is the analyzer of the local and the RSPAN session, and stops being a normal host
while it is a destination. ERSPAN needs r1 to accept an ERSPAN source session (Lab 999.2
step 5). Work on sw1 and sw3 from their consoles.

**Configure.**

1. On r1, Block A; on pc1, Block B.
2. On pc2, check for `tcpdump` (`command -v tcpdump`). pc2 is cut off from the internet, so
   if it has none, the interface counters of the destination port are the proof, and you
   record that pc2 could not decode the copies.

**Positive test.**

1. **Local SPAN on sw3.** On sw3, copy pc1's port (`Ethernet0/2`) to pc2's (`Ethernet0/3`):

   ```text
   monitor session 1 source interface Ethernet0/2 both
   monitor session 1 destination interface Ethernet0/3
   ```

   `show monitor session 1` shows the session up. On pc2, `tcpdump -n -i <IF> icmp`, where
   `<IF>` is pc2's interface (for example `eth0`); from pc1, `ping -c 10 172.16.10.1`. pc2
   sees pc1's requests and r1's replies, though neither is addressed to it. Record
   `show interfaces Ethernet0/3 | include packets output` before and after: the count
   rises with the copies. Remove the session with `no monitor session 1`.
2. **RSPAN from sw1 to sw3.** Copy sw1's trunk to r1 (sw1 `e0/0`) to pc2 on sw3 (`e0/3`),
   over VLAN
   901. On sw1, make the RSPAN VLAN and carry it on the trunk to sw3, `e0/3`:

   ```text
   vlan 901
    name RSPAN
    remote-span
   interface Ethernet0/3
    switchport trunk allowed vlan add 901
   ```

   On sw3, enter the same block with `interface Ethernet0/0`, its trunk to sw1, in place of
   `Ethernet0/3`, which is pc2's port. Then, on sw1 and sw3:

   ```text
   ! sw1
   monitor session 2 source interface Ethernet0/0 both
   monitor session 2 destination remote vlan 901
   ! sw3
   monitor session 2 source remote vlan 901
   monitor session 2 destination interface Ethernet0/3
   ```

   From pc1, `ping -c 10 172.16.10.1` again. pc2, or its port counters, sees the frames
   that cross sw1 `e0/0`, with their 802.1Q tags removed or kept as your image does;
   record which. If either switch rejects `remote-span` or the remote session, record the
   message and that IOL-L2 does not run RSPAN, and go on.
3. **ERSPAN from r1 to `admin-201`.** On r1:

   ```text
   monitor session 3 type erspan-source
    source interface Ethernet0/2 rx
    destination
     erspan-id 10
     ip address 10.200.0.74
     origin ip address 10.200.0.76
     exit
    no shutdown
   ```

   On `admin-201`, as root, in `evidence/18.3/<date>/`,
   `tcpdump -n -i <IF> --print -w erspan.pcap ip proto 47`, with `<IF>` found as in Lab
   18.2; from pc1, `ping -c 10 172.16.10.1`. GRE packets
   from `10.200.0.76` arrive, each holding a frame that r1 received on `e0/2`. Wireshark
   shows the ERSPAN header with session ID 10, and the frame inside it.
   `show monitor session 3` shows the session. IOS XE brings the session up only when its
   source and its destination are complete, so `no shutdown` comes last. If r1 rejects a
   line, record it.

**Negative test.** Undo each fault before the next.

1. **The RSPAN VLAN is not on the trunk.** Remove VLAN 901 from sw1 `e0/3`
   (`switchport trunk allowed vlan remove 901`). The session on sw1 stays up, but pc2 sees
   nothing: the copies have no path. Put it back.
2. **A session copies one direction.** On sw3, remove session 2 (`no monitor session 2`),
   which holds `Ethernet0/3` as its destination, then build session 1 of step 1 again with
   `source interface Ethernet0/2 rx` and its destination line. pc2 sees pc1's requests but
   not r1's replies, which leave sw3 on `e0/2`. Remove the session.
3. **The ERSPAN destination is wrong.** Change the destination `ip address` to
   `10.200.0.73`, an address of the Admin segment that no host holds (in a build of the Lab
   Selector, check `LAB-VALUES.md`). `show monitor session 3` still shows the session, but
   r1 has no ARP entry for `.73` (`show ip arp` shows it incomplete). Only r1's ARP
   requests for `.73` go out (`tcpdump -n -i <IF> arp`, in a second shell on `admin-201`,
   shows them), and no GRE packet arrives. Put `10.200.0.74` back.

**Evidence.** The session outputs, the captures or counters of each kind, any rejected
lines, and the outputs of the faults. pc2 is cut off, so copy its `tcpdump` output from its
console into the evidence folder, or record the port counters of sw3 instead.

**Return to baseline.** Stop `tcpdump` on pc2 and on `admin-201` (`Ctrl+C`), remove the
sessions and VLAN 901, then Lab 999.4.

### Lab 18.4 — IP SLA

**Goal.** Configure an ICMP echo and a UDP jitter operation, read their statistics, and use
one to move r2's default route to a backup path when its primary path fails without its
link going down.

| Objective | Topic |
| --- | --- |
| 4.4 | Configure and verify IPSLA |

**Uses.** r1, r2, sw1, and sw2, from the baseline, with Block E. The probe of operation 20
crosses sw2 and sw1 on VLAN 99. Both need IP SLA (Lab 999.2 step 5).
Work on r2 from its console during the failover: its management address is on the path that
fails.

**Configure.**

1. On r1 and r2, Block E.
2. On r2, an ICMP echo to r1's VLAN 99 address, tracked, and a default route that follows
   it, with a floating backup through the router link:

   ```text
   ip sla 20
    icmp-echo 172.16.99.1 source-interface Ethernet0/2.99
    frequency 5
    timeout 2000
   ip sla schedule 20 life forever start-time now
   track 20 ip sla 20 reachability
    delay down 10 up 10
   no ip route 0.0.0.0 0.0.0.0 172.16.99.1
   ip route 0.0.0.0 0.0.0.0 172.16.99.1 track 20
   ip route 0.0.0.0 0.0.0.0 172.16.0.1 250
   ```

   The backup has the distance 250, so it is used only while the tracked route is gone.
3. A timed operation: on r2, `ip sla responder`; on r1:

   ```text
   ip sla 30
    udp-jitter 172.16.0.2 17000 num-packets 20
    frequency 30
   ip sla schedule 30 life forever start-time now
   ```

**Positive test.**

- On r2, `show ip sla statistics 20` shows the return code `OK` and the round-trip time;
  `show track 20` shows the state `Up`; and `show ip route 0.0.0.0` shows the route through
  `172.16.99.1`.
- On r1, after a minute, `show ip sla statistics 30` shows the round-trip times, the jitter
  in each direction, and the packet loss. On r2, `show ip sla responder` counts the
  operation's control messages.
- **The failover.** On r1, `shutdown` on `Ethernet0/2.99`. r2's own `Ethernet0/2.99` stays
  up, so a route without tracking would stay in the table and send traffic to an address
  that no longer answers. Instead, after the timeouts and the down delay, `show track 20`
  is `Down`, `show ip route 0.0.0.0` on r2 shows the route through `172.16.0.1` with the
  distance 250, and `ping 10.200.0.76` (r1's uplink) from r2 succeeds through the router
  link; `show ip cef 10.200.0.76` shows the next hop `172.16.0.1`. `no shutdown` on r1:
  after the up delay, the route through `172.16.99.1` comes back. Record the times from the
  log (`%TRACK-6-STATE`).

**Negative test.** Undo each fault before the next.

1. **No tracking.** On r2, enter `no ip route 0.0.0.0 0.0.0.0 172.16.99.1 track 20`, then
   `ip route 0.0.0.0 0.0.0.0 172.16.99.1`, and shut r1's `Ethernet0/2.99` again. The route
   stays, the backup never appears, and `ping 10.200.0.76` from r2 fails. Put the tracked
   route back (remove the untracked one, then enter the tracked one), and `no shutdown` on
   r1.
2. **No responder.** On r2, `no ip sla responder`. At the next run of operation 30,
   `show ip sla statistics 30` on r1 shows a failed return code, such as `No connection`
   or `Timeout`; record it. Put the responder back.
3. **An operation that is never scheduled.** On r1, configure `ip sla 31` with
   `icmp-echo 172.16.0.2` and no `ip sla schedule`. `show ip sla statistics 31` has no
   results, and `show ip sla configuration 31` says that it is pending. Remove it.

**Evidence.** The statistics of both operations, the track and route outputs before, during,
and after the failover, the log lines, and the outputs of the faults.

**Return to baseline.** Lab 999.4, which also puts back r2's untracked default route.

### Lab 18.5 — Catalyst Center: workflows on paper

**Goal.** Describe how Catalyst Center would build, watch, and fix the lab of Chapter 999,
in its traditional and its AI-powered workflows.

| Objective | Topic |
| --- | --- |
| 4.5 | Describe how Cisco Catalyst Center (formerly Cisco DNA Center) is used to apply network configuration, monitoring, and management using traditional and AI-powered workflows |

**Uses.** No device. Cisco's Catalyst Center documentation, the configurations of Lab 999.3,
and the evidence of Labs 18.1 to 18.4.

**Configure.** Read Cisco's user guide of the current Catalyst Center release, and write
down where each of these lives: the network hierarchy (areas, buildings, floors), the
network settings (servers such as AAA, syslog, SNMP, and NTP), the image repository, the
templates, the discovery and the inventory, provisioning, the network and client health of
assurance, the issues with their suggested actions, and the AI features (AI Network
Analytics and the AI assistant). Record the release that you read.

**Positive test.** Fill a table with one row for each task below: the workflow of Catalyst
Center that does it (design, policy, provision, or assurance), what you give it, and what it
does on the devices.

1. Put `ntp-201a`, `syslog-201a`, and `nms-201` into every device of the lab (what Labs
   14.4, 14.6, and 18.1 did by hand).
2. Add the five devices of the lab to the inventory, with the credentials of Lab 999.3.
3. Push the trunk and VLAN settings of Lab 999.3 to sw1, sw2, and sw3 with a template, and
   name the variables of the template.
4. Find the fault of Lab 18.1 step 2 (a link down) as an issue of assurance, and say what
   it would show without a person looking.
5. Find, with AI Network Analytics, a deviation from the baseline that a fixed threshold
   would miss, such as a rise in failed onboarding at one hour of the day.
6. Upgrade the IOS XE image of the routers with the image repository and its compliance
   check.

**Negative test.** For each row, name one thing that Catalyst Center needs from the network
before the workflow can run (for example SNMP and SSH access for discovery, or NetFlow for
application experience), and say whether the lab of Chapter 999 has it.

**Evidence.** The table, the release of the documentation, and the needs of the negative
test.

**Return to baseline.** Nothing to undo.

### Lab 18.6 — NETCONF and RESTCONF

**Goal.** Enable NETCONF and RESTCONF on r1, read its configuration with both, change one
setting with RESTCONF, and recognize the errors of a failed request.

| Objective | Topic |
| --- | --- |
| 4.6 | Configure and verify NETCONF and RESTCONF |

**Uses.** r1 and `admin-201`, from the baseline. r1 needs NETCONF and RESTCONF (Lab 999.2
step 5). `aaa new-model` changes the login of r1's console too: keep an SSH session from
`admin-201` to r1 open as `<ADMIN>` while you configure it, and log in on the console with
`<ADMIN>` afterward.

**Configure.**

1. On r1:

   ```text
   aaa new-model
   aaa authentication login default local
   aaa authorization exec default local
   ip http secure-server
   ip http authentication local
   netconf-yang
   restconf
   ```

   `<ADMIN>` already has privilege 15 from Lab 999.3. NETCONF takes a minute or two to
   start: wait until `show netconf-yang status` shows it running, and
   `show platform software yang-management process` lists its processes as running.
2. From `admin-201`, confirm that r1 listens: `ssh -p 830 <ADMIN>@10.200.0.76 -s netconf`
   prints r1's hello, a long list of capabilities, then waits. Press `Ctrl+C` for now.

**Positive test.**

1. **NETCONF.** Open the session again with `ssh -p 830 <ADMIN>@10.200.0.76 -s netconf`, and
   paste these three messages one at a time. Each ends with `]]>]]>`, the end-of-message
   mark of NETCONF 1.0, which this hello asks for:

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <hello xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"><capabilities><capability>urn:ietf:params:netconf:base:1.0</capability></capabilities></hello>]]>]]>
   <rpc message-id="1" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"><get-config><source><running/></source><filter><native xmlns="http://cisco.com/ns/yang/Cisco-IOS-XE-native"><hostname/></native></filter></get-config></rpc>]]>]]>
   <rpc message-id="2" xmlns="urn:ietf:params:xml:ns:netconf:base:1.0"><close-session/></rpc>]]>]]>
   ```

   The reply to message 1 is an `rpc-reply` with `<hostname>r1</hostname>`, and message 2
   ends the session with `<ok/>`. On r1, `show netconf-yang sessions` lists the session
   while it is open.
2. **RESTCONF, read.** From `admin-201`, each command asks for the password:

   ```text
   curl -sk -u '<ADMIN>' -H 'Accept: application/yang-data+json' https://10.200.0.76/restconf/data/Cisco-IOS-XE-native:native/hostname
   curl -sk -u '<ADMIN>' -H 'Accept: application/yang-data+json' https://10.200.0.76/restconf/data/ietf-interfaces:interfaces/interface=Ethernet0%2F1
   ```

   The first returns `{"Cisco-IOS-XE-native:hostname": "r1"}`; the second returns
   `Ethernet0/1` in the model `ietf-interfaces`. The `/` of the interface name is `%2F`,
   because a `/` would start the next part of the path.
3. **RESTCONF, change.** Merge a description into `Ethernet0/1` with `PATCH`:

   ```text
   curl -sk -u '<ADMIN>' -X PATCH -H 'Content-Type: application/yang-data+json' -H 'Accept: application/yang-data+json' -w '%{http_code}\n' -d '{"ietf-interfaces:interface":[{"name":"Ethernet0/1","description":"set by RESTCONF"}]}' https://10.200.0.76/restconf/data/ietf-interfaces:interfaces/interface=Ethernet0%2F1
   ```

   The code is `204` (no content). `show running-config interface Ethernet0/1` on r1 shows
   the description. Record any log line of the change, and whether it names `<ADMIN>`.
   If the second read returned no `Ethernet0/1`, the image does not map its interfaces to
   `ietf-interfaces`: use the native model, and record it. Read
   `Cisco-IOS-XE-native:native/interface/Ethernet=0%2F1`, which returns
   `Cisco-IOS-XE-native:Ethernet` with the name `0/1`, and send the `PATCH` to the same URL
   with this body:

   ```json
   {"Cisco-IOS-XE-native:Ethernet":[{"name":"0/1","description":"set by RESTCONF"}]}
   ```

**Negative test.** Record the HTTP code or the NETCONF reply of each.

1. **A wrong password.** Repeat the first read with a wrong password, adding
   `-w '%{http_code}\n'`: `401`.
2. **A resource that does not exist.** Read `interface=Ethernet9%2F9`: `404`, with an error
   body in the RESTCONF format.
3. **A media type that RESTCONF does not speak.** Repeat the first read with
   `-H 'Accept: text/plain'`. Record the code, such as `406`, and the error.
4. **A NETCONF request without a hello.** Open the NETCONF session and paste message 1
   without the hello. r1 does not answer it, or closes the session; record which.

**Evidence.** The NETCONF replies, the RESTCONF responses and codes, the description on r1,
and the outputs of the faults.

**Return to baseline.** Lab 999.4. The configuration of Lab 999.3 has no `aaa new-model`, so
the reset puts back the console login of the baseline.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 18.1: three faults found with ping, traceroute, SNMP, syslog, and a conditional
  debug.
- [ ] Lab 18.2: Flexible NetFlow cache read and exports seen on `admin-201`.
- [ ] Lab 18.3: local SPAN, RSPAN, and ERSPAN copies proven, or recorded as not supported.
- [ ] Lab 18.4: ICMP echo and UDP jitter operations, and a tracked default route that fails
  over.
- [ ] Lab 18.5: the Catalyst Center table of workflows.
- [ ] Lab 18.6: NETCONF and RESTCONF reads, a RESTCONF change, and their errors.

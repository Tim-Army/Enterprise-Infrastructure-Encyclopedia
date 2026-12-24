# Chapter 25: ENARSI Labs — Infrastructure Services

## Learning Objectives

- Troubleshoot device management: the console and VTY lines, SSH, HTTPS, SCP, and TFTP.
- Troubleshoot SNMPv2c and SNMPv3 polls and traps.
- Troubleshoot with logging: the buffer, syslog, debugs, conditional debugs, timestamps, and
  model-driven telemetry.
- Troubleshoot DHCP for IPv4 and IPv6: the client, the IOS server, the relay, and options.
- Troubleshoot with IP SLA: connectivity, delay, jitter, and tracking.
- Troubleshoot Flexible NetFlow with NetFlow v9 and IPFIX export.
- Read network and device health in Catalyst Center Assurance.

## Theory and Architecture

Domain 4.0 of the 300-410 ENARSI v1.1 exam topics, *Infrastructure Services*, is 25 percent
of the exam, the largest domain. Every objective says *troubleshoot*. As in Chapter 24, each
lab builds a working state, proves it with a positive test, and then hands you *tickets*:
a ticket states only what a user reports. You plant the fault as the ticket says, without
reading the expected cause, find the cause with the commands of the Validation table, and
compare your finding with the expected cause. Catalyst Center needs a licensed appliance
that this lab does not have, so Lab 25.7 is a paper lab.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 25.1 | 4.1 Troubleshoot device management: 4.1.a Console and VTY; 4.1.b Telnet, HTTP, HTTPS, SSH, SCP; 4.1.c (T)FTP | Troubleshoot |
| 25.2 | 4.2 Troubleshoot SNMP (v2c, v3) | Troubleshoot |
| 25.3 | 4.3 Troubleshoot network problems using logging (local, syslog, debugs, conditional debugs, timestamps, telemetry) | Troubleshoot |
| 25.4 | 4.4 Troubleshoot IPv4 and IPv6 DHCP (DHCP client, IOS DHCP server, DHCP relay, DHCP options) | Troubleshoot |
| 25.5 | 4.5 Troubleshoot network performance issues using IP SLA (jitter, tracking objects, delay, connectivity) | Troubleshoot |
| 25.6 | 4.6 Troubleshoot NetFlow (v9, flexible NetFlow, IPFIX) | Troubleshoot |
| 25.7 | 4.7 Troubleshoot network problems using Cisco Catalyst Center Assurance (connectivity, monitoring, device health, network health) | Paper |

### How this chapter uses the earlier labs

Lab 13.2 copies files with SFTP and SCP, Lab 14.4 polls r1 with SNMPv3, Lab 14.6 sends its
messages to syslog, Lab 10.7 serves DHCPv4 from r2 through a relay on r1, Lab 18.1 uses
conditional debugs, Lab 18.2 builds Flexible NetFlow, Lab 18.4 tracks a default route with
IP SLA, and Lab 18.5 describes Catalyst Center. This chapter assumes them, and spends its
time on finding faults.

### Where the labs run

- **Labs 25.1 to 25.6** run on r1 and r2, with pc1 for Labs 25.4 and 25.6, `admin-201` for
  Labs 25.1, 25.3, and 25.6, and the servers of the shared lab (`nms-201`,
  `syslog-201a`, `ntp-201a`) for Labs 25.2 and 25.3. They need no r3.
- **Lab 25.7** needs no device.
- **On Packet Tracer,** run Labs 25.1 (SCP between r1 and r2, as Lab 13.2 does, in place
  of `admin-201`), 25.2 (SNMPv2c only), and 25.4 (IPv4 only) where its commands exist.
  Record what it accepts of the syslog and debug parts of Lab 25.3 (with the Server of Lab
  14.6), of `ip http secure-server`, and of the `icmp-echo` operations of Lab 25.5, and
  read the rest as paper labs.

### Shared prerequisites

- Labs 25.1 to 25.6 start from the baseline of Chapter 999 (Lab 999.3), and their Return to
  baseline step puts the lab back there (Lab 999.4).
- Where a lab names them: Block A and Block B (Chapter 10), and Block E (Chapter 12).
- **The console stays open.** Several tickets cut off SSH. Keep r1's console open.
- **Log messages and debugs.** Read them on the console, in the buffer (`show logging`),
  or in the SSH session after `terminal monitor`; Lab 25.3 keeps debugs off the console.
  Enter `undebug all` when a ticket is solved.
- **Placeholders.** `<ADMIN>` is the local administrator of the baseline, `<COMMUNITY>` an
  SNMP community of your choice, and `<AUTH-PASS>`, `<PRIV-PASS>`, and `<ENGINE-ID>` those
  of Lab 14.4. Keep them out of your evidence.

## Design Considerations

- **Lines.** The console and the VTY lines each have their own login, `exec-timeout`, and
  `transport input`. `transport input ssh` refuses Telnet before any login.
- **SSH needs an RSA key** and a domain name to make it. Without a key, the SSH server is
  off, and `show ip ssh` says so.
- **HTTPS** needs `ip http secure-server` and a method to authenticate its users
  (`ip http authentication local` or AAA). `no ip http server` turns off plain HTTP.
- **SCP on the router** needs `ip scp server enable`, and AAA exec authorization, because
  the SCP server starts an exec session for the copy.
- **TFTP** has no login. A transfer starts at UDP port 69, and continues between two
  ephemeral ports, so an ACL that permits only port 69 lets the request in and stops the
  transfer. FTP uses TCP 21 for control and a second connection for data.
- **SNMPv2c** authenticates with a community, in clear text, and an ACL limits who may use
  it. **SNMPv3** has users in groups; a group sets the security level, the view, and the
  ACL. A user's keys are made from its passwords and the router's engine ID, so a new engine
  ID makes every user's keys invalid. A view decides which objects a group may read.
- **Traps** need a host (`snmp-server host`) and the trap types
  (`snmp-server enable traps`). A host without the types receives nothing.
- **Logging** has four destinations, each with its own level: the console, the monitor
  (the VTY sessions with `terminal monitor`), the buffer, and the syslog hosts
  (`logging trap`). A level includes every more severe one.
- **Timestamps.** `service timestamps log datetime` gives the date and time;
  `uptime` gives the time since the boot. A `*` before the time says that the clock is not
  synchronized.
- **Conditional debugs** limit a debug to an interface, an address, or a user. A condition
  that matches nothing shows nothing, though the debug is on.
- **Model-driven telemetry** sends YANG data on a schedule or on a change to a receiver,
  over gRPC or NETCONF. It replaces the periodic polls of SNMP where the receiver supports
  it.
- **DHCP relay.** `ip helper-address` sends the client's broadcast to the server as unicast,
  with the relay's interface address as `giaddr`. The server chooses the pool by `giaddr`,
  and sends its answer back to it, so it needs a route to that address. `no service dhcp`
  turns off the relay as well as the server.
- **DHCP options.** The pool hands out the gateway (option 3), the DNS servers (option 6),
  the domain (option 15), and any other with `option <N>`. A client keeps its options until
  it renews.
- **DHCPv6.** The router's advertisements tell the host what to do: the *M* flag says to ask
  DHCPv6 for an address, the *O* flag for other settings only, and a prefix with its *A*
  flag allows SLAAC. The relay (`ipv6 dhcp relay destination`) forwards to the server, which
  answers the relay. The default route of an IPv6 host comes from the advertisements, never
  from DHCPv6.
- **IP SLA** operations measure from the router: `icmp-echo` (connectivity and round-trip
  time), `tcp-connect` (a TCP session), and `udp-jitter` (delay, jitter, and loss in each
  direction), which needs `ip sla responder` on the far router. An operation runs only when
  scheduled. `threshold` marks a result *over threshold* without failing it.
- **Tracking.** `track ... reachability` is up while the operation answers;
  `track ... state` is up only while it answers within its threshold. `delay down` and
  `delay up` hold the old state for a time, so that a short loss does not move a route.
- **Flexible NetFlow** has a record (the key fields that define a flow, and the fields it
  collects), an exporter (where and how to send), and a monitor (the record, the exporter,
  and the cache timeouts) applied to an interface in one direction. NetFlow v9 and IPFIX
  (version 10) both send templates first, then the data. A collector must know the format
  and listen on the port.
- **Catalyst Center Assurance** scores the health of each device from 1 to 10 (*Poor* 1 to
  3, *Fair* 4 to 7, *Good* 8 to 10), from measures such as reachability, CPU, memory, and
  link errors, and the network health as the share of devices that are *Good*. It raises
  *issues* with suggested actions, and its path trace follows a flow through the devices.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2.

This chapter adds no networks outside the address plan. Its DHCPv6 pool hands out addresses
of VLAN 10, `fd00:db8:3:10::/64`.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| SSH refused, the console works | No RSA key, or `transport input` without `ssh` | `show ip ssh`, `show crypto key mypubkey rsa`, `show line vty 0` |
| Sessions end by themselves | `exec-timeout` | `show line vty 0`, `show running-config \| section line` |
| SCP closes at once | No `ip scp server enable`, or no exec authorization | `show running-config \| include scp\|aaa`, `debug ip scp` |
| A TFTP transfer starts, then times out | An ACL permits port 69 only | `show access-lists`, the log of the denies |
| SNMP polls time out | Wrong community, the ACL of the community or group, or no route | `show snmp`, `show snmp community`, `show access-lists` |
| SNMPv3 reports an authentication error | Wrong password, or keys made for another engine ID | `show snmp user`, `show snmp engineID` |
| A walk returns nothing, a get of `sysName` works | The view excludes the subtree | `show snmp view` |
| No traps arrive | No trap types enabled, or the host is wrong | `show snmp host`, `show snmp` (traps sent) |
| The syslog server misses some messages | `logging trap` level, or the source address | `show logging` |
| Log lines show no date | `service timestamps ... uptime` | `show running-config \| include timestamps` |
| A debug shows nothing | No `terminal monitor`, the monitor level, or a condition that matches nothing | `show debugging`, `show debug condition`, `show logging` |
| Clients get no DHCP address | Relay missing or turned off, no pool for `giaddr`, no route back, pool exhausted | `show ip dhcp server statistics`, `debug ip dhcp server events` and `packet`, `show ip dhcp pool` |
| Clients get an address but no DNS | The option is not in the pool, or the client did not renew | `show running-config \| section dhcp pool`, the client's lease |
| IPv6 hosts get no global address | No *M* flag and no SLAAC prefix, or the relay is wrong | `show ipv6 interface`, `show ipv6 dhcp interface`, `show ipv6 dhcp binding` |
| An IP SLA operation shows no data | Not scheduled, no responder, or wrong port | `show ip sla summary`, `show ip sla statistics`, `show ip sla responder` |
| A track does not follow the probe at once | `delay down` or `delay up`, or `state` against `reachability` | `show track` |
| The NetFlow cache is empty | The monitor is on the wrong interface or direction | `show flow interface`, `show flow monitor ... cache` |
| The collector receives nothing | Destination, port, source, or no route | `show flow exporter statistics`, a capture on the collector |

## Security and Best Practices

- Allow only SSH on the lines, set an `exec-timeout`, and restrict the lines with an ACL.
- Use SCP or SFTP for files. TFTP and FTP send everything in clear text; use them only on a
  trusted segment, and only for as long as a copy takes.
- Prefer SNMPv3 at `authPriv`. Where SNMPv2c remains, make it read-only and limit it with an
  ACL.
- Set the clock by NTP before you rely on log times, and send the logs to a central server.
- Keep debugs short, limit them with conditions, and send them to the buffer.
- Turn off `service dhcp` on routers that neither serve nor relay DHCP, and use DHCP
  snooping on the access switches.
- Send NetFlow and telemetry from a fixed source address to a collector on the management
  network.

## References and Knowledge Checks

**References:**

- Cisco, [300-410 ENARSI v1.1 exam
  topics](https://learningnetwork.cisco.com/s/enarsi-exam-topics).
- [RFC 3414](https://www.rfc-editor.org/rfc/rfc3414) (SNMPv3 users),
  [RFC 5424](https://www.rfc-editor.org/rfc/rfc5424) (syslog),
  [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131) (DHCP),
  [RFC 8415](https://www.rfc-editor.org/rfc/rfc8415) (DHCPv6),
  [RFC 3954](https://www.rfc-editor.org/rfc/rfc3954) (NetFlow v9), and
  [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011) (IPFIX).
- Chapters 10, 13, 14, and 18 for the first labs of these services, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. Which two things does the SSH server of IOS need before it starts?
2. Why does SCP to the router need AAA exec authorization?
3. Why can an ACL that permits UDP port 69 stop a TFTP transfer?
4. Which three things does an SNMPv3 group set?
5. Why does a new engine ID break the SNMPv3 users?
6. What does a trap host receive if no trap types are enabled?
7. Name the four destinations of IOS logging. Which one does `logging trap` set?
8. What does a `*` before a log time mean?
9. Why can a debug show nothing while it is on?
10. Which address does the DHCP server use to choose a pool for a relayed request, and why
    does it need a route to it?
11. What does `no service dhcp` turn off?
12. What do the *M* and *O* flags of a router advertisement tell a host?
13. Which IP SLA operation needs a responder, and what does it measure?
14. What is the difference between tracking `reachability` and tracking `state`?
15. What is the difference between NetFlow v9 and IPFIX on the wire, and what does a
    collector need for each?

## Hands-On Lab

### Lab 25.1 — Troubleshoot device management: lines, SSH, HTTPS, SCP, and TFTP

**Goal.** Manage r1 by SSH, HTTPS, SCP, and TFTP, and find the cause of each of four
tickets.

| Objective | Topic |
| --- | --- |
| 4.1.a | Console and VTY |
| 4.1.b | Telnet, HTTP, HTTPS, SSH, SCP |
| 4.1.c | (T)FTP |

**Uses.** r1, r2, and `admin-201`, from the baseline, with Block E, and r1's console, which
stays open.

**Configure.** Where this lab says `flash:`, use the file system that `dir` shows, as in
Lab 13.2.

1. On r1 and r2, Block E.
2. **The lines** on r1:

   ```text
   line con 0
    exec-timeout 15 0
    logging synchronous
   line vty 0 15
    exec-timeout 15 0
    transport input ssh
   ```

3. **HTTPS and SCP** on r1. After `aaa new-model`, the console asks for a username at its
   next login: log in there as `<ADMIN>`.

   ```text
   no ip http server
   ip http secure-server
   ip http authentication local
   aaa new-model
   aaa authentication login default local
   aaa authorization exec default local
   ip scp server enable
   ```

4. **TFTP.** r1 offers a copy of its configuration, and r2 fetches it:

   ```text
   copy running-config flash:r1-backup.cfg
   tftp-server flash:r1-backup.cfg
   ```

   On r2: `copy tftp://172.16.0.1/r1-backup.cfg flash:r1-from-tftp.cfg`.

**Positive test.**

- From `admin-201`, `ssh <ADMIN>@10.200.0.76` works, and `nc -zv -w 5 10.200.0.76 23` is
  refused at once: the line accepts SSH only.
- `curl -sk -o /dev/null -w '%{http_code}\n' https://10.200.0.76/` prints `401`, or on an
  image with the WebUI a redirect to its login (`302`) or the page (`200`): any HTTP code
  shows that the HTTPS server answers.
  `curl -sk -o /dev/null -w '%{http_code}\n' http://10.200.0.76/` fails to connect: plain
  HTTP is off.
- `scp -O <ADMIN>@10.200.0.76:flash:r1-backup.cfg .` copies the file to `admin-201`.
- On r2, the TFTP copy reports the bytes copied. `verify /md5` of the file on r1 and of the
  copy on r2 give the same hash.

**Negative test.** Plant each fault on r1 from the console, read only the ticket, and find
the cause before you read it. Undo each fault before the next.

1. **Ticket 1: "SSH to r1 stopped working after a cleanup; the console works."** Plant it:
   `crypto key zeroize rsa`, and confirm. *Expected cause:* without an RSA key, the SSH
   server is off: `show ip ssh` says that SSH is disabled, and `admin-201` gets a refusal.
   Fix it with `crypto key generate rsa modulus 2048`; `show ip ssh` then says version 2
   again (the baseline sets `ip ssh version 2`). The host key is new, so on `admin-201`
   enter `ssh-keygen -R 10.200.0.76` before the next login. The zeroize may also have
   removed the key of the HTTPS server's self-signed certificate: run the `curl` of the
   positive test again, and if it fails, enter `no ip http secure-server` and
   `ip http secure-server` to make a new one; if it still fails, remove the old trustpoint
   (`no crypto pki trustpoint TP-self-signed-<n>`, the name from
   `show running-config | include trustpoint`), then enter `ip http secure-server` again.
2. **Ticket 2: "My SSH session ends after a minute of reading."** Plant it: under
   `line vty 0 15`, `exec-timeout 1 0`. Log in again and wait. *Expected cause:* the line
   ends an idle session after one minute. `show line vty 0` shows the idle time out. Put
   `15 0` back.
3. **Ticket 3: "SCP to r1 fails, but SSH works."** Plant it:
   `no aaa authorization exec default local`. *Expected cause:* the SCP server needs exec
   authorization for the copy, and SSH does not. SSH still logs in, but at privilege 1
   (`r1>`): without exec authorization the user's privilege 15 is not applied. Record the
   message of `scp`, and `debug ip scp` on r1 if the image has it. Put the line back.
4. **Ticket 4: "The TFTP copy from r1 starts, then times out."** Plant it on r1:

   ```text
   ip access-list extended LINK-IN
    permit udp host 172.16.0.2 host 172.16.0.1 eq tftp
    deny udp any any log
    deny ip any any log
   interface Ethernet0/1
    ip access-group LINK-IN in
   ```

   Copy again from r2. *Expected cause:* r2's request to port 69 passes, and r1 answers
   from an ephemeral port. r2's acknowledgments go to that port, and the ACL denies them:
   the log names UDP from `172.16.0.2` to a high port, and the copy on r2 times out. If
   the copy succeeds, r1 answers from port 69 on this image: record it. Remove the ACL
   from the interface.

**Paper part.** FTP from r1 to a server: which connections does it open, and why does a
firewall need to know FTP to let it pass? *Expected:* a control connection to TCP 21, and a
data connection for each transfer: from the server to the client in active mode, or from
the client to a port that the server names in passive mode. Only a firewall that reads the
control connection knows which data port to open.

**Evidence.** The configuration of steps 2 to 4, the outputs of `curl`, `scp`, and the TFTP
copy with the hashes, and for each ticket the output that showed its cause.

**Return to baseline.** Delete `flash:r1-backup.cfg` on r1 and `flash:r1-from-tftp.cfg` on
r2 (on a platform whose reset keeps flash), and the copy on `admin-201`. Then Lab 999.4,
and on `admin-201`, `ssh-keygen -R 10.200.0.76`: r1's key after the reset is not the one
that Ticket 1 made.

### Lab 25.2 — Troubleshoot SNMPv2c and SNMPv3

**Goal.** Poll r1 with SNMPv2c and SNMPv3, receive its traps, and find the cause of each of
four tickets.

| Objective | Topic |
| --- | --- |
| 4.2 | Troubleshoot SNMP (v2c, v3) |

**Uses.** r1 and `nms-201` (on `svc-201a`), from the baseline, as in Lab 14.4.

**Configure.**

1. On r1, Lab 14.4 step 1 (the SNMPv3 view, group, and user), and on `svc-201a`, Lab 14.4
   step 4 (the trap receiver), with r1's engine ID from `show snmp engineID`.
2. **SNMPv2c** on r1, read-only, for the manager only, with an ACL of its own:

   ```text
   ip access-list standard SNMP-V2
    10 permit host 10.200.0.49
   snmp-server community <COMMUNITY> RO SNMP-V2
   ```

3. **Traps**, as in Lab 14.4 step 5:

   ```text
   snmp-server enable traps snmp linkdown linkup
   snmp-server host 10.200.0.49 version 3 priv ccna-snmp
   ```

4. On `svc-201a`, in bash, the two kinds of query, as in Lab 14.4 step 3:

   ```text
   read -rs AUTH
   read -rs PRIV
   Q="--clientaddr=10.200.0.49 -v3 -l authPriv -u ccna-snmp -a SHA -x AES"
   snmpget $Q -A "$AUTH" -X "$PRIV" 10.200.0.76 1.3.6.1.2.1.1.5.0
   snmpwalk $Q -A "$AUTH" -X "$PRIV" 10.200.0.76 1.3.6.1.2.1.2.2.1.2
   snmpget --clientaddr=10.200.0.49 -v2c -c '<COMMUNITY>' 10.200.0.76 1.3.6.1.2.1.1.5.0
   ```

**Positive test.**

- Both gets return `r1.ccna.lab`, and the walk lists r1's interfaces.
- On r1, `shutdown` and then `no shutdown` on `Ethernet0/1`: the trap log of Lab 14.4
  (`/var/log/lab201/snmp/snmptrap.log`) shows both traps. `show snmp` counts the traps sent.

**Negative test.** Plant each fault on r1, read only the ticket, and find the cause before
you read it. Undo each fault before the next.

1. **Ticket 1: "SNMPv2c polls time out since this morning; SNMPv3 works."** Plant it: in
   `SNMP-V2`, `no 10`, then `10 permit host 10.200.0.48`. *Expected cause:* the community's
   ACL no longer permits the manager, so r1 drops the request without an answer.
   `show access-lists SNMP-V2` shows no match for `10.200.0.49`, and SNMPv3 still works,
   because its group uses `SNMP-MGR`. Put `10.200.0.49` back the same way.
2. **Ticket 2: "The interface walk returns nothing, but the host name works."** Plant it:
   `snmp-server view CCNA-RO 1.3.6.1.2.1.2 excluded`. *Expected cause:* the view of the
   group now leaves out the interfaces subtree. The walk ends at once, with no object, and
   `show snmp view` lists the exclusion. Remove the line.
3. **Ticket 3: "After someone set the engine ID, every SNMPv3 poll fails."** Plant it:
   `snmp-server engineID local 800000090300AABBCCDDEEFF`, and read the warning. *Expected
   cause:* the user's keys were made from the old engine ID. The manager reports an
   authentication error or an unknown user, and SNMPv2c still works. Undo it with
   `no snmp-server engineID local`, and enter the `snmp-server user` line of Lab 14.4
   step 1 again: IOS does not keep the passwords, so it cannot make the keys again by
   itself. Check that `show snmp engineID` gives the engine ID that the trap receiver has.
4. **Ticket 4: "The trap log shows nothing when a link goes down."** Plant it:
   `no snmp-server enable traps snmp linkdown linkup`, then `shutdown` and `no shutdown` on
   `Ethernet0/1`. *Expected cause:* the host is still defined, but no trap type is
   enabled, so r1 sends nothing: `show snmp` counts no new traps, and `show snmp host`
   still lists the host. Put the line back.

**Evidence.** The configuration of steps 2 and 3, the outputs of the queries, the trap log
lines, and for each ticket the output that showed its cause. Leave the community and the
passwords out.

**Return to baseline.** On `svc-201a`, follow the Return to baseline of Lab 14.4:
`unset AUTH PRIV`, stop `snmptrapd.socket` and `snmptrapd.service`, remove the two lines
from `/etc/snmp/snmptrapd.conf` and the saved `usmUser` line from
`/var/lib/snmp/snmptrapd.conf`, and start both again. Then Lab 999.4.

### Lab 25.3 — Troubleshoot with logging, debugs, and telemetry

**Goal.** Send r1's messages to the buffer and to syslog with the right time, limit a debug
with a condition, start a telemetry subscription, and find the cause of each of five
tickets.

| Objective | Topic |
| --- | --- |
| 4.3 | Troubleshoot network problems using logging (local, syslog, debugs, conditional debugs, timestamps, telemetry) |

**Uses.** r1, r2, `syslog-201a` and `ntp-201a` (on `svc-201a`), and `admin-201`, from the
baseline, with Block E. The CCNA syslog file of Lab 999.1 step 4 is
`/var/log/lab201/ccna.log`. Telemetry needs NETCONF on r1 (Lab 999.2 step 5).

**Configure.**

1. On r1 and r2, Block E.
2. **Time and logging** on r1, as in Lab 14.6 step 1:

   ```text
   ntp server 10.200.0.47
   service timestamps log datetime msec localtime show-timezone
   service timestamps debug datetime msec localtime show-timezone
   logging buffered 65536 debugging
   logging console warnings
   logging trap notifications
   logging source-interface Ethernet0/0
   logging host 10.200.0.45
   ```

3. **A conditional debug:** packets to r1, from the router link only. As in Lab 18.1, the
   ACL keeps the debug small, and the condition limits it to one interface:

   ```text
   access-list 101 permit icmp any host 172.16.0.1
   access-list 101 permit icmp any host 10.200.0.76
   debug condition interface Ethernet0/1
   debug ip packet 101 detail
   ```

4. **Telemetry:** the CPU load every 10 seconds to `admin-201`, which runs no receiver in
   this lab:

   ```text
   netconf-yang
   telemetry ietf subscription 101
    encoding encode-kvgpb
    filter xpath /process-cpu-ios-xe-oper:cpu-usage/cpu-utilization/five-seconds
    source-address 10.200.0.76
    stream yang-push
    update-policy periodic 1000
    receiver ip address 10.200.0.74 57500 protocol grpc-tcp
   ```

   If the image rejects these lines, record it, and read this part on paper.

**Positive test.**

- `show ntp status` says synchronized, and `show clock` has no `*`.
- On `syslog-201a`, `tail -f /var/log/lab201/ccna.log`. On r1, `interface Loopback9`, then
  `no interface Loopback9`: the file shows `%LINK-3-UPDOWN`, `%LINEPROTO-5-UPDOWN`, and
  `%LINK-5-CHANGED` with the date and time. `show logging` counts the messages sent to the
  host.
- From r2, `ping 172.16.0.1`: `show logging` on r1 shows the packet debug lines (the
  console shows none: it logs warnings only). From `admin-201`, `ping -c 3 10.200.0.76`:
  no new debug lines, because the condition names `Ethernet0/1`. If the image ignores the
  condition for this debug, record it.
- `show telemetry ietf subscription 101 detail` says that the subscription is valid, and
  `show telemetry internal connection` (or the receiver state) shows that the connection to
  `10.200.0.74` is not up: nothing listens there. A valid subscription with a receiver that
  does not answer is the first thing to check when a collector gets no data.

**Negative test.** Plant each fault on r1, read only the ticket, and find the cause before
you read it. Undo each fault before the next.

1. **Ticket 1: "The syslog server no longer gets the line protocol messages, though
   `%LINK-3-UPDOWN` still arrives."** Plant it: `logging trap errors`, then create and
   remove `Loopback9`. *Expected cause:* level 3 sends 0 to 3 only: `%LINK-3-UPDOWN` is 3,
   and `%LINEPROTO-5-UPDOWN` and `%LINK-5-CHANGED` are 5. `show logging` shows the trap
   level. Put `notifications` back.
2. **Ticket 2: "The log lines have no date, only something like `1d02h`."** Plant it:
   `service timestamps log uptime`, and make a message. *Expected cause:* the timestamps
   give the time since the boot. Put the `datetime` line back.
3. **Ticket 3: "The packet debug shows nothing, though r2's pings arrive."** Plant it:
   `debug condition interface Ethernet0/3`, then
   `no debug condition interface Ethernet0/1`, and ping from r2 again. *Expected cause:*
   the only condition names an interface that the pings do not use. `show debug condition`
   lists it, and `show debugging` shows that the debug is on. Put `Ethernet0/1` back as
   the condition, and remove `Ethernet0/3`.
4. **Ticket 4: "The syslog server gets nothing from r1 at all."** Plant it:
   `logging source-interface Ethernet0/1`, and make a message. *Expected cause:* the
   messages now leave from `172.16.0.1`, an address that the policy of gw-201 does not let
   through to the servers (Lab 999.1 step 2), and that the server's filter does not accept.
   `show logging` still counts messages sent: the router cannot know that they are lost.
   Put `Ethernet0/0` back.
5. **Ticket 5: "In my SSH session, the debug shows nothing, but `show logging` has it."**
   Plant it: log in to r1 by SSH from `admin-201`, and ping from r2. *Expected cause:* a
   session sees log messages only after `terminal monitor`, and only up to the monitor
   level (`logging monitor`, debugging by default). Enter `terminal monitor` in the
   session.

Then enter `undebug all`, `no debug condition all`, and `no access-list 101`.

**Evidence.** The configuration of steps 2 to 4, the syslog lines, the debug lines, the
telemetry outputs, and for each ticket the output that showed its cause.

**Return to baseline.** Lab 999.4.

### Lab 25.4 — Troubleshoot DHCP for IPv4 and IPv6

**Goal.** Serve IPv4 and IPv6 addresses and options from r2 through a relay on r1, and find
the cause of each of four tickets.

| Objective | Topic |
| --- | --- |
| 4.4 | Troubleshoot IPv4 and IPv6 DHCP (DHCP client, IOS DHCP server, DHCP relay, DHCP options) |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block A and Block E. pc1
takes its addresses by DHCP, as in Lab 10.7 step 4; it needs a DHCPv6 client too (for
example `dhcpcd`).

**Configure.**

1. On r1, Block A; on r1 and r2, Block E.
2. **The IPv4 server** on r2, as in Lab 10.7 step 2, with an NTP server as option 42 and a
   direct route back to the relay over the link (the default route through VLAN 99 would
   also reach it):

   ```text
   ip dhcp excluded-address 172.16.10.1 172.16.10.99
   ip dhcp excluded-address 172.16.10.200 172.16.10.254
   ip dhcp pool VLAN10
    network 172.16.10.0 255.255.255.0
    default-router 172.16.10.1
    dns-server 172.16.30.10
    domain-name ccna.lab
    option 42 ip 10.200.0.47
   ip route 172.16.10.0 255.255.255.0 172.16.0.1
   ```

3. **The IPv6 server** on r2:

   ```text
   ipv6 dhcp pool V6-VLAN10
    address prefix fd00:db8:3:10::/64
    dns-server fd00:db8:3:30::10
    domain-name ccna.lab
   interface Ethernet0/1
    ipv6 dhcp server V6-VLAN10
   ```

4. **The relays and the advertisements** on r1. The *M* flag sends pc1 to DHCPv6, and the
   prefix is announced without SLAAC:

   ```text
   interface Ethernet0/2.10
    ip helper-address 172.16.0.2
    ipv6 address fd00:db8:3:10::1/64
    ipv6 nd managed-config-flag
    ipv6 nd prefix fd00:db8:3:10::/64 no-autoconfig
    ipv6 dhcp relay destination fd00:db8:3:1::2 Ethernet0/1
   ```

5. On pc1, start the DHCP client for IPv4 (Lab 10.7 step 4) and for IPv6 (`dhcpcd -6 <IF>`,
   or the client of your image).

**Positive test.**

- pc1 has an IPv4 address from `172.16.10.100` to `172.16.10.199`, the gateway
  `172.16.10.1`, and the DNS server `172.16.30.10`. Its lease shows option 42
  (`dhcpcd -U <IF>` prints the lease, if `option ntp_servers` is in `dhcpcd.conf`; other
  clients keep it in a lease file).
- pc1 has an IPv6 address from `fd00:db8:3:10::/64` with a prefix length of 128, and a
  default route through r1's link-local address, which came from the advertisement.
- On r2, `show ip dhcp binding` and `show ipv6 dhcp binding` list pc1. On r1,
  `show ipv6 dhcp interface Ethernet0/2.10` shows the relay and its destination.

**Negative test.** Plant each fault, read only the ticket, and find the cause before you
read it. After each fault and each undo, release and renew pc1's leases. Undo each fault
before the next.

1. **Ticket 1: "No client in VLAN 10 gets an IPv4 address, and r2 sees no request."**
   Plant it on r1: `no service dhcp`. *Expected cause:* the command turns off the relay as
   well as the server. `show ip dhcp server statistics` on r2 counts no new DISCOVER. If
   r2 still counts them, the image forwards the broadcasts as plain UDP: record it. Record
   whether IPv6 still works: it does not use that service. Enter `service dhcp`.
2. **Ticket 2: "New clients get an address but cannot resolve names."** Plant it on r2: in
   the pool `VLAN10`, `no dns-server`. *Expected cause:* the pool no longer hands out
   option 6. pc1's lease has no DNS server after the renew; a client that does not renew
   keeps the old one, which is why the ticket says *new*. Put the line back.
3. **Ticket 3: "No address, and r2 counts the requests but sends no offer."** Plant it on
   r2: in the pool `VLAN10`, `network 172.16.11.0 255.255.255.0`, and
   `default-router 172.16.11.1`. *Expected cause:* the request comes with `giaddr`
   `172.16.10.1`, and no pool has that subnet. `show ip dhcp server statistics` counts
   DISCOVER messages and no OFFER, and `debug ip dhcp server events` shows that no pool
   matched. Put the original lines back.
4. **Ticket 4: "IPv6 hosts in VLAN 10 have only a link-local address."** Plant it on r1:
   `no ipv6 nd managed-config-flag`. *Expected cause:* without the *M* flag, pc1 does not
   ask DHCPv6 for an address, and the prefix says no SLAAC, so it has no global address.
   It still has a default route from the advertisement.
   `show ipv6 interface Ethernet0/2.10` no longer says that hosts use DHCP for their
   addresses. Put the flag back.

**Evidence.** The configuration of steps 2 to 4, pc1's leases and addresses, the bindings
on r2, and for each ticket the output that showed its cause.

**Return to baseline.** Stop pc1's DHCP clients. Then Lab 999.4.

### Lab 25.5 — Troubleshoot with IP SLA

**Goal.** Measure connectivity, delay, and jitter from r1 to r2, track the results, and find
the cause of each of four tickets.

| Objective | Topic |
| --- | --- |
| 4.5 | Troubleshoot network performance issues using IP SLA (jitter, tracking objects, delay, connectivity) |

**Uses.** r1 and r2, from the baseline, with Block E. Both need IP SLA (Lab 999.2 step 5).

**Configure.**

1. On r1 and r2, Block E. On r2, `ip sla responder`.
2. On r1, three operations, scheduled now, and two tracks on the first:

   ```text
   ip sla 10
    icmp-echo 172.16.0.2 source-interface Ethernet0/1
    threshold 50
    timeout 1000
    frequency 5
   ip sla schedule 10 life forever start-time now
   ip sla 20
    udp-jitter 172.16.0.2 17000 num-packets 20 interval 20
    frequency 30
   ip sla schedule 20 life forever start-time now
   ip sla 30
    tcp-connect 172.16.0.2 22 control disable
    frequency 30
   ip sla schedule 30 life forever start-time now
   track 10 ip sla 10 reachability
   track 11 ip sla 10 state
   ```

**Positive test.**

- `show ip sla summary` lists the three operations with the return code `OK`.
- `show ip sla statistics 10` gives the round-trip time; `show track 10` and
  `show track 11` are `Up`.
- `show ip sla statistics 20` gives the round-trip times, the jitter from source to
  destination and back, and no packet loss; the one-way delays need synchronized clocks
  (NTP on both), and may show zero without them.
- `show ip sla statistics 30` gives the time to open a TCP session to r2's SSH port.

**Negative test.** Plant each fault, read only the ticket, and find the cause before you
read it. Undo each fault before the next.

1. **Ticket 1: "The jitter operation reports no data, though r2 answers pings."** Plant it
   on r2: `no ip sla responder`. Wait for the next run (30 seconds). *Expected cause:* a
   jitter operation first asks the responder to open its port; with no responder, it gets
   no answer, and its return code is not `OK`. Operation 10 is still `OK`, because ICMP
   needs no responder, and so is operation 30: with `control disable` it needs no
   responder. Enter `ip sla responder` again.
2. **Ticket 2: "When r2's link fails, the routes that follow track 10 move only after half
   a minute."** Plant it on r1: under `track 10 ip sla 10 reachability`,
   `delay down 30`. Then `shutdown` on r2's `Ethernet0/1`. *Expected cause:* operation 10
   fails within a run or two, and track 11 goes `Down`, but track 10 holds `Up` for 30
   seconds: `show track 10` shows the delay that is running. Enter `no shutdown` on r2, and
   `no delay` under the track.
3. **Ticket 3: "Operation 30 shows no new result."** Plant it on r1:
   `no ip sla schedule 30`. *Expected cause:* an operation without a schedule does not
   run, and `show ip sla summary` no longer lists it as active. Schedule it again with the
   line of step 2.
4. **Ticket 4: "The TCP check to r2 fails, while ping works."** Plant it on r1:
   `no ip sla 30`, then enter operation 30 again with
   `tcp-connect 172.16.0.2 23 control disable`, and schedule it. *Expected cause:* r2
   accepts SSH only, so nothing answers on port 23, and the operation fails while
   operation 10 is `OK`. Put port 22 back the same way: `no ip sla 30`, the lines of step
   2, and the schedule.

**Paper part.** Operation 10 has `threshold 50`. If the round-trip time rises to 80
milliseconds and every probe still answers, what do tracks 10 and 11 show, and which one
should move a default route? *Expected:* the operation returns *over threshold*; track 10
(reachability) stays `Up`, and track 11 (state) goes `Down`. A route that should leave a
slow path follows the state; a route that should leave only a dead path follows the
reachability.

**Evidence.** The operations and tracks, the statistics of each operation, and for each
ticket the output that showed its cause.

**Return to baseline.** Lab 999.4.

### Lab 25.6 — Troubleshoot Flexible NetFlow with v9 and IPFIX

**Goal.** Export pc1's flows from r1 as NetFlow v9 and as IPFIX, see the difference on the
wire, and find the cause of each of four tickets.

| Objective | Topic |
| --- | --- |
| 4.6 | Troubleshoot NetFlow (v9, flexible NetFlow, IPFIX) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and `admin-201`, from the baseline, with Block A and
Block B, as in Lab 18.2. r1 needs Flexible NetFlow (Lab 999.2 step 5).

**Configure.**

1. On r1, Block A; on pc1, Block B.
2. On r1, the record, the exporter, and the monitor of Lab 18.2 step 2 (`FR-LAB`,
   `FE-ADMIN` with NetFlow v9 to `10.200.0.74` on UDP port 2055, and `FM-LAB` on
   `Ethernet0/2.10` input).
3. On `admin-201`, watch the exports as in Lab 18.2 step 3:
   `tcpdump -n -X -i <IF> udp port 2055`.
4. From pc1, `ping -c 20 172.16.99.2`.

**Positive test.**

- `show flow monitor FM-LAB cache` lists the flow from `172.16.10.100` to `172.16.99.2`.
- `show flow exporter statistics` counts packets sent, and the capture on `admin-201`
  shows them. `-X` dumps from the IP header: the NetFlow version is the two bytes at
  offset `0x001c` (after 20 bytes of IP and 8 of UDP), `00 09`.
- **IPFIX.** On r1, under `flow exporter FE-ADMIN`, `export-protocol ipfix`. Ping again:
  the bytes at `0x001c` are now `00 0a`, version 10. If the image refuses the change while
  the monitor is in use, remove the monitor from `Ethernet0/2.10`, change it, and apply it
  again. Put `netflow-v9` back.

**Negative test.** Plant each fault on r1, read only the ticket, and find the cause before
you read it. Undo each fault before the next.

1. **Ticket 1: "The NetFlow cache has no flow from pc1, though pc1 sends traffic."** Plant
   it: on `Ethernet0/2.10`, `no ip flow monitor FM-LAB input`, then on `Ethernet0/0`,
   `ip flow monitor FM-LAB input`, `clear flow monitor FM-LAB cache`
   (`clear flow monitor name FM-LAB cache` on images that want the keyword), and ping from
   pc1. The cache now holds the flows of your management session. *Expected cause:* the
   monitor now watches what arrives on the Admin segment, and pc1's traffic arrives on
   `Ethernet0/2.10`. `show flow interface` shows where each monitor is. Move it back.
2. **Ticket 2: "The collector receives nothing since the change."** Plant it: under
   `flow exporter FE-ADMIN`, `transport udp 9995`. *Expected cause:* r1 exports to a port
   that the collector does not listen on. `show flow exporter statistics` still counts
   packets sent, and the capture on port 2055 shows none: the router cannot know that no
   one listens. Put 2055 back.
3. **Ticket 3: "A long transfer is reported to the collector only after it ends."** Plant
   it: under `flow monitor FM-LAB`, `cache timeout active 1800` (if refused, as for IPFIX
   above). From pc1, run `ping -i 0.5 172.16.99.2` for two minutes, then stop it, and note
   when its flow reaches the capture. *Expected cause:* an active flow is exported only
   when the active timeout ends; this flow ends when the ping stops, and is exported after
   the inactive timeout (15 seconds). A flow that lasts longer than 30 minutes would
   appear only every half hour. Put `60` back.
4. **Ticket 4: "Since the upgrade, the collector receives packets and shows no flows."**
   Plant it: `export-protocol ipfix`, and consider a collector set to NetFlow v9 only.
   *Expected cause:* the packets arrive, but their version is 10, which such a collector
   does not decode. The capture shows `00 0a`. Configure the collector for IPFIX, or put
   `netflow-v9` back.

**Evidence.** The record, exporter, and monitor, the cache, the exporter statistics, the
capture of a v9 and an IPFIX packet, and for each ticket the output that showed its cause.

**Return to baseline.** Lab 999.4.

### Lab 25.7 — Catalyst Center Assurance on paper

**Goal.** Read network and device health as Catalyst Center Assurance shows them, and
answer four questions and three cases from the scores and the data behind them.

| Objective | Topic |
| --- | --- |
| 4.7 | Troubleshoot network problems using Cisco Catalyst Center Assurance (connectivity, monitoring, device health, network health) |

**Uses.** No lab node. A paper lab, with the Design Considerations of this chapter, Lab
18.5, and Cisco's Catalyst Center Assurance user guide of a current release.

**Configure.** Nothing. Suppose that Catalyst Center manages the five devices of Chapter
999, collects SNMP, syslog, and streaming telemetry from them, and shows these device
health scores:

| Device | Health | Data behind it |
| --- | --- | --- |
| r1 | 3 | CPU 95 percent for an hour |
| r2 | 9 | All measures normal |
| sw1 | 6 | Errors on one link, rising |
| sw2 | 10 | All measures normal |
| sw3 | 1 | Not reachable by SNMP or SSH since 09:40 |

Work out:

1. The class of each device (*Poor*, *Fair*, or *Good*), and the network health.
2. Which device to look at first, and why.
3. For each device below *Good*, the first thing to check on the device, with the command
   of this chapter or Chapter 24 that does it.
4. What a path trace from pc1 to `172.16.99.2` would add, and what it needs from the
   devices.

**Positive test.** Compare your work with the expected answers:

1. r1 *Poor*, r2 *Good*, sw1 *Fair*, sw2 *Good*, sw3 *Poor*. Two of five are *Good*, so the
   network health is 40 percent.
2. sw3, which is down: it carries pc2, and Catalyst Center can see nothing on it. A score
   of 1 (or, in some releases, no score) often means *unreachable*; confirm it in the
   guide. *Unreachable* may also be a management fault (an ACL, CoPP, or SNMP) rather than
   an outage: check from a second path before you send someone.
3. r1: `show processes cpu sorted`, and what is sending to its control plane
   (`show policy-map control-plane`, Lab 24.4). sw1: `show interfaces` for the errors and
   the duplex of the link. sw3: its console, then SNMP (Lab 25.2) and SSH (Lab 25.1) from
   the management hosts.
4. The devices that the flow crosses, the interfaces, and where an ACL or a route stops
   it. It needs the inventory, the routing and ACL configuration of each device, and for
   live statistics, NetFlow or telemetry.

**Negative test.** For each case, say what Assurance would show, and why the score alone
misleads:

1. **The SNMP credentials of sw2 change on the switch but not in Catalyst Center.**
   *Expected:* sw2 becomes unreachable for the collector, and its score falls, though it
   forwards traffic normally.
2. **r1's clock is an hour off.** *Expected:* its events and issues appear at the wrong
   time against the others, and a correlation across devices fails. NTP (Lab 25.3) is a
   prerequisite of Assurance.
3. **A link of sw1 flaps every hour for a minute.** *Expected:* the score is *Good* most of
   the time; the issue and the trend of the link show it, and a single reading of the
   score does not.

**Evidence.** Your table, your answers, the release of the guide that you read, and what you
had to correct.

**Return to baseline.** None.

## Lab Verification

Each lab is complete when its positive test passed, each ticket of its negative test showed
the cause written there or a cause that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 25.1: SSH, HTTPS, SCP, and TFTP to r1, and the four tickets.
- [ ] Lab 25.2: SNMPv2c and SNMPv3 polls and traps, and the four tickets.
- [ ] Lab 25.3: the buffer, syslog, a conditional debug, telemetry, and the five tickets.
- [ ] Lab 25.4: DHCP for IPv4 and IPv6 through the relay, and the four tickets.
- [ ] Lab 25.5: the three IP SLA operations and their tracks, and the four tickets.
- [ ] Lab 25.6: NetFlow v9 and IPFIX exports, and the four tickets.
- [ ] Lab 25.7: the health scores, the four answers, and the three cases.

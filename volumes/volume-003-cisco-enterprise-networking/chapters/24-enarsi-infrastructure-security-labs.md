# Chapter 24: ENARSI Labs — Infrastructure Security

## Learning Objectives

- Troubleshoot device access through AAA with TACACS+, RADIUS, and the local database, and
  tell a reject from an error.
- Troubleshoot IPv4 ACLs (standard, extended, and time-based) and the IPv6 traffic filter.
- Troubleshoot unicast reverse path forwarding in strict and loose mode.
- Troubleshoot control plane policing for management, routing, and unwanted traffic.
- Describe the IPv6 first-hop security features, and say which attack each one stops.

## Theory and Architecture

Domain 3.0 of the 300-410 ENARSI v1.1 exam topics, *Infrastructure Security*, is 20 percent
of the exam. Three of its four objectives say *troubleshoot*, so this chapter does more than
configure. Each configure lab first builds a working state, then hands you *tickets*: a
ticket states only what a user reports. You find the cause with the commands of the
Validation table, and compare your finding with the expected cause, which follows the
ticket. The fourth objective says *describe*, so Lab 24.5 is a paper lab.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 24.1 | 3.1 Troubleshoot device security using IOS AAA (TACACS+, RADIUS, local database) | Troubleshoot |
| 24.2 | 3.2 Troubleshoot device security using IOS features: 3.2.a IPv4 access control lists (standard, extended, time-based) | Troubleshoot |
| 24.3 | 3.2.b IPv6 traffic filter; 3.2.c Unicast reverse path forwarding (uRPF) | Troubleshoot |
| 24.4 | 3.3 Troubleshoot control plane policing (CoPP) (Telnet, SSH, HTTP(S), SNMP, EIGRP, OSPF, BGP) | Troubleshoot |
| 24.5 | 3.4 Describe IPv6 First Hop security features (RA guard, DHCP guard, binding table, ND inspection/snooping, source guard) | Paper |

A **troubleshoot** lab sets something up and proves it with a positive test. In the negative
test, you plant each fault as the lab says, without reading its expected cause, work from
the symptom to the cause, then read the expected cause and undo the fault before the next.
A **paper** lab gives you a network on paper; you work out what each device does and compare
it with the expected answers.

### How this chapter uses the earlier labs

Lab 13.1 configures AAA with TACACS+ and RADIUS, Lab 19.2 adds privilege levels from the
server and command authorization, Lab 13.6 and Lab 19.3 build IPv4 and IPv6 ACLs, Lab 19.4
builds a first CoPP policy, and Lab 13.7 puts RA guard on an access switch. This chapter
assumes them, and spends its time on finding faults.

### Where the labs run

- **Labs 24.1 to 24.4** run on r1, with r2 for Lab 24.4, pc1 for Labs 24.2 to 24.4,
  `admin-201` for Labs 24.1, 24.2, and 24.4, and the servers of the shared lab for Lab
  24.1. They need no r3.
- **Lab 24.5** needs no device.
- **On Packet Tracer,** Lab 24.2 runs without its time-based part. Packet Tracer has no
  uRPF, no CoPP, and no `test aaa`; read Labs 24.3 and 24.4 as paper labs, and run Lab 24.1
  with the Packet Tracer server of Lab 13.1.

### Shared prerequisites

- Labs 24.1 to 24.4 start from the baseline of Chapter 999 (Lab 999.3), and their Return to
  baseline step puts the lab back there (Lab 999.4).
- Where a lab names them: Block A and Block B (Chapter 10), Block E (Chapter 12), the pc1
  address of Block G (Chapter 12), Block Q (Chapter 22), and Block T of this chapter.
- **The console stays open.** Each lab changes who may reach r1. Keep r1's console open, and
  undo a fault there if it locks you out.
- **Log messages and debugs.** Read them on the console, or enter `terminal monitor` in the
  SSH session. Enter `undebug all` when a ticket is solved.
- **Placeholders.** `<SECRET>` and `<LAB_ADMIN>` are those of Lab 999.1, and
  `<LAB_PASSWORD>` that of Chapter 13; `<ADMIN>` is the local administrator of the
  baseline; `<COMMUNITY>` is an SNMP community of your choice. Keep them out of your
  evidence.

## Design Considerations

- **A method list moves on only after an error.** An *error* is no answer: a server that
  is down, unreachable, or drops the request. A *reject* is an answer: the user or the
  password is wrong. After a reject, the login fails, and the router does not try the next
  method. `local` at the end of a list is a way in when every server is silent, not when a
  server says no.
- **A server answers only its clients.** The server holds a key for each client only, so
  it cannot check or answer a request from an address that it does not know. With a key
  that does not match, the server drops the request, or answers in a way that the router
  cannot validate. Either way, the router sees an error. `ip tacacs source-interface` and
  `ip radius source-interface` fix the source address.
- **Authentication is not authorization.** A user can log in and still get level 1 if the
  line has no `authorization exec` list, or if the server sends no level. Accounting
  records appear only for the lists that a line applies.
- **A standard ACL** matches the source address only. On a line, `access-class ... in`
  filters who may open a session to the router; `out` filters the sessions that the router
  opens from that line. An IPv4 `access-class` does not filter IPv6 sessions:
  `ipv6 access-class` does.
- **A wildcard is not a mask.** In an ACL, a 1 bit means *ignore*. IOS stores the address
  ANDed with the inverse of the wildcard, so a mask typed in place of a wildcard changes the
  address too.
- **An extended ACL** matches the protocol, both addresses, and both ports. A port written
  after the source address is the *source* port: `permit tcp host A eq 22 host B` matches
  replies from an SSH server, not sessions to one.
- **A time-based ACL** uses a `time-range`. An entry with an inactive time range matches
  nothing, and the packet goes on to the next entry. The router's clock decides, so a
  wrong clock or time zone makes the entry active at the wrong time: set the clock by NTP.
- **An IPv6 ACL ends with implicit permits for neighbor discovery**, before its implicit
  deny. An explicit `deny ipv6 any any` at the end hides them. It applies to an interface
  with `ipv6 traffic-filter`, and to the lines with `ipv6 access-class`.
- **uRPF** checks the *source* address of each packet that arrives on an interface against
  the FIB. *Strict* mode (`reachable-via rx`) requires the best path back to the source to
  be this interface; *loose* mode (`reachable-via any`) requires only a route. Loose mode
  ignores the default route unless `allow-default` is set. Strict mode drops legitimate
  traffic where routing is asymmetric, so use it at the edge toward single-homed networks.
- **CoPP** is a QoS policy on the `control-plane` interface. It sees only packets to the
  router itself, and the replies of sessions that the router opens. Classes are matched in
  order, and what matches none goes to `class-default`. A class for routing protocols must
  match both directions of BGP: TCP to port 179, and from port 179. A class that drops all
  other TCP also drops the replies of TACACS+, SCP, or HTTP sessions that the router opens.
- **IPv6 first-hop security** works on the access switch. RA guard drops router
  advertisements from host ports, DHCPv6 guard drops DHCPv6 server messages from host
  ports, the binding table (device tracking) learns which address is behind which port, ND
  inspection checks neighbor discovery messages against it, and source guard drops data
  traffic from addresses that it does not hold.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2.

This chapter adds these addresses. `172.16.98.21` and `192.0.2.99` are outside the address
plan; the two VLAN 100 addresses are taken from the Transit network and spoofed on pc1.
Ticket 3 of Lab 24.1 removes the loopback (and Lab 999.4 resets r1 anyway), and the Return
to baseline of Lab 24.3 removes pc1's addresses.

| Address | Where | Lab |
| --- | --- | --- |
| `172.16.98.21/32` | r1 `Loopback1`, a source that is no AAA client | 24.1 |
| `172.16.100.200/32`, `192.0.2.99/32`, `fd00:db8:3:100::200/128` | pc1, spoofed sources (the first and last from VLAN 100) | 24.3 |

**Block T, AAA on r1 with TACACS+, RADIUS, and the local database.** From the console, with
an SSH session to r1 left open. It joins the server definitions of Lab 13.1 into one list:

```text
aaa new-model
tacacs server TACACS-201
 address ipv4 10.200.0.44
 key <SECRET>
radius server RADIUS-201A
 address ipv4 10.200.0.42 auth-port 1812 acct-port 1813
 key <SECRET>
aaa group server tacacs+ TAC-GRP
 server name TACACS-201
 ip tacacs source-interface Ethernet0/0
aaa group server radius RAD-GRP
 server name RADIUS-201A
 ip radius source-interface Ethernet0/0
aaa authentication login default local
aaa authentication login VTY group TAC-GRP group RAD-GRP local
aaa authorization exec VTY group TAC-GRP group RAD-GRP local
aaa accounting exec VTY start-stop group RAD-GRP
line vty 0 15
 login authentication VTY
 authorization exec VTY
 accounting exec VTY
```

Without a TACACS+ server (Lab 999.1 step 3), leave out the `tacacs server` and the
`aaa group server tacacs+` blocks, and `group TAC-GRP` in both lists.

Check: `test aaa group RAD-GRP <LAB_ADMIN> <LAB_PASSWORD> new-code` reports the user
authenticated, and `show aaa servers` lists each server `UP`.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| Logins work, but take seconds longer | The first server does not answer, so the router waits, then moves on | `show aaa servers`, `show tacacs`, `debug aaa authentication` |
| A server user fails, a local user works, after a delay | No server answers: wrong address, key, or source address | `show aaa servers`, the server's log, `debug radius` or `debug tacacs` |
| A local user fails at once while the server is up | The server rejects the user, and a reject ends the list | `debug aaa authentication` (`FAIL`, no next method) |
| The user logs in at level 1 | No `authorization exec` on the line, or the server sends no level | `show privilege`, `show running-config \| section line vty`, `debug aaa authorization` |
| The server has no accounting records | No `accounting` list on the line, or none for that event | `show running-config \| section line vty`, `show aaa sessions` |
| An ACL entry never counts | Order, wildcard, port on the wrong side, direction, or an inactive time range | `show access-lists`, `show time-range`, `show clock` |
| SSH to the router is refused from one host | `access-class` on the lines | `show line vty 0`, `show access-lists` |
| IPv6 stops after an ACL change | An explicit deny hides the neighbor discovery permits | `show ipv6 access-list`, `show ipv6 neighbors` |
| Some hosts lose traffic after uRPF | Strict mode on an asymmetric path, or loose mode with only a default route | `show ip interface \| include verify`, `show ip traffic \| include RPF`, `show cef interface` |
| A management protocol to the router times out | CoPP drops it, or polices it too low | `show policy-map control-plane`, the class counters |
| A routing session to the router fails after a CoPP change | The routing class misses a direction or a protocol | `show policy-map control-plane`, `show ip bgp summary`, `show ip ospf neighbor` |

## Security and Best Practices

- End each login list with `local`, and keep a local account that only the console uses,
  so that a failed server does not lock out every administrator.
- Use TACACS+ for administrators where you need command authorization and accounting, and
  RADIUS where the same server also serves network access.
- Set the source interface of every AAA protocol, and give each server only the addresses
  that it needs as clients.
- Restrict the lines with `access-class` and `ipv6 access-class` both, and allow only SSH.
- Use uRPF strict mode toward single-homed edges, and loose mode where routing is
  asymmetric.
- Give every router a CoPP policy: routing and management first, unwanted traffic dropped,
  and everything else policed. Test it under load before it goes into production, and read
  its counters after every change.
- Turn on RA guard and DHCPv6 guard on every host port, and use the binding table where the
  switches support it.

## References and Knowledge Checks

**References:**

- Cisco, [300-410 ENARSI v1.1 exam
  topics](https://learningnetwork.cisco.com/s/enarsi-exam-topics).
- [RFC 3704](https://www.rfc-editor.org/rfc/rfc3704) (ingress filtering and uRPF),
  [RFC 6105](https://www.rfc-editor.org/rfc/rfc6105) (RA guard),
  [RFC 8907](https://www.rfc-editor.org/rfc/rfc8907) (TACACS+), and
  [RFC 2865](https://www.rfc-editor.org/rfc/rfc2865) (RADIUS).
- Chapters 13 and 19 for the first AAA, ACL, CoPP, and RA guard labs, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. What is the difference between an error and a reject in a method list, and what does
   the router do after each?
2. Why does a server ignore a request from an address that is not one of its clients, and
   what does the router see?
3. A user logs in through RADIUS and gets level 1. Name two causes.
4. What does `access-class ... out` on a line filter?
5. Which address does IOS store for `permit 10.200.0.64 255.255.255.240`, and which hosts
   does it match?
6. In `permit tcp host A eq 22 host B`, which side is port 22 on?
7. What does an ACL entry with an inactive time range do with a packet?
8. Why does an explicit `deny ipv6 any any` at the end of an IPv6 ACL break neighbor
   discovery?
9. Does an IPv4 `access-class` on the lines stop SSH over IPv6?
10. What does uRPF strict mode check, and what does loose mode check?
11. Why does loose mode drop a source that only the default route covers? (What would the
    check mean if a default route counted?)
12. Which packets does a CoPP policy see?
13. Which two ACL lines does a CoPP class need for BGP, and why?
14. Why can a CoPP class that drops all other TCP break TACACS+ on the router?
15. Which first-hop security feature stops a rogue router advertisement, a rogue DHCPv6
    server, and a host that sends from a stolen address?

## Hands-On Lab

### Lab 24.1 — Troubleshoot AAA: TACACS+, RADIUS, and the local database

**Goal.** Run logins through a list of TACACS+, RADIUS, and the local database, and find the
cause of each of four login tickets.

| Objective | Topic |
| --- | --- |
| 3.1 | Troubleshoot device security using IOS AAA (TACACS+, RADIUS, local database) |

**Uses.** r1, `admin-201`, `radius-201a`, and, if you have one, the TACACS+ server on
`tacacs-201` (Lab 999.1 step 3), from the baseline, and r1's console, which stays open.

**Configure.**

1. Enter Block T on r1, and run its check.
2. On r1, turn on the debugs that the tickets need, and keep them on until the last
   ticket:

   ```text
   debug aaa authentication
   debug aaa authorization
   debug radius
   debug tacacs
   ```

**Positive test.**

- From `admin-201`, `ssh <LAB_ADMIN>@10.200.0.76` succeeds at once. With a TACACS+ server,
  the debug shows that TACACS+ answered; without one, RADIUS.
- In that session, `show privilege` gives the level that the server sent: 15 if your
  server sends `shell:priv-lvl=15` for `<LAB_ADMIN>` (Lab 19.2), else 1. Record which; it
  decides whether ticket 2 shows anything.
- `ssh <ADMIN>@10.200.0.76` fails: a server that answers rejects `<ADMIN>` (unless it also
  has that user), and the router does not try `local`. The debug shows the reject. Log in
  as `<ADMIN>` on the console: the console uses the `default` list, which is local only.
- `show aaa sessions` lists the session of `<LAB_ADMIN>`, and the RADIUS server's
  accounting log has its start record (`/var/log/freeradius/radacct/` on `svc-201a`).

**Negative test.** Plant each fault on r1 from the console, read only the ticket, and find
the cause before you read it. Undo each fault before the next.

1. **Ticket 1: "Logins work, but take several seconds longer since this morning."** Plant
   it: under `tacacs server TACACS-201`, `address ipv4 192.0.2.44`. *Expected cause:*
   nothing answers at `192.0.2.44`, so after the TACACS+ timeout (5 seconds by default)
   the router moves on to RADIUS, which accepts. Exec authorization tries TACACS+ first
   too, so each login waits about 10 seconds. `show tacacs` counts failed connections, and
   the debug shows the error and the next method. Without a TACACS+ server, plant it on
   RADIUS instead (`address ipv4 192.0.2.42 auth-port 1812 acct-port 1813`): logins of
   `<LAB_ADMIN>` then fail, and `<ADMIN>` gets in through `local`, which is ticket 3's
   symptom, after about 20 seconds (a timeout of 5 seconds and three retransmissions) for
   authentication, and possibly as long again for exec authorization, which also asks
   RADIUS first. Record how long it took. Put the address back.
2. **Ticket 2: "I log in, but I cannot enter configuration mode."** Plant it: under
   `line vty 0 15`, `no authorization exec VTY`. *Expected cause:* the line no longer asks
   for exec authorization, so the router ignores the level that the server sends, and the
   session starts at level 1. `show privilege` says 1, and `debug aaa authorization` shows
   nothing for the login. If your server sends no level, the session was at level 1
   before too: record that the ticket shows nothing. Put the line back.
3. **Ticket 3: "Only the local account works, and only after a delay."** Plant it:

   ```text
   interface Loopback1
    ip address 172.16.98.21 255.255.255.255
   aaa group server radius RAD-GRP
    ip radius source-interface Loopback1
   aaa group server tacacs+ TAC-GRP
    ip tacacs source-interface Loopback1
   ```

   *Expected cause:* the requests now come from `172.16.98.21`, which no server has as a
   client. gw-201 forwards to the servers only the sources that Lab 999.1 allows, and
   `172.16.98.21` is not one of them, so it drops the requests: no server ever sees them,
   and the router sees an error from every group, so only `local` remains. The debugs show
   the timeouts, for the authentication list and again for the authorization list, so
   record how long the login took; the servers' logs show nothing. (Had the requests
   reached a server, it would not have answered either: it has no key for an unknown
   client.) Put `Ethernet0/0` back in both groups, and remove `Loopback1`.
4. **Ticket 4: "The accounting server has no record of my session."** Plant it: under
   `line vty 0 15`, `no accounting exec VTY`. *Expected cause:* the line applies no
   accounting list, so the router sends no start or stop record. The login and the level
   are as before, and the server's accounting log has no new record. Put the line back.

Then enter `undebug all`.

**Paper part.** On r1, `aaa authentication login default group RAD-GRP` without `local`,
applied to the console too, and the RADIUS server down: who can log in on the console, and
how would you recover? *Expected:* nobody can, because no method remains after the error;
recovery is the password recovery of the platform, which takes the router out of service.
That is why the `default` list in Block T is local only.

**Evidence.** The configuration of Block T, the `test aaa` result, `show privilege`,
`show aaa servers` and `show tacacs` after each ticket, the debug lines that showed each
cause, and for ticket 3 that the servers' logs show no request. Leave the keys and
passwords out.

**Return to baseline.** Lab 999.4.

### Lab 24.2 — Troubleshoot IPv4 ACLs: standard, extended, and time-based

**Goal.** Restrict the lines with a standard ACL, filter pc1 with an extended ACL that
allows SSH only in working hours, and find the cause of each of four tickets.

| Objective | Topic |
| --- | --- |
| 3.2.a | IPv4 access control lists (standard, extended, time-based) |

**Uses.** r1, sw1, sw2, sw3, pc1, and `admin-201`, from the baseline, with Block A and Block
B, and r1's console, which stays open.

**Configure.**

1. On r1, Block A; on pc1, Block B.
2. **A standard ACL on the lines.** Only the Admin segment may open a session to r1:

   ```text
   ip access-list standard VTY-MGMT
    10 permit 10.200.0.64 0.0.0.15
    20 deny any log
   line vty 0 15
    access-class VTY-MGMT in
   ```

3. **A time range.** Read `show clock` on r1, and choose a window that holds the current
   time and ends at least an hour later. For a clock that reads 14:10:

   ```text
   time-range TR-WORK
    periodic daily 14:00 to 16:00
   ```

4. **An extended ACL for pc1** that allows ping always, and SSH to r1 only in the window:

   ```text
   ip access-list extended PC1-IN
    10 permit icmp host 172.16.10.100 any echo
    20 permit tcp host 172.16.10.100 host 172.16.10.1 eq 22 time-range TR-WORK
    30 deny ip any any log
   interface Ethernet0/2.10
    ip access-group PC1-IN in
   ```

**Positive test.**

- From `admin-201`, `ssh <ADMIN>@10.200.0.76` succeeds, and `show access-lists VTY-MGMT`
  counts it in entry 10.
- From pc1, `ping -c 3 172.16.10.1` succeeds. `ssh <ADMIN>@172.16.10.1` passes `PC1-IN`
  entry 20, and then the lines refuse it, because pc1 is not on the Admin segment:
  `VTY-MGMT` entry 20 counts it and logs the deny. One session, two ACLs.
- `show time-range TR-WORK` says `(active)`, and `show access-lists PC1-IN` marks entry 20
  `(active)`.

**Negative test.** Plant each fault on r1, read only the ticket, and find the cause before
you read it. Undo each fault before the next.

1. **Ticket 1: "Since the change, no administrator can open a session to r1."** Plant it:
   in `VTY-MGMT`, enter `no 10`, then `10 permit 10.200.0.64 255.255.255.240` (a line with
   a number that exists is refused, not replaced). *Expected cause:* a mask typed as a
   wildcard. Read the entry in `show access-lists VTY-MGMT`: IOS keeps only the address
   bits that the wildcard checks, so it stores `0.0.0.0` with the wildcard
   `255.255.255.240`. The entry now matches any source whose last four bits are zero.
   `admin-201`, `10.200.0.74`, has `1010` there, so entry 20 denies it, and the log names
   it. Record the line exactly as r1 shows it, and put `0.0.0.15` back the same way.
2. **Ticket 2: "The access class on the lines does nothing."** Plant it: under
   `line vty 0 15`, `no access-class VTY-MGMT in`, then `access-class VTY-MGMT out` (a
   line keeps an `in` and an `out` class side by side). Then SSH from pc1 to
   `172.16.10.1`. *Expected cause:* `out` filters the sessions that the router opens from
   a line, not those that come in. pc1 now reaches the password prompt (cancel it), and
   `VTY-MGMT` counts nothing. Remove the `out` class, and put the `in` class back.
3. **Ticket 3: "pc1's SSH attempts to r1 now time out; before, the lines refused them at
   once."** Plant it: in `PC1-IN`, enter `no 20`, then
   `20 permit tcp host 172.16.10.100 eq 22 host 172.16.10.1 time-range TR-WORK`. *Expected
   cause:* `eq 22` stands after the source address, so it matches packets *from* port 22.
   pc1 sends from a high port to port 22, so entry 30 denies it, and the log shows the
   destination port 22. The SYN never reaches the lines, so `VTY-MGMT` stops counting. Put
   the original entry 20 back the same way.
4. **Ticket 4: "At the same minute, every SSH attempt from VLAN 10 changed from a refusal
   to a timeout."** Plant it: on r1, `clock set` to a time outside the window, for example
   two hours after the end. *Expected cause:* the time range is now inactive, so entry 20
   matches nothing, and the packet goes on to entry 30. `show time-range` and
   `show access-lists PC1-IN` mark entry 20 `(inactive)`; IOS checks the time ranges on a
   timer, so allow up to a minute after `clock set`. The clock is the cause, not the ACL:
   set it back, and note that NTP (Chapter 13) keeps it right.

**Evidence.** The ACLs and the time range, `show access-lists` and `show time-range` after
each test, the log lines of the denies, and for each ticket the output that showed its
cause.

**Return to baseline.** Lab 999.4. It does not set the clock: set it by hand or by NTP.

### Lab 24.3 — Troubleshoot the IPv6 traffic filter and uRPF

**Goal.** Filter pc1's IPv6 traffic and the IPv6 sessions to r1, check source addresses with
uRPF in strict and loose mode, and find the cause of each of five tickets.

| Objective | Topic |
| --- | --- |
| 3.2.b | IPv6 traffic filter |
| 3.2.c | Unicast reverse path forwarding (uRPF) |

**Uses.** r1, sw1, sw2, sw3, and pc1, from the baseline, with Block A, Block B, the r1 part
of Block E, and the pc1 address line of Block G, and r1's console, which stays open.

**Configure.**

1. On r1, Block A and the r1 part of Block E; on pc1, Block B and the address line of Block
   G. On r1, give VLAN 10 its IPv6 address, as in Lab 19.3:

   ```text
   interface Ethernet0/2.10
    ipv6 address fd00:db8:3:10::1/64
    ipv6 nd ra suppress all
   ```

2. **The IPv6 traffic filter**, for pings from VLAN 10 and pc1's SSH to r1. The first line
   names no host, so that the spoofed pings below reach uRPF and are not denied here:

   ```text
   ipv6 access-list PC1-IN6
    permit icmp any any echo-request
    permit tcp host fd00:db8:3:10::100 host fd00:db8:3:10::1 eq 22
   interface Ethernet0/2.10
    ipv6 traffic-filter PC1-IN6 in
   ```

3. **An IPv4 access class on the lines,** as an administrator might set it, from the
   Admin segment only:

   ```text
   ip access-list standard VTY-MGMT
    permit 10.200.0.64 0.0.0.15
   line vty 0 15
    access-class VTY-MGMT in
   ```

4. **uRPF in strict mode** on pc1's interface:

   ```text
   interface Ethernet0/2.10
    ip verify unicast source reachable-via rx
    ipv6 verify unicast source reachable-via rx
   ```

5. **Spoofed sources on pc1**, as root, for the tickets:

   ```text
   ip addr add 172.16.100.200/32 dev <IF>
   ip addr add 192.0.2.99/32 dev <IF>
   ip -6 addr add fd00:db8:3:100::200/128 dev <IF>
   ```

   Run an ordinary ping to r1 just before each spoofed ping. If pc1's entry for r1 has
   expired, pc1 would ask for r1's MAC address from the spoofed address, r1 would not
   answer that request, and the spoofed ping would never leave pc1.

**Positive test.**

- From pc1, `ping -c 3 172.16.10.1` and `ping -6 -c 3 fd00:db8:3:10::1` succeed: their
  sources are on `Ethernet0/2.10`, which is also r1's path back to them.
- `ping -c 3 -I 172.16.100.200 172.16.10.1` fails. r1's path to `172.16.100.200` is
  `Ethernet0/2.100`, not the interface that the packet came in on, so strict mode drops it.
  `show ip interface Ethernet0/2.10 | include verify` shows the drop counter, and
  `show ip traffic | include RPF` counts it.
- `ping -6 -c 3 -I fd00:db8:3:100::200 fd00:db8:3:10::1` fails the same way.
  `show ipv6 traffic` counts the drop.
- `show ipv6 access-list PC1-IN6` counts the echo requests. Record whether the spoofed ones
  count there too: that shows whether the filter or uRPF runs first on your image.

**Negative test.** Plant each fault on r1, read only the ticket, and find the cause before
you read it. Undo each fault before the next.

1. **Ticket 1: "After we tightened the IPv6 ACL, pc1 lost IPv6 altogether."** Plant it:
   add `deny ipv6 any any log` at the end of `PC1-IN6`, then `clear ipv6 neighbors` on r1
   and `ip -6 neigh flush dev <IF>` on pc1. *Expected cause:* the explicit deny comes
   before the implicit permits for neighbor discovery, so neither side can resolve the
   other. The log shows the denied neighbor solicitations. Remove the entry, so that the
   next tickets start from step 2. (To keep such a deny, put the permits for neighbor
   discovery before it, with lower sequence numbers, for example
   `sequence 5 permit icmp any any nd-ns` and `sequence 6 permit icmp any any nd-na`:
   lines typed without a number go to the end.)
2. **Ticket 2: "The lines allow the Admin segment only, yet pc1 has a session to r1."**
   From pc1, `ssh -6 <ADMIN>@fd00:db8:3:10::1`: it reaches the password prompt (cancel it).
   Nothing to plant: this is the state of step 3. *Expected cause:* an IPv4 `access-class`
   does not filter IPv6 sessions. Add an IPv6 one:

   ```text
   ipv6 access-list VTY-MGMT6
    permit ipv6 fd00:db8:201::/64 any
   line vty 0 15
    ipv6 access-class VTY-MGMT6 in
   ```

   pc1's session is now refused. Keep both.
3. **Ticket 3: "pc1 should be filtered, but `PC1-IN6` counts nothing."** Plant it: on
   `Ethernet0/2.10`, `no ipv6 traffic-filter PC1-IN6 in`, then
   `ipv6 traffic-filter PC1-IN6 out` (an interface keeps an `in` and an `out` filter side
   by side). *Expected cause:* the filter now checks what leaves toward pc1, so pc1's
   requests are not counted and not filtered. pc1's pings to r1 still work, because an
   outbound filter does not check the packets that r1 sends itself (record it if your
   image differs); its SSH still reaches the lines, which refuse it as in ticket 2.
   Traffic that r1 routes to pc1 would meet the filter, and only echo requests would pass.
   Remove the `out` filter, and put the `in` filter back.
4. **Ticket 4: "After a move to loose mode, the spoofed packets from VLAN 10 still
   pass."** Plant it: on `Ethernet0/2.10`, `ip verify unicast source reachable-via any` in
   place of `rx`. From pc1, ping `172.16.10.1` from `172.16.100.200`, then from
   `192.0.2.99`. *Expected cause:* loose mode asks only whether a route to the source
   exists. The connected route to `172.16.100.0/24` exists, so the first spoofed ping
   passes (its replies go to VLAN 100, so pc1 sees none: the uRPF drop counter of
   `show ip interface Ethernet0/2.10` does not rise, and the echo counts of
   `show ip traffic` do). For `192.0.2.99`, only the default route matches, which loose
   mode ignores, so it is dropped. Add `allow-default` and ping again: now it passes too,
   and pc1 still sees no reply, because r1 sends it by the default route to gw-201; the
   echo count of `show ip traffic` rises, and the uRPF drop counter stops. Put strict mode
   back.
5. **Ticket 5: "Since uRPF, a router behind VLAN 10 cannot reach anything."** Paper only:
   a second router on VLAN 10 sends traffic from its own networks, to which r1 routes
   through another interface. *Expected cause:* strict mode drops it, because the path
   back to those sources is not `Ethernet0/2.10`. The fixes are a route to them through
   VLAN 10, or loose mode on that interface.

**Evidence.** The ACLs, the uRPF lines, `show ip interface` and `show ip traffic` for each
spoofed ping, the IPv6 counters, and for each ticket the output that showed its cause.

**Return to baseline.** On pc1, remove the three spoofed addresses. Then Lab 999.4.

### Lab 24.4 — Troubleshoot control plane policing

**Goal.** Protect r1 with a CoPP policy for routing, management, unwanted, and ICMP
traffic, and find the cause of each of four tickets.

| Objective | Topic |
| --- | --- |
| 3.3 | Troubleshoot control plane policing (CoPP) (Telnet, SSH, HTTP(S), SNMP, EIGRP, OSPF, BGP) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, and `admin-201`, from the baseline, with Block A,
Block B, Block E, and Block Q (IPv4 only), and r1's console, which stays open. r1 needs
CoPP (Lab 999.2 step 5). `admin-201` needs `curl` and the SNMP tools (`snmpget`).

**Configure.**

1. On r1, Block A; on pc1, Block B; on r1 and r2, Block E and Block Q without the `ospfv3`
   lines. Check that r2 is `FULL` in `show ip ospf neighbor`.
2. **eBGP between r1 and r2** over the router link. r2 waits for r1 to connect, so that you
   know which side uses port 179. r1:

   ```text
   router bgp 65001
    neighbor 172.16.0.2 remote-as 65002
   ```

   r2:

   ```text
   router bgp 65002
    neighbor 172.16.0.1 remote-as 65001
    neighbor 172.16.0.1 transport connection-mode passive
   ```

3. **Services on r1** for the management classes:

   ```text
   ip http secure-server
   ip access-list standard SNMP-MGR
    permit 10.200.0.64 0.0.0.15
   snmp-server community <COMMUNITY> RO SNMP-MGR
   line vty 0 15
    transport input ssh telnet
   ```

   Telnet is on so that the policy, not the line, refuses it.
4. **The CoPP policy.** Routing first, management from the Admin segment, then unwanted
   traffic, which is dropped: Telnet, HTTP, and all other TCP to the router. ICMP is
   policed, and the rest falls into `class-default`:

   ```text
   ip access-list extended COPP-ROUTING
    permit ospf any any
    permit eigrp any any
    permit tcp any any eq bgp
    permit tcp any eq bgp any
   ip access-list extended COPP-MGMT
    permit tcp 10.200.0.64 0.0.0.15 any eq 22
    permit tcp 10.200.0.64 0.0.0.15 any eq 443
    permit udp 10.200.0.64 0.0.0.15 any eq snmp
   ip access-list extended COPP-UNWANTED
    permit tcp any any eq telnet
    permit tcp any any eq www
    permit tcp any any
   ip access-list extended COPP-ICMP
    permit icmp any any
   class-map match-all CM-ROUTING
    match access-group name COPP-ROUTING
   class-map match-all CM-MGMT
    match access-group name COPP-MGMT
   class-map match-all CM-UNWANTED
    match access-group name COPP-UNWANTED
   class-map match-all CM-ICMP
    match access-group name COPP-ICMP
   policy-map PM-COPP
    class CM-ROUTING
    class CM-MGMT
     police 256000 conform-action transmit exceed-action drop
    class CM-UNWANTED
     drop
    class CM-ICMP
     police 8000 conform-action transmit exceed-action drop
    class class-default
     police 64000 conform-action transmit exceed-action drop
   control-plane
    service-policy input PM-COPP
   ```

   If the image rejects `drop` in a class, use
   `police 8000 conform-action drop exceed-action drop`, and record it. EIGRP has a line
   although this lab runs none: with Block P of Chapter 21, it would match there.

**Positive test.**

- `show ip bgp summary` on r1 lists r2 as established, and `show ip ospf neighbor` lists it
  `FULL`. `show policy-map control-plane` counts packets in `CM-ROUTING`.
- From `admin-201`: `ssh <ADMIN>@10.200.0.76` works;
  `curl -sk -o /dev/null -w '%{http_code}\n' https://10.200.0.76/` prints an HTTP code
  (any code proves the session); `snmpget -v2c -c '<COMMUNITY>' 10.200.0.76 sysName.0`
  returns `r1.ccna.lab` (the host name and the domain name of the baseline). Each counts
  in `CM-MGMT`.
- From `admin-201`, `nc -zv -w 5 10.200.0.76 23` times out, and does not get a refusal: CoPP
  dropped the SYN before the line could answer. `CM-UNWANTED` counts it.
- From pc1, `ssh <ADMIN>@172.16.10.1` times out the same way: pc1 is not on the Admin
  segment, so its SSH falls through to `CM-UNWANTED`.

**Negative test.** Plant each fault on r1 from the console, read only the ticket, and find
the cause before you read it. Undo each fault before the next.

1. **Ticket 1: "The BGP session to r2 went down after the CoPP review, and stays down."**
   Plant it: in `COPP-ROUTING`, remove `permit tcp any eq bgp any`, then
   `clear ip bgp 172.16.0.2`. *Expected cause:* r1 opens the session, so r2's segments come
   from port 179 to a high port on r1. They no longer match `CM-ROUTING`, fall into
   `CM-UNWANTED` (all other TCP), and are dropped. `show policy-map control-plane` counts
   drops in `CM-UNWANTED`, and `show ip bgp summary` never reaches established. Put the
   line back and clear the session.
2. **Ticket 2: "The HTTPS management tool times out, while SSH works."** Plant it: in
   `COPP-MGMT`, enter `no permit tcp 10.200.0.64 0.0.0.15 any eq 443`, then
   `permit tcp 10.200.0.64 0.0.0.15 any eq www`. *Expected cause:* HTTPS no longer matches
   `CM-MGMT`, so it falls into `CM-UNWANTED`, and `curl` times out. Put the line back.
3. **Ticket 3: "OSPF still works, but the CoPP report counts it in `class-default`."**
   Plant it: in `COPP-ROUTING`, enter `no permit ospf any any`, then
   `permit ospf any host 172.16.0.1`. *Expected cause:* OSPF hellos go to `224.0.0.5`, not
   to r1's address, so they fall into `class-default`, which polices them but lets this
   little traffic through. The adjacency stays up, and the counters of `class-default`
   rise. `CM-ROUTING` still counts the BGP packets (and, only while an adjacency forms,
   the OSPF packets that r2 sends to `172.16.0.1` itself), so compare the counters of
   `class-default` before and after, and wait for a few hellos. Under a flood of other
   traffic in `class-default`, OSPF would lose its hellos with it. Put the original line
   back.
4. **Ticket 4: "A vendor needs Telnet to r1, and cannot connect, although Telnet is on."**
   Nothing to plant: this is the state of step 4. *Expected cause:* CoPP drops Telnet in
   `CM-UNWANTED`, before the line sees it, and the timeout, not a refusal, is the sign.
   The answer is SSH for the vendor, not a hole in the policy.

**Paper part.** With Block T of Lab 24.1 on r1 as well, which line of this policy breaks
TACACS+ logins, and how would you fix it? *Expected:* `permit tcp any any` in
`COPP-UNWANTED`: the replies of the TACACS+ server come from port 49 to a high port on r1,
and are dropped, so every login waits for the timeout and moves on to RADIUS. Add
`permit tcp host 10.200.0.44 eq tacacs any` to `COPP-MGMT`, or above `CM-UNWANTED` in a
class of its own.

**Evidence.** The policy, `show policy-map control-plane` after each test, the outputs of
`curl`, `snmpget`, and `nc`, and for each ticket the counter that showed its cause. Leave
the community out.

**Return to baseline.** Lab 999.4.

### Lab 24.5 — IPv6 first-hop security on paper

**Goal.** For each of five attacks on an IPv6 access network, name the first-hop security
feature that stops it, where it is attached, and what it needs.

| Objective | Topic |
| --- | --- |
| 3.4 | Describe IPv6 First Hop security features (RA guard, DHCP guard, binding table, ND inspection/snooping, source guard) |

**Uses.** No lab node. A paper lab, with the Design Considerations of this chapter and Lab
13.7, which puts RA guard on sw3.

**Configure.** Nothing. Draw an access switch with one uplink to two routers, R-A and R-B,
which also run a DHCPv6 server, and three host ports: pc1, pc2, and an attacker, pc-x. Work
out, for each attack, the feature that stops it, the ports that it is attached to, and its
role on each port:

1. pc-x sends router advertisements that name itself as the default router.
2. pc-x answers DHCPv6 requests with its own DNS server.
3. pc-x answers the neighbor solicitations for pc1's address with its own MAC address.
4. pc-x sends traffic with pc2's IPv6 address as source.
5. pc-x sends router advertisements in fragments, so that the switch cannot read the
   ICMPv6 header in the first fragment.

**Positive test.** Compare your work with the expected answers:

| Attack | Feature | Attached to | Role |
| --- | --- | --- | --- |
| 1 | RA guard | Host ports (and the uplink, as a router port) | `device-role host` drops RAs; `device-role router` allows them |
| 2 | DHCPv6 guard | Host ports (and the uplink) | `device-role client` drops server messages; `device-role server` allows them |
| 3 | ND inspection, with the binding table | Host ports | Drops an advertisement whose address and MAC do not match the binding |
| 4 | Source guard, with the binding table | Host ports | Drops data from a source address that has no binding on that port |
| 5 | An IPv6 ACL on the host ports with `deny ipv6 any any undetermined-transport` | Host ports | Drops a first fragment whose upper-layer header cannot be read |

Then answer:

- What does the binding table learn from, and which features depend on it? *Expected:*
  from neighbor discovery and DHCPv6 snooping (device tracking); ND inspection and source
  guard depend on it.
- Why does RA guard on the uplink need the router role? *Expected:* the uplink carries the
  real advertisements; with the host role, the switch would drop them, and no host would
  learn its gateway.
- What does a host lose when a feature drops a legitimate message? *Expected:* with RA
  guard, its default router and SLAAC; with DHCPv6 guard, its DHCPv6 address or options;
  with ND inspection or source guard, its traffic until its binding is learned.

**Negative test.** For each mistake, say what breaks:

1. **RA guard with the host role on the uplink.** *Expected:* no host gets an RA, so none
   learns a default router or a SLAAC prefix.
2. **Source guard on a port whose host has a static address that the switch never saw in
   neighbor discovery or DHCPv6.** *Expected:* the binding table has no entry, and the
   host's traffic is dropped until the host sends neighbor discovery messages that create
   one.
3. **DHCPv6 guard with the server role on every port.** *Expected:* it stops nothing:
   pc-x's server messages are allowed.

**Evidence.** Your drawing, your table, your answers, and what you had to correct.

**Return to baseline.** None.

## Lab Verification

Each lab is complete when its positive test passed, each ticket or fault of its negative
test showed the cause written there or a cause that you recorded and explained, its
evidence is in `evidence/<lab>/<date>/` on `admin-201`, and the devices are back at the
baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 24.1: logins through TACACS+, RADIUS, and the local database, and the four
  tickets.
- [ ] Lab 24.2: the standard, extended, and time-based ACLs, and the four tickets.
- [ ] Lab 24.3: the IPv6 filter, uRPF in strict and loose mode, and the five tickets.
- [ ] Lab 24.4: the CoPP policy, and the four tickets.
- [ ] Lab 24.5: the five attacks, the three answers, and the three mistakes.

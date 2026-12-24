# Chapter 19: ENCOR Labs — Security

## Learning Objectives

- Configure and verify device access control on the lines, with local users, privilege
  levels, and login protection.
- Configure and verify authentication and authorization with AAA, with a privilege level
  that the server returns and command authorization.
- Configure and verify ACLs for IPv4 and IPv6, and edit them in place.
- Configure and verify control plane policing.
- Describe how a REST API is secured.
- Describe the components of network security design: threat defense, endpoint security,
  next-generation firewalls, TrustSec, and MACsec.

## Theory and Architecture

Domain 5.0 of the 350-401 ENCOR v1.2 exam topics, *Security*, is 20 percent of the exam. It
has four objectives, two of them with parts, and this chapter has one lab for each
objective or part that a lab can configure, and paper labs for the two that ask for a
description. All labs run on the lab of [Chapter 999](999-ccna-lab-infrastructure.md) and
start from its baseline.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 19.1 | 5.1.a Configure and verify device access control: lines and local user authentication | Configure and troubleshoot |
| 19.2 | 5.1.b Configure and verify device access control: authentication and authorization using AAA | Configure and troubleshoot |
| 19.3 | 5.2.a Configure and verify infrastructure security features: ACLs | Configure and troubleshoot |
| 19.4 | 5.2.b Configure and verify infrastructure security features: CoPP | Configure and troubleshoot |
| 19.5 | 5.3 Describe REST API security | Observe, and a paper part |
| 19.6 | 5.4 Describe the components of network security design (threat defense, endpoint security, next-generation firewall, TrustSec and MACsec) | Paper |

The kinds are those of Chapter 15. A **configure** lab sets something up, proves it with a
positive test, and breaks it on purpose in a negative test, undoing each fault before the
next. An **observe** lab builds a known state and reads it. A **paper** lab answers from
documentation what the lab cannot run.

### How this chapter uses the CCNA labs

The CCNA labs of Chapter 13 already configure local usernames and AAA with TACACS+ and
RADIUS for logins (Lab 13.1), standard and extended IPv4 ACLs (Lab 13.6), and Layer 2
security on the access switch (Lab 13.7). The labs of this chapter add what ENCOR asks for
beyond them: privilege levels and login protection on the lines, a privilege level that
the RADIUS server returns, command authorization and accounting, editing ACLs by sequence
number, object groups, IPv6 ACLs, CoPP, and the security of the REST API that Lab 18.6
enabled.

### Where the labs run

- **All configure labs run on r1.** Labs 19.1, 19.2, and 19.5 reach r1 from `admin-201` on
  the Admin segment. Labs 19.3 and 19.4 send traffic from pc1, so they also use sw1, sw2,
  sw3, and pc1, and Lab 19.3 uses r2 as a target, which sw2 carries VLAN 99 to. They fit
  on CML-Free with the core topology.
- **The servers are those of Lab 13.1.** `radius-201a` (`10.200.0.42`) and, if you
  installed one in Lab 999.1 step 3, the TACACS+ server on `tacacs-201` (`10.200.0.44`). r1
  reaches them from its uplink, which the policy of Volume CCI accepts from the Admin
  segment, and Lab 999.1 step 3 made `10.200.0.76` a client of both.
- **The paper labs** (19.6, and the paper part of 19.5) need no device.
- **On Packet Tracer,** Lab 19.1 and the IPv4 parts of Lab 19.3 may run; Packet Tracer has
  no link to the shared lab, so Labs 19.2 and 19.5 cannot run as written (use the `aaa1`
  server of Lab 13.1 for what it accepts). It has no CoPP (Chapter 24), so read Lab 19.4
  as a paper lab. Record what Packet Tracer accepts of object groups and IPv6 ACLs.

### Shared prerequisites

- Each lab starts from the baseline of Chapter 999 (Lab 999.3), and its Return to baseline
  step puts the lab back there (Lab 999.4). The baseline has `<ADMIN>` with privilege 15,
  an enable secret, SSH version 2, and `login local` on the vty lines.
- Where a lab names them: Block A and Block B of Chapter 10, and Block G of Chapter 12
  (pc1's IPv6 address).
- Lab 999.2's record of the image: Lab 19.4 needs r1 to accept CoPP (Lab 999.2 step 5),
  and Lab 19.5 needs RESTCONF, as Lab 18.6 did.
- **Keep the console.** Labs 19.1, 19.2, and 19.4 change how r1 accepts logins and
  management traffic. Keep a console session to r1 open in each, so that a mistake cannot
  lock you out.

## Design Considerations

- **Privilege levels.** IOS has levels 0 to 15. Level 1 is user EXEC (`>`), level 15
  privileged EXEC, and levels 2 to 14 are empty until
  `privilege exec level <N> <COMMAND>` moves a command to them. A user at a level runs
  every command at that level and below. The prompt shows `#` at every level above 1, so
  only `show privilege` tells the levels apart.
- **Protect the lines, not only the users.** `access-class` on the vty lines limits who can
  try to log in at all; `transport input ssh` refuses Telnet; `exec-timeout` closes an idle
  session; `login block-for` stops guessing for a time after failed logins.
- **Secrets and passwords.** `secret` stores a one-way hash: type 9 (scrypt), type 8
  (PBKDF2), or type 5 (MD5). `password` stores the text, or, with
  `service password-encryption`, a type 7 string that anyone can reverse. Use `secret`
  with scrypt.
- **AAA has three parts.** Authentication says who you are, authorization what you may do
  (an EXEC session, a privilege level, each command), and accounting records what you did.
  RADIUS returns authorization with the authentication answer, as attributes such as
  `shell:priv-lvl`; TACACS+ asks the server again for each command, so it can authorize and
  account per command.
- **An ACL is read from the top.** The first entry that matches decides, and an implicit
  `deny` ends every ACL. Sequence numbers let you insert and remove entries in place;
  object groups let one entry name many hosts or services. An IPv6 ACL also ends with
  implicit permits for neighbor discovery before its implicit deny, so an explicit
  `deny ipv6 any any` at the end blocks neighbor discovery too.
- **CoPP protects the CPU.** Traffic to the router itself (routing protocols, management,
  ICMP to its addresses) goes to its control plane. A policy on `control-plane` classifies
  it and polices each class, so a flood of one kind cannot starve the others. Classify
  management traffic first and generously, so that you never police your own access away.
- **REST APIs are secured in layers.** TLS protects the connection and proves the server
  with a certificate; the client authenticates with a credential (HTTP Basic, a token, or a
  certificate) on every request; the server authorizes each resource; and access lists,
  rate limits, and logs protect the interface itself.
- **Security design is defense in depth.** Threat defense, endpoint security,
  next-generation firewalls, segmentation with TrustSec, and encryption on the wire with
  MACsec each cover what the others cannot.

## Implementation and Automation

Each lab lists its commands in the order to enter them, with the addresses of Chapter 999
and IOL interface names; translate them with the interface map of Lab 999.2. This chapter
adds no address and no VLAN outside the address plan; Lab 19.3 gives r1's `e0/2.10` the
IPv6 address `fd00:db8:3:10::1/64` of VLAN 10. It adds two local users on r1, `oper` and
`legacy`, and one RADIUS user, `<LAB-OPER>`; their passwords are placeholders
(`<OPER-PASSWORD>`, `<LEGACY-PASSWORD>`), as in every chapter of this book.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| SSH closes at once, before the password prompt | The vty `access-class` denies the source, or the lines are in quiet mode after failed logins | `show access-lists`, `show login`, the log |
| A user is at level 1 where a higher level was expected | No privilege level from the server, or exec authorization is not on the line | `show privilege`, `show running-config \| section aaa` |
| A command says `% Authorization failed` | Command authorization is on and the server or the local level does not permit it | `show aaa servers`, the TACACS+ server's log |
| An ACL entry never counts a match | An entry above it matches first, or the ACL is on the wrong interface or direction | `show ip access-lists`, `show ip interface <IF>` |
| IPv6 neighbors fail after an IPv6 ACL is applied | An explicit `deny ipv6 any any` removed the implicit neighbor discovery permits | `show ipv6 access-list`, `show ipv6 neighbors` |
| Pings to the router drop under load but pass to other hosts | CoPP polices ICMP to the control plane | `show policy-map control-plane` |
| A RESTCONF client says the certificate is not trusted | The router's certificate is self-signed and the client does not trust it | `openssl s_client`, `show crypto pki certificates` |

## Security and Best Practices

- Give each person an account, at the lowest level that does the job, and use AAA so that
  accounts live on one server and every command is logged.
- Limit the vty lines with an ACL to the management networks, and allow SSH only.
- Keep a local account for the case where every AAA server is unreachable, with a strong
  secret, and protect the console as carefully as the network.
- Never use `password` or type 7; use `secret` with scrypt.
- Apply CoPP on every router, and test it before production with the traffic it must let
  through.
- Use a certificate that clients can verify for every management API, and never disable
  verification outside a lab.

## References and Knowledge Checks

**References:**

- Cisco, [350-401 ENCOR v1.2 exam
  topics](https://learningnetwork.cisco.com/s/encor-exam-topics).
- [Chapter 07](07-cisco-identity-access-control-and-segmentation.md) for AAA, TrustSec, and
  MACsec, [Chapter 08](08-ios-xe-programmability-and-network-automation.md) for the APIs,
  and [Chapter 01](01-cisco-enterprise-architecture-and-ios-xe-foundations.md) for the
  planes of IOS XE.
- Chapter 13, the CCNA labs that this chapter builds on, and
  [Chapter 999](999-ccna-lab-infrastructure.md), the lab.

**Knowledge checks:**

1. Which commands can a user at privilege level 5 run, and how do you add one?
2. What does `access-class` on the vty lines do that a user's password cannot?
3. What does `login block-for 60 attempts 3 within 30` do, and how do you see its state?
4. Why is type 7 not a protection, and what should you use instead?
5. Name the three parts of AAA, and say what each does.
6. How does a RADIUS server give a user privilege level 15?
7. Why can TACACS+ authorize each command and RADIUS cannot?
8. What happens to a packet that no entry of an ACL matches?
9. How do you insert an entry between two entries of a named ACL, and renumber the ACL?
10. What does an IPv6 ACL permit by default that an IPv4 ACL does not, and how can an
    explicit deny break it?
11. Which traffic does CoPP act on, and which traffic does it never see?
12. What do `conform-action` and `exceed-action` of a policer decide?
13. Why does HTTP Basic authentication need TLS?
14. How does a client of the Catalyst Center API authenticate after its first request?
15. What does TrustSec use in place of IP addresses to apply policy, and where is the tag
    carried?
16. What does MACsec protect, and between which devices?

## Hands-On Lab

### Lab 19.1 — Lines, local users, and privilege levels

**Goal.** Control who can reach r1's lines and what each local user can do there, and see
each protection refuse a login.

| Objective | Topic |
| --- | --- |
| 5.1.a | Configure and verify device access control: lines and local user authentication |

**Uses.** r1 and `admin-201`, from the baseline, and r1's console, which stays open.

**Configure.** On r1:

1. A minimum length for new secrets and passwords, and a user at level 5 with one command
   moved to its level:

   ```text
   security passwords min-length 10
   username oper privilege 5 algorithm-type scrypt secret <OPER-PASSWORD>
   privilege exec level 5 clear counters
   ```

   From here on, r1 refuses a new secret or password shorter than 10 characters, so choose
   `<OPER-PASSWORD>`, and `<LEGACY-PASSWORD>` of fault 4, with at least 10.

2. Limit the vty lines to `admin-201` and the management VLAN, close idle sessions, and
   stop password guessing:

   ```text
   ip access-list standard VTY-MGMT
    10 permit host 10.200.0.74
    20 permit 172.16.99.0 0.0.0.255
    30 deny any log
   line vty 0 15
    access-class VTY-MGMT in
    exec-timeout 10 0
   line con 0
    exec-timeout 10 0
   login block-for 60 attempts 3 within 30
   login on-failure log
   ```

3. Read `show running-config | section username|line|login`, `show privilege`, and
   `show login`.

**Positive test.**

- From `admin-201`, `ssh oper@10.200.0.76`: the prompt is `r1#`, as at every level above
  1, and `show privilege` says level 5. `clear counters` runs (confirm it).
  `configure terminal` is refused, because it is a level 15 command.
- From `admin-201`, `ssh <ADMIN>@10.200.0.76` works as before. `show access-lists VTY-MGMT`
  counts the permits.

**Negative test.** Undo each fault before the next.

1. **A source that the lines do not allow.** From the console, in `VTY-MGMT`, enter
   `no 10` and `10 permit host 10.200.0.73`. Use the sequence number: an entry added
   without one goes after `deny any log` and never matches. SSH from `admin-201` closes
   before the password prompt, and the log of r1 shows the deny (`%SEC-6-IPACCESSLOGS`).
   Put `10.200.0.74` back the same way, as entry 10.
2. **Password guessing.** From `admin-201`, log in as `oper` with a wrong password three
   times within 30 seconds. r1 logs `%SEC_LOGIN-1-QUIET_MODE_ON`, and for 60 seconds it
   refuses every vty login, even with the right password; `show login` on the console
   shows the quiet period and the time left. After it ends, the log shows
   `%SEC_LOGIN-5-QUIET_MODE_OFF`. Each failed login also logs `%SEC_LOGIN-4-LOGIN_FAILED`.
3. **A short secret.** `username short algorithm-type scrypt secret abc123` is refused
   because of the minimum length. Record the message.
4. **A reversible password.** Enter `username legacy password <LEGACY-PASSWORD>` and
   `service password-encryption`, then read `show running-config | include username`: the
   line of `legacy` shows `password 7` and a string, which any type 7 tool turns back into
   the password, while `oper` shows `secret 9`. Remove `legacy` and
   `service password-encryption`.

**Evidence.** The configuration, the outputs of the positive test, and for each fault the
message or log line that showed it.

**Return to baseline.** Lab 999.4.

### Lab 19.2 — AAA: privilege from the server, and command authorization

**Goal.** Let the RADIUS server set a user's privilege level, authorize and account each
command with TACACS+ where a server is available, and see the fallback to local accounts.

| Objective | Topic |
| --- | --- |
| 5.1.b | Configure and verify device access control: authentication and authorization using AAA |

**Uses.** r1, `admin-201`, `radius-201a`, and, if you have one, the TACACS+ server on
`tacacs-201`, from the baseline, and r1's console, which stays open.

**Configure.**

1. **A RADIUS user with a level.** On `svc-201a`, as root, add a user to the FreeRADIUS
   users file (`/etc/freeradius/3.0/mods-config/files/authorize`), at the top:

   ```text
   <LAB-OPER> Cleartext-Password := "<OPER-PASSWORD>"
           Cisco-AVPair = "shell:priv-lvl=5"
   ```

   Check it with `freeradius -C` and restart `freeradius`.
2. **RADIUS login and exec authorization on r1.** From the console. After
   `aaa new-model`, the `default` list makes the console ask for a username, as in Lab
   18.6: log in there as `<ADMIN>`.

   ```text
   aaa new-model
   radius server RADIUS-201A
    address ipv4 10.200.0.42 auth-port 1812 acct-port 1813
    key <SECRET>
   aaa group server radius RAD-GRP
    server name RADIUS-201A
    ip radius source-interface Ethernet0/0
   aaa authentication login default local
   aaa authentication login VTY group RAD-GRP local
   aaa authorization exec VTY group RAD-GRP local
   aaa accounting exec VTY start-stop group RAD-GRP
   privilege exec level 5 clear counters
   line vty 0 15
    login authentication VTY
    authorization exec VTY
    accounting exec VTY
   ```

3. **TACACS+ command authorization and accounting**, if your TACACS+ server runs (Lab 13.1
   step 2). On the server, permit `<LAB-ADMIN>` every `show` command and deny `configure`;
   how depends on the server that you installed, so record what you set. On r1, enter only
   `tacacs server TACACS-201` and `aaa group server tacacs+ TAC-GRP` from Lab 13.1 step 2,
   with their lines (its login, exec, and accounting lists would replace those of step 2
   here), then:

   ```text
   aaa authorization commands 15 CMD group TAC-GRP local
   aaa accounting commands 15 CMD start-stop group TAC-GRP
   line vty 0 15
    authorization commands 15 CMD
    accounting commands 15 CMD
   ```

   Without a TACACS+ server, record step 3 as not run.

**Positive test.**

- On r1, `test aaa group RAD-GRP <LAB-OPER> <OPER-PASSWORD> new-code` reports the user
  authenticated, and lists the attribute `priv-lvl` of 5.
- From `admin-201`, `ssh <LAB-OPER>@10.200.0.76`: `show privilege` says level 5, with no
  local user of that name on r1, and `clear counters` runs. `ssh <LAB-ADMIN>@10.200.0.76`
  gives level 15 if your users-file entry for it has `shell:priv-lvl=15`, else 1; record
  which.
- `show aaa sessions` on r1 lists the open sessions, and `show aaa servers` counts the
  authentication and accounting requests. The FreeRADIUS log on `svc-201a` shows the
  accepts if `auth = yes` is set in `radiusd.conf` (it is off by default); else capture UDP
  1812 and 1813 there.
- With step 3: in a session of `<LAB-ADMIN>` at level 15 (enter `enable` first if the
  session is at level 1, because `commands 15` covers only level 15 commands),
  `show ip interface brief` runs, and `configure terminal` returns
  `% Authorization failed`. The server's accounting log lists each command with the user
  and the time.

**Negative test.** Undo each fault before the next.

1. **No exec authorization.** Under `line vty 0 15`, `no authorization exec VTY`. Log in as
   `<LAB-OPER>` again: the login works, but `show privilege` says 1, because r1 no longer
   asks for the level. Put it back.
2. **The server is down.** Under `radius server RADIUS-201A`,
   `address ipv4 192.0.2.42 auth-port 1812 acct-port 1813`, an address that nothing
   answers. After the timeout, `<LAB-OPER>` fails (r1 has no such local user), and
   `<ADMIN>` succeeds through the `local` fallback. Put `10.200.0.42` back.
3. **The server rejects.** Log in as `<LAB-OPER>` with a wrong password: the server sends a
   reject, and r1 does not try `local`. Compare with fault 2 in the log.
4. **Command authorization without a fallback** (with step 3). Change the list to
   `aaa authorization commands 15 CMD group TAC-GRP` (no `local`), and point the TACACS+
   server at `192.0.2.44` as Lab 13.1 fault 2 does. In the open SSH session, every level
   15 command now fails; the console, which the list does not cover, still works. Put both
   back.

**Evidence.** The users file entry (without its password), the configuration of r1, the
`test aaa` output, `show privilege` for each user, the server logs, and the results of the
faults.

**Return to baseline.** On `svc-201a`, remove the entry of `<LAB-OPER>` from the users file,
check it with `freeradius -C`, and restart `freeradius`; on the TACACS+ server, remove what
step 3 set. Then Lab 999.4.

### Lab 19.3 — ACLs: editing, object groups, and IPv6

**Goal.** Build an inbound ACL for VLAN 10 on r1, change it in place by sequence number,
rewrite it with object groups, and filter IPv6 with the implicit rules of an IPv6 ACL in
mind.

| Objective | Topic |
| --- | --- |
| 5.2.a | Configure and verify infrastructure security features: ACLs |

**Uses.** r1, r2, sw1, sw2, sw3, and pc1, from the baseline, with Block A, Block B, and
Block G. r2 answers pings at `172.16.99.2`; sw2 carries VLAN 99 to it.

**Configure.**

1. On r1, Block A; on pc1, Block B and the pc1 part of Block G (only its address line; the
   default route of Block G points at sw1, which this lab does not use). On r1, give VLAN
   10 its IPv6 address:

   ```text
   interface Ethernet0/2.10
    ipv6 address fd00:db8:3:10::1/64
    ipv6 nd ra suppress all
   ```

   r1 routes IPv6 from the baseline, so without the last line it would send router
   advertisements on VLAN 10, and pc1 could add an address of its own from them and ping
   from it, which the ACL below does not permit.

2. An IPv4 ACL for what pc1 may send, with gaps between the sequence numbers:

   ```text
   ip access-list extended PC1-IN
    10 permit icmp host 172.16.10.100 any echo
    20 permit tcp host 172.16.10.100 host 172.16.10.1 eq 22
    30 deny ip any any log
   interface Ethernet0/2.10
    ip access-group PC1-IN in
   ```

3. An IPv6 ACL that permits pc1's echo requests only:

   ```text
   ipv6 access-list PC1-IN6
    permit icmp host fd00:db8:3:10::100 any echo-request
   interface Ethernet0/2.10
    ipv6 traffic-filter PC1-IN6 in
   ```

**Positive test.**

- From pc1: `ping -c 3 172.16.99.2` and `ping -c 3 172.16.10.1` succeed;
  `ssh <ADMIN>@172.16.10.1` reaches the password prompt (cancel it);
  `nc -zv 172.16.99.2 22`, or `ssh <ADMIN>@172.16.99.2`, fails, and r1 logs the deny of
  entry 30.
- `show ip access-lists PC1-IN` counts the matches of each entry.
- From pc1: `ping -6 -c 3 fd00:db8:3:10::1` succeeds: the echo requests match the permit,
  and pc1's neighbor solicitations and advertisements pass through the implicit permits of
  the IPv6 ACL. `ssh -6 <ADMIN>@fd00:db8:3:10::1` fails. `show ipv6 access-list PC1-IN6`
  counts the matches.
- **Editing in place.** Insert an entry between 10 and 20, then renumber:

  ```text
  ip access-list extended PC1-IN
   15 permit udp host 172.16.10.100 any eq domain
  ip access-list resequence PC1-IN 100 10
  ```

  `show ip access-lists PC1-IN` lists the entries as 100, 110, 120, and 130, in the same
  order, with their counters.
- **Object groups.** Write the same policy with groups, then swap the ACL on the interface:

  ```text
  object-group network OG-PC1
   host 172.16.10.100
  object-group network OG-R1
   host 172.16.10.1
  ip access-list extended PC1-IN-OG
   10 permit icmp object-group OG-PC1 any echo
   20 permit tcp object-group OG-PC1 object-group OG-R1 eq 22
   30 deny ip any any log
  interface Ethernet0/2.10
   ip access-group PC1-IN-OG in
  ```

  Repeat the IPv4 tests: the results are the same. Add `host 172.16.10.101` to `OG-PC1`,
  and read `show object-group`: a host added to the group is covered by every entry that
  names it, without a change to the ACL. If the image rejects object groups in an ACL,
  record it and go on with `PC1-IN`.

**Negative test.** Undo each fault before the next. Use `PC1-IN` on the interface.

1. **Order matters.** Add `95 deny icmp host 172.16.10.100 host 172.16.99.2` to `PC1-IN`,
   which the resequence numbered from 100. pc1's ping to `172.16.99.2` now fails, and its
   ping to `172.16.10.1` still works: entry 95 matches first. Remove it.
2. **An explicit deny ends IPv6 neighbor discovery.** Add `deny ipv6 any any log` at the
   end of `PC1-IN6`. On pc1, `ip -6 neigh flush dev <IF>`, and on r1,
   `clear ipv6 neighbors`; then `ping -6 -c 3 fd00:db8:3:10::1`: it fails, because pc1's
   neighbor solicitations and advertisements are now denied before the implicit permits
   are reached, so neither side can resolve the other. Read
   `show ipv6 neighbors` on r1 and the log. Remove the entry; the ping works again.
3. **The wrong direction.** Move `PC1-IN` to `out` on `Ethernet0/2.10`. pc1's traffic is no
   longer filtered on the way in, and the counters of `PC1-IN` stay at zero for pc1's
   pings. The ping to r2 fails, because r2's replies leave on this interface and match
   entry 30; the ping to `172.16.10.1` still works, because an outbound ACL does not filter
   packets that r1 sends itself. Record what pc1 sees, and put it back to `in`.

**Evidence.** The ACLs, the counters after each test, the log lines of the denies, and the
results of the faults.

**Return to baseline.** Lab 999.4.

### Lab 19.4 — Control plane policing

**Goal.** Police ICMP to r1's control plane while management traffic passes untouched, and
read the counters of each class.

| Objective | Topic |
| --- | --- |
| 5.2.b | Configure and verify infrastructure security features: CoPP |

**Uses.** r1, sw1, sw2, sw3, pc1, and `admin-201`, from the baseline, with Block A and Block
B, and r1's console, which stays open. r1 needs CoPP (Lab 999.2 step 5).

**Configure.**

1. On r1, Block A; on pc1, Block B.
2. On r1, a class for management traffic, which is never policed, and a class for ICMP to
   the router, policed to 8000 bits per second:

   ```text
   ip access-list extended COPP-MGMT
    permit tcp 10.200.0.64 0.0.0.15 any eq 22
    permit tcp 172.16.99.0 0.0.0.255 any eq 22
   ip access-list extended COPP-ICMP
    permit icmp any any
   class-map match-all CM-MGMT
    match access-group name COPP-MGMT
   class-map match-all CM-ICMP
    match access-group name COPP-ICMP
   policy-map PM-COPP
    class CM-MGMT
    class CM-ICMP
     police 8000 conform-action transmit exceed-action drop
   control-plane
    service-policy input PM-COPP
   ```

   The classes are matched in order, so SSH is classified before anything else. Traffic
   that matches no class falls into `class-default`, which has no policer here.

**Positive test.**

- From pc1, `ping -c 5 172.16.10.1`: every reply arrives. `show policy-map control-plane`
  counts the packets of `CM-ICMP` as conformed.
- From pc1, as root, `ping -c 200 -i 0.02 -s 1000 172.16.10.1`, about 400 kilobits per
  second. Many replies are lost; `show policy-map control-plane` counts the exceeded and
  dropped packets of `CM-ICMP`.
- During the flood, SSH from `admin-201` to `10.200.0.76` stays responsive, and its packets
  count in `CM-MGMT`.
- From pc1, during a second flood, `ping -c 5 172.16.99.2`: the pings that r1 forwards to
  r2 are not policed, because transit traffic does not reach the control plane.

**Negative test.** Undo each fault before the next.

1. **Police without dropping.** Change the policer to `exceed-action transmit`. Repeat the
   flood: every reply arrives, and the exceeded counter still rises. The policer measures;
   only the action drops.
2. **A class that never matches.** Change `COPP-ICMP` to `permit icmp any host 10.200.0.76`.
   pc1's flood to `172.16.10.1` now falls into `class-default` and is not policed; the
   counters of `CM-ICMP` stay still. Put `permit icmp any any` back.
3. **The order of the classes.** Move `CM-ICMP` above `CM-MGMT` (remove and add the classes
   in that order), and add `permit tcp any any eq 22` to `COPP-ICMP`. SSH now counts in the
   policed class; during a flood from pc1, the SSH session from `admin-201` stalls. Use the
   console to put the policy back as it was, and remove the SSH entry from `COPP-ICMP`.

**Evidence.** The policy, `show policy-map control-plane` after each test, and the results
of the faults.

**Return to baseline.** Lab 999.4.

### Lab 19.5 — REST API security

**Goal.** See what protects a REST API on r1 and what does not, and describe the
mechanisms that the lab cannot show.

| Objective | Topic |
| --- | --- |
| 5.3 | Describe REST API security |

**Uses.** r1 and `admin-201`, from the baseline. r1 needs RESTCONF (Lab 999.2 step 5).

**Configure.** On r1, enter Lab 18.6 step 1 (AAA, the HTTPS server, NETCONF, and
RESTCONF), with the precautions of Lab 18.6 about the console.

**Positive test.** From `admin-201`:

1. **Basic authentication is encoding, not encryption.** Send a request with a made-up
   account, so that no real password appears on the screen, and show the headers:

   ```text
   curl -sk -v -u 'demo:demo' https://10.200.0.76/restconf/data/Cisco-IOS-XE-native:native/hostname 2>&1 | grep -iE 'authorization|^< HTTP'
   ```

   The header is `Authorization: Basic ZGVtbzpkZW1v`. `echo ZGVtbzpkZW1v | base64 -d` gives
   `demo:demo`: anyone who sees the request sees the credential, so it must travel inside
   TLS. The status line, `< HTTP/1.1 401`, is the answer.
2. **The certificate.** Repeat a request of Lab 18.6 with `-sS` in place of `-sk`
   (`-s` alone would hide the error): `curl` refuses with a certificate error and exit code
   60, because
   the certificate of r1 is self-signed and nobody vouches for it. Read it:

   ```text
   openssl s_client -connect 10.200.0.76:443 </dev/null 2>/dev/null | openssl x509 -noout -subject -issuer -dates
   ```

   The subject and the issuer are the same. A client that accepts such a certificate
   without checking it cannot tell r1 from an impostor.
3. **An ACL on the API.** On r1:

   ```text
   ip access-list standard HTTP-MGMT
    permit host 10.200.0.74
   ip http access-class ipv4 HTTP-MGMT
   ```

   The reads of Lab 18.6 still work from `admin-201`. If the image rejects the command,
   record it.
4. **Authorization.** Read the hostname as `oper` of Lab 19.1 (enter the `username oper`
   and `privilege exec level 5` lines of its step 1 first): RESTCONF refuses a user below
   level 15. Record the code.

**Negative test.**

1. **The ACL denies the client.** Change `HTTP-MGMT` to `permit host 10.200.0.73`. The
   requests from `admin-201` fail; record how (a refused connection or an HTTP code). Put
   `10.200.0.74` back.
2. **Plain HTTP.** Enter `ip http server` and send the read to `http://10.200.0.76/...`.
   Cisco documents RESTCONF over HTTPS only, but some releases also answer
   over plain HTTP: record what this image does, and why plain HTTP would expose the
   credential of step 1. Enter `no ip http server`.

**Paper part.** Write a short answer to each, from the Catalyst Center API reference and
RFC 8040:

- How does a client get a token from the Catalyst Center API
  (`POST /dna/system/api/v1/auth/token` with Basic authentication), and in which header does
  it send the token afterward (`X-Auth-Token`)? Why is a token that expires better than a
  password on every request?
- What do OAuth 2.0 scopes add to a token?
- Which TLS versions should a management API accept, and why should it reject the older
  ones?
- What does rate limiting protect against, and where would you log API access?

**Evidence.** The header and its decoding, the certificate fields, the codes of each test
and fault, and the answers of the paper part.

**Return to baseline.** Lab 999.4.

### Lab 19.6 — Network security design on paper

**Goal.** Place the components of a security design on the lab of Chapter 999 and the
shared lab, and say what each would stop.

| Objective | Topic |
| --- | --- |
| 5.4 | Describe the components of network security design (threat defense, endpoint security, next-generation firewall, TrustSec and MACsec) |

**Uses.** No device. The topology of Chapter 999, Cisco's design guides for the components,
and [Chapter 07](07-cisco-identity-access-control-and-segmentation.md).

**Configure.** For each component, write down from the documentation what it is, where it
sits, and what it needs from the network:

- **Threat defense:** intrusion prevention, malware defense, and the sharing of threat
  intelligence between products, and how detection leads to containment.
- **Endpoint security:** protection on the host (antimalware, EDR), posture checks before
  access, and how 802.1X or MAB ties the endpoint to its port (Volume CCI tests them).
- **Next-generation firewall:** application identification, user identity, intrusion
  prevention, and URL filtering, beyond the ports and addresses of an ACL.
- **TrustSec:** security group tags (SGTs) assigned at login, carried inline in the frame
  or exchanged with SXP, and enforced with SGACLs between groups instead of addresses.
- **MACsec:** IEEE 802.1AE encryption of each frame between two directly connected devices,
  host to switch or switch to switch, keyed with MKA.

**Positive test.** On a copy of the topology of Chapter 999, mark where each component
would go: for example a next-generation firewall in place of `gw-201`, MACsec on the
trunks between sw1, sw2, and sw3, SGTs for the VLANs of users, voice, and servers, and
endpoint security on pc1 and pc2. For each, name one attack from the labs of this book
that it would stop or reveal, such as a trunk that DTP forms on an access port (Lab 17.1)
or the guessing of Lab 19.1.

**Negative test.** For each component, name one thing it cannot do alone (for example,
MACsec does not stop a compromised endpoint, and an ACL does not see the application), and
the component that covers it.

**Evidence.** The marked topology and the table of components, attacks, and gaps.

**Return to baseline.** Nothing to undo.

## Lab Verification

Each lab is complete when its positive test passed, each fault of its negative test showed
the result written there or a result that you recorded and explained, its evidence is in
`evidence/<lab>/<date>/` on `admin-201`, and the devices and servers are back at the
baseline.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

- [ ] Lab 19.1: a level 5 user, the vty ACL, and login blocking, each proven.
- [ ] Lab 19.2: a privilege level from RADIUS, and command authorization with TACACS+ or a
  record that it was not run.
- [ ] Lab 19.3: an IPv4 ACL edited in place, the same policy with object groups, and an IPv6
  ACL with its implicit rules.
- [ ] Lab 19.4: CoPP that drops an ICMP flood and leaves management traffic alone.
- [ ] Lab 19.5: Basic authentication, the certificate, an ACL on the API, the level 5
  user refused, and the paper part.
- [ ] Lab 19.6: the design on the topology, with attacks and gaps.

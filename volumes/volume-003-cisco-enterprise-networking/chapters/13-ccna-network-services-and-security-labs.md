# Chapter 13: CCNA Labs — Network Services and Security

## Learning Objectives

- Configure local usernames, and make a router and a switch AAA clients of TACACS+ and
  RADIUS servers for management logins.
- Copy configurations and software files to and from a device with SFTP and SCP, and check
  them with a hash.
- Configure PAT and static NAT on an IOS XE router, and read its translations.
- Diagnose name resolution faults in A, AAAA, CNAME, MX, NS, and PTR records.
- Describe site-to-site and remote access IPsec VPNs, their protocols, and tunnel and
  transport modes, from a tunnel you build and capture.
- Configure standard, extended, numbered, and named IPv4 ACLs, and place them.
- Configure DHCP snooping, dynamic ARP inspection, storm control, RA guard, and port
  security on an access switch.

## Theory and Architecture

Domain 4.0 of the CCNA 200-301 v2.0 exam topics, *Network Services and Security*, is 20
percent of the exam. It has seven objectives, and this chapter has one lab for each. All
labs run on the CCNA lab of [Chapter 999](999-ccna-lab-infrastructure.md). Some start from
its baseline; the others start from the routed state that
[Chapter 12](12-ccna-ip-routing-labs.md) builds (Block H, below). Each Uses line says which.

### Objectives and labs

| Lab | Objective | Kind |
| --- | --- | --- |
| 13.1 | 4.1 Configure network devices with local usernames and as an AAA client (TACACS+ and RADIUS) for management | Configure and troubleshoot |
| 13.2 | 4.2 Manage device configuration and software files using secure file transfer operations with SFTP/SCP | Configure and troubleshoot |
| 13.3 | 4.3 Configure NAT/PAT on IOS XE routers | Configure and troubleshoot |
| 13.4 | 4.4 Diagnose issues with DNS records (A, AAAA, CNAME, MX, NS, and PTR) to support host, web application, and mail server access by name | Configure, then diagnose |
| 13.5 | 4.5 Describe IPsec remote access and site-to-site VPNs (protocols and transport modes) | Observe and compare, with a paper part for remote access |
| 13.6 | 4.6 Configure IPv4 access control lists (standard, extended, numbered, and named ACLs) | Configure and troubleshoot |
| 13.7 | 4.7 Configure Layer 2 security features: 4.7.a DHCP snooping; 4.7.b Dynamic ARP inspection; 4.7.c Storm control; 4.7.d RA guard; 4.7.e Port security | Configure and troubleshoot |

The kinds are those of [Chapter 10](10-ccna-network-infrastructure-and-connectivity-labs.md):
a **configure** lab proves its work with a positive test and breaks it on purpose in a
negative test, undoing each fault before the next. An **observe** lab for an objective that
asks you to describe builds a known state, has you predict what you will see, and then
compares.

### What these labs add to the lab

Chapter 999 plans the services that this chapter configures:

- **AAA and file transfer** use the reused servers of Volume CCI: `tacacs-201`
  (`10.200.0.44`), `radius-201a` (`10.200.0.42`), and `files-201` (`10.200.0.51`), which
  Lab 999.1 prepared for the CCNA lab. r1 reaches them from its uplink, `10.200.0.76`, and
  sw1 from its VLAN 99 address, `172.16.99.11`; both are clients there.
- **PAT on r1** translates the user VLANs 10, 20, and 30 to `10.200.0.76`, and leaves the
  management VLAN 99 untranslated, as Chapter 999 says.
- **DNS** extends the zone `ccna.lab` on srv3 (`172.16.30.10`) that the baseline serves.
- **The access switch sw3** gets the Layer 2 protections on its edge ports, `e0/2` (pc1)
  and `e0/3` (pc2), which Chapters 10 and 11 left for this chapter.

### Shared prerequisites

- The baseline of Chapter 999 (Lab 999.3), and Chapter 999's interface map for images other
  than IOL.
- For Labs 13.1, 13.2, and 13.3, the shared lab prepared by Lab 999.1: the routes to
  `172.16.0.0/16` on `gw-201` and `admin-201`, and the CCNA lab as a client of the reused
  servers. Packet Tracer cannot reach the shared lab: see each lab's Packet Tracer note.
- For Labs 13.3, 13.4, 13.6, and 13.7, Block H, and Lab 999.2's record of what the switch
  image does. If the switch image does not route, Block H cannot be built on that platform:
  use Chapter 11's fallback (r1 subinterfaces as the gateways) and record it.
- A shell with root rights on the Linux nodes, as in Chapter 10.
- On CML-Free, the core topology without the east-west variant: Block H uses r2.

## Design Considerations

- **Two starting states.** Labs 13.1, 13.2, and 13.5 need no routing and start from the
  baseline. Labs 13.3, 13.4, 13.6, and 13.7 need hosts that reach each other and the shared
  lab through their gateways, so they start from Block H, the end state of Chapter 12. In
  the baseline the user VLANs have no gateway at all, and srv3's route to the lab points at
  `172.16.30.1`, which nothing answers until Block H adds VRRP.
- **Keep a way in before AAA.** Lab 13.1 turns on `aaa new-model`. Enter it from the
  console, keep that session open, and make the console use the local database, so that a
  wrong server setting does not lock you out.
- **Upstream already routes back.** Lab 999.1 gave `gw-201` and `admin-201` a route to
  `172.16.0.0/16` through r1. So pc1 reaches `admin-201` with or without NAT, and Lab 13.3
  proves PAT by the source address that `admin-201` sees, not by whether a ping works.
- **Where traffic enters r1.** In Block H, sw1, sw2, and r2 send their default traffic to
  r1 over VLAN 99 (`172.16.99.1`), because their static default route (distance 1) beats
  the OSPF default (110). So r1's NAT inside interfaces include `Ethernet0/2.99`, though
  VLAN 99 itself is not translated.
- **srv3 has its own way out.** srv3's default route is its NAT link, so srv3 never uses
  r1's PAT. Lab 13.3 gives it a route to the Admin segment through `172.16.30.1` for its
  static NAT test only.
- **ACLs inbound.** Chapter 999 records an IOL issue: ARP can fail across an IOL-to-IOL
  link with an outbound ACL. Lab 13.6 applies its ACLs inbound.
- **Layer 2 security on an emulator.** Chapter 999 warns that storm control and RA guard may
  be accepted without taking effect on a virtual switch. Lab 13.7 tests the effect, by
  counters and by what the hosts receive, and records the result.
- **IPsec on an emulator.** Whether the router image has the crypto commands was not
  checked. Lab 13.5 asks you to record it; without them, its configuration part becomes a
  paper part.

## Implementation and Automation

Commands are in the order to enter them, with the addresses of Chapter 999 and IOL
interface names. The placeholders are those of Chapter 999, and `<IF>` is a Linux node's
interface, as in Chapter 11. This chapter adds:

- `<LAB_PASSWORD>`, the password of `<LAB_ADMIN>` on `radius-201a` and `tacacs-201`
  (Lab 999.1).
- `<HELP_PASSWORD>`, a second password you generate for a local user with low privilege.
- `<DIR>`, the folder for configurations and images that Lab 999.1 made for the account
  `ccna` on `files-201`.
- `<PSK>`, a pre-shared key you generate for the IPsec tunnel of Lab 13.5.
- `<PC1_MAC>`, pc1's MAC address in the IOS form `aaaa.bbbb.cccc`, read with `ip link` on
  pc1 or `show mac address-table interface Ethernet0/2` on sw3.

**Block H, the routed state of Chapter 12.** From the baseline:

1. Lab 11.1 steps 2 to 4: `Port-channel1`, routing on sw1 and sw2 with their default
   route, the SVIs, and Blocks C and D on pc1 and pc2.
2. Chapter 12's Block E and Block F: the routed core and OSPF.
3. Lab 12.4 Configure steps 1 to 5: HSRP for VLANs 10 and 20, VRRP for VLAN 30, tracking, pc1
   on Block C with `172.16.10.1` as gateway, and pc2 on DHCP from r2 through the relay. On
   Packet Tracer, use the changes that Lab 12.4 gives for it.

Check: `show ip ospf neighbor` on r1 lists r2 twice, sw1, and sw2, all `FULL`; `show
standby brief` on sw1 shows group 10 `Active`; pc1 pings `172.16.255.1`; pc2 has a lease
from `172.16.20.100` to `172.16.20.199` and pings `172.16.255.1`; srv3 pings
`172.16.255.1`.

## Validation and Troubleshooting

| Symptom | Likely cause | Check |
| --- | --- | --- |
| A server user cannot log in, and the local user cannot either | The server answers and rejects the local user: `local` is used only when no server answers | `show tacacs`, `show aaa servers`, the server's log |
| Every AAA login waits several seconds before it works | The server does not answer, and the device falls back to `local` after the timeout | `show aaa servers` (the server's state and timeouts), `ping` the server from the source interface |
| A server logs a bad key or an unknown client | The key differs, or the packets come from an address that is not a client | `show running-config \| section server`, the source interface |
| A server user logs in at `>`, not `#` | The server returns no privilege level, or exec authorization is missing | `show privilege`, the authorization list on the lines |
| `scp` to the device fails at once | No `ip scp server enable`, no exec authorization, or a new OpenSSH client that speaks SFTP | The client's error, `scp -O`, `show running-config \| include scp\|authorization` |
| A copy to `files-201` fails | Wrong user, password, or path, or the account allows SFTP only | The router's error message, the server's log |
| No NAT translations | `ip nat inside` or `outside` missing on an interface, or the ACL does not match the source | `show ip nat statistics`, `show access-lists`, `debug ip nat` briefly |
| A name does not resolve | The client uses another DNS server, the record is missing or misspelled, or a CNAME target lacks its trailing dot | `dig @<SERVER> <NAME>`, `named-checkzone`, the client's `/etc/resolv.conf` |
| A query outside `ccna.lab` is refused | BIND allows recursion only for its local networks | The `status:` line of `dig`, `named.conf.options` |
| An ACL drops more than intended | Line order, a missing `permit` at the end (implicit deny), or a mask written where a wildcard belongs | `show access-lists` (match counters), `show ip interface` |
| A host loses DHCP after snooping is on | The uplink is not trusted, or option 82 is inserted and the relay drops it | `show ip dhcp snooping`, `show ip dhcp snooping statistics` |
| A static host loses its gateway after DAI is on | Its ARP has no binding to match | `show ip arp inspection statistics`, `show ip dhcp snooping binding`, the log |
| A port is `err-disabled` | A port security violation in `shutdown` mode | `show port-security interface`, `show interfaces status err-disabled` |

## Security and Best Practices

- Use TACACS+ for device administration where you need command authorization and
  accounting, and keep a local administrator for when the servers are down. Make the
  console authenticate locally.
- Store local passwords with `secret` (type 9, scrypt, or type 8), never `password`.
- Move configurations and images with SFTP or SCP, not TFTP or FTP, and check every image
  with a hash before you boot it.
- NAT is not a firewall: a route from the outside to the inside addresses, as the shared lab
  has, bypasses it.
- Give a DNS server's recursion only to the clients it serves.
- Put extended ACLs near the source, standard ACLs near the destination, and end every ACL
  with an explicit line you can count.
- Turn on DHCP snooping, DAI, and port security on every access VLAN and edge port, and
  trust only the uplinks.
- Prefer IKEv2 with AES and SHA-2 for IPsec, and avoid IKEv1 aggressive mode.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- [Chapter 999](999-ccna-lab-infrastructure.md), the CCNA lab;
  [Chapter 07](07-cisco-identity-access-control-and-segmentation.md) for AAA design; and
  [Chapter 06](06-cisco-network-services-qos-and-application-delivery.md) for network
  services.

**Knowledge checks:**

1. With `aaa authentication login VTY group TAC-GRP local`, when does the device check its
   local usernames, and when does it not?
2. Compare TACACS+ and RADIUS: transport and port, what each encrypts, and which separates
   authorization from authentication.
3. Why does a new OpenSSH client need `scp -O` to copy files from an IOS SCP server?
4. What is the difference between merging a file into the running configuration and
   `configure replace`?
5. Define inside local, inside global, outside local, and outside global, and give each
   value for pc1's ping to `admin-201` through PAT.
6. Why does `ip nat inside` go on r1's `Ethernet0/2.99` though VLAN 99 is not translated?
7. A CNAME's target is written without a trailing dot. What name does the server look up?
8. Which record type answers `dig -x`, and in which zone does it live?
9. What do ESP and AH protect, and which survives NAT? Which ports does IKE use?
10. How do tunnel mode and transport mode differ in the packet they send?
11. Where do you place a standard ACL and an extended ACL, and why? What ends every ACL?
12. Why does sw3 need `no ip dhcp snooping information option` in this lab, and why does
    DAI need a static binding for pc1?
13. Name the three port security violation modes and what each does.

## Hands-On Lab

### Lab 13.1 — Local usernames and AAA with TACACS+ and RADIUS

**Goal.** Log in to r1 through TACACS+ and to sw1 through RADIUS, keep local usernames as
the fallback and for the console, and find the fault when a login fails.

| Objective | Topic |
| --- | --- |
| 4.1 | Configure network devices with local usernames and as an AAA client (TACACS+ and RADIUS) for management |

**Uses.** r1, sw1, `admin-201`, `tacacs-201`, and `radius-201a`, from the baseline. The
baseline already has a local administrator and SSH on every device.

**TACACS+ and RADIUS.** TACACS+ runs over TCP port 49, encrypts the whole body of each
packet, and keeps authentication, authorization, and accounting separate, so a server can
authorize each command. RADIUS runs over UDP, ports 1812 (authentication) and 1813
(accounting), encrypts only the password, and returns authorization with the
authentication answer. A method list tries its methods in order, and moves to the next
method only when one gives no answer (an *error*); a *reject* from a server ends the login.

**Configure.**

1. **Local usernames.** On r1, read the baseline user and add one with low privilege:

   ```text
   show running-config | include username
   username helpdesk privilege 1 algorithm-type scrypt secret <HELP_PASSWORD>
   ```

   Read the type number after `secret` in each line: 9 is scrypt, 8 PBKDF2, and 5 MD5.
2. **TACACS+ on r1.** From the console, with an SSH session to r1 left open:

   ```text
   aaa new-model
   tacacs server TACACS-201
    address ipv4 10.200.0.44
    key <SECRET>
   aaa group server tacacs+ TAC-GRP
    server name TACACS-201
    ip tacacs source-interface Ethernet0/0
   aaa authentication login default local
   aaa authentication login VTY group TAC-GRP local
   aaa authorization exec VTY group TAC-GRP local
   aaa accounting exec VTY start-stop group TAC-GRP
   line vty 0 15
    login authentication VTY
    authorization exec VTY
    accounting exec VTY
   ```

   The `default` list, which the console uses, is local only. `aaa new-model` replaces the
   baseline's `login local` on the lines with the `VTY` list.
3. **RADIUS on sw1.** From the console:

   ```text
   aaa new-model
   radius server RADIUS-201A
    address ipv4 10.200.0.42 auth-port 1812 acct-port 1813
    key <SECRET>
   aaa group server radius RAD-GRP
    server name RADIUS-201A
    ip radius source-interface Vlan99
   aaa authentication login default local
   aaa authentication login VTY group RAD-GRP local
   aaa authorization exec VTY group RAD-GRP local
   line vty 0 15
    login authentication VTY
    authorization exec VTY
   ```

4. Read the result on each: `show aaa servers`, `show tacacs` (r1), and `show running-config
   | section aaa`.

**Positive test.**

- On r1, `test aaa group TAC-GRP <LAB_ADMIN> <LAB_PASSWORD> new-code` reports that the user
  was authenticated; on sw1, the same with `RAD-GRP`.
- From `admin-201`, `ssh <LAB_ADMIN>@10.200.0.76` and `ssh <LAB_ADMIN>@172.16.99.11`
  succeed. In each session, `show privilege` gives the level the server returned: 15 if it
  sends one (for RADIUS, the Cisco attribute `shell:priv-lvl=15`), else 1. Record which.
- `show tacacs` on r1 counts the session; `show aaa servers` on both shows the server `UP`
  with requests and accepts.
- From the console of r1, log in as `<ADMIN>`: the console uses the local `default` list. The
  prompt is `>`, though the account has level 15, because IOS does not apply exec
  authorization to the console unless you configure `aaa authorization console`. Enter
  `enable` with the enable secret of the baseline.
- Log out of r1's console and log in as `helpdesk`: the prompt is `>`, and `show
  privilege` gives level 1. Only someone who knows the enable secret gets further. Log in as
  `<ADMIN>` again, and enter `enable`.

**Negative test.** Stage each fault, test the login, and undo it before the next:

1. **A local user while the server answers.** From `admin-201`, `ssh <ADMIN>@10.200.0.76`.
   `tacacs-201` does not know `<ADMIN>` (unless your server also has that user), so it
   rejects it, and the router does not try `local`. Read `show tacacs`.
2. **The server does not answer.** On r1, under `tacacs server TACACS-201`, `address ipv4
   192.0.2.44`, an address from the documentation range that nothing answers. Log in as
   `<ADMIN>` again: after the timeout (5 seconds by default), the router falls back to
   `local`, and the login works. `<LAB_ADMIN>` now fails. Put `10.200.0.44` back.
3. **Wrong key.** On sw1, `key` under `radius server RADIUS-201A` with a wrong value. The
   server cannot verify the request and drops it, so sw1 times out and falls back to
   `local`. Log in as `<LAB_ADMIN>` and as `<ADMIN>`, read `show aaa servers` and the
   server's log, and record what each did. Put `<SECRET>` back.
4. **Not a client.** On sw1, add `interface Loopback1` with `ip address 172.16.98.1
   255.255.255.255`, and `ip radius source-interface Loopback1` under `aaa group server
   radius RAD-GRP`. The server receives a request from an address that is not one of its
   clients (Lab 999.1 lets it through gw-201), logs it, and does not answer, so sw1 falls back
   to `local` after the timeout.
   Put `Vlan99` back, and remove `Loopback1`.

**Packet Tracer.** Packet Tracer cannot reach the shared lab. Add a Server, `aaa1`, at
`172.16.99.50/24` with the gateway `172.16.99.1`, on sw1 `e1/1` (`g1/0/6`) as an access port in
VLAN 99 (with the east-west variant, which uses that port for sw4, take a free port). Turn on
its AAA service with r1 and sw1 as clients (`172.16.99.1` and `172.16.99.11`), the key
`<SECRET>`, and `<LAB_ADMIN>` as a user. Packet Tracer lists the older forms, `tacacs-server
host 172.16.99.50 key <SECRET>` and `radius-server host 172.16.99.50 key <SECRET>`, and `aaa
authentication login VTY group tacacs+ local`. It lists no `aaa group server`, no
`source-interface`, and no `test aaa`: leave them out, and r1 uses its VLAN 99 address by
itself. On r1, also leave out `algorithm-type scrypt`. Record what it accepted.

**Evidence.** The configuration of steps 1 to 3, the `test aaa` results, the `show
privilege`, `show tacacs`, and `show aaa servers` outputs, and for each fault what the login
did and the counters that showed why.

**Return to baseline.** Lab 999.4.

### Lab 13.2 — Configuration and software files with SFTP and SCP

**Goal.** Back up a configuration to `files-201` with SFTP, copy files to and from r1 with
SCP, check them with a hash, and restore a configuration.

| Objective | Topic |
| --- | --- |
| 4.2 | Manage device configuration and software files using secure file transfer operations with SFTP/SCP |

**Uses.** r1, `files-201`, and `admin-201`, from the baseline.

**Configure.**

1. Read r1's file systems and files: `show file systems`, `dir`, and the `System image
   file` line of `show version`. IOL keeps its image on the host, so its flash may hold no
   image; a Cat8000v has one in `bootflash:`. Use the file system name that `dir` shows
   (`flash:` below).
2. Save a copy of the configuration on the router, and hash it:

   ```text
   copy running-config flash:r1-backup.cfg
   verify /md5 flash:r1-backup.cfg
   ```

3. **SFTP, router as client.** Copy the file to `files-201`; the router asks for the
   password of `ccna`:

   ```text
   copy flash:r1-backup.cfg sftp://ccna@10.200.0.51/<DIR>/r1-backup.cfg
   ```

   The path is relative to the account's home folder. On `files-201`, `md5sum
   <DIR>/r1-backup.cfg` (from that home folder) gives the same hash as step 2.
4. **SCP, router as server.** On r1:

   ```text
   aaa new-model
   aaa authentication login default local
   aaa authorization exec default local
   ip scp server enable
   ```

   The SCP server needs exec authorization. From `admin-201`, pull the file and push a
   small test file back:

   ```text
   scp -O <ADMIN>@10.200.0.76:flash:r1-backup.cfg .
   md5sum r1-backup.cfg
   echo ccna-scp-test > scp-test.txt
   scp -O scp-test.txt <ADMIN>@10.200.0.76:flash:scp-test.txt
   ```

   `-O` makes OpenSSH 9.0 and later use the SCP protocol; without it, they use SFTP, which
   this server does not speak. On r1, `dir` lists `scp-test.txt`, and `more
   flash:scp-test.txt` shows its line.
5. **SCP, router as client.** Copy the backup back from `files-201`:

   ```text
   copy scp://ccna@10.200.0.51/<DIR>/r1-backup.cfg flash:r1-restore.cfg
   verify /md5 flash:r1-restore.cfg
   ```

   If `files-201` allows the account SFTP only (OpenSSH's `internal-sftp`), this copy fails:
   record it, and use `sftp://` in its place.
6. **A software file.** Copy one file that stands for an image, in both directions, and
   compare hashes: the image itself if `dir` shows one, or else the file of step 4. Read
   how a real upgrade would continue (paper part): copy the image, `verify /md5` against the
   hash Cisco publishes, set `boot system`, save, and reload.

**Positive test.**

- The hashes of `r1-backup.cfg` on r1, on `files-201`, and on `admin-201`, and of
  `r1-restore.cfg`, are all the same.
- **Restore by merge.** On r1, add `interface Loopback99` with `description test`. Then
  `copy flash:r1-backup.cfg running-config`: the merge leaves `Loopback99` in place,
  because the file has no line that removes it.
- **Restore by replace.** `configure replace flash:r1-backup.cfg` and answer its prompt:
  `Loopback99` is gone, and `show archive config differences flash:r1-backup.cfg
  system:running-config` shows no difference other than lines the device writes itself. Some
  releases ask for confirmation, or refuse, when `aaa new-model` is removed: record it if so,
  and take `Loopback99` as the test. The file of step 2 is older than step 4, so the replace
  also removes the AAA lines and `ip scp server enable`; read them in the differences before
  you answer. Afterward, enter the lines of step 4 again, and check that its first `scp` works:
  the negative tests need them.

**Negative test.** Stage each fault, read the error, and undo it before the next:

1. **Wrong password.** Repeat step 3 and give a wrong password: the copy fails with an
   authentication error. Read the server's log.
2. **Wrong path.** Repeat step 3 to `<DIR>-missing/`: the server refuses to open the file.
3. **No exec authorization.** On r1, `no aaa authorization exec default local`, then repeat
   the first `scp` of step 4: it fails. Put the line back.
4. **The SFTP protocol.** Repeat the first `scp` of step 4 without `-O`. Record the error
   (an OpenSSH client older than 9.0 succeeds, because it still uses SCP).

**Packet Tracer.** Its command lists have SCP between IOS devices, and no SFTP, `verify /md5`,
or `configure replace`; its PCs have no `scp`. Do step 1 and the lines of step 4 on r1. Then,
on r2, use `copy scp: flash:` to get the file from `172.16.99.1`, and `copy flash: scp:` to
send one back, as `<ADMIN>`. Compare the files by size. Record the rest as not run there.

**Evidence.** The `dir` and `show version` lines of step 1, every hash, the copy
commands with their output, the merge and replace results, and each fault's error.

**Return to baseline.** Lab 999.4. Delete the files you copied to `files-201` and
`admin-201`.

### Lab 13.3 — PAT and static NAT on r1

**Goal.** Translate the user VLANs to r1's uplink address with PAT, publish srv3's DNS
service on that address with static NAT, and read the translations.

| Objective | Topic |
| --- | --- |
| 4.3 | Configure NAT/PAT on IOS XE routers |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, pc2, srv3, and `admin-201`: Block H.

**Terms.** *Inside local* is a host's own address (pc1, `172.16.10.100`); *inside global*
is the address it gets outside (`10.200.0.76` with a port); *outside global* is the real
address of the far host (`admin-201`, `10.200.0.74`); *outside local* is how the inside
sees that host, the same address here, because only the inside is translated.

**Configure.**

1. Apply Block H.
2. **PAT.** On r1:

   ```text
   ip access-list standard NAT-USERS
    10 permit 172.16.10.0 0.0.0.255
    20 permit 172.16.20.0 0.0.0.255
    30 permit 172.16.30.0 0.0.0.255
   interface Ethernet0/0
    ip nat outside
   interface Ethernet0/1
    ip nat inside
   interface Ethernet0/2.99
    ip nat inside
   interface Ethernet0/2.100
    ip nat inside
   ip nat inside source list NAT-USERS interface Ethernet0/0 overload
   ```

   Traffic from the user VLANs reaches r1 on `Ethernet0/2.99`, where sw1, sw2, and r2 send
   their default traffic, or on `Ethernet0/2.100` and `Ethernet0/1`. The ACL keeps VLAN 99
   untranslated.
3. **Static NAT.** Publish srv3's DNS on UDP port 53 of r1's uplink address:

   ```text
   ip nat inside source static udp 172.16.30.10 53 interface Ethernet0/0 53
   ```

   srv3 answers the Admin segment only by a route through the lab; add it on srv3 for this
   lab: `ip route add 10.200.0.64/28 via 172.16.30.1`.
4. On `admin-201`, start a capture of ICMP and DNS: `tcpdump -n -i <IF> icmp or udp port
   53`, as root, where `<IF>` is its Admin interface. If it has no `tcpdump`, capture r1's
   `e0/0` link with the platform's tool.

**Positive test.**

- From pc1, `ping -c 3 10.200.0.74`, and from pc2 the same. The capture shows requests from
  `10.200.0.76`, not from `172.16.10.100` or the address of pc2.
- On r1, `show ip nat translations` lists each ping as `icmp`, with the inside local
  address, the inside global `10.200.0.76` and an ID in place of a port, and the outside
  addresses. `show ip nat statistics` counts hits and names the inside and outside
  interfaces.
- From sw1, `ping 10.200.0.74 source Vlan99`: the capture shows `172.16.99.11`, which is not
  translated.
- From `admin-201`, `dig @10.200.0.76 srv3.ccna.lab`: srv3 answers `172.16.30.10`, and `show
  ip nat translations` shows the static `udp` entry with `10.200.0.76:53` as inside global.
- `clear ip nat translation *` removes the dynamic entries; the static entry stays.

**Negative test.** Stage each fault, predict, test, and undo it before the next:

1. **A missing inside interface.** On r1, `no ip nat inside` on `Ethernet0/2.99`. pc1's
   ping still succeeds, because `admin-201` routes `172.16.0.0/16` back to r1, but the
   capture shows `172.16.10.100`, and no new translation appears. Put the line back.
2. **The ACL misses a VLAN.** On r1, `ip access-list standard NAT-USERS` and `no 20`. pc2's
   pings leave untranslated; pc1's are still translated. Put line 20 back.
3. **Inside and outside swapped.** On r1, make `Ethernet0/0` inside and `Ethernet0/2.99`
   outside. Predict, then read `show ip nat statistics` and the capture. Put them back.
4. **An outside host starts the session.** From `admin-201`, `ping -c 3 172.16.10.100`
   while PAT is on. Predict whether pc1's replies leave r1 translated, and whether the ping
   succeeds; then read the capture and `show ip nat translations`, and explain the result.
5. **No route back for static NAT.** On srv3, `ip route del 10.200.0.64/28`, then repeat
   the `dig` from `admin-201`: srv3 sends its answer out its NAT link, so the query times
   out. Add the route again.

**Packet Tracer.** Disconnect `adm1` from r1 first, and connect it again after the lab. Make
`Ethernet0/0` (`g0/0/0`) the outside interface on a test network: a Server at `203.0.113.10/24`
on it, and r1 at `203.0.113.1/24`. pc1 pings the Server, and Simulation mode shows the source
before and after r1. Record it. Packet Tracer's NAT may not take the `static udp` form with
`interface`: use `ip nat inside source static udp 172.16.30.10 53 203.0.113.1 53`.

**Evidence.** The NAT configuration, the captures with the translated and untranslated
sources, `show ip nat translations` and `show ip nat statistics` for each test, and for each
fault what changed.

**Return to baseline.** Lab 999.4, which also removes srv3's extra route.

### Lab 13.4 — DNS records for hosts, a web application, and mail

**Goal.** Extend the zone `ccna.lab` with each record type of the objective, reach a host,
a web page, and a mail server by name, and diagnose the faults that break a name.

| Objective | Topic |
| --- | --- |
| 4.4 | Diagnose issues with DNS records (A, AAAA, CNAME, MX, NS, and PTR) to support host, web application, and mail server access by name |

**Uses.** r1, sw1, sw2, sw3, pc1, pc2, and srv3: Block H, and Chapter 12's Block G on pc1.

**Records.** An **A** record maps a name to an IPv4 address and an **AAAA** record to an
IPv6 address. A **CNAME** makes one name an alias of another, and may not share its name
with other records. An **MX** record names a zone's mail server with a preference (lower
wins), and must point at a name with an address, not at an alias. An **NS** record names a
zone's name servers. A **PTR** record maps an address back to a name, in a reverse zone
under `in-addr.arpa`. In a zone file, a name without a trailing dot gets the zone name
appended.

**Configure.**

1. Apply Block H, and Block G on pc1.
2. On srv3, as root, give it an IPv6 address and a route to the lab's IPv6 prefixes:

   ```text
   ip -6 addr add fd00:db8:3:30::10/64 dev <IF>
   ip -6 route add fd00:db8:3::/48 via fd00:db8:3:30::2
   ```

3. On srv3, replace the zone file and add a reverse zone for VLAN 30:

   ```text
   cat > /etc/bind/db.ccna.lab <<'EOF'
   $TTL 300
   @     IN SOA   srv3.ccna.lab. admin.ccna.lab. ( 2 3600 600 86400 300 )
         IN NS    srv3.ccna.lab.
         IN MX    10 mail.ccna.lab.
   srv3  IN A     172.16.30.10
   srv3  IN AAAA  fd00:db8:3:30::10
   r1    IN A     172.16.10.1
   mail  IN A     172.16.30.10
   www   IN CNAME srv3.ccna.lab.
   EOF
   cat >> /etc/bind/named.conf.local <<'EOF'
   zone "30.16.172.in-addr.arpa" { type master; file "/etc/bind/db.172.16.30"; };
   EOF
   cat > /etc/bind/db.172.16.30 <<'EOF'
   $TTL 300
   @     IN SOA   srv3.ccna.lab. admin.ccna.lab. ( 1 3600 600 86400 300 )
         IN NS    srv3.ccna.lab.
   10    IN PTR   srv3.ccna.lab.
   EOF
   named-checkconf
   named-checkzone ccna.lab /etc/bind/db.ccna.lab
   named-checkzone 30.16.172.in-addr.arpa /etc/bind/db.172.16.30
   systemctl reload named
   ```

   The `r1` line is the baseline's record, kept as it is for the diagnosis below.
4. **A web application.** On srv3, serve a page on port 80:

   ```text
   mkdir -p /tmp/www
   echo ccna-web > /tmp/www/index.html
   python3 -m http.server 80 --directory /tmp/www &
   ```

5. **Clients.** On pc1, as root: `printf 'nameserver 172.16.30.10\nsearch ccna.lab\n' >
   /etc/resolv.conf` (with systemd-resolved, `resolvectl dns <IF> 172.16.30.10` and
   `resolvectl domain <IF> ccna.lab`). pc2 has the server and the domain from its DHCP
   lease (Block H). On r1, `ip name-server 172.16.30.10`; `ip domain lookup` is on by
   default, and the baseline set `ip domain name ccna.lab`.

**Positive test.**

- On srv3, each record type answers: `dig @127.0.0.1 srv3.ccna.lab A`, `... AAAA`, `dig
  @127.0.0.1 www.ccna.lab` (the CNAME, then the A record of its target), `dig @127.0.0.1
  ccna.lab MX`, `dig @127.0.0.1 ccna.lab NS`, and `dig @127.0.0.1 -x 172.16.30.10` (the
  PTR, `srv3.ccna.lab.`). Read the `status:` line (`NOERROR`) and the `aa` flag of each.
- **Host by name.** From pc1, `ping -c 3 srv3`, which the search domain completes, and
  `ping -6 -c 3 srv3.ccna.lab` (`ping6` on an older busybox), which uses the AAAA record.
  From pc2, `ping -c 3 srv3.ccna.lab`. On r1, `ping srv3.ccna.lab`, then `show hosts`.
- **Web application by name.** From pc1, `wget -qO- http://www.ccna.lab/` prints
  `ccna-web`.
- **Mail by name.** From pc1, `nslookup -type=mx ccna.lab` (where its `nslookup` takes the
  option), then `nslookup mail.ccna.lab`. No mail server runs in the lab, so the test ends
  at the address a mail client would connect to.

**Negative test.** Stage each fault on srv3, reload (`systemctl reload named`), find it
from the symptom on a client, and undo it before the next:

1. **A record that points at the wrong device.** From pc1, `ping -c 3 r1.ccna.lab`
   succeeds, but on r1, `show ip interface brief` has no `172.16.10.1`: since Block H, that
   address is the HSRP gateway on sw1 and sw2 (`show standby brief`). Correct the record to
   r1's loopback, `172.16.255.1`, raise the serial to 3, reload, and ping again.
2. **A missing trailing dot.** Change the CNAME target to `srv3.ccna.lab` without the dot.
   `named-checkzone` accepts it, but `dig @127.0.0.1 www.ccna.lab` shows the target
   `srv3.ccna.lab.ccna.lab.` with no address, and `wget` on pc1 fails to resolve. Put the
   dot back.
3. **CNAME and other data.** Add `www IN A 172.16.30.10` under the CNAME line.
   `named-checkzone` reports that a CNAME cannot share its name with other data. Run the
   reload anyway, and record whether BIND still answers the zone as before. Remove the
   line.
4. **An MX target without an address.** Remove the `mail` A record. The MX query still
   answers `10 mail.ccna.lab.`, but `nslookup mail.ccna.lab` gets `NXDOMAIN`, so a mail
   client has no address. Put the record back.
5. **A missing PTR.** `dig @127.0.0.1 -x 172.16.30.20` returns `NXDOMAIN` with the SOA of
   the reverse zone: no record for that address. Explain why a log or a traceroute shows
   that address without a name.
6. **The wrong server or no recursion.** On pc1, set `nameserver 172.16.30.11`, an unused
   address of VLAN 30: every name times out. Put `172.16.30.10` back. Then, from pc1,
   `nslookup www.cisco.com`: srv3 refuses (`REFUSED`), because BIND by default recurses
   only for its own networks, and pc1 is on VLAN 10.

**Packet Tracer.** The help of the Server's DNS service names A, CNAME, NS, and SOA records,
and no MX or PTR; try AAAA and record it. Its HTTP service stands in for the web page, and its
EMAIL service for the mail server. Run the parts it supports, and record the rest as not run
there.

**Evidence.** The zone files and `named-checkzone` outputs, each `dig` answer, the pings,
`wget`, and `nslookup` from the clients, `show hosts` on r1, and for each fault the symptom
and the output that showed the cause.

**Return to baseline.** Lab 999.4. If the reset kept srv3's disk, also remove the reverse
zone line from `named.conf.local` and the file `db.172.16.30`, stop the web server, and run
srv3's script of Lab 999.3 again, which writes the baseline zone file.

### Lab 13.5 — IPsec VPNs: site-to-site and remote access

**Goal.** Build a site-to-site IPsec tunnel between r1 and r2, see what ESP hides in a
capture, compare tunnel mode with transport mode, and describe remote access VPNs.

| Objective | Topic |
| --- | --- |
| 4.5 | Describe IPsec remote access and site-to-site VPNs (protocols and transport modes) |

**Uses.** r1 and r2, from the baseline, and the platform's packet capture (Chapter 11,
*Shared prerequisites*).

**Protocols.** IKE (Internet Key Exchange) authenticates the peers and agrees on keys, on
UDP port 500, or 4500 once NAT is detected (NAT traversal). IKEv2 sets up an IKE security
association and then an IPsec one in four messages. ESP (IP protocol 50) encrypts and
authenticates the payload; AH (IP protocol 51) authenticates the whole packet, including the
outer addresses, but does not encrypt, so it breaks when NAT changes an address. In
**tunnel mode** ESP wraps the whole original packet in a new IP header; in **transport
mode** it keeps the original header and protects only the payload, so it is used between
the two endpoints themselves, for example under GRE.

**Configure.**

1. On r1 and r2, enter `crypto ikev2 proposal TEST` in configuration mode and record
   whether the image takes it; leave with `exit` and remove it. If it is rejected, the
   image has no crypto: make steps 2 to 5 a paper part, and read the outputs in Cisco's
   IKEv2 configuration guide.
2. Address the router link, as Lab 10.7 does: `ip address 172.16.0.1 255.255.255.252` on
   r1 `Ethernet0/1`, and `172.16.0.2` on r2. Add a test network behind each router, outside
   the address plan (the tunnel of step 3 takes `172.16.250.0/30`, also outside it):

   ```text
   ! r1
   interface Loopback1
    ip address 172.16.201.1 255.255.255.0
   ! r2
   interface Loopback1
    ip address 172.16.202.1 255.255.255.0
   ```

3. **Site-to-site, tunnel mode.** On r1 (r2 the same with the peer `172.16.0.1`, its own
   tunnel address `172.16.250.2`, and a route to `172.16.201.0/24`):

   ```text
   crypto ikev2 proposal PROP-LAB
    encryption aes-cbc-256
    integrity sha256
    group 14
   crypto ikev2 policy POL-LAB
    proposal PROP-LAB
   crypto ikev2 keyring KR-LAB
    peer r2
     address 172.16.0.2
     pre-shared-key <PSK>
   crypto ikev2 profile PROF-LAB
    match identity remote address 172.16.0.2 255.255.255.255
    authentication remote pre-share
    authentication local pre-share
    keyring local KR-LAB
   crypto ipsec transform-set TS-LAB esp-aes 256 esp-sha256-hmac
    mode tunnel
   crypto ipsec profile IPSEC-LAB
    set transform-set TS-LAB
    set ikev2-profile PROF-LAB
   interface Tunnel0
    ip address 172.16.250.1 255.255.255.252
    tunnel source Ethernet0/1
    tunnel destination 172.16.0.2
    tunnel mode ipsec ipv4
    tunnel protection ipsec profile IPSEC-LAB
   ip route 172.16.202.0 255.255.255.0 Tunnel0
   ```

4. Start a capture on the r1 to r2 link, then `clear crypto session` on r1: the tunnel came up
   as soon as both ends had it, and the capture must see IKE start again. On r1, `ping
   172.16.202.1 source Loopback1 size 110 repeat 20`, then the same with `size 100`, and read:

   ```text
   show crypto ikev2 sa
   show crypto ipsec sa
   show crypto session
   show interfaces Tunnel0
   ```

5. **Transport mode, under GRE.** On r1 and r2, change the transform set to `mode transport`
   and the tunnel to `tunnel mode gre ip`, then `clear crypto session`. Send both pings and
   capture again, and read `show crypto ipsec sa`.

**Positive test.**

- `show crypto ikev2 sa` shows the peer `172.16.0.2` in state `READY` with AES-CBC-256,
  SHA256, and DH group 14. `show crypto ipsec sa` shows the `encaps` and `decaps` counters
  rising with each ping, and `in use settings ={Tunnel, }`.
- The capture of step 4 shows IKE on UDP 500, then only ESP packets between `172.16.0.1`
  and `172.16.0.2`: the test network addresses and the ICMP inside are not visible.
- After step 5, `in use settings ={Transport, }`, and the capture still shows ESP between the
  same endpoints. Compare the length of the same ping in both captures, and explain the
  difference from the headers each mode adds: at 110 bytes, expect IP packets of about 172
  bytes in step 4 and 188 in step 5. With `size 100`, both are 172 bytes, because ESP pads to a
  block of 16 bytes and the 4 bytes of GRE fit in the padding.
- **Remote access (paper part).** Fill in this table from the theory above and Cisco's
  Secure Client documentation, and say which kind the lab built:

  | | Site-to-site | Remote access |
  | --- | --- | --- |
  | Endpoints | Two gateways, for whole networks | A client on one user's computer, and a head-end (router or firewall) |
  | Protocols | IKE and ESP | TLS or DTLS (Cisco Secure Client), or IKEv2 with ESP |
  | Who starts it | Either gateway, when traffic needs it | The user |
  | Users notice it | No | Yes: they start the client and log in |
  | Split tunneling | Not applicable | Sends only company traffic through the tunnel, the rest directly |

**Negative test.** Stage each fault, read the outputs and the log, and undo it before the
next:

1. **Key mismatch.** On r2, change `<PSK>` in `KR-LAB` to another value, then `clear crypto
   session` on r1. The IKE SA does not form, and the ping fails; read the log on both.
2. **Proposal mismatch.** On r2, `group 19` in place of `group 14` in `PROP-LAB`, then
   `clear crypto session` on both routers, because an SA that is up keeps its old group. Record
   what `show crypto ikev2 sa` shows, then put `group 14` back.
3. **Traffic outside the tunnel.** On r1, `ping 172.16.0.2`, the router link. Predict
   whether it is encrypted, then read the capture (plain ICMP) and `show crypto ipsec sa`
   (the counters do not rise): only what is routed into `Tunnel0` is protected.

**Packet Tracer.** Its ISR4331 lists no IKEv2 and no IPsec tunnel interface, but IKEv1 with a
crypto map. If `crypto isakmp policy` is rejected, enter `license boot level securityk9`,
accept the license, save, and reload. Build the tunnel with a crypto map, and read `show crypto
isakmp sa` and `show crypto ipsec sa`. The virtual tunnel interface and transport mode are
paper parts.

**Evidence.** Whether the image has crypto, the configuration, the four outputs of step 4,
the two captures with the ESP packets, the `in use settings` lines, the remote access table,
and for each fault the log and SA state.

**Return to baseline.** Lab 999.4.

### Lab 13.6 — Standard, extended, numbered, and named IPv4 ACLs

**Goal.** Limit SSH to sw1 with a standard ACL, filter traffic between VLANs with extended
ACLs, edit a named ACL by sequence number, and find the fault when an ACL drops the wrong
traffic.

| Objective | Topic |
| --- | --- |
| 4.6 | Configure IPv4 access control lists (standard, extended, numbered, and named ACLs) |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, pc2, srv3, and `admin-201`: Block H. Make every ACL
change on sw1 from its console, so that an ACL on the lines cannot shut you out.

**Rules.** An ACL is read from the top, and the first match decides; a packet that matches
no line is denied (the *implicit deny*). A standard ACL matches the source address only, so
it goes near the destination; an extended ACL matches protocol, source, destination, and
ports, so it goes near the source, where it drops traffic before it crosses the network.
A wildcard mask has 0 for the bits that must match: `0.0.0.255` matches a `/24`. Numbered
standard ACLs use 1 to 99 and 1300 to 1999, extended ACLs 100 to 199 and 2000 to 2699;
named ACLs take a name and the same lines, and every ACL has sequence numbers to edit by.

**Configure.**

1. Apply Block H.
2. **Standard, numbered, on the lines.** On sw1, allow SSH from VLAN 99 and `admin-201`
   only:

   ```text
   access-list 10 permit 172.16.99.0 0.0.0.255
   access-list 10 permit host 10.200.0.74
   line vty 0 15
    access-class 10 in
   ```

3. **Standard, named.** Replace ACL 10 with a named ACL, and add a line by sequence number:

   ```text
   ip access-list standard VTY-MGMT
    10 permit 172.16.99.0 0.0.0.255
    20 permit host 10.200.0.74
   line vty 0 15
    no access-class 10 in
    access-class VTY-MGMT in
   no access-list 10
   ```

4. **Extended, numbered.** On sw1, stop pc1 from pinging r2's loopback, inbound on its
   gateway:

   ```text
   access-list 110 deny icmp host 172.16.10.100 host 172.16.255.2 echo
   access-list 110 permit ip any any
   interface Vlan10
    ip access-group 110 in
   ```

5. **Extended, named.** VLAN 20 holds IoT devices, which may reach srv3 only for DNS and
   ping, and nothing else in VLAN 30. pc2's gateway is sw2 (HSRP active for VLAN 20), and
   sw1 takes over if sw2 fails, so apply the ACL on both. On sw1 and sw2:

   ```text
   ip access-list extended IOT-TO-SERVERS
    10 permit udp 172.16.20.0 0.0.0.255 host 172.16.30.10 eq domain
    20 permit tcp 172.16.20.0 0.0.0.255 host 172.16.30.10 eq domain
    30 permit icmp 172.16.20.0 0.0.0.255 host 172.16.30.10 echo
    40 deny ip 172.16.20.0 0.0.0.255 172.16.30.0 0.0.0.255 log
    50 permit ip any any
   interface Vlan20
    ip access-group IOT-TO-SERVERS in
   ```

   Line 50 also passes pc2's DHCP broadcasts and the HSRP hellos of the peer SVI.
6. Read `show access-lists`, `show ip interface Vlan20` (the inbound ACL line), and `show
   running-config | section line vty`.

**Positive test.**

- From `admin-201`, `ssh <ADMIN>@172.16.99.11` works. From r2, `ssh -l <ADMIN>
  172.16.99.11` works, because its source is `172.16.99.2` on its VLAN 99 subinterface.
- On r2, `ip ssh source-interface Loopback0`, and SSH to sw1 again: the source is now
  `172.16.255.2`, and sw1 refuses the connection. On sw1, `ip access-list standard
  VTY-MGMT` and `15 permit host 172.16.255.2`: the SSH from r2 works. `show access-lists
  VTY-MGMT` shows line 15 between 10 and 20. Remove it with `no 15`, and on r2 `no ip ssh
  source-interface`.
- From pc1, `ping -c 3 172.16.255.2` fails and `ping -c 3 172.16.255.1` works; the deny
  line of ACL 110 counts the echoes.
- From pc2, `ping -c 3 172.16.30.10` and `nslookup srv3.ccna.lab` work, and lines 10 and 30
  count them on sw2. `nc -w 3 172.16.30.10 22` from pc2 fails, at once with `Host is
  unreachable` if sw2 sends its ICMP message, or else after the timeout; line 40 counts it, and
  sw2 logs `%SEC-6-IPACCESSLOGP`. Whether srv3 listens on port 22 does not matter: the packet
  never reaches it. From pc1, the same `nc` is not filtered.
- **One gateway only.** Shut `Vlan10` on sw1, so that sw2 becomes HSRP active for VLAN 10:
  pc1's ping to `172.16.255.2` now works, because ACL 110 is only on sw1. `no shutdown`,
  and explain why a filter on a gateway pair must be on both.

**Negative test.** Stage each fault, predict, test, and undo it before the next:

1. **Implicit deny.** On sw2, `ip access-list extended IOT-TO-SERVERS` and `no 50`. pc2 reaches
   only srv3's DNS and ping, and its ping to `172.16.255.1` fails. Its DHCP request (`udhcpc -i
   <IF>`) is a broadcast, which reaches `Vlan20` on both switches: sw2 now drops it, but sw1
   still has line 50 and its own `ip helper-address`, so expect pc2 to get a lease through sw1.
   Remove line 50 on sw1 too, and expect no lease. Both switches are now HSRP active for VLAN
   20, because each drops the hellos of the other. Put line 50 back on both, check `show
   standby brief`, and run `udhcpc` again so that pc2 has its address for the next fault.
2. **Order.** On sw2, add `5 deny ip 172.16.20.0 0.0.0.255 172.16.30.0 0.0.0.255`. DNS and
   ping to srv3 fail, though their permit lines remain: line 5 matches first. Remove it.
3. **A mask in place of a wildcard.** On sw1, in `VTY-MGMT`, replace line 10 with `10
   permit 172.16.99.0 255.255.255.0`. Read how `show access-lists VTY-MGMT` shows it, and
   test SSH from r2: it is refused, because the line now matches any address whose last
   octet is 0. `admin-201` still gets in by line 20. Put the wildcard back.
4. **A standard ACL near the source.** On sw2, `access-list 20 deny 172.16.20.0 0.0.0.255`,
   `access-list 20 permit any`, and `ip access-group 20 in` on `Vlan20` in place of
   `IOT-TO-SERVERS`. pc2 loses srv3 and everything else beyond its gateway, because a
   standard ACL cannot name the destination. Put `IOT-TO-SERVERS` back and remove ACL 20.

**Packet Tracer.** Packet Tracer takes standard, extended, numbered, and named ACLs. Its PCs
have no `nc`: test the deny line with the Web Browser of pc2 to `http://172.16.30.10`, with
the HTTP service on srv3 turned on. Whether it takes `log` on an ACL line was not checked.

**Evidence.** Every ACL as `show access-lists` shows it, with the counters after each test,
the SSH results, the log line, the HSRP test, and for each fault what failed and the line
that caused it.

**Return to baseline.** Lab 999.4.

### Lab 13.7 — Layer 2 security on the access switch

**Goal.** Protect sw3's edge ports with port security, DHCP snooping, dynamic ARP
inspection, storm control, and RA guard, and prove each by the traffic it drops.

| Objective | Topic |
| --- | --- |
| 4.7 | Configure Layer 2 security features |
| 4.7.a | DHCP snooping |
| 4.7.b | Dynamic ARP inspection |
| 4.7.c | Storm control |
| 4.7.d | RA guard |
| 4.7.e | Port security |

**Uses.** r1, r2, sw1, sw2, sw3, pc1, pc2, and srv3: Block H. pc1 has a static address
(Block C with gateway `172.16.10.1`), and pc2 a DHCP lease from r2 through the relay on sw1
and sw2. sw3 does not route; its uplinks `e0/0` and `e0/1` are trunks, and `e0/2` and `e0/3`
are access ports.

**Configure.** On sw3, in this order:

1. **Port security (4.7.e).** On pc1's port, allow one MAC address, learn it as sticky, and
   count violations without shutting the port:

   ```text
   interface Ethernet0/2
    switchport port-security maximum 1
    switchport port-security mac-address sticky
    switchport port-security violation restrict
    switchport port-security
   ```

   Port security needs a static access port, which `e0/2` is. The violation modes are
   `protect` (drop, no count or log), `restrict` (drop, count, and log), and `shutdown`
   (the default: err-disable the port).
2. **DHCP snooping (4.7.a).** Trust the uplinks, toward the relays; rate-limit the edge
   ports:

   ```text
   ip dhcp snooping vlan 10,20
   no ip dhcp snooping information option
   ip dhcp snooping
   interface range Ethernet0/0 - 1
    ip dhcp snooping trust
   interface range Ethernet0/2 - 3
    ip dhcp snooping limit rate 10
   ```

   By default, a snooping switch inserts option 82 with a relay address (giaddr) of 0, and
   an IOS relay drops such a request on an untrusted interface. The relays here are sw1 and
   sw2, so sw3 must not insert it. Then renew pc2 (`udhcpc -i <IF>`), so that sw3 learns its
   lease: snooping records only the leases it sees.
3. **Dynamic ARP inspection (4.7.b).** Trust the uplinks:

   ```text
   ip arp inspection vlan 10,20
   interface range Ethernet0/0 - 1
    ip arp inspection trust
   ```

   DAI checks each ARP from an untrusted port against the snooping bindings. pc2 has one;
   pc1, with a static address, has none. Predict what happens to pc1.
4. **Storm control (4.7.c).** On the edge ports, limit broadcasts to 1 percent of the
   bandwidth and send a trap when they exceed it:

   ```text
   interface range Ethernet0/2 - 3
    storm-control broadcast level 1.00
    storm-control action trap
   ```

5. **RA guard (4.7.d).** Only routers may send router advertisements, and none sits on an
   edge port:

   ```text
   ipv6 nd raguard policy HOSTS
    device-role host
   interface range Ethernet0/2 - 3
    ipv6 nd raguard attach-policy HOSTS
   ```

**Positive test.**

- **Port security.** `show port-security interface Ethernet0/2` shows `Secure-up`, one
  sticky address, and 0 violations; `show running-config interface Ethernet0/2` holds the
  sticky MAC address.
- **DHCP snooping.** `show ip dhcp snooping` lists VLANs 10 and 20 and the trusted ports;
  `show ip dhcp snooping binding` lists pc2's lease on `Ethernet0/3`.
- **DAI.** On pc1, `ip neigh flush dev <IF>`, then `ping -c 3 172.16.10.1`: it fails.
  `show ip arp inspection statistics vlan 10` counts drops, and sw3 logs
  `%SW_DAI-4-DHCP_SNOOPING_DENY`. Add a static binding, and the ping works:

  ```text
  ip source binding <PC1_MAC> vlan 10 172.16.10.100 interface Ethernet0/2
  ```

  If the image's DAI does not use a static binding, use an ARP ACL, the method that Cisco
  documents for hosts with a static address: `arp access-list PC1`, `permit ip host
  172.16.10.100 mac host <PC1_MAC>`, then `ip arp inspection filter PC1 vlan 10`. Record which
  one worked. pc2 pings `172.16.20.1` throughout, by its DHCP binding.
- **Storm control.** `show storm-control Ethernet0/2` shows the level. From pc1, with iputils
  `ping` as root, `ping -b -f -l 20000 -s 1400 -c 20000 172.16.10.255`, the broadcast address
  of VLAN 10 (busybox `ping` has no flood option: install iputils, or record this test as not
  run). Without `-l`, a flood that gets no replies sends only 100 packets a second, which can
  stay under the level. Expect `%STORM_CONTROL-3-FILTERED` in the log. The burst can last less
  than a second, so read `show storm-control Ethernet0/2` on sw3 while it runs, and repeat it
  if you miss the level. On an emulator that does not enforce storm control, record that
  nothing happened, and check `show standby brief` before you go on, because the burst also
  reached sw1 and sw2.
- **RA guard.** pc1 must accept router advertisements: `sysctl net.ipv6.conf.<IF>.accept_ra`
  gives 1 or 2. On pc1, `ip -6 route show default dev <IF>` shows one route through the
  link-local address of sw1 and one through that of sw2: their RAs come in on the trunk, which
  has no policy. `show ipv6 nd raguard policy HOSTS` lists `e0/2` and `e0/3`.

**Negative test.** Stage each fault, read the counters and the log, and undo it before the
next:

1. **A new MAC address on pc1.** On pc1, `ip link set dev <IF> down`, `ip link set dev <IF>
   address 02:00:00:00:10:99`, `ip link set dev <IF> up`, then ping `172.16.10.1`: it
   fails, and `show port-security interface Ethernet0/2` counts violations (DAI also drops
   this host's ARP now, so read the port security counter). Change the violation mode to
   `shutdown` and ping again: the port goes `err-disabled` (`show interfaces status
   err-disabled`). Put pc1's MAC address back, then `shutdown` and `no shutdown` on `e0/2`,
   and set `restrict` again.
2. **A rogue DHCP server.** Move pc1's port to VLAN 20 (`switchport access vlan 20` on
   `e0/2`), and on pc1 run busybox's DHCP server (if pc1 has no `udhcpd`, record this fault
   as not run):

   ```text
   ip -4 addr flush dev <IF>
   ip addr add 172.16.20.66/24 dev <IF>
   printf 'start 172.16.20.50\nend 172.16.20.60\ninterface <IF>\n' > /tmp/udhcpd.conf
   printf 'lease_file /tmp/udhcpd.leases\nopt router 172.16.20.66\n' >> /tmp/udhcpd.conf
   printf 'opt subnet 255.255.255.0\n' >> /tmp/udhcpd.conf
   touch /tmp/udhcpd.leases
   udhcpd -f /tmp/udhcpd.conf
   ```

   Renew pc2 several times: it keeps getting r2's addresses (`.100` to `.199`), and `show ip
   dhcp snooping statistics` counts any offers dropped on the untrusted port. It may stay at 0:
   snooping forwards a client's request only to trusted ports, so the rogue server may never
   see one. Record which happened. Then trust `e0/2` for a moment (`ip dhcp snooping trust`)
   and renew pc2: it now receives offers from both servers and takes whichever answers first,
   so it may take an address from `.50` to `.60` with the rogue gateway. Remove the trust, stop
   `udhcpd`, renew pc2, return `e0/2` to VLAN 10, and put pc1 back on Block C with gateway
   `172.16.10.1`.
3. **Option 82 inserted.** On sw3, `ip dhcp snooping information option`, and renew pc2.
   Expect no lease: the relays on sw1 and sw2 drop the request. Read `show ip dhcp
   snooping statistics` on sw3 and, on r2, `show ip dhcp server statistics` (no new
   DISCOVER). Record the result, and put `no ip dhcp snooping information option` back.
4. **A spoofed address.** On pc1, `ip -4 addr flush dev <IF>`, `ip addr add 172.16.10.150/24
   dev <IF>`, and `ip route replace default via 172.16.10.1`. pc1's ARP for its gateway now
   claims an address with no binding: the ping fails and DAI logs it. Put Block C back.
5. **RA guard on the wrong port.** On sw3, `ipv6 nd raguard attach-policy HOSTS` on `e0/0` and
   `e0/1` too. On pc1, repeat `ip -6 route del default dev <IF>` until `ip -6 route show
   default dev <IF>` is empty, and to hasten the next RA, on sw1 and sw2 `ipv6 nd ra interval
   10` on `Vlan10`. Wait a minute: the default route does not return, because sw3 drops the
   legitimate RAs. Read the drop counters (`show device-tracking counters interface
   Ethernet0/0` on current IOS XE; `show ipv6 snooping counters` on older releases). Remove the
   policy from the uplinks, and the default route returns with the next RA; then `no ipv6 nd ra
   interval` on sw1 and sw2.

**Packet Tracer.** The 2960 lists port security, DHCP snooping, DAI, and `storm-control
broadcast level`. It lists no `storm-control action`, no RA guard, which is a paper part, and
neither a static binding nor an ARP ACL for DAI. So a host with a static address cannot be
allowed there: give pc1 a lease instead, with a VLAN 10 pool on r2 and `ip helper-address
172.16.100.2` on `Vlan10` of sw1 and sw2, as Lab 12.4 does for VLAN 20, and its ping works.
Packet Tracer's Server can act as the rogue DHCP server of fault 2.

**Evidence.** The configuration, the outputs of the positive test for each feature, the log
lines, and for each fault the counters and the state that showed it.

**Return to baseline.** Lab 999.4.

## Lab Verification

Complete this sign-off once Labs 13.1 to 13.7 have been run end to end on at least one
platform. Until then the labs are unverified: this chapter was written from the exam topics
and Chapter 999, and no command or lab of it has been run on a device, an emulator, or
Packet Tracer.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter covers domain 4.0 of the CCNA v2.0 exam topics with one lab for each of its
seven objectives: AAA and local usernames, secure file transfer, NAT and PAT, DNS records,
IPsec VPNs, IPv4 ACLs, and the Layer 2 security features.

- [ ] Can configure local usernames and a TACACS+ and a RADIUS method list, and explain
      when the device falls back to local.
- [ ] Can back up, copy, verify, and restore files with SFTP and SCP.
- [ ] Can configure PAT and static NAT, and read inside and outside, local and global.
- [ ] Can diagnose a name that fails from its A, AAAA, CNAME, MX, NS, or PTR record.
- [ ] Can describe site-to-site and remote access VPNs, IKE, ESP, AH, and tunnel and
      transport modes.
- [ ] Can write, place, and edit standard, extended, numbered, and named ACLs.
- [ ] Can configure and test DHCP snooping, DAI, storm control, RA guard, and port
      security.

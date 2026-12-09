# Chapter 999: CCNA Lab Infrastructure

## Learning Objectives

- Build the CCNA lab of this volume on one of four platforms: Cisco Modeling Labs (CML),
  GNS3, EVE-NG or containerlab with your own images, or Cisco Packet Tracer.
- Explain why the core topology has five network devices and three helper nodes.
- Address the lab from its plan, and connect it to the shared lab of Volume CCI where the
  platform allows it.
- Take a baseline of the lab and reset to it between labs.
- Record what your platform cannot do, so that a lab that depends on it is marked and not
  faked.

## Theory and Architecture

### What this chapter is for

Chapters 10 to 14 hold the labs for the Cisco CCNA exam, 200-301 v2.0, one chapter for each
of its five domains. Every lab starts from the same known state, so that its evidence can be
compared with that of another lab. This chapter builds that state: the topology, its
addresses, and its baseline.

The exam topics come from Cisco's *Implementing and Administering Cisco Solutions (200-301
CCNA) v2.0* exam topics document. The [README](../README.md) of this volume records the
change of version: the last day to test on version 1.1 is 2 February 2027, and version 2.0
is first testable on 3 February 2027. Check both dates on Cisco's exam page before you plan
a test. The labs follow version 2.0 only.

### The four platforms

| Platform | What it is | Images | Limits that shape the labs |
| --- | --- | --- | --- |
| Cisco Modeling Labs (CML) 2.11 | A Cisco network emulator, run as a VM or on bare metal, with a web GUI and a REST API | Included. CML-Free has IOL, IOL-L2, ASAv, Ubuntu, Alpine, and Desktop nodes; 2.11 adds a Catalyst 9800 WLC and access points | CML-Free runs 5 network devices and 5 auxiliary nodes at once. External connectors and unmanaged switches count toward neither. An access point counts as a network device. A node does not start above 80% memory use |
| GNS3 with the GNS3 VM | An open-source emulator with a desktop GUI and a server API | None included: you supply the images under your own license | The memory of the host |
| EVE-NG or containerlab | Emulators that run the same kinds of images; containerlab builds a lab from a YAML file | None included: you supply them | The memory of the host |
| Cisco Packet Tracer | A network simulator from the Cisco Networking Academy, free with an account | Built in | A simulator with its own command set, which cannot connect to the shared lab |

The facts about CML come from Cisco's CML-Free page and the CML 2.11 release notes, checked
on 8 December 2026. The features of GNS3, EVE-NG, containerlab, and Packet Tracer were
**not** checked against their documentation. So each lab names the features it needs, and
its evidence records what your platform did. A lab that your platform cannot run is recorded
as not run on that platform, with the reason.

### The core topology

The core topology fits CML-Free: five network devices and three of the five auxiliary nodes.
The same topology is built on the other platforms, so a lab reads the same everywhere.
Interface names are those of IOL; the interface map of Lab 999.2 translates them for other
images.

| Node | Role | CML | GNS3, EVE-NG, containerlab | Packet Tracer |
| --- | --- | --- | --- | --- |
| r1 | Edge router: uplink and NAT/PAT to the shared lab, OSPF | IOL-XE | An IOS XE image: IOL-XE or Cat8000v | ISR4331 |
| r2 | Second router: OSPF, DHCP server | IOL-XE | An IOS XE image: IOL-XE or Cat8000v | ISR4331 |
| sw1 | Distribution switch: SVIs, HSRP, VRRP master, OSPF | IOL-L2-XE | IOL-L2 (IOS XE build) or IOSvL2 | 3650-24PS |
| sw2 | Distribution switch: SVIs, HSRP, VRRP backup, OSPF | IOL-L2-XE | IOL-L2 (IOS XE build) or IOSvL2 | 3650-24PS |
| sw3 | Access switch: edge ports, port security, Layer 2 security | IOL-L2-XE | IOL-L2 (IOS XE build) or IOSvL2 | 2960-24TT |
| pc1 | Client on VLAN 10 | Desktop | A Linux VM or container | PC |
| pc2 | Client on VLAN 20 | Alpine | A Linux VM or container | PC |
| srv3 | DNS server (BIND) on VLAN 30 | Ubuntu | A Linux VM or container | Server (DNS service) |
| ext | Bridge to the Admin segment of the shared lab | External connector | Cloud node (GNS3, EVE-NG); a host bridge (containerlab) | None |

Objective 4.3 names NAT/PAT on IOS XE routers, so the routers run IOS XE. An IOL image that
you supply may be an older classic IOS build: check `show version`. IOSv runs IOS 15, and the
labs do not use it for routers.

#### Links

| Link | End A | End B | Baseline |
| --- | --- | --- | --- |
| Uplink | r1 `e0/0` | ext | Routed, `10.200.0.76/28` |
| Router link | r1 `e0/1` | r2 `e0/1` | Up, no address (Chapter 12 adds `172.16.0.0/30`) |
| r1 to sw1 | r1 `e0/2` | sw1 `e0/0` | 802.1Q trunk; r1 has subinterface `e0/2.99` |
| r2 to sw2 | r2 `e0/2` | sw2 `e0/0` | 802.1Q trunk; r2 has subinterface `e0/2.99` |
| sw1 to sw2, link 1 | sw1 `e0/1` | sw2 `e0/1` | 802.1Q trunk |
| sw1 to sw2, link 2 | sw1 `e0/2` | sw2 `e0/2` | Cabled and shut down; Lab 11.1 bundles both links with LACP |
| sw1 to sw3 | sw1 `e0/3` | sw3 `e0/0` | 802.1Q trunk |
| sw2 to sw3 | sw2 `e0/3` | sw3 `e0/1` | 802.1Q trunk |
| srv3 | srv3 | sw1 `e1/0` | Access port, VLAN 30 |
| pc1 | pc1 | sw3 `e1/0` | Access port, VLAN 10 |
| pc2 | pc2 | sw3 `e1/1` | Access port, VLAN 20 |

Every trunk carries VLANs 10, 20, 30, 99, and 100, with native VLAN 999.

#### The wireless topology

Wireless needs a controller and an access point, and on CML-Free both count as network
devices. So the wireless labs use a second topology: r1, sw1, sw3, a Catalyst 9800 WLC
node, and one access point, with a wireless client as an auxiliary node. On Packet Tracer,
use its wireless controller and a lightweight access point, if your release has them. If
your emulator has no access point image, the wireless labs are paper labs: they read
captured outputs, and the lab records that.

### Topology

```text
            Admin segment of the shared lab (VLAN 3, 10.200.0.64/28)
                                  |
                                 ext
                                  | e0/0  10.200.0.76
                                 r1 e0/1 ----------- e0/1 r2
                                  | e0/2                  | e0/2
                                  | trunk                 | trunk
                                  | e0/0                  | e0/0
                    srv3 -- e1/0 sw1 e0/1 ======== e0/1 sw2
                                     e0/2 -------- e0/2      (shut in the baseline)
                                  | e0/3                  | e0/3
                                  |        trunks         |
                                  | e0/0                  | e0/1
                                  +---------- sw3 --------+
                                        e1/0 /   \ e1/1
                                          pc1     pc2
```

### Address plan

The internal addresses come from `172.16.0.0/16` and `fd00:db8:3::/48`, which the shared
lab does not use. The VLAN number is the third octet of IPv4 and the fourth group of IPv6.

| VLAN or link | Name | IPv4 | IPv6 | Gateway |
| --- | --- | --- | --- | --- |
| 10 | Users | `172.16.10.0/24` | `fd00:db8:3:10::/64` | `172.16.10.1` (HSRP; sw1 active) |
| 20 | Voice-IoT | `172.16.20.0/24` | `fd00:db8:3:20::/64` | `172.16.20.1` (HSRP; sw2 active) |
| 30 | Servers | `172.16.30.0/24` | `fd00:db8:3:30::/64` | `172.16.30.1` (VRRP; sw1 master) |
| 99 | Mgmt | `172.16.99.0/24` | `fd00:db8:3:99::/64` | none in the baseline |
| 100 | Transit (OSPF broadcast segment, DR/BDR) | `172.16.100.0/24` | `fd00:db8:3:100::/64` | none |
| 999 | Native-Unused | none | none | none |
| r1–r2 | Point-to-point link | `172.16.0.0/30` | `fd00:db8:3:1::/64` | none |
| r1 loopback | Router ID | `172.16.255.1/32` | `fd00:db8:3:ff::1/128` | none |
| r2 loopback | Router ID | `172.16.255.2/32` | `fd00:db8:3:ff::2/128` | none |

The host part is the same in every internal VLAN: r1 is `.1` on the transit VLAN only, and:

| Device | VLAN 99 (baseline) | VLAN 100 (Chapter 12) | VLANs 10, 20, 30 (Chapter 11) |
| --- | --- | --- | --- |
| r1 | `172.16.99.1` | `172.16.100.1` | none |
| r2 | `172.16.99.2` | `172.16.100.2` | none |
| sw1 | `172.16.99.11` | `172.16.100.11` | `.2` |
| sw2 | `172.16.99.12` | `172.16.100.12` | `.3` |
| sw3 | `172.16.99.13` | none | none |
| srv3 | none | none | `172.16.30.10` |

r2 serves DHCP for VLANs 10 and 20 from host numbers 100 to 199, and sw1 and sw2 relay to
it (Lab 10.7). The Rapid PVST+ roots (Lab 11.5): sw1 is the primary root of VLANs 10, 30,
99, and 100 and the secondary of VLAN 20; sw2 the reverse.

Two addresses are added on the Admin segment of the shared lab, `10.200.0.64/28`. Its host
numbers are 1 to 14 (`10.200.0.65` to `10.200.0.78`). gw-201 has host number 1 and
admin-201 host number 10. Packet Tracer uses neither new address.

| Host | Role | From | IPv4 | IPv6 |
| --- | --- | --- | --- | --- |
| emu-003 | Emulator server: the CML, GNS3, or EVE-NG VM, or the containerlab host | This volume | `10.200.0.75` | `fd00:db8:201::30b` |
| r1-003 | Uplink of r1 through the external connector | This volume | `10.200.0.76` | `fd00:db8:201::30c` |
| gw-201 | Default gateway of the Admin segment | Volume CCI | `10.200.0.65` | See Volume CCI |
| radius-201a | RADIUS server 1 | Volume CCI | `10.200.0.42` | `fd00:db8:201::20a` |
| tacacs-201 | TACACS+ server | Volume CCI | `10.200.0.44` | `fd00:db8:201::20c` |
| syslog-201a | Central syslog 1 | Volume CCI | `10.200.0.45` | `fd00:db8:201::20d` |
| ntp-201a | NTP server 1 | Volume CCI | `10.200.0.47` | `fd00:db8:201::20f` |
| nms-201 | SNMPv3 manager | Volume CCI | `10.200.0.49` | `fd00:db8:201::211` |
| files-201 | SFTP server | Volume CCI | `10.200.0.51` | `fd00:db8:201::213` |
| admin-201 | Administrator workstation, and the Ansible control host | Volume CCI | `10.200.0.74` | `fd00:db8:201::30a` |

Once Chapter 13 sets up NAT, r1 translates the internal addresses to `10.200.0.76` (PAT),
so every reused server sees the CCNA lab as one client. Lab 999.1 adds that client to them.

### The baseline

The baseline is the state after Lab 999.3: every network device has a host name, a local
administrator, SSH, and an address on VLAN 99; the links are up as the Links table says;
and r1 has its uplink. Routing, FHRP, DHCP, NAT, ACLs, the EtherChannel, the spanning-tree
roots, and the security features are not in the baseline: the labs add them. A lab that
needs another lab's work says so in its Uses line.

## Design Considerations

- **Fit CML-Free first.** A topology that runs on the free tier runs everywhere. The limit
  of five network devices is why the labs use one access switch and no third router.
- **IOS XE where the exam names it.** IOL-XE, IOL-L2-XE, and Cat8000v run IOS XE.
- **Mark what a platform cannot do.** Some features may be missing or not enforced on a
  platform: Power over Ethernet on an emulator, storm control and RA guard on a virtual
  switch, SSH file transfer and Ansible on a simulator. These were not checked for every
  platform. A lab names its features, and its evidence says whether your platform supported
  each.
- **Reuse the shared lab.** RADIUS, TACACS+, syslog, NTP, SNMP, SFTP, and the Ansible host
  already exist in Volume CCI. Packet Tracer cannot reach them, so on it the labs use the
  servers that Packet Tracer simulates.
- **Objectives that ask you to describe still get a lab.** Objectives that ask you to
  describe or interpret (for example 1.2, 1.5, 3.4, 4.5, 5.1, and 5.3) get labs that
  observe, read outputs, or compare, and say so.

## Implementation and Automation

### Naming and placeholders

- Node names are lowercase: `r1`, `sw1`, `pc1`. The host name on the device is the same.
- Interface names differ by image: IOL uses `Ethernet0/0` (`e0/0`), Cat8000v
  `GigabitEthernet1`, and Packet Tracer's ISR4331 `GigabitEthernet0/0/0`. The labs write
  IOL names. The interface map of Lab 999.2 translates them.
- `<ADMIN>` is your local administrator, `<PASSWORD>` a password you generate for the run,
  `<SECRET>` a shared secret or key that Lab 999.1 sets on a reused server, and
  `<LAB_ADMIN>` the test administrator of `radius-201a` and `tacacs-201` (Lab 999.1).

### Scripted builds

CML has a REST API and the `virl2_client` Python library, the GNS3 server has a REST API,
and containerlab builds a lab from a YAML topology file. Each can build the core topology
from a script. The Lab Selector will gain a platform choice that writes such a file; until
then, build the topology by hand from the tables of this chapter. Build it in the Packet
Tracer GUI and save the `.pkt` file.

### Evidence

Keep the evidence of each lab in `evidence/<lab>/<date>/` on `admin-201`, as Volume CCI
does. With Packet Tracer, keep it on the computer that runs Packet Tracer, with the saved
`.pkt` file. Name the platform, its version, and the images in a text file in each folder.

## Validation and Troubleshooting

After Lab 999.3, and after every reset:

- Every network device answers `show version` and shows its host name.
- `show cdp neighbors` on sw1 lists r1, sw2, and sw3.
- `show interfaces trunk` on sw1 lists `e0/0`, `e0/1`, and `e0/3`, with VLANs 10, 20, 30,
  99, and 100 allowed and VLAN 999 native.
- From sw1, `ping 172.16.99.1` (r1) and `ping 172.16.99.13` (sw3) succeed.
- From `admin-201`, SSH reaches r1 at `10.200.0.76` (CML, GNS3, EVE-NG, containerlab). Both
  are in the Admin segment, so no route is needed.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A node does not start on CML | Five network devices are already running on CML-Free, or the server is above 80% of its memory | Stop a node; give the server more memory |
| `admin-201` cannot reach r1 | The external connector or cloud node is not bridged to the Admin network of the hypervisor | Bridge it to the network that carries VLAN 3 |
| ARP fails across an IOL-to-IOL link with an outbound ACL | A known issue of IOL in CML 2.11 | Apply the ACL inbound on the other side, and record it |
| A command is rejected | The image or Packet Tracer does not have it | Record it as a platform limit in the lab's evidence |

## Security and Best Practices

- The lab is isolated: only r1 reaches the shared lab.
- Generate the passwords of each run, and never commit them or the shared secrets. Write
  them as `<PASSWORD>` or `<SECRET>` in the evidence.
- Use images under a license you hold. CML includes its images; for GNS3, EVE-NG, and
  containerlab, obtain the images from Cisco under your own agreement.

## References and Knowledge Checks

**References:**

- Cisco, [200-301 CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf).
- Cisco, [CML-Free](https://developer.cisco.com/docs/modeling-labs/cml-free/) and the
  [CML release notes](https://developer.cisco.com/docs/modeling-labs/cml-release-notes/).
- [Volume CCI, Chapter 999](../../volume-201-fortiswitch-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md),
  the shared lab.

**Knowledge checks:**

1. Why does the core topology have exactly five network devices?
2. Why do the routers run IOS XE and not IOSv?
3. Why is the second link between sw1 and sw2 shut down in the baseline?
4. What does r1 do so that the reused servers see the CCNA lab as one client?
5. How does a lab record a feature that your platform does not have?

## Hands-On Lab

### Lab 999.1 — Prepare the shared lab for the CCNA lab

**Goal.** The reused servers of Volume CCI accept `10.200.0.76` as a client. Skip this lab
on Packet Tracer.

**Uses.** `radius-201a`, `tacacs-201`, `syslog-201a`, `nms-201`, `files-201`, `admin-201`.

1. Confirm that the shared lab runs: from `admin-201`, ping `10.200.0.65` and each reused
   host of the address plan.
2. On `radius-201a` and `tacacs-201`, add `10.200.0.76` as a client with a shared secret,
   `<SECRET>`, and a test administrator, `<LAB_ADMIN>`.
3. On `syslog-201a`, accept plain syslog over UDP 514 from `10.200.0.76` into a file of its
   own. The CCNA labs read syslog content (objective 5.6); they do not need TLS.
4. On `files-201`, add an SFTP account `ccna` with a folder for configurations and images.
5. On `nms-201`, plan an SNMPv3 user for the CCNA devices.
6. On `admin-201`, install Ansible and the `cisco.ios` collection, for Lab 14.5.

**Expected result.** Each server lists the client `10.200.0.76`, and on `admin-201`,
`ansible-galaxy collection list cisco.ios` lists the collection.

**Rollback.** Remove the client entries, the account `ccna`, and the SNMPv3 user when the
CCNA lab is retired.

### Lab 999.2 — Deploy the platform

**Goal.** The platform runs, and the interface map is filled in.

**Uses.** `emu-003`, or the computer that runs Packet Tracer.

1. Deploy one platform:
   - **CML.** Deploy CML 2.11 (Free or a paid tier) on the hypervisor as `emu-003`, at
     `10.200.0.75/28` with the gateway `10.200.0.65`. Give it the memory and CPUs that the
     release notes ask for.
   - **GNS3.** Deploy the GNS3 VM as `emu-003`, connect a GNS3 client to it, and import
     your IOS XE router and switch images and a Linux image.
   - **EVE-NG or containerlab.** Deploy the server as `emu-003`, and add your images.
   - **Packet Tracer.** Install the current release on your computer.
2. Record the platform, its version, and the image of each node in
   `evidence/999.2/<date>/platform.txt`.
3. Fill in the interface map: for each row of the Links table, the interface name on each
   end for your images.

**Expected result.** The platform starts a test router node and shows its console.

**Rollback.** Delete the test node.

### Lab 999.3 — Build the core topology and the baseline

**Goal.** The core topology runs with the baseline configuration.

**Uses.** All nodes of the core topology, and `admin-201`.

1. Add the nodes and the links of the Links table. On CML, add an external connector in
   bridge mode to the Admin network; on GNS3 and EVE-NG, a cloud node bridged to it; on
   containerlab, a host bridge to it.
2. On each network device, set the host name, a local administrator, and SSH. For sw1:

   ```text
   hostname sw1
   username <ADMIN> privilege 15 secret <PASSWORD>
   ip domain name ccna.lab
   crypto key generate rsa modulus 2048
   ip ssh version 2
   line vty 0 15
    login local
    transport input ssh
   ```

3. On sw1, sw2, and sw3, create the VLANs, and make the inter-switch and router-facing links
   of the Links table 802.1Q trunks. Shut down the second link between sw1 and sw2. Give
   each switch its VLAN 99 address. For sw1:

   ```text
   vlan 10
    name Users
   vlan 20
    name Voice-IoT
   vlan 30
    name Servers
   vlan 99
    name Mgmt
   vlan 100
    name Transit
   vlan 999
    name Native-Unused
   interface range Ethernet0/0 - 1 , Ethernet0/3
    switchport trunk encapsulation dot1q
    switchport mode trunk
    switchport trunk native vlan 999
    switchport trunk allowed vlan 10,20,30,99,100,999
    no shutdown
   interface Ethernet0/2
    shutdown
   interface Ethernet1/0
    switchport mode access
    switchport access vlan 30
    no shutdown
   interface Vlan99
    ip address 172.16.99.11 255.255.255.0
    no shutdown
   ```

   On sw3, `e1/0` is an access port in VLAN 10 and `e1/1` in VLAN 20. If an image rejects
   `switchport trunk encapsulation dot1q`, it supports 802.1Q only: leave the line out.
4. On r1 and r2, bring up the links and add the VLAN 99 subinterface. On r1, give the uplink
   its address and a default route. For r1:

   ```text
   interface Ethernet0/0
    ip address 10.200.0.76 255.255.255.240
    no shutdown
   interface Ethernet0/1
    no shutdown
   interface Ethernet0/2
    no shutdown
   interface Ethernet0/2.99
    encapsulation dot1Q 99
    ip address 172.16.99.1 255.255.255.0
   ip route 0.0.0.0 0.0.0.0 10.200.0.65
   ```

   On r2, the same without `e0/0` and the route, with `172.16.99.2` on `e0/2.99`.
5. Save the configuration of every device (`copy running-config startup-config`).
6. Take the baseline: on CML, export the lab as a YAML file; on GNS3, take a snapshot named
   `baseline-003`; on EVE-NG and containerlab, save the configurations next to the topology;
   on Packet Tracer, save the file as `ccna-baseline.pkt`.

**Expected result.** The checks of *Validation and Troubleshooting* pass.

**Rollback.** Delete the lab from the platform.

### Lab 999.4 — Reset to the baseline

**Goal.** Every lab starts from the baseline.

**Uses.** All nodes of the core topology, and the reused hosts that the last lab changed.

1. Restore the baseline: on CML, wipe the lab and import the YAML file; on GNS3, restore the
   snapshot `baseline-003`; on EVE-NG and containerlab, load the saved configurations; on
   Packet Tracer, open `ccna-baseline.pkt`.
2. Put back by hand anything a lab changed on a reused host of Volume CCI.

**Expected result.** After a reset, the checks of *Validation and Troubleshooting* pass
without an edit.

**Rollback.** None: this lab changes nothing that it does not also restore.

### Cleanup

When a run of labs ends, delete the run's passwords from every node, and shut `emu-003`
down. Remove the client entries of `10.200.0.76` if the CCNA lab will not return.

## Lab Verification

Complete this sign-off once Labs 999.1 to 999.4 have been run end to end on at least one
platform. Until then the lab is unverified: this chapter was written from the exam topics,
Cisco's CML documentation, and Volume CCI's Chapter 999, and no node of it has been built.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter builds the CCNA lab of Volume III on CML, GNS3, EVE-NG or containerlab, or
Packet Tracer: five network devices that fit CML-Free, three helper nodes, a wireless
variant, and a bridge to the shared lab of Volume CCI. Labs 999.1 to 999.4 prepare the
shared lab, deploy the platform, build the baseline, and reset to it.

- [ ] Can name the five network devices and the image each runs on your platform.
- [ ] Can address any node from the plan.
- [ ] Has taken the baseline and reset to it.
- [ ] Knows how a lab records a feature that the platform does not have.

# Chapter 999: Shared Lab Infrastructure

## Learning Objectives

- Build the lab that every requirement lab of this volume runs on.
- Build `ems-204`, the FortiClient EMS server, on each host operating system that EMS 8.0 supports, one at a time.
- Add a domain controller, a 389 Directory Server, and one endpoint for each operating system type that FortiClient runs on.
- Reuse the lab network and the service hosts of Volume CCI, and the FortiGate-VM, the mail server, and the FortiAnalyzer-VM of Volume CCII.
- Name the host or service that stands behind each prerequisite of Chapter 01.
- Take a baseline that every lab starts from and returns to, and store the evidence of each lab by operating system.

## Theory and Architecture

### What this chapter is for

The requirement labs of this volume share one lab, so that each lab starts from the same known state and the evidence of one lab can be compared with another. This chapter builds that lab and its baseline.

The lab is not a new network. It reuses the lab of
[Volume CCI, Chapter 999](../../volume-201-fortiswitch-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md),
which already has the gateway, a DHCP server, RADIUS, syslog, and NTP servers, an SFTP server, a certificate authority, and an administrator workstation. It also reuses three hosts of
[Volume CCII, Chapter 999](../../volume-202-fortianalyzer-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md):
the FortiGate-VM, the mail server, and, as an option, the FortiAnalyzer-VM. This chapter adds the EMS server, two directory servers, and the endpoints.

### The FortiClient and EMS under test

The labs are written for **FortiClient EMS 8.0** on a Linux host named `ems-204`, and for **FortiClient 8.0** on the endpoints, because Chapter 01 checked every pane, XML setting, and command against the 8.0.0 documents. Four facts shape the labs:

- **The EMS host comes in four flavors.** EMS 8.0.0 installs on Ubuntu 22.04 LTS, Ubuntu 24.04 LTS, Red Hat Enterprise Linux 9, and CentOS Stream 9 (Chapter 01, prerequisite P3). Labs 999.2 to 999.5 build `ems-204` once on each. Only one flavor runs at a time, and all four use the same name and address, so the requirement labs do not change. Run the requirement labs once for each flavor you need to assess.
- **The endpoints come in eight types.** FortiClient runs on Windows, Windows Server, macOS, and Linux, and has separate apps for iOS, Android, and Chromebooks (Chapter 01). Labs 999.10 to 999.17 build one endpoint of each type. Chapter 01 names no Linux distributions for FortiClient, so take them from the FortiClient (Linux) release notes of your release.
- **The license sets how many endpoints register.** The free trial license covers three endpoints and, like every EMS 8.0 license, is activated through FortiCloud (Chapter 01, *Prerequisites*). Register at most three endpoints at a time and deregister one before you add the next, or apply a purchased ZTNA or EPP license. Chapter 01 does not say which features the trial license includes, so check the License Information widget before you plan a lab.
- **The host must be large and alone.** The EMS host needs at least 6 virtual CPUs, 12 GB of RAM, and 80 GB of free disk, with no other installed services, and it must not be a domain controller (P3).

EMS 7.0 and 7.2 run on Windows Server and have no `emscli`. This lab does not build them.

### Topology

`ems-204`, the two directory servers, and the reused FortiGate are on the Lab-Services segment of Volume CCI (segment 2, VLAN 2, `10.200.0.32/27`). The endpoints are on the Users-MAB segment (segment 6, VLAN 6, `10.200.0.112/28`), where `dhcp-201` gives each a reserved address.

- **Administrators** reach the EMS console from `admin-201` on the Admin segment, through the gateway `gw-201`.
- **Endpoints** register with `ems-204` over FortiClient Telemetry (TLS on port 8013), download installers from it over HTTPS, and build their VPN tunnel and ZTNA connections to `fgt-202`.
- **`fgt-202`** is the IPsec VPN gateway, the ZTNA access proxy, the SAML identity provider, and the FortiGate that connects to EMS through the Fabric connector.
- **`dc-204`** is the Active Directory domain controller and the DNS server of the zone `lab204.example`, which holds the name `ems-204.lab204.example`.
- **`ds-204`** is a 389 Directory Server. Chapter 01 documents only Active Directory as an EMS authentication server, so `ds-204` stands behind `fgt-202` and `radius-201a` as their LDAP user store, and Lab 2.7 records whether EMS itself accepts it.
- **Services** answer on the Lab-Services segment: RADIUS, NTP, syslog, SFTP, mail, and the certificate authority.

The endpoints and the VPN gateway are in one lab network, so a tunnel from an endpoint to `fgt-202` crosses only `gw-201`. That proves the settings of the tunnel. It does not prove remote access over the internet.

### Address plan

The lab uses the segments of Volume CCI, Chapter 999, and adds no network. The hosts this volume adds to Lab-Services take the last four addresses of that segment, host numbers 27 to 30.

| Host | Role | From | IPv4 | IPv6 |
| --- | --- | --- | --- | --- |
| ems-204 | FortiClient EMS 8.0 under test, on one of four host operating systems | This volume | `10.200.0.59` | `fd00:db8:201::21b` |
| dc-204 | Active Directory domain controller with LDAPS, and DNS for `lab204.example` | This volume | `10.200.0.60` | `fd00:db8:201::21c` |
| ds-204 | 389 Directory Server with LDAPS, the LDAP user store behind `fgt-202` and `radius-201a` | This volume | `10.200.0.61` | `fd00:db8:201::21d` |
| ems-204b | Second EMS VM, for the HA cluster of Lab 2.17 (optional) | This volume | `10.200.0.62` | `fd00:db8:201::21e` |
| fct-204w | Endpoint: Windows 11 with FortiClient 8.0 | This volume | `10.200.0.115` | `fd00:db8:201::603` |
| fct-204s | Endpoint: Windows Server with FortiClient 8.0 | This volume | `10.200.0.116` | `fd00:db8:201::604` |
| fct-204m | Endpoint: macOS with FortiClient 8.0, on Apple hardware | This volume | `10.200.0.117` | `fd00:db8:201::605` |
| fct-204u | Endpoint: Ubuntu with FortiClient (Linux) 8.0 | This volume | `10.200.0.118` | `fd00:db8:201::606` |
| fct-204r | Endpoint: a Red Hat family Linux with FortiClient (Linux) 8.0 | This volume | `10.200.0.119` | `fd00:db8:201::607` |
| fct-204i | Endpoint: iPhone or iPad with the FortiClient app (a physical device) | This volume | `10.200.0.120` | `fd00:db8:201::608` |
| fct-204a | Endpoint: Android device with the FortiClient app (a physical device) | This volume | `10.200.0.121` | `fd00:db8:201::609` |
| fct-204c | Endpoint: Chromebook with the FortiClient extension (a physical device) | This volume | `10.200.0.122` | `fd00:db8:201::60a` |
| fgt-202 | FortiGate-VM: VPN gateway, ZTNA access proxy, SAML identity provider, and Fabric connector | Volume CCII | `10.200.0.56` | `fd00:db8:201::218` |
| mail-202 | SMTP server with STARTTLS and an account, for alert email | Volume CCII | `10.200.0.57` | `fd00:db8:201::219` |
| faz-202 | FortiAnalyzer-VM that takes EMS and FortiClient logs (optional) | Volume CCII | `10.200.0.54` | `fd00:db8:201::216` |
| gw-201 | Default gateway of the segments | Volume CCI | `10.200.0.33` | See Volume CCI |
| dhcp-201 | DHCP server of the Users-MAB segment | Volume CCI | See Volume CCI | See Volume CCI |
| radius-201a | RADIUS server | Volume CCI | `10.200.0.42` | `fd00:db8:201::20a` |
| syslog-201a | Central syslog, TLS over TCP | Volume CCI | `10.200.0.45` | `fd00:db8:201::20d` |
| ntp-201a | NTP server 1 | Volume CCI | `10.200.0.47` | `fd00:db8:201::20f` |
| ntp-201b | NTP server 2 | Volume CCI | `10.200.0.48` | `fd00:db8:201::210` |
| files-201 | SFTP server, for EMS database backups | Volume CCI | `10.200.0.51` | `fd00:db8:201::213` |
| ca-201 | Lab certificate authority, which stands in for the DoD PKI | Volume CCI | `10.200.0.52` | `fd00:db8:201::214` |
| admin-201 | Administrator workstation | Volume CCI | `10.200.0.74` | `fd00:db8:201::30a` |

Each endpoint has a reserved address on the Users-MAB segment, so that the evidence and the firewall rules can name it. The first seven are reservations in the DHCP scope of `dhcp-201`, `10.200.0.115` to `10.200.0.121`, and the Chromebook has the first static address after the scope. Only three endpoints register at a time with the trial license. If the 802.1X and MAB labs of Volume CCI run in the same build, their test endpoints take addresses from the same scope, so run one set of endpoints at a time.

### How prerequisites map to this lab

Each prerequisite of [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md) needs a host or a service in the lab.

| ID | Prerequisite | Lab host or service |
| --- | --- | --- |
| P1 | A zero trust network access (ZTNA) or endpoint protection platform (EPP) license applied to EMS for each managed endpoint (EPP includes every ZTNA feature) | The trial license of `ems-204`, activated through FortiCloud in Lab 999.6, for three endpoints at a time. A purchased ZTNA or EPP license replaces it |
| P2 | An EPP license for the endpoints that use the EPP-only features | Not built in this lab unless your license includes EPP. The software inventory step of Lab 2.14 needs it |
| P3 | A supported EMS host or platform: Ubuntu 22.04 or 24.04 LTS, Red Hat Enterprise Linux 9 with an active Red Hat subscription, or CentOS Stream 9 (Windows Server for EMS 7.0 and 7.2), with at least 6 virtual CPUs, 12 GB RAM, and 80 GB free disk, no other installed services, and not a domain controller; or a virtualization platform for the EMS VM image, or Docker Compose or Kubernetes | `ems-204`, built on Ubuntu 24.04, Ubuntu 22.04, RHEL 9, or CentOS Stream 9 (Labs 999.2 to 999.5). RHEL 9 needs your own Red Hat subscription |
| P4 | Internet access from the EMS host during installation and upgrades: the Linux distribution, PostgreSQL, and other package repositories, and FortiCloud (or, in an air-gapped network, the dependencies bundle or an HTTP proxy) | The uplink of `gw-201` to the internet, open for `ems-204` during Labs 999.2 to 999.6 and during an upgrade |
| P5 | Access from EMS to the FortiGuard servers (or a FortiManager that serves FortiClient software and signatures) | The same uplink, open for `ems-204` when a lab builds a FortiClient installer or updates signatures (Lab 2.15) |
| P6 | DoD-approved network time (NTP) servers configured as the time source of the EMS host | `ntp-201a` and `ntp-201b`, as the time sources of the operating system of `ems-204` |
| P7 | A DNS name (FQDN) for EMS and server certificates for it from a DoD-approved CA for the web server (GUI, installer downloads, and websocket) and endpoint control services | The name `ems-204.lab204.example` in the DNS of `dc-204`, and a web server certificate and an endpoint control certificate from `ca-201` |
| P8 | The DoD PKI root and intermediate CA certificates (the issuing CA chain of each server certificate that EMS or FortiClient validates) | The CA certificate of `ca-201`, which stands in for the DoD PKI chain |
| P9 | A code signing certificate from a DoD-approved CA, with its password, and a timestamp server | A code signing certificate from `ca-201`. No timestamp server is built: Lab 2.15 says what that leaves untested |
| P10 | A custom intermediate CA certificate and private key (PEM or PKCS12) from the organization's PKI, and FortiOS 7.6.3 or later on the FortiGates | Not built in this lab. `ca-201` can issue the intermediate CA, and `fgt-202` then needs FortiOS 7.6.3 or later |
| P11 | A remote backup server reachable over SCP or SFTP (or FTP from emscli), with a user that has write access to the target location | `files-201`, with an account and a directory for the backups of `ems-204` |
| P12 | A second EMS VM (and, from 7.4.6, witness database nodes) on a virtualization platform, deployed as a new 7.4.5 or later EMS VM HA deployment, with hostnames set | `ems-204b`, optional, deployed from the EMS VM image with `ems-204` for Lab 2.17. The witness nodes are not built |
| P13 | An Elasticsearch cluster running Elasticsearch 8.14.0 or later, with an API key for EMS (and its CA certificate when the cluster checks client certificates) | Not built in this lab. Lab 2.10 names the All Events page and does not test it |
| P14 | An SMTP server that accepts mail from EMS over SMTPS or STARTTLS, with a certificate from a CA in the certificate store of the EMS host | `mail-202`, with an account for `ems-204` and a mailbox for the ISSO |
| P15 | A FortiAnalyzer (or FortiAnalyzer Cloud) that accepts logs from the endpoints and from EMS, with EMS added as an authorized device; or a syslog server for FortiClient logs | `faz-202` if the lab of Volume CCII has it, and `syslog-201a` for the FortiClient logs |
| P16 | An Active Directory domain (AD DS) reachable over LDAPS with a server certificate, a bind account for the read-only connection, and DNS resolution of the domain for Kerberos | `dc-204`, the domain `lab204.example`, over LDAPS with a certificate from `ca-201` |
| P17 | A Microsoft Entra ID tenant with EMS or the FortiGate registered as an application (Entra ID-joined endpoints for seamless autoconnect, and Windows Hello for Business for its logon) | Not built in this lab: an Entra ID tenant is a cloud service outside the lab network |
| P18 | A SAML identity provider (FortiAuthenticator, FortiGate, Entra ID, Okta, or AD FS), preferably one that enforces CAC | `fgt-202` as the SAML identity provider, with its users from `dc-204` or `ds-204`. It does not enforce CAC, because the lab has no CAC |
| P19 | A RADIUS server with EMS as a client (shared secret) and PAP, CHAP, or EAP-MD5 | `radius-201a`, with `10.200.0.59` as a client |
| P20 | A FortiGate connected to EMS through the FortiClient EMS Fabric connector and authorized in EMS (FortiOS 6.2.0 or later for dynamic endpoint groups, 7.0.0 or later for the ZTNA device certificate) | `fgt-202`, connected to `ems-204` through the Fabric connector and authorized in EMS (Lab 999.9) |
| P21 | A FortiGate IPsec VPN gateway (IKEv2; FortiClient 8.0.0 supports only IKEv2) or SSL VPN gateway configured to match the Remote Access profile, with a server certificate from a DoD-approved CA | `fgt-202`, as an IKEv2 IPsec VPN gateway with a server certificate from `ca-201` (Lab 999.9). It needs a licensed FortiGate-VM, because an evaluation license does not offer the AES-256 and SHA-384 that the labs use |
| P22 | A FortiGate ZTNA access proxy (ZTNA server and ZTNA rules) for the ZTNA destinations, on FortiOS 7.0.0 or later | `fgt-202`, as the ZTNA access proxy (Lab 999.9) |
| P23 | FortiToken Mobile on the users' Android or iOS devices, with tokens and push notification configured on the FortiGate | Not built in this lab: FortiToken Mobile needs tokens and a phone |
| P24 | CAC smart cards with user certificates from the DoD PKI, and smart card readers on the endpoints (FortiClient (Linux) does not support smart cards; FortiClient finds the certificate only for the user who was logged on when the card was inserted) | Not built in this lab: it has no CAC and no reader. A user certificate from `ca-201` in the certificate store of the endpoint stands in, and Labs 3.2 and 4.6 say what that leaves untested |
| P25 | An endpoint operating system on which FortiClient supports the module: Vulnerability Scan on Windows, Windows Server, macOS, and Linux (not iOS or Android); ZTNA TCP forwarding on the desktop platforms, while iOS and Android support only the ZTNA HTTPS proxy with the ZTNA certificate pushed through an MDM; smart card authentication not on Linux | The endpoints `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r`, `fct-204i`, `fct-204a`, and `fct-204c` (Labs 999.10 to 999.17) |

## Design Considerations

- **Reuse before you build.** The hosts of Volumes CCI and CCII already meet the prerequisites for time, certificates, backup, mail, logging, RADIUS, and the FortiGate. Building them twice would give two certificate authorities and two sources of time to keep apart.
- **One EMS flavor at a time.** The four builds of `ems-204` share a name, an address, and certificates. Keep each as its own virtual machine with its own `baseline-204` snapshot, and start only one.
- **Three endpoints at a time.** With the trial license, pick the three endpoint types a lab needs, and deregister an endpoint in *Endpoints > All Endpoints* before you start a fourth.
- **Physical endpoints are optional.** macOS runs only on Apple hardware, and the iOS, Android, and Chromebook endpoints are devices. Connect them to the Users-MAB segment through a switch port or an access point of your own, or leave them out and record that their rows were not tested.
- **Keep the lab closed.** The lab network must not reach a production network. The outward steps are the installation of EMS, its FortiCloud license, FortiGuard downloads, and the app stores of the mobile endpoints. Close the uplink for `ems-204` again when a lab does not need it.
- **One baseline for this volume.** The snapshots of `ems-204`, `dc-204`, `ds-204`, and the endpoints are named `baseline-204`. `fgt-202` gets a `baseline-204` snapshot besides the one of Volume CCII. A lab that changes a reused host of Volume CCI puts it back by hand.

## Implementation and Automation

### Addressing and naming rules

Host names end in `-204` for the hosts this volume adds, in `-202` for hosts of Volume CCII, and in `-201` for hosts of Volume CCI. The last letter of an endpoint name is its operating system type: `w` Windows, `s` Windows Server, `m` macOS, `u` Ubuntu, `r` Red Hat family, `i` iOS or iPadOS, `a` Android, and `c` Chromebook. The DNS zone and the Active Directory domain are `lab204.example`, the VPN gateway name of `fgt-202` is `vpn-204.lab204.example`, the suffix of `ds-204` is `dc=ds204,dc=example`, the FQDN of EMS is `ems-204.lab204.example`, and the snapshot is `baseline-204`.

The lab scripts of [Volume CMI](../../volume-901-lab-selector/README.md) build the reused hosts of Volume CCI, and its Lab Selector plans a build for the labs of this volume. [Open it with the FortiClient and EMS lab set selected](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/downloads/volume-901-lab-selector/lab-scripts/selector/lab-selector.html?sets=forticlient-ems), or select that lab set on the page. The scripts do not build the hosts of this chapter, which you deploy by hand in the labs below.

### Evidence

Save the output that each lab's **Evidence** line names in `evidence/<lab>/<ems-flavor>/<endpoint>/<date>/` on `admin-201`, for example `evidence/3.1/rhel9/fct-204w/`. Put the output of `sudo emscli system get info` at the top of each file, with the FortiClient version and the operating system of the endpoint, and replace passwords, keys, and secrets with `<SECRET>`. A lab that uses no endpoint leaves that folder level out.

## Validation and Troubleshooting

The lab is at its baseline when these checks pass without an edit:

- `ems-204.lab204.example` resolves to `10.200.0.59` on `admin-201` and on each endpoint, and the EMS console opens over HTTPS from `admin-201`.
- `sudo emscli system get info` on `ems-204` shows the EMS version and the operating system of the flavor you started.
- *Dashboard > Status* shows an active license, and *Endpoints > All Endpoints* shows the endpoints of the run as connected.
- *Fabric & Connectors > Fabric Devices* shows `fgt-202` as authorized.
- The checks of Lab 999.1 pass.

| Symptom | Cause | Fix |
| --- | --- | --- |
| The EMS installer stops | The host is too small, has another service installed, or cannot reach the package repositories or FortiCloud | Check the size against P3, and open the uplink of `gw-201` for `10.200.0.59` |
| The console opens by address and not by name | `admin-201` does not use `dc-204` as its DNS server, or the record is missing | Add the record on `dc-204`, and point the resolver at `10.200.0.60` |
| An endpoint does not register | Port 8013 is closed on the path, the connection key differs, the license has no free seat, or the endpoint does not trust `ca-201` | Check the rule on `gw-201`, the key, the License Information widget, and the certificate store of the endpoint |
| A fourth endpoint is refused | The trial license covers three endpoints | Deregister one in *Endpoints > All Endpoints* |
| `fgt-202` does not appear under Fabric Devices | The Fabric connector on the FortiGate does not point at `ems-204.lab204.example`, or the two do not trust each other's certificates | Check the connector on the FortiGate, then authorize the device in EMS |
| The IPsec tunnel does not come up | `fgt-202` has an evaluation license, or its proposals do not match the Remote Access profile | Use a licensed FortiGate-VM, and compare phase 1 and phase 2 on both sides |

## Security and Best Practices

- Keep the lab network apart from production, and keep the lab's secrets out of production systems.
- Generate the passwords, keys, and the connection key for a run, write them as `<SECRET>` in the evidence, and delete them from every host when the run ends.
- Use your own FortiCloud account, Red Hat subscription, and app store accounts, and do not share their passwords or tokens with anyone, including an assistant.
- Never register a production endpoint with `ems-204`, and never install a lab installer on a production endpoint. EMS changes the endpoints it manages.
- Take the snapshot before a lab that can lock you out, such as Labs 2.3, 2.6, and 3.2.
- Shut the virtual machines down when the lab is idle.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md) for the prerequisites this lab provides.
- [Volume CCI, Chapter 999](../../volume-201-fortiswitch-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md) for the lab network, the reused service hosts, and how they are built.
- [Volume CCII, Chapter 999](../../volume-202-fortianalyzer-stig-and-srg-mapping/chapters/999-shared-lab-infrastructure.md) for `fgt-202`, `mail-202`, and `faz-202`.
- Fortinet, *FortiClient EMS 8.0.0 Administration Guide* (installation, license types, and required services and ports), *FortiClient EMS 8.0.0 CLI Reference*, the *FortiClient 8.0.0 Administration Guide*, and the release notes of FortiClient for each operating system (Fortinet Document Library). Chapter 01 has no command for the installation of EMS or FortiClient.
- The FortiOS Administration Guide of the release on `fgt-202`, for the Fabric connector, the IPsec VPN gateway, the ZTNA access proxy, and the SAML identity provider.
- The documentation of Windows Server (AD DS) and of 389 Directory Server, for `dc-204` and `ds-204`.

**Knowledge checks:**

1. Why do the four builds of `ems-204` share one name and one address?
2. Why can only three endpoints register at a time, and what do you do before you start a fourth?
3. Which role does `ds-204` have in this lab, and why is it not simply an EMS authentication server?
4. Which prerequisites of Chapter 01 are not built in this lab, and why?
5. What does a tunnel inside the lab network prove, and what does it not prove?

## Hands-On Lab

**Shared prerequisites.** The lab of Volume CCI, built through its Labs 999.1 and 999.2, so that the gateway, the DHCP server, and the service hosts run. `fgt-202` and `mail-202` of Volume CCII, built as that volume's Chapter 999 describes. A hypervisor with room for `ems-204` (6 virtual CPUs, 12 GB of RAM, 80 GB of disk), two small directory servers, and three endpoints at a time. The EMS 8.0 installer and the FortiClient 8.0 installers, which you download from the vendor with your own account, and a FortiCloud account. **Cost:** none with the trial license of EMS. RHEL 9 needs a Red Hat subscription, Windows needs its own licenses or evaluation media, a licensed FortiGate-VM is needed for the VPN labs, and the macOS, iOS, Android, and Chromebook endpoints are hardware you already have.

### Lab 999.1 — Prepare the reused servers for the new hosts

**Goal.** Each reused server accepts the hosts of this volume before they exist, so the requirement labs do not stop at the server.

1. Confirm that the lab of Volume CCI runs: from `admin-201`, ping `10.200.0.33` and each reused host of the address plan.
2. On `ca-201`, issue a web server certificate and an endpoint control certificate for `ems-204.lab204.example`, a code signing certificate, LDAPS certificates for `dc-204` and `ds-204`, a server certificate for the VPN gateway and ZTNA proxy of `fgt-202`, and a user certificate for a test VPN user. Note where the CA certificate is published.
3. On `radius-201a`, add `10.200.0.59` as a client with a shared secret and PAP, CHAP, or EAP-MD5, which are the methods EMS offers, and add a test administrator.
4. On `ntp-201a` and `ntp-201b`, confirm that they answer `10.200.0.59`.
5. On `syslog-201a`, confirm that the listener takes TLS on TCP from the Users-MAB segment, for the FortiClient logs.
6. On `files-201`, create an account and a directory for the backups of `ems-204`.
7. On `mail-202`, create an account for `ems-204` and a mailbox for the ISSO.
8. On `dhcp-201`, reserve the addresses of the address plan for the endpoints, by the MAC address of each.
9. On `gw-201`, allow the Users-MAB segment to reach `ems-204` on the ports that *Required services and ports* of the EMS Administration Guide lists for endpoints, and `fgt-202` for IKE, IPsec, and the ZTNA proxy. Allow `10.200.0.59` out through the uplink for the installation.

**Expected result.** Every reused server has what the labs name, and you hold the certificates and secrets.

### Lab 999.2 — Build ems-204 on Ubuntu 24.04 LTS

**Goal.** `ems-204` runs EMS 8.0 on Ubuntu 24.04 LTS and answers on `10.200.0.59`.

1. Create a virtual machine with 6 virtual CPUs, 12 GB of RAM, and an 80 GB disk, with one adapter on the Lab-Services segment. Install Ubuntu Server 24.04 LTS with no other services.
2. Give it the address `10.200.0.59/27`, the default route `10.200.0.33`, the DNS server `10.200.0.60`, and the host name `ems-204`. Point its time service at `ntp-201a` and `ntp-201b`.
3. Install EMS 8.0 with the installer, as the EMS 8.0.0 Administration Guide describes for Ubuntu. To run Lab 2.2, install with the `enable_fips` installation parameter, because FIPS mode is set at installation.
4. Record the result.

   ```text
   sudo emscli system get info
   ```

**Expected result.** The output shows the EMS version, the FIPS state, Ubuntu 24.04, and the kernel, and the console answers on `https://10.200.0.59`.

### Lab 999.3 — Build ems-204 on Ubuntu 22.04 LTS

**Goal.** The same server on Ubuntu 22.04 LTS.

1. Shut down any other build of `ems-204`. Repeat Lab 999.2 on a new virtual machine with Ubuntu Server 22.04 LTS.
2. Record `sudo emscli system get info`, and note every installation step that differed from Ubuntu 24.04.

**Expected result.** The output names Ubuntu 22.04. The host is assessed against the Ubuntu 22.04 LTS STIG (Chapter 01).

### Lab 999.4 — Build ems-204 on Red Hat Enterprise Linux 9

**Goal.** The same server on RHEL 9, the flavor closest to a DoD build.

1. Shut down any other build of `ems-204`. Create the same virtual machine with RHEL 9, and register it with your own Red Hat subscription, which P3 requires.
2. Set the address, the route, the DNS server, the host name, and the time sources as in Lab 999.2.
3. Install EMS 8.0 as the Administration Guide describes for RHEL, with `enable_fips` if you run Lab 2.2.
4. Record `sudo emscli system get info`, and note every step that differed from Ubuntu.

**Expected result.** The output names RHEL 9. The host is assessed against the RHEL 9 STIG (Chapter 01).

### Lab 999.5 — Build ems-204 on CentOS Stream 9

**Goal.** The same server on CentOS Stream 9, which has no STIG.

1. Shut down any other build of `ems-204`. Repeat Lab 999.4 with CentOS Stream 9. It needs no subscription.
2. Record `sudo emscli system get info`.

**Expected result.** The output names CentOS Stream 9. Chapter 01 says to use RHEL 9 or Ubuntu for a DoD deployment, or to assess CentOS Stream against the General Purpose Operating System SRG, so record this flavor as a comparison build.

### Lab 999.6 — License and first setup of EMS

**Goal.** The flavor of `ems-204` you started has an active license, the lab's certificates, and a console that only `admin-201` reaches. Repeat this lab on each flavor.

1. Open the console from `admin-201`, log on as the built-in admin, and set its password.
2. License EMS through your FortiCloud account with the trial license, and check *Dashboard > Status* (System Information).
3. Upload the two certificates of Lab 999.1 under *System Settings > EMS Server Certificates*, and choose them under *System Settings > EMS Settings* (Webserver Certificate, Endpoint Control Certificate).
4. Limit the console to the administrator workstation.

   ```text
   sudo emscli config set console --allowed.hosts 10.200.0.74
   ```

5. Close the uplink of `gw-201` for `10.200.0.59` until a lab needs FortiGuard.

**Expected result.** The console opens from `admin-201` by the name `ems-204.lab204.example` with a certificate that chains to `ca-201`, and the license is active.

### Lab 999.7 — Build the domain controller dc-204

**Goal.** An Active Directory domain with LDAPS, and DNS for the lab.

1. Install Windows Server on a virtual machine at `10.200.0.60/27` and promote it to the first domain controller of `lab204.example`, with DNS.
2. Add the DNS records of `ems-204`, `dc-204`, `ds-204`, and the VPN gateway name of `fgt-202`.
3. Install the LDAPS certificate of Lab 999.1, and create a bind account, a group for EMS administrators with two test administrators, and two test users for the endpoints.

**Expected result.** An LDAPS connection from `admin-201` to `dc-204` validates against `ca-201`, and the names resolve.

### Lab 999.8 — Build the 389 Directory Server ds-204

**Goal.** A Linux directory with LDAPS, for the users of `fgt-202` and `radius-201a`.

1. Install 389 Directory Server on a small Linux virtual machine at `10.200.0.61/27`, with the suffix `dc=ds204,dc=example`.
2. Install the LDAPS certificate of Lab 999.1, and create a bind account, a group, and two test users.
3. Point `radius-201a` at `ds-204` as a user store, if your RADIUS server takes one.

**Expected result.** An LDAPS search from `admin-201` returns the test users, and the certificate validates against `ca-201`.

### Lab 999.9 — Prepare the FortiGate fgt-202

**Goal.** `fgt-202` is the Fabric device, the VPN gateway, the ZTNA access proxy, and the SAML identity provider of the labs. The FortiOS commands are in the FortiOS documentation, not in this volume.

1. Start `fgt-202`, take a snapshot named `baseline-204`, and install the server certificate and the CA certificate of Lab 999.1.
2. Add the FortiClient EMS Fabric connector with the name `ems-204.lab204.example`, then authorize the FortiGate in EMS under *Fabric & Connectors > Fabric Devices*.
3. Configure an IKEv2 IPsec VPN gateway for remote users with AES-256, SHA-384, Diffie-Hellman group 16 or higher, PFS, and key lifetimes of 28800 seconds or less, with no split tunnel. Chapter 01 gives the client side of each value.
4. Add `dc-204` and `ds-204` as LDAP servers over LDAPS, and `radius-201a` as a RADIUS server.
5. Configure a ZTNA server and a ZTNA rule for one test destination, for example the HTTPS console of `files-201`.
6. Configure the FortiGate as a SAML identity provider for the EMS console, with the test administrators of `dc-204`.

**Expected result.** `fgt-202` shows as authorized in EMS, and its VPN gateway, ZTNA server, and identity provider are ready for the labs.

### Lab 999.10 — Build the Windows 11 endpoint fct-204w

**Goal.** A Windows 11 endpoint that registers with `ems-204`. It is the endpoint with the full set of modules.

1. Install Windows 11 on a virtual machine on the Users-MAB segment, join it to `lab204.example`, and log on as a test user.
2. In EMS, create a FortiClient installer under *Deployment & Installers > FortiClient Installer*, which needs the uplink of P5.
3. Install the CA certificate of `ca-201` and the installer on the endpoint, and register it with `ems-204.lab204.example`.
4. Check the endpoint under *Endpoints > All Endpoints*.

**Expected result.** `fct-204w` shows as connected, with its FortiClient version and its user.

### Lab 999.11 — Build the Windows Server endpoint fct-204s

**Goal.** The same on Windows Server.

1. Repeat Lab 999.10 with Windows Server on a virtual machine named `fct-204s`.
2. Note the modules that are missing. Chapter 01 records that the Application Firewall is not available on Windows Server.

**Expected result.** `fct-204s` shows as connected.

### Lab 999.12 — Build the macOS endpoint fct-204m

**Goal.** The same on macOS, on Apple hardware.

1. Connect a Mac to the Users-MAB segment, trust the CA certificate of `ca-201`, and install the FortiClient (macOS) installer that EMS built.
2. Register it with `ems-204.lab204.example`, and grant the system permissions that the FortiClient (macOS) release notes list.

**Expected result.** `fct-204m` shows as connected. If you have no Mac, record that the macOS rows were not tested.

### Lab 999.13 — Build the Ubuntu endpoint fct-204u

**Goal.** The same on Ubuntu with FortiClient (Linux).

1. Install an Ubuntu release that the FortiClient (Linux) 8.0 release notes list, on a virtual machine on the Users-MAB segment.
2. Create the FortiClient (Linux) installer in EMS (Chapter 01 records this from EMS 7.4.0), install it, trust `ca-201`, and register.
3. Note what Linux does not have. Chapter 01 records no smart card support and no Application Firewall on FortiClient (Linux).

**Expected result.** `fct-204u` shows as connected.

### Lab 999.14 — Build the Red Hat family endpoint fct-204r

**Goal.** The same on each Red Hat family distribution that the FortiClient (Linux) release notes list.

1. Repeat Lab 999.13 with a Red Hat family distribution, with the RPM installer.
2. Repeat it for each further distribution you assess, on a new virtual machine with the same name, one at a time.

**Expected result.** `fct-204r` shows as connected, and the evidence names the distribution and its release.

### Lab 999.15 — Build the iOS or iPadOS endpoint fct-204i

**Goal.** A mobile endpoint with the FortiClient app.

1. Connect an iPhone or iPad to the Users-MAB segment through an access point of your own, trust `ca-201`, and install the FortiClient app from the App Store.
2. Register it with `ems-204.lab204.example`.
3. Note the limits. Chapter 01 records that iOS has no Vulnerability Scan, and supports only the ZTNA HTTPS proxy, with the ZTNA certificate pushed through an MDM.

**Expected result.** `fct-204i` shows as connected. If you have no device, record that the iOS rows were not tested.

### Lab 999.16 — Build the Android endpoint fct-204a

**Goal.** The same on Android.

1. Repeat Lab 999.15 with an Android device and the FortiClient app from Google Play. Chapter 01 records the same limits for Android, and no Application Firewall.

**Expected result.** `fct-204a` shows as connected, or the rows are recorded as not tested.

### Lab 999.17 — Build the Chromebook endpoint fct-204c

**Goal.** A Chromebook managed through the Google domain and the Web Filter extension.

1. Leave Chromebook management on in *System Settings > Feature Select* for this lab only. Lab 2.16 turns it off.
2. Add your Google domain and enroll a Chromebook, as the EMS Administration Guide describes. This needs a Google Workspace domain of your own and the Chromebook services certificate.

**Expected result.** `fct-204c` shows in EMS. Most labs do not use it, because the Chromebook rows of Chapter 01 cover only Chromebook management and the Web Filter extension. If you have no Chromebook or domain, record that it was not tested.

### Lab 999.18 — Take the baseline and reset to it

**Goal.** A saved state that every requirement lab starts from, for each flavor of `ems-204`.

1. Back up the EMS database off the server.

   ```text
   sudo emscli execute backup --remote.file <FILE> --remote.ip 10.200.0.51 --remote.user <USER> --compress.type zip --backup.password <PASSWORD>
   ```

2. Snapshot the running flavor of `ems-204`, `dc-204`, `ds-204`, `fgt-202`, and the virtual endpoints. Name each snapshot `baseline-204`.
3. To reset between labs, restore the `baseline-204` snapshots. Put back by hand anything a lab changed on a reused host of Volume CCI or on `mail-202`, and re-register a physical endpoint if EMS no longer knows it.
4. In `evidence/` on `admin-201`, add a text file with the output of `sudo emscli system get info` for each flavor, the license, the endpoints and their FortiClient versions, the hypervisor, and where the lab's secrets are stored, not their values.

**Expected result.** After a reset, the checks under *Validation and Troubleshooting* pass without an edit.

### Cleanup

When a run of labs ends, delete the lab's secrets from every host, deregister the endpoints, remove the client entries for `10.200.0.59` from the reused servers if EMS will not return, restore the snapshot of `fgt-202` that Volume CCII uses, and shut the virtual machines down.

## Lab Verification

Complete this sign-off once Labs 999.1 to 999.18 have been run end to end. Until then, the lab is unverified: this chapter was written from Chapter 01 and from the Chapter 999 of Volumes CCI and CCII, and no host of it has been built.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter adds a FortiClient EMS 8.0 server to the lab network of Volume CCI, in a build for each of the four host operating systems, with an Active Directory domain controller, a 389 Directory Server, and an endpoint for each of the eight operating system types of FortiClient. It reuses the FortiGate-VM and the mail server of Volume CCII and the time, logging, file, RADIUS, and certificate hosts of Volume CCI, names the host or service behind each prerequisite of Chapter 01, and takes the `baseline-204` snapshots that every requirement lab returns to.

- [ ] Has prepared the reused servers and `fgt-202`.
- [ ] Has built `ems-204` on each host operating system to assess, and licensed it.
- [ ] Has built `dc-204`, `ds-204`, and the endpoints of the run.
- [ ] Has taken the `baseline-204` snapshots and can reset to them.

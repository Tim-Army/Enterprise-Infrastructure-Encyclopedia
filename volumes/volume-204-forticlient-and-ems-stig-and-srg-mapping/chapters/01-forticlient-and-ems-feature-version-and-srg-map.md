# Chapter 01: FortiClient and EMS Feature, Version, and SRG Map

## Learning Objectives

- Find the FortiClient or FortiClient EMS release that introduced a given
  feature, and tell which of the two products the release number belongs
  to.
- Map each FortiClient and EMS feature to the Unified Endpoint Management
  (UEM) Server SRG, UEM Agent SRG, or Virtual Private Network (VPN) SRG
  requirement it helps satisfy.
- Explain why the UEM SRGs are the closest match for EMS and the managed
  FortiClient agent, why the VPN SRG applies to the client's remote access
  role, and where the host operating system STIGs take over.
- Find the EMS GUI pane, the FortiClient XML setting, or the `emscli`
  command that configures each feature to meet its requirement.
- Use the map to scope an SRG-based assessment of FortiClient and EMS,
  which have no STIG of their own.
- Record the requirements that FortiClient and EMS cannot meet exactly,
  with their mitigations.

## Theory and Architecture

FortiClient is Fortinet's endpoint agent for Windows, macOS, and Linux
(with separate apps for iOS, Android, and Chromebooks). One agent provides
remote access VPN (SSL VPN and IPsec VPN), zero trust network access
(ZTNA) to applications behind a FortiGate, vulnerability scanning, web and
video filtering, malware protection (antivirus, anti-ransomware,
anti-exploit, removable media control, and sandboxing), an application
firewall, and compliance telemetry: it reports the state of the endpoint
so that it can be tagged and treated according to its security posture.
FortiClient EMS (Endpoint Management Server) is the server that manages
the agents. It deploys and upgrades FortiClient, pushes endpoint profiles
and policies to it, collects its status, software inventory, and events,
evaluates the security posture tags, and shares them with FortiGate
through the Security Fabric. This chapter treats the two together,
because neither is useful without the other and most settings are made on
EMS and enforced on the endpoint.

The pieces fit together like this:

- **FortiClient Telemetry.** Each agent registers with EMS over the
  endpoint control protocol, a TLS connection to EMS on port 8013 by
  default, optionally protected by a connection key. It sends a keepalive
  at the configured interval (60 seconds by default), reports changes, and
  receives new configuration.
- **Endpoint profiles and policies.** An *endpoint profile* holds the
  settings of one area (Remote Access, ZTNA Destinations, Web Filter,
  Video Filter, Vulnerability Scan, Malware Protection, Sandbox, Firewall,
  System Settings, and others). An *endpoint policy* combines profiles and
  assigns them to endpoint groups, AD groups, or users, with separate
  on-fabric and off-fabric profiles when on-fabric detection rules are
  used. Every profile is ultimately an XML document: the *XML
  Configuration* view of a profile shows the FortiClient XML, documented in
  the FortiClient XML Reference, and accepts settings that the GUI does
  not show.
- **Security posture tags.** Tagging rules (called Zero Trust tagging
  rules before 7.4) evaluate the endpoint's OS, software, vulnerabilities,
  certificates, and more. EMS shares the tags with FortiGate, which uses
  them in firewall and ZTNA policies, and FortiClient can allow or deny a
  VPN connection by tag.
- **The EMS server.** EMS 7.0 and 7.2 run on Windows Server with SQL
  Server. EMS 7.4.0 moved to a Linux-based model, and EMS 8.0.0 installs on
  Ubuntu 22.04 or 24.04 LTS, Red Hat Enterprise Linux 9, or CentOS Stream 9,
  with PostgreSQL, or as a VM image, a Docker Compose deployment, or a
  Kubernetes deployment. The Linux-based EMS has a command line, `emscli`,
  documented in the EMS CLI Reference from 7.4.4.

FortiClient and EMS have **no DISA STIG** (Volume CLXXII Chapter 10), so they are
assessed against SRGs, as described in Volume CLXXII Chapter 03. Volume CLXXII Chapter 10 assigns the
**host operating system STIG** to the endpoints, with the **VPN SRG** for
the client's remote access role, and the **Windows Server STIG** to the EMS
server, with the **UEM Server and Agent SRGs** as the closest match for
central endpoint management. For every FortiClient and EMS feature this
chapter gives **which FortiClient or EMS release introduced it**, **which
requirement it relates to**, and **which GUI pane, XML setting, or command
configures it to meet that requirement**.

### Where the version data comes from

Fortinet publishes no Feature Matrix for FortiClient or EMS, but it does
publish one **FortiClient & FortiClient EMS New Features Guide** per
release train: **7.0**, **7.2**, **7.4**, and **8.0** (docs.fortinet.com
lists no 7.6 train). Each guide covers both products and has an *Index*
page per release that lists the features added in that release, under
three headings: *ZTNA* (with the rows *Endpoint: Fabric Agent* and
*Endpoint: Remote Access*), which holds the FortiClient features;
*FortiClient EMS*, which holds the EMS features; and *Other*. The two
products also have separate release notes. The *What's new* page of the
**EMS release notes** only points to the New Features Guide, and the
**FortiClient (Windows) release notes** have no new-features section, so
the guides are the version source, and the release notes were used to
confirm the release lists:

- docs.fortinet.com lists FortiClient (Windows) release notes for 7.0.0 to
  7.0.14, 7.2.0 to 7.2.15, 7.4.0 to 7.4.8, and 8.0.0, and EMS release notes
  for 7.0.0 to 7.0.13 (no 7.0.5), 7.2.0 to 7.2.15 (no 7.2.11), 7.4.0 to
  7.4.8 (no 7.4.2), and 8.0.0.
- The guides list features up to 7.0.8, 7.2.5, and 7.4.8. The EMS release
  notes of the later releases that have a *What's new* page (7.0.9, 7.0.10,
  and 7.2.6 to 7.2.13) point to a guide that lists nothing for them, so
  those releases, like the rest of the later patch releases, have no
  entries.

The version column was built from the Index pages of the four guides with
these rules:

- Each linked feature is one entry, with the release of the Index heading
  it is listed under. In the 7.0 guide, whose Index is one page with a
  heading per release, the heading (FortiClient or EMS) comes from the
  guide's table of contents.
- The 7.2 Index omits one feature that the guide's table of contents lists
  for 7.2.3 (IPsec VPN autoconnect using Entra ID logon session
  information); it was added as an entry.
- The *FortiClient XML configuration changes* and *EMS CLI commands
  changes* links that the 7.4.5 to 8.0.0 Index pages list under *Other*
  point to the change logs of the XML Reference and the CLI Reference, not
  to features, and are not entries. A feature linked under two releases
  (*Zero Trust tag renamed to security posture tag*, under 7.4.0 and 7.4.3)
  is one entry, at the first release.
- The trains were maintained in parallel, so the same feature is sometimes
  listed in more than one train (the ZTNA application catalog in 7.2.5 and
  7.4.1, for example). Each listing is its own entry, and the map merges
  related entries into one row with one version per product and train.

That gives 208 entries: 29 in 7.0 (3 in 7.0.0, 9 each in 7.0.1
and 7.0.3, 3 in 7.0.6, 2 in 7.0.7, and 1 each in 7.0.2, 7.0.4, and 7.0.8),
76 in 7.2 (16 each in 7.2.0 and 7.2.1, 20 in 7.2.2, 9 in 7.2.3, 4 in
7.2.4, and 11 in 7.2.5), 87 in 7.4 (8 in 7.4.0, 20 in 7.4.1, 17 in 7.4.3,
15 in 7.4.4, 16 in 7.4.5, 7 in 7.4.6, and 4 in 7.4.8), and 16 in 8.0.0. By
product, 85 entries are FortiClient features, 122 are EMS features, and 1
(firmware maturity levels) applies to both. Each entry title was taken
from the guide and shortened where needed.

The table has two groups of rows:

- **Core platform features** (categories starting with *Core:*) are the
  long-standing capabilities that the requirements depend on: the EMS
  server, its console access, administrators, roles, session and lockout
  settings, login banner, certificates, logs, alerts, backups, and Feature
  Select; FortiClient Telemetry, profiles and policies, deployment, the
  disconnect lock, log upload, and updates; and the FortiClient remote
  access, endpoint protection, and ZTNA functions. Each one is described in
  the **FortiClient EMS 7.0.0 Administration Guide** or the **FortiClient
  7.0.0 XML Reference**, so it existed in the oldest train and is not in the
  New Features Guides. A few core rows have a different version entry,
  explained below.
- **New features** are the 208 entries of the guides, merged into
  122 rows. The categories were assigned for this chapter, and the
  titles were shortened from the guide text.

FortiClient and EMS share release numbers, so every version entry names
the product whose release introduced the feature:

| Version entry | Meaning |
| --- | --- |
| `EMS 7.0.0 or earlier` | A core EMS feature described in the EMS 7.0.0 Administration Guide, present in the oldest 7.x release |
| `FortiClient 7.0.0 or earlier` | A core FortiClient feature described in the FortiClient 7.0.0 XML Reference or the EMS 7.0.0 Administration Guide |
| `FortiClient and EMS 7.0.0 or earlier` | A core feature that needs both products (Telemetry, the disconnect lock, ZTNA) |
| `EMS 7.2.4 and later` | Introduced in EMS 7.2.4 (listed under *FortiClient EMS* in the guide); later releases and trains include it |
| `FortiClient 7.2.3 and later` | Introduced in FortiClient 7.2.3 (listed under *ZTNA*, *Endpoint: Fabric Agent* or *Endpoint: Remote Access*) |
| `FortiClient and EMS 7.4.4 and later` | Listed under *Other* for 7.4.4 (firmware maturity levels), which applies to both products |
| `EMS 7.2.5+; EMS 7.4.1+` | Listed in each of those releases; the first release listed in each product and train is shown |
| `EMS 8.0 (release not stated)` | Documented in the EMS 8.0.0 Administration Guide or CLI Reference but not in the EMS 7.0.0 Administration Guide, and in no New Features Guide (the administrator lockout settings, FIPS mode, and SNMP traps) |
| `FortiClient 8.0 (release not stated)` | Documented in the FortiClient 8.0.0 XML Reference but not in the 7.0.0 XML Reference, and in no New Features Guide (the invalid EMS certificate action and saved VPN passwords) |

Four cautions apply. First, a feature listed for one product often needs
the other: a FortiClient feature is usually configured in an EMS profile,
so it needs an EMS release that offers the setting, and many features also
need a FortiOS release on the FortiGate. Check both products and the
FortiGate before you rely on a row. Second, many FortiClient features are
specific to an operating system (Windows only, or not on Linux, for
example); the guides say which. Third, Fortinet revises the guides in
place, so a core row records a capability of the 7.0 train, but a detail
of it may have arrived in a later patch. Fourth, a row records a
capability, but its pane, XML setting, and command were checked against
the 8.0.0 documents; EMS 7.0 and 7.2 run on Windows Server, have no
`emscli`, and place some settings differently (the 7.0 guide's
*Administration > User Settings* became *Administration > Admin User
Settings*, for example).

### Where the SRG data comes from

The SRG column uses requirement IDs from the October 2026 DISA library:

| SRG column | SRG | Release | Applies to |
| --- | --- | --- | --- |
| **UEM-S** | Unified Endpoint Management Server SRG | V2R6, benchmark date 30 Sep 2026 | EMS: its administrators, sessions, audit records, cryptography, updates, and the management of endpoints (policy distribution, software deployment, inventory, and the trusted channel to the agents) |
| **UEM-A** | Unified Endpoint Management Agent SRG | V2R2, benchmark date 29 Jun 2026 | FortiClient as the managed agent: enrollment and unenrollment, accepting policies only from its server, certificates, audit records, and sending endpoint logs to a server |
| **VPN** | Virtual Private Network SRG | V3R5, benchmark date 01 Jul 2026 | FortiClient as the remote access VPN client: banner, authentication, certificate validation, IPsec and TLS cryptography, split tunneling, always-on VPN, and logout |

The two UEM SRGs come from one DISA package
(`U_UEM_Y26M10_SRG.zip`), which holds the UEM Server SRG and the UEM Agent
SRG.

**Why the UEM SRGs.** DISA has no SRG for endpoint protection platforms
or endpoint VPN managers. The UEM SRGs describe a server that enrolls
endpoints, pushes signed policies to an agent, deploys software, queries
the endpoints for their status, software, and logs, and keeps its own
accounts and audit records, and an agent that accepts that management.
That is what EMS and FortiClient do, so the **UEM Server SRG** is the
primary SRG for EMS and the **UEM Agent SRG** for the managed agent. The
UEM Server SRG also has its own requirement to disable non-essential
capabilities (UEM-S `SRG-APP-000141-UEM-000079`), so the Network Device
Management (NDM) SRG is not needed: EMS is a server application, not a
network device. The UEM SRGs were written with mobile devices in mind;
requirements about mobile device functions (wiping a work profile, for
example) have no FortiClient equivalent, and the map cites only the
requirements that EMS and FortiClient touch: 71 of the 137 rules of the
UEM Server SRG, and all 14 of the UEM Agent SRG. The requirement
reference lists the other 66 too, so that each rule of the SRG has a lab.

**Why the VPN SRG.** FortiClient is the remote access client of a
FortiGate VPN gateway. Most VPN SRG requirements are written for the
gateway and are assessed on the FortiGate (Volume CLXXII Chapter 10), but the client
must be configured to match: the IPsec proposals, Diffie-Hellman groups,
key lifetimes, and PFS of an IPsec VPN tunnel are set in the EMS Remote
Access profile, and the client is where the banner (the disclaimer
message) is shown, the gateway certificate is validated, smart cards are
used, and the tunnel is kept up. The map cites the VPN requirements that a
FortiClient setting implements or must match: 39 of the 92 rules of the
SRG. The requirement reference lists the other 53 too. They are duties of
the gateway, and their labs run on the FortiGate of the lab.

**The host operating systems.** Neither SRG covers the operating system
under EMS or FortiClient, and the map does not cite operating system
rules row by row. As Volume CLXXII Chapter 10 says, each **endpoint** is assessed
against its own operating system STIG (Windows 11, macOS, RHEL, Ubuntu,
iOS and iPadOS, and so on), and those STIGs also carry the endpoint's own
antivirus, firewall, and FIPS requirements, which FortiClient's malware
protection and firewall may help meet. The **EMS server** is assessed
against the **Windows Server STIG** for EMS 7.0 and 7.2. From EMS 7.4.0 the
server is a Linux host, so assess it against the STIG of its distribution
instead: the **RHEL 9 STIG** (V2R10 in the import) or the **Ubuntu 22.04
or 24.04 LTS STIG** (V2R10 and V1R7). CentOS Stream 9 has no STIG; use
RHEL 9 or Ubuntu for a DoD deployment, or assess CentOS Stream against the
General Purpose Operating System SRG. The map has one row for this
(UEM-S `SRG-APP-000516-UEM-000391`, configuration according to DoD
guidance, including STIGs).

The requirement IDs are the **rule version IDs** from the XCCDF files,
and the severity is the rule's severity (high = CAT I, medium = CAT II,
low = CAT III). Each feature maps to one of three kinds of relationship:

- **Implements a requirement.** The feature is how FortiClient or EMS
  meets a requirement. The EMS login banner implements the UEM Server
  banner requirement (UEM-S `SRG-APP-000068-UEM-000037`), and the
  disconnect lock implements the UEM Agent requirement to prevent
  unenrollment (UEM-A `SRG-APP-000516-UEM-100011`), for example.
- **Must be configured to meet a requirement.** The feature is in scope
  of a requirement and has to be set up correctly. An IPsec VPN tunnel must
  propose AES-256 and use Diffie-Hellman group 16 or higher (VPN
  `SRG-NET-000525-VPN-002330`, VPN `SRG-NET-000074-VPN-000250`), for
  example.
- **No direct requirement.** The feature is operational, such as a
  dashboard, a deployment option, a DNS or gateway selection improvement,
  or a protection function that no UEM or VPN requirement covers. It has
  no requirement of its own, but if it is not needed it falls under the UEM
  Server requirement to disable non-essential capabilities (UEM-S
  `SRG-APP-000141-UEM-000079`). 71 rows are of this kind. The
  endpoint protection functions (malware protection, web filtering, the
  application firewall, and sandboxing) are among them: they are often
  required by the endpoint's own STIG or by DoD policy, but not by the UEM
  or VPN SRGs.

The mapping is a starting point for an assessment, not a ruling. Confirm
it with your assessor, especially the use of the UEM SRGs for EMS and
FortiClient and the split between client and gateway VPN requirements.

### Where the commands come from

EMS is configured in its GUI, and FortiClient is configured through EMS
endpoint profiles. The command column was therefore built from the
**8.0.0** documents, the newest release: the **FortiClient EMS
Administration Guide** for every GUI pane and field, the **FortiClient XML
Reference** for every XML setting, and the **FortiClient EMS CLI
Reference** for every `emscli` command. The check was automatic: each GUI
pane had to appear in the Administration Guide, or be a heading path of its
outline (the left-pane section and the profile or page under it), and each
field label in parentheses had to appear in the guide; each XML element
had to be a documented tag that follows its parent in the reference's
samples, with a documented value; and each `emscli` command had to be a
documented command whose options and values appear in its section. All
132 GUI panes, 74 field labels, 25 XML settings, and 15 commands passed.
Read the column this way:

- **GUI:** entries name the EMS pane (*left-pane section > page or
  profile*); the text in parentheses names the fields to set, with the
  value where it matters. FortiClient settings are set in the endpoint
  profile and reach the endpoints through the endpoint policy.
- **XML:** entries give the element path below `<forticlient_configuration>`
  and the value to set, as `vpn/options/allow_personal_vpns=0`. Enter them
  in the profile's XML Configuration view (or import an XML file).
  Values in `<ANGLE_BRACKETS>` are placeholders for your own values, and a
  path to a `connection` element applies to each provisioned tunnel.
- Commands are `emscli` commands, run with `sudo` on the Linux-based EMS
  (EMS 7.4 and later) or in the EMS VM console. Statements are separated
  by `;` to fit in a table cell; enter each one on its own line.
- For **"No direct requirement"** rows, the entry shown is where the
  feature is turned off or left unconfigured when it is unused, often
  *System Settings > Feature Select* or `emscli feature set --disable`. A
  dash (**—**) means there is nothing to change: the feature is a platform
  change, a GUI change, a performance or compatibility improvement, or a
  capability that does nothing until it is configured.

Some requirements cannot be met exactly with FortiClient and EMS
settings. Record them on the checklist as open findings with mitigations,
or meet them another way:

- **Signed policies.** The UEM SRGs require EMS to sign each policy and
  FortiClient to accept only policies signed by an authorized certificate
  (UEM-S `SRG-APP-000427-UEM-000500`, UEM-S `SRG-APP-000427-UEM-000501`,
  UEM-S `SRG-APP-000427-UEM-000502`, all CAT I, and UEM-A
  `SRG-APP-000427-UEM-100007`). The guides document no signing of endpoint
  profiles or policies; they reach FortiClient over the TLS endpoint
  control connection. Install an EMS endpoint control certificate from a
  DoD-approved CA, set the FortiClient action on an invalid EMS
  certificate to deny (`endpoint_control/invalid_cert_action=deny`), keep
  the connection key, and record the finding.
- **FIPS-validated cryptography.** EMS can run in OpenSSL FIPS mode (the
  `enable_fips` installation parameter, or `EMS_FIPS_ENABLED` and `fips`
  for Docker and Kubernetes), but the guides cite no FIPS 140-3 validation
  for it (UEM-S `SRG-APP-000555-UEM-000393`, UEM-S
  `SRG-APP-000514-UEM-000389`). For FortiClient the guides document no FIPS
  mode at all, and the EMS 8.0.0 release notes list a known issue that
  the FIPS feature is unsupported but appears among the installer
  features (UEM-A `SRG-APP-000555-UEM-100014`, CAT I, and VPN
  `SRG-NET-000510-VPN-002170`). Ask Fortinet for the validation status of
  the release you deploy, rely on the operating system's validated
  modules where they apply, and record the finding.
- **Local administrator passwords.** The guides document no length,
  complexity, history, or change rules for EMS local administrator
  passwords, and do not say how they are stored (UEM-S
  `SRG-APP-000164-UEM-000094`, UEM-S `SRG-APP-000166-UEM-000096`, UEM-S
  `SRG-APP-000165-UEM-000095`, UEM-S `SRG-APP-000170-UEM-000100`, UEM-S
  `SRG-APP-000171-UEM-000101`). Only the password age is set (*Change
  password after x days*, which applies to built-in and EMS local users).
  Log administrators on through SAML SSO with an identity provider that
  enforces CAC, or through the directory, keep the built-in admin as the
  account of last resort, and give it a 15-character password by
  procedure.
- **Lockout.** *Admin Lockout Attempt* (3 by default, at most 10) locks an
  administrator out for the *Admin Lockout Period* in seconds, and the
  lockout ends when the period passes; it does not hold the account until
  an administrator releases it (UEM-S `SRG-APP-000345-UEM-000218`). Set a
  long lockout period, and let the directory or identity provider enforce
  the lockout for directory and SAML administrators.
- **Multifactor authentication.** EMS administrators get multifactor or
  CAC logon only through SAML SSO (UEM-S `SRG-APP-000149-UEM-000083`, UEM-S
  `SRG-APP-000154-UEM-000088`); the RADIUS logon added in 7.4.4 uses PAP,
  CHAP, or EAP-MD5. Use SAML with a CAC-enforcing identity provider.
- **Audit content of administrator actions.** The guides do not list
  which administrator actions EMS logs (account creation and changes,
  privileged functions, logons) or the fields of its log records, and they
  document no notification of account events (UEM-S
  `SRG-APP-000026-UEM-000015`, UEM-S
  `SRG-APP-000027-UEM-000016`, UEM-S `SRG-APP-000343-UEM-000216`, UEM-S
  `SRG-APP-000503-UEM-000378`, UEM-S `SRG-APP-000291-UEM-000165`). The EMS
  Administration Guide says to log all administrator activity for audit
  purposes.
  Send EMS system logs to FortiAnalyzer or syslog, check the records during
  the assessment, and alert on account events there.
- **Software verification.** The guides describe no digital signature
  check of EMS installers before an EMS upgrade (UEM-S
  `SRG-APP-000479-UEM-000354`, UEM-S `SRG-APP-000131-UEM-000076`), and the
  automatic upgrade to the latest patch release (added in 7.2.5) is enabled
  by default in the 8.0.0 guide. Turn
  off automatic upgrade where upgrades go through change control, verify
  each installer's hash against the Fortinet support site, and sign the
  FortiClient installers that EMS builds with your own code signing
  certificate (*Sign Software Packages*).
- **VPN client gaps.** The SSL VPN TLS version is negotiated with the
  FortiGate, and the Remote Access profile has no minimum TLS version
  setting (VPN `SRG-NET-000062-VPN-000200`, VPN
  `SRG-NET-000530-VPN-002340`); split tunneling is offered by the gateway
  (VPN `SRG-NET-000369-VPN-001620`); and the guides document no explicit
  logout message (VPN `SRG-NET-000519-VPN-002290`). Enforce TLS 1.2 or
  later and full tunnels on the FortiGate, leave the profile's split tunnel
  and network exclusion settings empty, and record the logout message as a
  finding. IPsec VPN is the better choice: from 7.4.6 EMS hides the SSL VPN
  option by default, and FortiClient 8.0.0 supports only IKEv2 for IPsec
  VPN.
- **Unenrollment.** The disconnect lock prevents users from disconnecting
  FortiClient from EMS, but two options weaken it: *Allow endpoint admin to
  disconnect without a password*, and uninstalling by an endpoint
  administrator without the key (7.2.1). Leave both off (UEM-A
  `SRG-APP-000516-UEM-100011`). FortiClient cannot wipe the device, so
  preventing the unenrollment is the option that applies.
- **SNMP traps.** EMS sends SNMP traps with a community string only
  (`emscli config set snmp`). Leave SNMP traps disabled (UEM-S
  `SRG-APP-000141-UEM-000079`).
- **Cloud services.** FortiAI (8.0.0) sends administrator queries to
  `fortiai.forticloud.com`, *Statistics Collection* (8.0.0) is enabled by
  default, the FortiGuard Forensics service uploads endpoint artifacts to
  Fortinet, and endpoints can send usage statistics. Disable each one
  unless the authorizing official approves it (UEM-S
  `SRG-APP-000141-UEM-000079`).
- **No STIG.** Without a STIG there is no DoD baseline for FortiClient or
  EMS themselves; use this map, the UEM and VPN SRGs, and the operating
  system STIGs as the baseline, and record the settings that differ from
  it.

### Prerequisites

A FortiClient or EMS feature often meets its requirement only if something
else is already in place. A **prerequisite** is anything that must exist
or be configured *before* a row's pane, XML setting, or command can meet
the requirement: a license, the EMS host or platform, internet,
FortiGuard, and NTP access for the EMS host, certificates and the CA
certificates of the DoD PKI, an external server (a backup server, an
Elasticsearch cluster, an email server, FortiAnalyzer or a syslog
server, an Active Directory domain, Microsoft Entra ID, a SAML identity
provider, a RADIUS server), a second EMS VM for HA, a FortiGate (Security
Fabric connection, VPN gateway, or ZTNA access proxy), FortiToken Mobile,
smart cards, and an endpoint operating system that supports the module.
Settings that the row's own pane or XML setting already creates are not
listed again, and neither are EMS itself, FortiClient Telemetry, and the
endpoint profiles and policies, which every endpoint row depends on.

The 25 prerequisites are listed once, with IDs, in *FortiClient and
EMS prerequisites*, and the feature map names the IDs each row needs in
its **FortiClient and EMS prerequisites** column. The list is written
for the products, not for this chapter's rows, so other chapters about
FortiClient and EMS can use the same IDs. A dash means the feature needs
nothing beyond EMS and its managed endpoints. "No direct requirement"
rows always show a dash, because their entry turns the feature off or
leaves it unconfigured, and so do the three rows whose only requirements
are the disable requirements (UEM-S `SRG-APP-000141-UEM-000079`, UEM-S
`SRG-APP-000383-UEM-000254`, UEM-S `SRG-APP-000142-UEM-000080`, VPN
`SRG-NET-000132-VPN-000450`). Four conventions keep the column readable:

- **Licenses.** The ZTNA or EPP license (P1) is listed on the
  Telemetry row (no endpoint can register without it) and on the rows
  of the functions that the license comparison names: remote access,
  ZTNA, Vulnerability Scan, security posture tags, and the Fabric
  connection. The EPP license (P2) is listed on the software inventory
  and FortiGuard outbreak alert rows; the other EPP functions (malware
  protection, the Application Firewall, cloud sandboxing) are "No direct
  requirement" rows.
- **FortiGate.** The VPN gateway (P21) is listed on every remote access
  row that configures a provisioned tunnel, the ZTNA access proxy (P22)
  on the ZTNA access rows, and the Fabric connection (P20) on the rows
  that share data with FortiGate or receive certificates from it.
- **Certificates.** The EMS FQDN and server certificates (P7) are
  listed on the console, certificate, Telemetry, and invalid certificate
  rows, and the DoD PKI CA certificates (P8) on the rows that validate a
  server certificate or install CA certificates on endpoints.
- **Platforms.** The endpoint operating system (P25) is listed only on
  the rows whose module the FortiClient feature comparison limits to
  some platforms (Vulnerability Scan, ZTNA, smart cards).

Fortinet publishes no feature matrix for FortiClient or EMS, so the
**licenses** come from the FortiClient 8.0.0 EMS Administration Guide:
*License types* (the free trial license for three endpoints, the EPP and
ZTNA per-endpoint licenses with their feature comparison, the FortiSASE
license, the FortiGuard Endpoint Forensics Analysis add-on, and the
Chromebook license) and *Licensing FortiClient* (licensing through
FortiCloud, which provides no EMS 8.0 license files). The
Chromebook license, the forensics add-on, and the FortiSASE license
cover only "No direct requirement" rows, so they are not in the table.
**Platform support** is given only where the guides state it: the EMS
host operating systems and minimum resources (P3), smart cards not on
FortiClient (Linux) (P24), and the module chart of the FortiClient 8.0.0
Administration Guide (P25), which also shows that the Application
Firewall is not available on Windows Server, Linux, iOS, or Android and
that FortiClient 8.0.0 supports only IKEv2 for IPsec VPN. Some FortiGate
features need a FortiOS release (P10, P20, P22). Check the License
Information widget, the release notes, and the feature comparison for
your exact releases and platforms before you plan on a licensed or
platform-specific feature.

During an assessment, check a row's prerequisites before its pane, XML
setting, or command: a correctly configured setting with a missing
prerequisite (endpoints that cannot register because no ZTNA license is
applied, the invalid certificate action set to deny with the default EMS
certificate, LDAPS with a certificate hostname check against a directory
whose CA is not trusted, email alerts without a reachable SMTP server,
IPsec VPN proposals that the FortiGate does not accept, a Vulnerability
Scan profile assigned to iOS devices) does not meet the requirement, and
the missing prerequisite is the finding.

## Design Considerations

- **Pick the releases first, then the features.** If your design depends
  on a feature introduced in a certain release (IPsec VPN only when
  connected to EMS in FortiClient 7.2.1, secure remote access compliance in
  FortiClient 7.2.3, the Linux-based EMS in 7.4.0, RADIUS for EMS
  administrators in 7.4.4, scheduled EMS backups in 7.4.5), that sets the
  minimum release of both products, and they must be vendor-supported
  releases (UEM-S `SRG-APP-001035-UEM-000408`).
- **Choose the EMS platform deliberately.** EMS 7.4 and later run on
  Linux; plan the host STIG (RHEL 9 or Ubuntu), FIPS mode at installation,
  and the PostgreSQL database (local or remote) together, and migrate a
  Windows Server EMS 7.2 with Fortinet's migration tool.
- **Prefer IPsec VPN and ZTNA.** Build remote access on IKEv2 IPsec VPN
  with AES-256, SHA-384, Diffie-Hellman group 16 or higher, and PFS, or on
  ZTNA, with smart card (CAC) certificates or SAML with a CAC-enforcing
  identity provider, and require the gateway to check the EMS serial number
  and the endpoint's security posture tags.
- **Lock the agent to EMS.** Deploy FortiClient from EMS installers with a
  connection key, the disconnect lock, and the invalid certificate action
  set to deny, and install the EMS certificates from a DoD-approved CA, so
  that endpoints accept configuration only from your EMS.
- **Keep EMS on the management network.** Restrict remote HTTPS access to
  allowed hosts, restrict administrators to trusted hosts, open only the
  ports in *Required services and ports*, and enable the EMS host firewall
  (UEM-S `SRG-APP-000142-UEM-000080`).
- **Send the logs out.** Send EMS system logs and FortiClient logs
  (including OS events) to FortiAnalyzer or syslog, and back up the EMS
  database weekly or more often to another system (UEM-S
  `SRG-APP-000125-UEM-000074`, UEM-S `SRG-APP-000358-UEM-000228`).
- **Turn off what is not used.** Use Feature Select to remove the features
  you do not use (Chromebooks, SSL VPN, Web Filter, forensics, FortiPAM,
  and so on), and disable personal VPNs, FortiAI, statistics collection,
  SNMP traps, and multitenancy unless they are needed.

## Implementation and Automation

### FortiClient and EMS prerequisites

What must be in place before the FortiClient and EMS features in the
feature map can meet their requirements (see *Prerequisites*). The GUI
panes, field labels, and commands were verified against the 8.0.0
documents with the same checks as the feature map; entries that are not
FortiClient or EMS settings are described in words.

[Download the prerequisites as CSV](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/data/volume-204-forticlient-and-ems-stig-and-srg-mapping/01-forticlient-and-ems-feature-version-and-srg-map-prerequisites.csv) (25 rows).

| ID | Prerequisite | What it enables | How to put it in place | Source |
| --- | --- | --- | --- | --- |
| P1 | A zero trust network access (ZTNA) or endpoint protection platform (EPP) license applied to EMS for each managed endpoint (EPP includes every ZTNA feature) | Endpoint registration (if no ZTNA license is applied, no endpoint can register to EMS), Fabric Agent telemetry, security posture tagging, the Dynamic Security Fabric connector, remote access (IPsec VPN and SSL VPN), Vulnerability Scan, and ZTNA | Buy the licenses (at least 25 endpoints), register them in FortiCloud with the EMS hardware ID, and log EMS in to FortiCloud; GUI: Dashboard > Status (License Information, License Source: FortiCare) | FortiClient 8.0.0 EMS Administration Guide, "License types" (Windows, macOS, and Linux licenses, and the EPP and ZTNA feature comparison) and "Licensing FortiClient" |
| P2 | An EPP license for the endpoints that use the EPP-only features | Antivirus, anti-ransomware, anti-exploit, cloud-based malware detection, the Application Firewall, software inventory, USB device control, the FortiClient Outbreak Detection service (FortiGuard outbreak alert rules), and FortiClient Cloud Sandbox (SaaS) | Buy EPP licenses for those endpoints (EMS applies licenses by the features enabled in each endpoint's profile); GUI: Dashboard > Status (License Information) | FortiClient 8.0.0 EMS Administration Guide, "License types" (EPP and the EPP and ZTNA feature comparison) and "FortiGuard Outbreak Alerts" (with an EPP license) |
| P3 | A supported EMS host or platform: Ubuntu 22.04 or 24.04 LTS, Red Hat Enterprise Linux 9 with an active Red Hat subscription, or CentOS Stream 9 (Windows Server for EMS 7.0 and 7.2), with at least 6 virtual CPUs, 12 GB RAM, and 80 GB free disk, no other installed services, and not a domain controller; or a virtualization platform for the EMS VM image, or Docker Compose or Kubernetes | Installing EMS (FIPS mode is chosen at installation) and assessing the host against its operating system STIG | Build the host to the System requirements and the Management capacity sizing, then install EMS on it; `emscli system get info` | FortiClient 8.0.0 EMS Administration Guide, "System requirements", "Management capacity", and "Installation parameters" (enable_fips); FortiClient EMS 7.0.0 Administration Guide (Windows Server) |
| P4 | Internet access from the EMS host during installation and upgrades: the Linux distribution, PostgreSQL, and other package repositories, and FortiCloud (or, in an air-gapped network, the dependencies bundle or an HTTP proxy) | EMS installation and upgrades, the automatic upgrade to the latest patch release, and the upgrade notifications, which EMS gets by checking FortiCloud for the latest patch release | Allow outbound access to the destinations listed for EMS installation and upgrade in Required services and ports, at least during upgrade windows; `emscli system set proxy` | FortiClient 8.0.0 EMS Administration Guide, "System requirements" (an active internet connection), "Required services and ports" (EMS installation and upgrade), and "Automatically upgrading EMS to latest patch release" (internet access is required); FortiClient & FortiClient EMS 7.4 New Features Guide, "Deploying EMS in air-gapped environments" |
| P5 | Access from EMS to the FortiGuard servers (or a FortiManager that serves FortiClient software and signatures) | Antivirus and vulnerability signature and engine updates, FortiClient installer creation and downloads, the FortiGuard outbreak alert rules, and the EMS and FortiClient upgrade and compatibility matrix signature | Allow outbound TCP 80, or TCP 443 for FortiGuard Anycast, to the FortiGuard servers and TCP 443 to forticlient-rs.forticloud.com; GUI: System Settings > FortiGuard Services (Enable SSL, Use FortiManager for client software/signature updates) | FortiClient 8.0.0 EMS Administration Guide, "Required services and ports" (FortiGuard, EMS installer creation) and "Configuring FortiGuard Services settings"; FortiClient & FortiClient EMS 7.4 New Features Guide, "FortiClient and EMS upgrade and compatibility matrix signature" |
| P6 | DoD-approved network time (NTP) servers configured as the time source of the EMS host | Accurate time stamps on EMS logs, alerts, and events | Point the time service of the EMS host at the NTP servers (an operating system setting); `emscli execute time` | FortiClient EMS 8.0.0 CLI Reference, "emscli execute time" (synch synchronizes the host time with the network time) |
| P7 | A DNS name (FQDN) for EMS and server certificates for it from a DoD-approved CA for the web server (GUI, installer downloads, and websocket) and endpoint control services | Browser trust of the EMS console, and FortiClient validation of the EMS certificate (name match, a CA trusted by the endpoint operating system, not expired), so that the invalid certificate action can be set to deny | Add the DNS record and request the certificates for the EMS FQDN; GUI: System Settings > EMS Server Certificates | FortiClient 8.0.0 EMS Administration Guide, "EMS Server Certificates" and "Adding an SSL certificate to FortiClient EMS"; FortiClient 8.0.0 Administration Guide, "Endpoint communication security" |
| P8 | The DoD PKI root and intermediate CA certificates (the issuing CA chain of each server certificate that EMS or FortiClient validates) | FortiClient validation of the VPN gateway certificate, the CA certificates that EMS installs on endpoints, and EMS validation of the LDAPS directory and SMTP server certificates | Download the CA certificates from the DoD PKI and install them in the EMS host certificate store; GUI: Endpoint Policy & Components > CA Certificates | FortiClient 8.0.0 EMS Administration Guide, "CA Certificates", "Adding an ADDS server" (Certificate for the LDAPS connection), and "Configuring SMTP Server settings" (the CA must be in the certificate store of the EMS host) |
| P9 | A code signing certificate from a DoD-approved CA, with its password, and a timestamp server | Signing of the Windows FortiClient installers that EMS creates or receives | GUI: System Settings > EMS Settings (Sign Software Packages, Timestamp server, Certificate) | FortiClient 8.0.0 EMS Administration Guide, "Configuring EMS settings" (Sign Software Packages, Timestamp server, Certificate, Password) |
| P10 | A custom intermediate CA certificate and private key (PEM or PKCS12) from the organization's PKI, and FortiOS 7.6.3 or later on the FortiGates | EMS signing the FortiClient ZTNA certificates with your own CA instead of its default ZTNA root CA | Issue the intermediate CA certificate and key from the organization's PKI, and upgrade the FortiGates to FortiOS 7.6.3 or later | FortiClient 8.0.0 EMS Administration Guide, "Uploading custom certificate and private key for ZTNA" |
| P11 | A remote backup server reachable over SCP or SFTP (or FTP from emscli), with a user that has write access to the target location | EMS database backups stored on another system | Create the backup account and directory on the server; GUI: System Settings > EMS Settings (Backup Server: Remote) | FortiClient 8.0.0 EMS Administration Guide, "Configuring EMS settings" (Scheduled Backup, Backup Server); FortiClient EMS 8.0.0 CLI Reference, "emscli execute backup" (copy service and remote user) |
| P12 | A second EMS VM (and, from 7.4.6, witness database nodes) on a virtualization platform, deployed as a new 7.4.5 or later EMS VM HA deployment, with hostnames set | The EMS VM HA cluster, in which the secondary nodes sync to the PostgreSQL database of the primary node | Deploy the VMs, set their hostnames, and join them to the primary node with the EMS VM ha commands; `emscli system set hostname`; `emscli ha get nodes` | FortiClient & FortiClient EMS 7.4 New Features Guide, "Creating an EMS VM HA cluster using the EMSCLI" and "Adding witness nodes to EMS VM HA clusters" |
| P13 | An Elasticsearch cluster running Elasticsearch 8.14.0 or later, with an API key for EMS (and its CA certificate when the cluster checks client certificates) | The Endpoints > All Events page (consolidated endpoint events) on on-premises EMS | Install EMS with the Elasticsearch parameters (elastic_api_key, elastic_ca_path), or enable the integration after installation | FortiClient 8.0.0 EMS Administration Guide, "All Events", "Installing EMS with ES integration", and "Enabling ES integration after EMS install" |
| P14 | An SMTP server that accepts mail from EMS over SMTPS or STARTTLS, with a certificate from a CA in the certificate store of the EMS host | EMS alerts and endpoint alerts by email | GUI: System Settings > SMTP Server (Server, Security: SMTPS, Send Test Email) | FortiClient 8.0.0 EMS Administration Guide, "Configuring EMS Alerts", "Configuring Endpoint Alerts", and "Configuring SMTP Server settings" |
| P15 | A FortiAnalyzer (or FortiAnalyzer Cloud) that accepts logs from the endpoints and from EMS, with EMS added as an authorized device; or a syslog server for FortiClient logs | Off-loading of FortiClient logs and Windows host events, and of EMS system logs | In FortiAnalyzer, add EMS in Device Manager with the EMS serial number; for syslog, set up a syslog server that the endpoints can reach | FortiClient 8.0.0 EMS Administration Guide, "Sending EMS system log messages to FortiAnalyzer" and "Relationship between FortiClient EMS, FortiGate, and FortiClient" (FortiClient sends logs and Windows host events to FortiAnalyzer); FortiClient 8.0.0 XML Reference (log_protocol syslog, netlog_server) |
| P16 | An Active Directory domain (AD DS) reachable over LDAPS with a server certificate, a bind account for the read-only connection, and DNS resolution of the domain for Kerberos | Directory administrators and AD groups assigned to admin roles, AD endpoint and user import, AD group tagging rules, the AD connector, and user verification with an LDAP server | GUI: Administration > Authentication Servers (LDAPS connection, Certificate hostname check) | FortiClient 8.0.0 EMS Administration Guide, "Adding an ADDS server", "AD connector", "Required services and ports" (Active Directory server connection), and "Configuring user verification with an LDAP server for authentication" |
| P17 | A Microsoft Entra ID tenant with EMS or the FortiGate registered as an application (Entra ID-joined endpoints for seamless autoconnect, and Windows Hello for Business for its logon) | The Entra ID authentication server, user verification with Entra ID, VPN autoconnect with the Entra ID logon, and Windows Hello for Business with FortiGate SAML-based IPsec VPN | Register the application in Entra ID; GUI: Administration > Authentication Servers | FortiClient 8.0.0 EMS Administration Guide, "Adding an Entra ID server", "Configuring user verification with Entra ID authentication", and "Autoconnect on logging in as an Entra ID user"; FortiClient & FortiClient EMS 7.4 New Features Guide, "Windows Hello Business support for FortiGate SAML-based IPsec VPN" |
| P18 | A SAML identity provider (FortiAuthenticator, FortiGate, Entra ID, Okta, or AD FS), preferably one that enforces CAC | SAML SSO for EMS administrators, SCIM provisioning from the identity provider, user verification with SAML, and SAML authentication for VPN with the FortiGate as the service provider | GUI: Administration > SAML SSO | FortiClient 8.0.0 EMS Administration Guide, "SAML SSO" (FortiGate, Okta, Entra ID, AD FS, and FortiAuthenticator as IdP), "Adding a SCIM server", and the user verification sections; FortiClient 8.0.0 Administration Guide, "SAML support for VPN" |
| P19 | A RADIUS server with EMS as a client (shared secret) and PAP, CHAP, or EAP-MD5 | RADIUS logon for EMS administrators | GUI: Administration > RADIUS (Client Secret, Test Connection) | FortiClient 8.0.0 EMS Administration Guide, "RADIUS" |
| P20 | A FortiGate connected to EMS through the FortiClient EMS Fabric connector and authorized in EMS (FortiOS 6.2.0 or later for dynamic endpoint groups, 7.0.0 or later for the ZTNA device certificate) | Sharing of endpoint information and security posture tags with FortiGate, FortiGate validation of the EMS-issued ZTNA certificates, distribution of the FortiGate SSL deep inspection CA certificates, and the per-VDOM and token-authenticated Fabric connections | Add the FortiClient EMS Fabric connector on the FortiGate (a FortiOS setting); GUI: Fabric & Connectors > Fabric Devices | FortiClient 8.0.0 EMS Administration Guide, "Relationship between FortiClient EMS, FortiGate, and FortiClient" and "Fabric Devices" |
| P21 | A FortiGate IPsec VPN gateway (IKEv2; FortiClient 8.0.0 supports only IKEv2) or SSL VPN gateway configured to match the Remote Access profile, with a server certificate from a DoD-approved CA | Every provisioned VPN tunnel, and the gateway side of full tunneling, SAML, FortiToken Mobile push, and the EMS serial number check (vpn-ems-sn-check) | Configure the VPN gateway on the FortiGate (FortiOS settings) | FortiClient 8.0.0 Administration Guide, "Configuring an IPsec VPN connection" (only IKEv2), "SAML support for VPN", and "Connecting VPN with FortiToken Mobile"; FortiClient & FortiClient EMS 7.2 New Features Guide (vpn-ems-sn-check in the FortiOS global settings) |
| P22 | A FortiGate ZTNA access proxy (ZTNA server and ZTNA rules) for the ZTNA destinations, on FortiOS 7.0.0 or later | ZTNA TCP forwarding and HTTPS access through the FortiGate with the device certificate that FortiClient receives from EMS | Configure the ZTNA server and rules on the FortiGate (FortiOS settings) | FortiClient 8.0.0 EMS Administration Guide, "Relationship between FortiClient EMS, FortiGate, and FortiClient" (FortiClient 7.0.0 and FortiOS 7.0.0 or later) |
| P23 | FortiToken Mobile on the users' Android or iOS devices, with tokens and push notification configured on the FortiGate | IPsec VPN with FortiToken Mobile push MFA | Assign FortiToken Mobile tokens to the VPN users on the FortiGate and enable push | FortiClient 8.0.0 Administration Guide, "Connecting VPN with FortiToken Mobile" |
| P24 | CAC smart cards with user certificates from the DoD PKI, and smart card readers on the endpoints (FortiClient (Linux) does not support smart cards; FortiClient finds the certificate only for the user who was logged on when the card was inserted) | Smart card certificate authentication for VPN | Issue the CACs and install the card readers on the endpoints | FortiClient 8.0.0 Administration Guide, "Access to certificates in Windows Certificates Stores" and "FortiClient feature comparison" |
| P25 | An endpoint operating system on which FortiClient supports the module: Vulnerability Scan on Windows, Windows Server, macOS, and Linux (not iOS or Android); ZTNA TCP forwarding on the desktop platforms, while iOS and Android support only the ZTNA HTTPS proxy with the ZTNA certificate pushed through an MDM; smart card authentication not on Linux | The module on that endpoint; an endpoint on an unsupported platform does not get the setting | Check the FortiClient feature comparison for each endpoint platform; for mobile ZTNA, set up the MDM integration; GUI: System Settings > MDM Integration | FortiClient 8.0.0 Administration Guide, "FortiClient feature comparison"; FortiClient 8.0.0 EMS Administration Guide, "Deploying ZTNA certificates to FortiClient mobile via MDM" |

### The FortiClient and EMS feature map

The SRG column uses the abbreviations defined in *Where the SRG data
comes from*: **UEM-S** is the UEM Server SRG, **UEM-A** the UEM Agent SRG,
and **VPN** the Virtual Private Network SRG. The requirement titles are
listed in the next table. The command column follows the conventions in
*Where the commands come from*.
The last column lists the IDs from *FortiClient and EMS prerequisites*.

[Download the feature map as CSV](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/data/volume-204-forticlient-and-ems-stig-and-srg-mapping/01-forticlient-and-ems-feature-version-and-srg-map-feature-map.csv) (185 rows).

| Category | Feature | Introduced (FortiClient or EMS) | SRG requirement(s) | Command to satisfy the requirement | FortiClient and EMS prerequisites | Lab |
| --- | --- | --- | --- | --- | --- | --- |
| Core: EMS platform | EMS server host: Windows Server for EMS 7.0 and 7.2; Linux (Ubuntu 22.04 or 24.04, RHEL 9, CentOS Stream 9) from EMS 7.4.0 | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000516-UEM-000391` | Assess the host against its operating system STIG (see Where the SRG data comes from) | P3 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| Core: EMS platform | Supported EMS release and EMS upgrades | EMS 7.0.0 or earlier | UEM-S `SRG-APP-001035-UEM-000408`; UEM-S `SRG-APP-000456-UEM-000330`; UEM-S `SRG-APP-000479-UEM-000354` | GUI: Dashboard > Status (System Information); `emscli execute upgrade ems --local.file <INSTALLER_FILE>` | P4 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates), [Lab 2.21](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-221--gaps-a-lockout-held-until-released-and-the-signature-check-of-ems-updates) |
| Core: EMS platform | EMS FIPS mode (OpenSSL FIPS mode, set at installation) | EMS 8.0 (release not stated) | UEM-S `SRG-APP-000514-UEM-000389`; UEM-S `SRG-APP-000555-UEM-000393`; UEM-S `SRG-APP-000179-UEM-000110`; UEM-S `SRG-APP-000412-UEM-000283` | Install with the enable_fips installation parameter; `emscli system get info fips` | P3 | [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| Core: EMS platform | Required services and ports, and the EMS host firewall | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000142-UEM-000080`; UEM-S `SRG-APP-000383-UEM-000254` | `emscli execute enable-firewall`; `emscli system set firewall deny --adapter <ADAPTER> --service <SERVICE>` | — | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| Core: EMS platform | Remote HTTPS access to the EMS console, allowed hosts, and HTTP-to-HTTPS redirect | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000191-UEM-000118`; UEM-S `SRG-APP-000412-UEM-000283`; UEM-S `SRG-APP-000439-UEM-000313` | GUI: System Settings > EMS Settings (Remote HTTPS Access: on, Redirect HTTP Request to HTTPS: on); `emscli config set console --allowed.hosts <HOST_LIST>` | P7 | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions), [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| Core: EMS platform | TLS 1.0 and 1.1 for EMS file downloads | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000014-UEM-000009` | GUI: System Settings > EMS Settings (Enable TLS 1.0/1.1: off) | — | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| Core: EMS platform | EMS server certificates (web server, endpoint control, and Chromebook services) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000427-UEM-000298`; UEM-S `SRG-APP-000191-UEM-000119`; UEM-S `SRG-APP-000605-UEM-000401` | GUI: System Settings > EMS Server Certificates; GUI: System Settings > EMS Settings (Webserver Certificate, Endpoint Control Certificate) (certificates from a DoD-approved CA) | P7 | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| Core: EMS platform | EMS database backup and restore | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000125-UEM-000074` | `emscli execute backup --remote.file <FILE> --remote.ip <HOST> --remote.user <USER> --compress.type zip --backup.password <PASSWORD>` | P11 | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| Core: EMS platform | Time stamps from the EMS host clock | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000116-UEM-000067`; UEM-S `SRG-APP-000374-UEM-000244` | `emscli execute time synch` (synchronize the host with DoD-approved time sources) | P6 | [Lab 2.13](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-213--time-the-host-clock-and-its-time-sources) |
| Core: EMS platform | Feature Select (features shown in EMS and enabled on endpoints) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000141-UEM-000079`; UEM-S `SRG-APP-000383-UEM-000254` | GUI: System Settings > Feature Select; `emscli feature set --disable --name <FEATURE>` | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default), [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| Core: EMS platform | SNMP traps from EMS (community string) | EMS 8.0 (release not stated) | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | `emscli config get snmp` (leave SNMP traps disabled) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: EMS platform | Multitenancy (multiple customer sites) | EMS 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > EMS Settings (Manage Multiple Customer Sites: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: EMS platform | Chromebook management (Google domains and the Web Filter extension) | EMS 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > Feature Select | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: EMS administration | Administrator accounts: built-in admin, EMS local, Windows, and LDAP administrators, with trusted hosts | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000148-UEM-000082`; UEM-S `SRG-APP-000151-UEM-000085`; UEM-S `SRG-APP-000329-UEM-000202` | GUI: Administration > Admin Users (Restrict Login to Trusted Hosts: on) (keep the built-in admin as the account of last resort) | — | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Core: EMS administration | Administrator roles (super, standard, endpoint, read-only, restricted, and custom roles) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000380-UEM-000251`; UEM-S `SRG-APP-000133-UEM-000078`; UEM-S `SRG-APP-000090-UEM-000051` | GUI: Administration > Admin Roles | — | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Core: EMS administration | Session expiration, disabling of inactive administrator accounts, and password age | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000295-UEM-000169`; UEM-S `SRG-APP-000003-UEM-000003`; UEM-S `SRG-APP-000025-UEM-000014`; UEM-S `SRG-APP-000174-UEM-000104` | GUI: Administration > Admin User Settings (Expire login session after x minutes: 15, Disable administrators' accounts when inactive for x days: 35, Change password after x days: 180) | — | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| Core: EMS administration | Administrator lockout after failed logons | EMS 8.0 (release not stated) | UEM-S `SRG-APP-000065-UEM-000036`; UEM-S `SRG-APP-000345-UEM-000218` | GUI: System Settings > EMS Settings (Admin Lockout Attempt: 3, Admin Lockout Period) | — | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner), [Lab 2.21](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-221--gaps-a-lockout-held-until-released-and-the-signature-check-of-ems-updates) |
| Core: EMS administration | Login banner before EMS logon | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000068-UEM-000037`; UEM-S `SRG-APP-000069-UEM-000038` | GUI: System Settings > EMS Settings (Enable login banner: on) (enter the Standard Mandatory DoD Notice and Consent Banner) | — | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| Core: EMS administration | Local administrator passwords | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000164-UEM-000094`; UEM-S `SRG-APP-000166-UEM-000096`; UEM-S `SRG-APP-000165-UEM-000095`; UEM-S `SRG-APP-000170-UEM-000100`; UEM-S `SRG-APP-000171-UEM-000101` | — (no password length, complexity, or history setting is documented; use directory accounts) | — | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| Core: EMS administration | Administrator authentication through Active Directory (LDAP or LDAPS) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000023-UEM-000012`; UEM-S `SRG-APP-000148-UEM-000082`; UEM-S `SRG-APP-000191-UEM-000117` | GUI: Administration > Authentication Servers (LDAPS connection: on, Certificate hostname check: on) | P8, P16 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius), [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Core: EMS administration | SAML single sign-on for administrators (FortiAuthenticator, FortiGate, Entra ID, Okta, AD FS) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000149-UEM-000083`; UEM-S `SRG-APP-000154-UEM-000088`; UEM-S `SRG-APP-000177-UEM-000108` | GUI: Administration > SAML SSO (use an identity provider that enforces CAC) | P18 | [Lab 2.8](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-28--multifactor-logon-saml-single-sign-on-with-the-fortigate-as-identity-provider) |
| Core: EMS administration | Fabric devices: FortiGate connections authorized by EMS | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000191-UEM-000117`; UEM-S `SRG-APP-000580-UEM-000398` | GUI: Fabric & Connectors > Fabric Devices (authorize only known FortiGates) | P1, P20 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius), [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel) |
| Core: EMS logging | EMS logs: log level and automatic clearing of logs, alerts, and events | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000089-UEM-000049`; UEM-S `SRG-APP-000090-UEM-000051`; UEM-S `SRG-APP-000120-UEM-000070` | GUI: System Settings > Logs (Log level: Info, Automatically clear logs older than) | — | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them), [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Core: EMS logging | Log Viewer | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000516-UEM-000392`; UEM-S `SRG-APP-000089-UEM-000050`; UEM-S `SRG-APP-000118-UEM-000068` | GUI: Administration > Log Viewer | — | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| Core: EMS logging | EMS alerts by email, and the SMTP server | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000474-UEM-000349`; UEM-S `SRG-APP-000108-UEM-000062`; UEM-S `SRG-APP-000191-UEM-000117` | GUI: System Settings > EMS Alerts; GUI: System Settings > SMTP Server (Security: SMTPS) | P8, P14 | [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts), [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| Core: EMS logging | Endpoint alerts (malware, vulnerabilities, out-of-date signatures and software, Telemetry disconnected by the user) | EMS 7.0.0 or earlier | UEM-A `SRG-APP-000089-UEM-100002`; UEM-S `SRG-APP-000474-UEM-000349` | GUI: System Settings > Endpoint Alerts | P14 | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts), [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts) |
| Core: Endpoint management | FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key | FortiClient and EMS 7.0.0 or earlier | UEM-S `SRG-APP-000191-UEM-000119`; UEM-S `SRG-APP-000395-UEM-000266`; UEM-S `SRG-APP-000580-UEM-000398`; UEM-S `SRG-APP-000439-UEM-000313`; UEM-A `SRG-APP-000516-UEM-100010` | GUI: System Settings > EMS Settings (FortiClient Telemetry Connection Key) (endpoints register with the EMS FQDN) | P1, P7 | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca), [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel), [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions), [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| Core: Endpoint management | Disconnect lock: Require Password to Disconnect from EMS (with silent registration and disable unregister) | FortiClient and EMS 7.0.0 or earlier | UEM-A `SRG-APP-000516-UEM-100011`; UEM-A `SRG-APP-000516-UEM-100010` | GUI: Endpoint Profiles > System Settings (Require Password to Disconnect from EMS: on); XML: `endpoint_control/disable_unregister=1` | — | [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| Core: Endpoint management | Action on an invalid EMS certificate (allow, warn, or deny) | FortiClient 8.0 (release not stated) | UEM-A `SRG-APP-000175-UEM-100008`; UEM-A `SRG-APP-000516-UEM-100006`; UEM-S `SRG-APP-000395-UEM-000266` | XML: `endpoint_control/invalid_cert_action=deny` | P7 | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage), [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel) |
| Core: Endpoint management | Keep-alive interval and offline timeout of endpoints | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000472-UEM-000347` | GUI: System Settings > EMS Settings (Keep Alive Interval, Offline Timeout) | — | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Core: Endpoint management | Endpoint policies and profiles assigned to endpoint groups | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000427-UEM-000500`; UEM-S `SRG-APP-000427-UEM-000501`; UEM-S `SRG-APP-000427-UEM-000502`; UEM-A `SRG-APP-000427-UEM-100007`; UEM-A `SRG-APP-000089-UEM-100004` | GUI: Endpoint Policy & Components > Manage Policies; GUI: Endpoint Profiles > Manage Profiles | — | [Lab 2.19](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-219--gaps-signed-policies), [Lab 3.4](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-34--gaps-signed-policies-and-fips-validated-cryptography-on-the-agent), [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| Core: Endpoint management | Endpoint list, status, and actions (quarantine, block, deregister, scan, upload logs) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000472-UEM-000347`; VPN `SRG-NET-000314-VPN-001060` | GUI: Endpoints > All Endpoints | — | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags), [Lab 4.8](04-virtual-private-network-srg-requirement-labs.md#lab-48--ending-a-session-logoff-and-disconnecting-an-endpoint-from-ems) |
| Core: Endpoint management | Software inventory of endpoints | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000472-UEM-000347` | GUI: Software Inventory > Applications | P2 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Core: Endpoint management | FortiClient installers and deployment to endpoints | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000378-UEM-000248`; UEM-S `SRG-APP-000456-UEM-000330` | GUI: Deployment & Installers > Manage Deployment; GUI: Deployment & Installers > FortiClient Installer | P5 | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing), [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| Core: Endpoint management | Code signing of Windows installers (Sign Software Packages) | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000427-UEM-000299`; UEM-S `SRG-APP-000427-UEM-000300`; UEM-S `SRG-APP-000131-UEM-000076` | GUI: System Settings > EMS Settings (Sign Software Packages: on) | P9 | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| Core: Endpoint management | CA certificates installed on endpoints | EMS 7.0.0 or earlier | UEM-A `SRG-APP-000427-UEM-100009`; UEM-S `SRG-APP-000427-UEM-000298` | GUI: Endpoint Policy & Components > CA Certificates; GUI: Endpoint Profiles > System Settings (Install CA Certificate on Client: on) | P8 | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage), [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| Core: Endpoint management | Security posture (Zero Trust) tagging rules | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Security Posture Tagging Rules | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Core: Endpoint management | On-fabric detection rules (separate on-fabric and off-fabric profiles) | EMS 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Policy & Components > On-fabric Detection Rules | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint management | Quarantine management of files and allowlist | EMS 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Quarantine Management > Files | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: FortiClient logging | FortiClient local logs: level and logged features | FortiClient 7.0.0 or earlier | UEM-A `SRG-APP-000089-UEM-100004`; UEM-A `SRG-APP-000097-UEM-100005`; UEM-A `SRG-APP-000089-UEM-100012` | GUI: Endpoint Profiles > System Settings (Level: Info, Features); XML: `system/log_settings/level=6` | — | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| Core: FortiClient logging | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory | FortiClient 7.0.0 or earlier | UEM-A `SRG-APP-000358-UEM-100013`; UEM-A `SRG-APP-000358-UEM-100003`; UEM-S `SRG-APP-000358-UEM-000228`; UEM-S `SRG-APP-000515-UEM-000390`; VPN `SRG-NET-000334-VPN-001260` | GUI: Endpoint Profiles > System Settings (Upload Logs to FortiAnalyzer/FortiManager: on, SSL Enabled: on, Send OS Events: on); XML: `system/log_settings/remote_logging/log_upload_ssl_enabled=1` | P15 | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts), [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database), [Lab 4.10](04-virtual-private-network-srg-requirement-labs.md#lab-410--off-loading-the-vpn-clients-logs) |
| Core: FortiClient agent | Signature and engine updates from FortiGuard or FortiManager | EMS 7.0.0 or earlier | UEM-S `SRG-APP-000456-UEM-000330`; UEM-S `SRG-APP-000439-UEM-000313` | GUI: System Settings > FortiGuard Services (Enable SSL: on); GUI: Endpoint Profiles > System Settings (FortiGuard Server Location) | P5 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates), [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| Core: Remote access | Provisioned SSL VPN and IPsec VPN tunnels (Remote Access profile) | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000371-VPN-001650`; VPN `SRG-NET-000510-VPN-002170`; VPN `SRG-NET-000138-VPN-000490` | GUI: Endpoint Profiles > Remote Access | P1, P21 | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| Core: Remote access | Personal VPN connections created by the user | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000132-VPN-000450`; VPN `SRG-NET-000019-VPN-000040` | GUI: Endpoint Profiles > Remote Access (Allow Personal VPN: off); XML: `vpn/options/allow_personal_vpns=0` | — | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Core: Remote access | VPN gateway certificate validation | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000580-VPN-002410`; VPN `SRG-NET-000164-VPN-000560`; VPN `SRG-NET-000355-VPN-002433` | GUI: Endpoint Profiles > Remote Access (Do Not Accept Invalid Server Certificate: on); XML: `vpn/sslvpn/options/disallow_invalid_server_certificate=1`; XML: `vpn/ipsecvpn/options/disallow_invalid_server_certificate=1` | P1, P8, P21 | [Lab 4.4](04-virtual-private-network-srg-requirement-labs.md#lab-44--validation-of-the-gateway-certificate) |
| Core: Remote access | VPN disclaimer message the user must accept | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000041-VPN-000110`; VPN `SRG-NET-000042-VPN-000120` | GUI: Endpoint Profiles > Remote Access (Disclaimer Message); XML: `vpn/ipsecvpn/connections/connection/disclaimer_msg=<DOD_NOTICE>` | P1, P21 | [Lab 4.5](04-virtual-private-network-srg-requirement-labs.md#lab-45--the-notice-and-consent-banner-before-the-tunnel) |
| Core: Remote access | Certificate and smart card (CAC) authentication for VPN | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000341-VPN-001350`; VPN `SRG-NET-000342-VPN-001360`; VPN `SRG-NET-000140-VPN-000500`; VPN `SRG-NET-000145-VPN-000510`; VPN `SRG-NET-000166-VPN-000590`; UEM-A `SRG-APP-000176-UEM-100001` | GUI: Endpoint Profiles > Remote Access (Use Smart Card Certificates: on); XML: `vpn/ipsecvpn/options/usesmcardcert=1`; XML: `vpn/ipsecvpn/connections/connection/ike_settings/authentication_method=Smartcard X509 Certificate` | P1, P21, P24, P25 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server), [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| Core: Remote access | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000512-VPN-002220`; VPN `SRG-NET-000132-VPN-000460`; VPN `SRG-NET-000074-VPN-000250`; VPN `SRG-NET-000317-VPN-001090`; VPN `SRG-NET-000230-VPN-000780`; VPN `SRG-NET-000337-VPN-001300` | GUI: Endpoint Profiles > Remote Access (DH Groups, Key Life); XML: `vpn/ipsecvpn/connections/connection/ike_settings/version=2`; XML: `vpn/ipsecvpn/connections/connection/ike_settings/dhgroup=<DH_GROUPS>`; XML: `vpn/ipsecvpn/connections/connection/ike_settings/proposals/proposal=<PROPOSAL>` (AES256 with SHA384, DH group 16 or higher, key life 28800 seconds or less) | P1, P21 | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| Core: Remote access | IPsec VPN phase 2: proposals, PFS, replay detection, and key life | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000525-VPN-002330`; VPN `SRG-NET-000063-VPN-000220`; VPN `SRG-NET-000371-VPN-001640`; VPN `SRG-NET-000147-VPN-000530`; VPN `SRG-NET-000337-VPN-001290` | GUI: Endpoint Profiles > Remote Access (Enable Replay Detection: on, Enable Perfect Forward Secrecy (PFS): on); XML: `vpn/ipsecvpn/connections/connection/ipsec_settings/pfs=1`; XML: `vpn/ipsecvpn/connections/connection/ipsec_settings/replay_detection=1`; XML: `vpn/ipsecvpn/connections/connection/ipsec_settings/key_life_seconds=<SECONDS>` | P1, P21 | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| Core: Remote access | Split tunnel and negative split tunnel (network exclusion, application based) | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000369-VPN-001620` | GUI: Endpoint Profiles > Remote Access (Split Tunnel) (leave unset, and disable split tunneling on the FortiGate) | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Core: Remote access | VPN autoconnect, always up, and VPN before logon | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000230-VPN-002436` | GUI: Endpoint Profiles > Remote Access (Show VPN before Logon: on); XML: `vpn/options/autoconnect_tunnel=<TUNNEL_NAME>` | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Core: Remote access | Disconnect IPsec VPN when the user logs off | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000518-VPN-002280`; VPN `SRG-NET-000213-VPN-000720` | XML: `vpn/ipsecvpn/options/disconnect_on_log_off=1` | P1, P21 | [Lab 4.8](04-virtual-private-network-srg-requirement-labs.md#lab-48--ending-a-session-logoff-and-disconnecting-an-endpoint-from-ems) |
| Core: Remote access | Block IPv6 traffic outside the IPsec VPN interface | FortiClient 7.0.0 or earlier | VPN `SRG-NET-000371-VPN-001650` | XML: `vpn/ipsecvpn/options/block_ipv6=1` | P1, P21 | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| Core: Remote access | Saved VPN passwords | FortiClient 8.0 (release not stated) | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | XML: `vpn/ipsecvpn/connections/connection/ui/save_password=0` | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Malware Protection: antivirus real-time protection and scans, anti-exploit, cloud-based malware detection | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Malware Protection | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Removable media access control | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Malware Protection (Removable Media Access) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Sandbox detection (FortiSandbox) | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Sandbox | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Web Filter | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Web Filter | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Application Firewall | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Firewall | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Vulnerability Scan of endpoints | FortiClient 7.0.0 or earlier | UEM-S `SRG-APP-000472-UEM-000347` | GUI: Endpoint Profiles > Vulnerability Scan; GUI: Dashboard > Vulnerability Scan | P1, P25 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Core: Endpoint protection | Single Sign-On Mobility Agent (SSOMA) for FortiAuthenticator | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings (FortiClient Single Sign-On Mobility Agent: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: Endpoint protection | Usage statistics sent to Fortinet from endpoints | FortiClient 7.0.0 or earlier | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings (Send Usage Statistics to Fortinet: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Core: ZTNA | ZTNA connection rules and ZTNA destinations (TCP forwarding through the FortiGate ZTNA access proxy) | FortiClient and EMS 7.0.0 or earlier | VPN `SRG-NET-000343-VPN-001370`; VPN `SRG-NET-000371-VPN-001650` | GUI: Endpoint Profiles > ZTNA Destinations | P1, P20, P22, P25 | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags), [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| Remote access | SSL VPN security improvements: the Do Not Warn Invalid Server Certificate option removed and off by default | FortiClient 7.0.0 and later | VPN `SRG-NET-000580-VPN-002410`; VPN `SRG-NET-000164-VPN-000560` | GUI: Endpoint Profiles > Remote Access (Do Not Accept Invalid Server Certificate: on) | P1, P8, P21 | [Lab 4.4](04-virtual-private-network-srg-requirement-labs.md#lab-44--validation-of-the-gateway-certificate) |
| User verification | Sending invitation emails to endpoint users | EMS 7.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: User Management > Invitations | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | FortiClient license and EMS communication enhancements: prohibit users from shutting down FortiClient, locally stored license expiration | EMS 7.0.0 and later | UEM-A `SRG-APP-000516-UEM-100011` | GUI: Endpoint Profiles > System Settings (Allow User to Shutdown When Registered to EMS: off); XML: `system/ui/allow_shutdown_when_registered=0` | — | [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| ZTNA | Improved TCP forwarding performance | FortiClient 7.0.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Dual stack IPv4 and IPv6 for SSL VPN, and on FortiClient (Linux) | FortiClient 7.0.1+; FortiClient 7.2.5+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | SAML authentication for SSL VPN (browser as external user agent) and IPsec VPN | FortiClient 7.0.1+; FortiClient 7.2.4+ | VPN `SRG-NET-000140-VPN-000500`; VPN `SRG-NET-000166-VPN-000580`; VPN `SRG-NET-000145-VPN-000510` | GUI: Endpoint Profiles > Remote Access (use an identity provider that enforces CAC) | P1, P18, P21 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| ZTNA | EMS distributes FortiGate SSL deep inspection CA certificates | EMS 7.0.1 and later | UEM-A `SRG-APP-000427-UEM-100009` | GUI: Endpoint Policy & Components > CA Certificates | P20 | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| Security posture tags | Zero Trust tagging rule enhancements: vulnerability severity, OS comparators, macOS 14, FortiClient version, wildcard certificate subject CN | EMS 7.0.1+; FortiClient 7.2.2+ | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Security Posture Tagging Rules | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| ZTNA | ZTNA TCP forwarding rules provisioned by EMS, and FQDN-based forwarding services | EMS 7.0.1+; FortiClient 7.0.3+ | VPN `SRG-NET-000343-VPN-001370`; VPN `SRG-NET-000371-VPN-001650` | GUI: Endpoint Profiles > ZTNA Destinations | P1, P20, P22, P25 | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags), [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| FortiGuard services | FortiGuard Outbreak Alerts service, and tagging of endpoints with specific vulnerabilities | EMS 7.0.1 and later | UEM-S `SRG-APP-000474-UEM-000349`; UEM-S `SRG-APP-000378-UEM-000249` | GUI: FortiGuard Outbreak Alerts | P2, P5 | [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts), [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| EMS logging | Diagnostic tool (EMS debug logs, optional database backup) | EMS 7.0.1 and later | UEM-S `SRG-APP-000226-UEM-000137` | GUI: Administration > Generate Diagnostic Logs | — | [Lab 2.17](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-217--failure-diagnostic-logs-and-the-state-of-the-ha-cluster) |
| Chromebook | FortiClient Cloud Chromebook support | EMS 7.0.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > Feature Select | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint protection | Anti-ransomware file backup and restoration, and FDS updates of its behavior rules | FortiClient 7.0.2 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Malware Protection (Anti-Ransomware) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| FortiClient logging | Logging to FortiAnalyzer Cloud, its configuration improvements, and the FortiAnalyzer Cloud entitlement for FortiClient Cloud | FortiClient 7.0.3+; FortiClient 7.2.0+; EMS 7.4.3+; FortiClient 7.4.3+ | UEM-A `SRG-APP-000358-UEM-100013`; UEM-S `SRG-APP-000358-UEM-000228` | GUI: Endpoint Profiles > System Settings (Upload Logs to FortiAnalyzer/FortiManager: on) | P15 | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts), [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| ZTNA | Browser as external user agent for ZTNA user authentication | FortiClient 7.0.3 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | FortiGate-powered host check for the free VPN client | FortiClient 7.0.3 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Security posture tags | Tag management and visibility; Zero Trust tags renamed security posture tags; security posture tag enhancements | EMS 7.0.3+; FortiClient 7.4.0+; EMS 7.4.3+ | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Tag Monitor | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Endpoint management | Separate endpoint profiles (Remote Access, ZTNA, Web Filter, and other profile types) | EMS 7.0.3 and later | UEM-S `SRG-APP-000380-UEM-000251` | GUI: Endpoint Profiles > Manage Profiles | — | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| EMS administration | Certificate provisioning for Active Directory LDAPS connections | EMS 7.0.3 and later | UEM-S `SRG-APP-000191-UEM-000117` | GUI: Administration > Authentication Servers (LDAPS connection: on, Certificate) | P8, P16 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| EMS platform | Redundancy using SQL Server, and Azure SQL managed instance support | EMS 7.0.3+; EMS 7.2.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| User verification | Individual onboarding, authentication server configuration for onboarding, and group assignment by invitation code | EMS 7.0.6+; EMS 7.2.0+ | UEM-S `SRG-APP-000148-UEM-000082`; UEM-A `SRG-APP-000516-UEM-100010` | GUI: System Settings > EMS Settings (Enforce User Verification: Enable, Onboarding Lockout Attempt: 3) | P16, P17, P18 | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what), [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| Licensing | User-based licensing, FortiFlex support, and removal of legacy license SKUs | EMS 7.0.6+; EMS 7.2.2+; EMS 7.4.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Forensics | FortiGuard Forensics service (on-premise EMS, macOS reports, on-demand artifact collection) and the forensics agent in FortiClient (Windows) | EMS 7.0.6+; EMS 7.2.2+; FortiClient 7.2.2+; EMS 7.4.1+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > Feature Select | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| ZTNA | ZTNA certificate serial number mismatch handling | FortiClient 7.0.7 and later | VPN `SRG-NET-000343-VPN-001370` | — | P1, P20, P22, P25 | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags) |
| Remote access | Autoconnect with Microsoft Entra ID (Azure AD) logon: SSL VPN, IPsec VPN, and ZTNA automatic login | FortiClient 7.0.7+; FortiClient 7.2.3+; FortiClient 7.4.3+ | VPN `SRG-NET-000230-VPN-002436` | GUI: Endpoint Profiles > Remote Access | P1, P17, P18, P20, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| ZTNA | Wildcard support for ZTNA FQDN rules | FortiClient 7.2.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| ZTNA | FortiGate ZTNA service portal support, and GUI for ZTNA portals and SaaS applications in ZTNA Destination profiles | FortiClient 7.2.0+; EMS 7.2.1+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > ZTNA Destinations | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| ZTNA | Inline CASB solution for SaaS applications | FortiClient 7.2.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| FortiPAM | FortiPAM integration: privileged access agent, client executable integrity check, and admin session recording | FortiClient 7.2.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings (Privileged Access Agent: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Security posture tags | FortiEDR, FortiSIEM, and Fabric connector tags for security posture checks | FortiClient 7.2.0+; EMS 7.2.5+ | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Security Posture Tagging Rules | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Remote access | Closest gateway selection for VPN, and closest PoP for IPsec VPN using GeoDNS | FortiClient 7.2.0+; FortiClient 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | VPN autoconnect and always up logic improvement | FortiClient 7.2.0 and later | VPN `SRG-NET-000230-VPN-002436` | GUI: Endpoint Profiles > Remote Access | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Remote access | Load-balanced SSL VPN and IPsec VPN gateways with one FQDN | FortiClient 7.2.0+; FortiClient 7.4.3+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Improved certificate UX | EMS 7.2.0 and later | UEM-S `SRG-APP-000427-UEM-000298` | GUI: System Settings > EMS Server Certificates | P7 | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| Security posture tags | ZTNA AD group lookup rule improvement, and DWORD and string values in registry key tagging rules | EMS 7.2.0 and later | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Security Posture Tagging Rules | P1, P16 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| EMS administration | AD connector (proxy between EMS and the AD server) | EMS 7.2.0 and later | UEM-S `SRG-APP-000191-UEM-000117` | GUI: Administration > Authentication Servers (Use Connector) | P16 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| Endpoint management | Initial FortiClient deployment changes | EMS 7.2.0 and later | UEM-S `SRG-APP-000378-UEM-000248` | GUI: Deployment & Installers > Manage Deployment | — | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| Web Filter | Web Filter and Video Filter changes: Linux support, Video Filter profile, ISDB queries, scheduling, remote categories, Referrer Host, search keyword scanning | FortiClient 7.2.1+; EMS 7.4.3+; FortiClient 7.4.3+; EMS 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Web Filter | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | FortiClient agent upgrade improvements and transparent FortiClient upgrade | FortiClient 7.2.1+; FortiClient 7.4.0+ | UEM-S `SRG-APP-000456-UEM-000330`; UEM-S `SRG-APP-000378-UEM-000248` | GUI: Deployment & Installers > Manage Deployment | — | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates), [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| SSOMA | SSOMA improvements and FSSOMA connectivity status | FortiClient 7.2.1+; FortiClient 7.4.4+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings (FortiClient Single Sign-On Mobility Agent: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Network lockdown for off-fabric endpoints (SSL VPN, then IPsec VPN with hotel mode) | FortiClient 7.2.1 and later | VPN `SRG-NET-000230-VPN-002436`; VPN `SRG-NET-000019-VPN-000040` | GUI: Endpoint Profiles > Remote Access (Network Lockdown: on) | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Remote access | IPsec VPN connection only when FortiClient is connected to EMS, with the EMS serial number in FortiOS logs | FortiClient 7.2.1 and later | VPN `SRG-NET-000343-VPN-001370`; VPN `SRG-NET-000148-VPN-000540` | — (enable vpn-ems-sn-check on the FortiGate) | P1, P21 | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags) |
| Remote access | Certificate path configuration for automated certificate selection | FortiClient 7.2.1 and later | VPN `SRG-NET-000166-VPN-000590` | GUI: Endpoint Profiles > Remote Access | P1, P21 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| Fabric connectors | FortiGate per-VDOM connection, Fabric Devices enhancements, and token (OAuth 2.0) authentication of Fabric connectors | EMS 7.2.1+; EMS 7.4.1+ | UEM-S `SRG-APP-000191-UEM-000117`; UEM-S `SRG-APP-000580-UEM-000398` | GUI: Fabric & Connectors > Fabric Devices | P1, P20 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius), [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel) |
| EMS administration | Entra ID integration (Entra ID authentication server) | EMS 7.2.1 and later | UEM-S `SRG-APP-000023-UEM-000012` | GUI: Administration > Authentication Servers | P17 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| Endpoint management | Send endpoints a one-way message | EMS 7.2.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| MDM | MDM integration for mobile ZTNA certificates: Jamf, Intune, Workspace ONE, ManageEngine, with EMS HA and multitenancy | EMS 7.2.1+; EMS 7.4.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > MDM Integration | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | FortiClient and EMS persistent connection | EMS 7.2.1 and later | UEM-S `SRG-APP-000191-UEM-000119` | GUI: System Settings > EMS Settings (Use Persistent Connections) | — | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| Endpoint management | Administrator can uninstall FortiClient without the disconnect password | EMS 7.2.1 and later | UEM-A `SRG-APP-000516-UEM-100011` | GUI: Endpoint Profiles > System Settings (Allow endpoint admin to disconnect without a password: off) | — | [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| EMS administration | SAML SSO enhancements for administrator logon | EMS 7.2.1 and later | UEM-S `SRG-APP-000149-UEM-000083` | GUI: Administration > SAML SSO | P18 | [Lab 2.8](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-28--multifactor-logon-saml-single-sign-on-with-the-fortigate-as-identity-provider) |
| Remote access | Encryption recommended by the NCSC: AES-GCM and PRF algorithms for IPsec VPN proposals | FortiClient 7.2.2 and later | VPN `SRG-NET-000525-VPN-002330`; VPN `SRG-NET-000230-VPN-000780`; VPN `SRG-NET-000510-VPN-002170` | GUI: Endpoint Profiles > Remote Access (Encryption, Authentication) | P1, P21 | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life), [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life), [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| Remote access | SSL VPN DTLS and split DNS on macOS and Linux, split DNS for IPsec VPN, and DNS resilience with the Windows NRPT | FortiClient 7.2.2+; FortiClient 7.4.8+; FortiClient 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint protection | PUA detection, and vulnerability scan on new software or PUA detection | EMS 7.2.2+; EMS 7.4.5+ | UEM-S `SRG-APP-000472-UEM-000347` | GUI: Dashboard > Vulnerability Scan | P1, P25 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| Endpoint management | Export endpoint information | EMS 7.2.2 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS administration | Password recovery for EMS administrators (PasswordRecovery tool) | EMS 7.2.2 and later | UEM-S `SRG-APP-000151-UEM-000085` | — (restrict root access to the EMS host) | — | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| EMS logging | Fortinet email server for sending alerts | EMS 7.2.2 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > SMTP Server | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint protection | Exceptions for the Firewall Detect & Block Exploits feature | EMS 7.2.2 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Firewall | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Secure remote access compliance enforcement: allow or deny VPN by security posture tag | FortiClient 7.2.3+; FortiClient 7.4.3+ | UEM-S `SRG-APP-000378-UEM-000249`; VPN `SRG-NET-000343-VPN-001370` | XML: `vpn/options/secure_remote_access=1` | P1, P21 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags), [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags) |
| Remote access | IKEv2 for FortiClient (macOS), IKEv2 on multiple protocols, and LDAP for IPsec IKEv2 VPN | FortiClient 7.2.3+; FortiClient 7.4.1+ | VPN `SRG-NET-000132-VPN-000460` | XML: `vpn/ipsecvpn/connections/connection/ike_settings/version=2` | P1, P21 | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| Remote access | IPsec VPN and ZTNA prioritized over SSL VPN; SSL VPN option hidden in EMS by default | FortiClient 7.2.3+; EMS 7.4.6+ | VPN `SRG-NET-000132-VPN-000450` | `emscli feature get --name <FEATURE>` (keep the sslvpn feature disabled) | — | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Endpoint management | Managing 3000 profiles and policies | EMS 7.2.3 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | IPsec VPN through FortiADC | FortiClient 7.2.4 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Source IP address anchoring for IPsec VPN (public IP in on-fabric detection rules) | FortiClient 7.2.4 and later | VPN `SRG-NET-000019-VPN-002435` | GUI: Endpoint Policy & Components > On-fabric Detection Rules | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| EMS logging | Sending EMS system log messages to FortiAnalyzer | EMS 7.2.4 and later | UEM-S `SRG-APP-000358-UEM-000228`; UEM-S `SRG-APP-000515-UEM-000390`; UEM-S `SRG-APP-000125-UEM-000074` | GUI: System Settings > Logs (Send system log messages externally: FortiAnalyzer) | P15 | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| Remote access | IPsec VPN with FortiToken Mobile push MFA | FortiClient 7.2.5 and later | VPN `SRG-NET-000140-VPN-000500`; VPN `SRG-NET-000145-VPN-000510` | — (configured on the FortiGate) | P1, P21, P23 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| Remote access | SAML authentication for VPN before logon | FortiClient 7.2.5 and later | VPN `SRG-NET-000230-VPN-002436`; VPN `SRG-NET-000140-VPN-000500` | GUI: Endpoint Profiles > Remote Access (Show VPN before Logon: on) | P1, P18, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown), [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| ZTNA | ZTNA application catalog, and auto-detected FortiGate non-web ZTNA applications | EMS 7.2.5+; EMS 7.4.1+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Fabric & Connectors > ZTNA Applications Catalog | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Post-installation setup wizard | EMS 7.2.5+; EMS 7.4.3+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Automatic upgrade of EMS to the latest patch release | EMS 7.2.5+; EMS 7.4.1+ | UEM-S `SRG-APP-000456-UEM-000330`; UEM-S `SRG-APP-000380-UEM-000251` | GUI: System Settings > EMS Settings (Let EMS schedule automatic upgrade); `emscli config set autoupgrade --enable false` (when upgrades must go through change control) | P4 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates), [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Endpoint management | On-fabric detection based on destination address | EMS 7.2.5+; EMS 7.4.1+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Policy & Components > On-fabric Detection Rules | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| ZTNA | JWT support for ZTNA UID and tag sharing | FortiClient 7.4.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > EMS Settings (Enable ZTNA Token: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | FortiClient (Linux) and ARM installer creation, and uploading a custom FortiClient installer | EMS 7.4.0 and later | UEM-S `SRG-APP-000378-UEM-000248`; UEM-S `SRG-APP-000131-UEM-000076` | GUI: Deployment & Installers > FortiClient Installer | P5 | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| EMS platform | Linux-based EMS model, with RHEL 9 and CentOS 9 support | EMS 7.4.0 and later | UEM-S `SRG-APP-000516-UEM-000391` | Assess the Linux host against its operating system STIG | P3 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| Fabric connectors | Access key for Security Fabric devices connecting to FortiClient Cloud | EMS 7.4.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Security posture tags | Security posture rules based on the CrowdStrike ZTA score | FortiClient 7.4.1 and later | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Security Posture Tags > Security Posture Tagging Rules | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| FortiClient GUI | FortiTray icons for on-fabric and VPN status, FortiClient GUI enhancement, and FortiClient GUI update | EMS 7.4.1+; FortiClient 7.4.1+; FortiClient 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| FortiClient logging | Sending email events from the Microsoft Exchange server | FortiClient 7.4.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| ZTNA | ZTNA destinations over UDP | FortiClient 7.4.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | IPsec VPN over TCP on Windows, macOS, and Linux | FortiClient 7.4.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | IKEv2 session resumption | FortiClient 7.4.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Remote Access (Enable Session Resumption: off) | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | FortiClient hotfix deployment via EMS | EMS 7.4.1 and later | UEM-S `SRG-APP-000456-UEM-000330` | GUI: Deployment & Installers > FortiClient Installer | P5 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| EMS platform | EMS as a VM image (KVM, VMware, then Hyper-V and VirtualBox) | EMS 7.4.1 and later | UEM-S `SRG-APP-000516-UEM-000391` | Assess the VM host as a Linux server | P3 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| EMS administration | Assign AD and local Windows server groups to admin roles | EMS 7.4.1 and later | UEM-S `SRG-APP-000023-UEM-000012`; UEM-S `SRG-APP-000380-UEM-000251` | GUI: Administration > Admin Users | P16 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius), [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Endpoint protection | FortiEndpoint (FortiClient integration of the FortiEDR agent) | EMS 7.4.1 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > Feature Select | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | EAP-TTLS for IPsec VPN (LDAP user authentication over a TLS tunnel) | FortiClient 7.4.3 and later | VPN `SRG-NET-000166-VPN-000580` | GUI: Endpoint Profiles > Remote Access (EAP Authentication Method: EAP-TTLS) | P1, P21 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| ZTNA | Upload a custom certificate and private key for ZTNA | EMS 7.4.3 and later | UEM-S `SRG-APP-000427-UEM-000298` | GUI: System Settings > EMS Settings (EMS CA Certificate (ZTNA)) | P10, P20 | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| EMS logging | Consolidated endpoint events, with EMS installed with a separate time series Elasticsearch database | EMS 7.4.3 and later | UEM-A `SRG-APP-000358-UEM-100013`; UEM-S `SRG-APP-000516-UEM-000392` | GUI: Endpoints > All Events | P13 | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts), [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| Endpoint protection | Vulnerability detection popup on endpoints | EMS 7.4.3 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Licensing | Behavior of EMS with an expired license (endpoints no longer deregistered) | EMS 7.4.3 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint protection | FortiDeceptor integration (deception tokens and lures) | FortiClient 7.4.4 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > FortiDeceptor Campaign | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint protection | FortiData integration (data protection) | FortiClient 7.4.4 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Data Protection | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Dual IPsec VPN tunnel support | FortiClient 7.4.4 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS administration | RADIUS server authentication for administrators | EMS 7.4.4 and later | UEM-S `SRG-APP-000148-UEM-000082`; UEM-S `SRG-APP-000023-UEM-000012` | GUI: Administration > RADIUS (Authentication Method) | P19 | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what), [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| EMS platform | EMS VM CLI and EMS CLI (emscli) enhancements | EMS 7.4.4 and later | UEM-S `SRG-APP-000380-UEM-000251` | `emscli system get info` | — | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| Endpoint management | Endpoint health check (feature status of each endpoint) | EMS 7.4.4 and later | UEM-S `SRG-APP-000472-UEM-000347`; UEM-S `SRG-APP-000474-UEM-000349` | GUI: Endpoints > All Endpoints | — | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags), [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts) |
| EMS platform | EMS upgrade notification improvement | EMS 7.4.4 and later | UEM-S `SRG-APP-000456-UEM-000330` | GUI: System Settings > EMS Alerts (New EMS version is available for deployment) | P4, P14 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| User verification | Custom invitation email template for on-premise EMS | EMS 7.4.4 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > Invitation Email Template | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Upgrade and compatibility matrix signature, and firmware maturity levels (Feature and Mature tags) | EMS 7.4.4+; FortiClient and EMS 7.4.4+ | UEM-S `SRG-APP-001035-UEM-000408` | GUI: Dashboard > Status (System Information) | P5 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| Remote access | Windows Hello for Business with FortiGate SAML-based IPsec VPN | FortiClient 7.4.5 and later | VPN `SRG-NET-000140-VPN-000500`; VPN `SRG-NET-000145-VPN-000510` | GUI: Endpoint Profiles > Remote Access | P1, P17, P18, P21 | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| EMS platform | Deploying EMS with Docker Compose or on Kubernetes | EMS 7.4.5 and later | UEM-S `SRG-APP-000516-UEM-000391`; UEM-S `SRG-APP-000514-UEM-000389` | Set EMS_FIPS_ENABLED (Docker Compose) or fips (Kubernetes) to true | P3 | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates), [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| EMS platform | EMS Performance dashboard | EMS 7.4.5 and later | UEM-S `SRG-APP-000474-UEM-000349` | GUI: Dashboard > Performance | — | [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts) |
| EMS platform | EMS scheduled backup to a remote server | EMS 7.4.5 and later | UEM-S `SRG-APP-000125-UEM-000074` | GUI: System Settings > EMS Settings (Scheduled Backup, Backup Server) | P11 | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| Security posture tags | Tag evaluation visibility, and improved ZTNA and VPN troubleshooting | EMS 7.4.5 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Adding and expanding disks on EMS VMs | EMS 7.4.5 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | EMS VM HA clusters created with the EMSCLI, with witness nodes | EMS 7.4.5 and later | UEM-S `SRG-APP-000225-UEM-000136` | `emscli ha get status` | P12 | [Lab 2.17](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-217--failure-diagnostic-logs-and-the-state-of-the-ha-cluster) |
| EMS platform | EMS VM password recovery ISO | EMS 7.4.5 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Open source licensing requirements page | EMS 7.4.5 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | EMS in air-gapped environments (dependencies bundle or HTTP proxy) | EMS 7.4.6 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | PostgreSQL database: auto-adjusted configuration, versions 15 to 18, standalone remote DB on RHEL, DB node timeout | EMS 7.4.6+; EMS 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | EMS GUI changes from 7.4.6 (auto start, traffic keep strategy, session resumption, mode config types) | EMS 7.4.6 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | IPsec VPN failover with priority groups | FortiClient 7.4.8 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Setting EMS network routes | EMS 7.4.8+; EMS 8.0.0+ | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Endpoint management | New OS support for Windows and Linux endpoints | FortiClient 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Excluding ZTNA application traffic from the IKEv2 VPN tunnel | FortiClient 8.0.0 and later | VPN `SRG-NET-000369-VPN-001620` | XML: `vpn/options/exclude_ztna_apps=0` | P1, P21 | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| Remote access | Post-quantum preshared key (PPK) for IPsec VPN | FortiClient 8.0.0 and later | VPN `SRG-NET-000371-VPN-001650` | XML: `vpn/ipsecvpn/connections/connection/ike_settings/ppk_mode=<PPK_MODE>` | P1, P21 | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| EMS administration | FortiAI assistant for EMS administrators (cloud service) | EMS 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | `emscli config set ai --enable.feature false` | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Security posture tags | Endpoint posture risk and visibility scores | EMS 8.0.0 and later | UEM-S `SRG-APP-000378-UEM-000249` | GUI: Dashboard > Endpoint Posture Score | P1 | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| EMS platform | New EMS version installed side by side with production EMS | EMS 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | — | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS administration | SCIM connection between EMS and the SAML identity provider | EMS 8.0.0 and later | UEM-S `SRG-APP-000023-UEM-000012` | GUI: Administration > Authentication Servers | P18 | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| Endpoint protection | Granular process-level access control on endpoints | EMS 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > System Settings | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| Remote access | Improvements to creating and editing remote access profiles | EMS 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: Endpoint Profiles > Remote Access | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| EMS platform | Anonymous statistics sent to Fortinet | EMS 8.0.0 and later | No direct requirement; if unused, disable (UEM-S `SRG-APP-000141-UEM-000079`) | GUI: System Settings > EMS Settings (Statistics Collection: off); `emscli config set stats --enabled false` | — | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |

### Requirement reference

Every requirement of the three SRGs, with its severity in the current
releases. 124 of them are used in the map and in this chapter's text. The
other 119 (66 of the UEM Server SRG and 53 of the VPN SRG) are cited by no
feature row, and the guides this chapter was built from document no
setting for them. Labs 2.22 to 2.32 test the 66 on EMS, mostly by
observation, and Labs 4.12 to 4.22 test the 53 on the FortiGate gateway
of the lab:

[Download the requirement reference as CSV](https://tim-army.github.io/Enterprise-Infrastructure-Encyclopedia/data/volume-204-forticlient-and-ems-stig-and-srg-mapping/01-forticlient-and-ems-feature-version-and-srg-map-requirements.csv) (243 rows).

| SRG | Requirement | Severity | Requirement title | Lab |
| --- | --- | --- | --- | --- |
| UEM-S | `SRG-APP-000001-UEM-000001` | CAT II | The UEM server must limit the number of concurrent sessions per privileged user account to three or less concurrent sessions. | [Lab 2.29](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-229--gaps-concurrent-sessions-the-session-lock-and-cached-authenticators) |
| UEM-S | `SRG-APP-000002-UEM-000002` | CAT II | The UEM server must conceal, via the session lock, information previously visible on the display with a publicly viewable image. | [Lab 2.29](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-229--gaps-concurrent-sessions-the-session-lock-and-cached-authenticators) |
| UEM-S | `SRG-APP-000003-UEM-000003` | CAT II | The UEM server must initiate a session lock after a 15-minute period of inactivity. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000004-UEM-000004` | CAT II | The MDM server must provide the capability for users to directly initiate a session lock. | [Lab 2.29](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-229--gaps-concurrent-sessions-the-session-lock-and-cached-authenticators) |
| UEM-S | `SRG-APP-000005-UEM-000005` | CAT II | The MDM server must retain the session lock until the user reestablishes access using established identification and authentication procedures. | [Lab 2.29](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-229--gaps-concurrent-sessions-the-session-lock-and-cached-authenticators) |
| UEM-S | `SRG-APP-000014-UEM-000009` | CAT II | The UEM server must use TLS 1.2, or higher, to protect the confidentiality of sensitive data during electronic dissemination using remote access. | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| UEM-S | `SRG-APP-000023-UEM-000012` | CAT II | The UEM server must provide automated mechanisms for supporting account management functions. | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| UEM-S | `SRG-APP-000024-UEM-000013` | CAT II | The UEM server must automatically remove or disable temporary user accounts after 72 hours if supported by the UEM server. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000025-UEM-000014` | CAT II | The UEM server must automatically disable accounts after a 35-day period of account inactivity. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000026-UEM-000015` | CAT II | The UEM server must automatically audit account creation. | [Lab 2.20](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-220--gaps-audit-records-of-account-events-privileged-functions-and-logons) |
| UEM-S | `SRG-APP-000027-UEM-000016` | CAT II | The UEM server must automatically audit account modification. | [Lab 2.20](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-220--gaps-audit-records-of-account-events-privileged-functions-and-logons) |
| UEM-S | `SRG-APP-000028-UEM-000017` | CAT II | The UEM server must automatically audit account disabling actions. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000029-UEM-000018` | CAT II | The UEM server must automatically audit account removal actions. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000065-UEM-000036` | CAT II | The UEM server must enforce the limit of three consecutive invalid logon attempts by a user during a 15-minute time period. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000068-UEM-000037` | CAT II | The UEM server must display the Standard Mandatory DoW Notice and Consent Banner before granting access to the application. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000069-UEM-000038` | CAT III | The UEM server must retain the access banner until the user acknowledges acceptance of the access conditions. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000080-UEM-000044` | CAT II | The UEM server must protect against an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by nonrepudiation. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000089-UEM-000049` | CAT II | The UEM server must provide audit record generation capability for DoW-defined auditable events within all application components. | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| UEM-S | `SRG-APP-000089-UEM-000050` | CAT II | The UEM server must be configured to provide audit records in a manner suitable for the authorized administrators to interpret the information. | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| UEM-S | `SRG-APP-000090-UEM-000051` | CAT II | The UEM server must be configured to allow only specific administrator roles to select which auditable events are to be audited. | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000091-UEM-000052` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to access privileges occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000092-UEM-000053` | CAT II | The UEM server must initiate session auditing upon startup. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000095-UEM-000055` | CAT II | The UEM server must be configured to produce audit records containing information to establish what type of events occurred. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000096-UEM-000056` | CAT II | The UEM server must be configured to produce audit records containing information to establish when (date and time) the events occurred. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000097-UEM-000057` | CAT II | The UEM server must be configured to produce audit records containing information to establish where the events occurred. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000098-UEM-000058` | CAT II | The UEM server must be configured to produce audit records containing information to establish the source of the events. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000099-UEM-000059` | CAT II | The UEM server must be configured to produce audit records that contain information to establish the outcome of the events. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000100-UEM-000060` | CAT II | The UEM server must be configured to generate audit records containing information that establishes the identity of any individual or process associated with the event. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000101-UEM-000061` | CAT II | The UEM server must be configured to generate audit records containing the full-text recording of privileged commands or the individual identities of group account users. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000108-UEM-000062` | CAT II | The UEM SRG must alert the information system security officer (ISSO) and system administrator (SA) (at a minimum) in the event of an audit processing failure. | [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts) |
| UEM-S | `SRG-APP-000116-UEM-000067` | CAT II | The UEM server must use host operating system clocks to generate time stamps for audit records. | [Lab 2.13](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-213--time-the-host-clock-and-its-time-sources) |
| UEM-S | `SRG-APP-000118-UEM-000068` | CAT II | The UEM server must protect audit information from any type of unauthorized read access. | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| UEM-S | `SRG-APP-000119-UEM-000069` | CAT II | The UEM server must protect audit information from unauthorized modification. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000120-UEM-000070` | CAT II | The UEM server must protect audit information from unauthorized deletion. | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| UEM-S | `SRG-APP-000125-UEM-000074` | CAT II | The UEM server must back up audit records at least every seven days onto a log management server. | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| UEM-S | `SRG-APP-000131-UEM-000076` | CAT II | The UEM server must prevent the installation of patches, service packs, or application components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization. | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| UEM-S | `SRG-APP-000133-UEM-000078` | CAT II | The UEM server must limit privileges to change the software resident within software libraries. | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000141-UEM-000079` | CAT II | The UEM server must be configured to disable nonessential capabilities. | [Lab 2.16](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-216--nonessential-capabilities-feature-select-and-the-services-that-are-on-by-default) |
| UEM-S | `SRG-APP-000142-UEM-000080` | CAT II | The firewall protecting the UEM server platform must be configured so only DoW-approved ports, protocols, and services are enabled. (Refer to the DoW Ports, Protocols, Services Management [PPSM] Category Assurance Levels [CAL] list for DoW-approved ports, protocols, and services). | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| UEM-S | `SRG-APP-000148-UEM-000082` | CAT II | The UEM server must uniquely identify and authenticate organizational users (or processes acting on behalf of organizational users). | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000149-UEM-000083` | CAT II | The UEM server must be configured to use a DoW Central Directory Service to provide multifactor authentication for network access to privileged and nonprivileged accounts. | [Lab 2.8](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-28--multifactor-logon-saml-single-sign-on-with-the-fortigate-as-identity-provider) |
| UEM-S | `SRG-APP-000151-UEM-000085` | CAT II | All UEM server local accounts created during application installation and configuration must be removed. Note: In this context local accounts refers to user and or administrator accounts on the server that use user name and password for user access and authentication. | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000153-UEM-000087` | CAT II | The UEM server must ensure users are authenticated with an individual authenticator prior to using a group authenticator. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000154-UEM-000088` | CAT II | The UEM server must be configured to use DoW PKI for multifactor authentication. This requirement is included in SRG-APP-000149. | [Lab 2.8](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-28--multifactor-logon-saml-single-sign-on-with-the-fortigate-as-identity-provider) |
| UEM-S | `SRG-APP-000156-UEM-000090` | CAT I | The UEM server must use FIPS-validated SHA-2 or higher hash function to provide replay-resistant authentication mechanisms for network access to privileged accounts. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000157-UEM-000091` | CAT II | The UEM server must implement replay-resistant authentication mechanisms for network access to nonprivileged accounts. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000164-UEM-000094` | CAT II | The UEM server must enforce a minimum 15-character password length. | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| UEM-S | `SRG-APP-000165-UEM-000095` | CAT II | The UEM server must prohibit password reuse for a minimum of five generations. | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| UEM-S | `SRG-APP-000166-UEM-000096` | CAT II | The UEM server must enforce password complexity by requiring that at least one uppercase character be used. | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| UEM-S | `SRG-APP-000167-UEM-000097` | CAT II | The UEM server must enforce password complexity by requiring that at least one lowercase character be used. | [Lab 2.31](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-231--gaps-lowercase-numeric-and-special-characters-in-local-passwords) |
| UEM-S | `SRG-APP-000168-UEM-000098` | CAT II | The UEM server must enforce password complexity by requiring that at least one numeric character be used. | [Lab 2.31](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-231--gaps-lowercase-numeric-and-special-characters-in-local-passwords) |
| UEM-S | `SRG-APP-000169-UEM-000099` | CAT II | The UEM server must enforce password complexity by requiring that at least one special character be used. | [Lab 2.31](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-231--gaps-lowercase-numeric-and-special-characters-in-local-passwords) |
| UEM-S | `SRG-APP-000170-UEM-000100` | CAT II | UEM server must require the change of at least 50 percent of the previous password's characters. | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| UEM-S | `SRG-APP-000171-UEM-000101` | CAT II | For UEM server using password authentication, the application must store only cryptographic representations of passwords. | [Lab 2.18](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-218--gaps-local-administrator-password-rules) |
| UEM-S | `SRG-APP-000172-UEM-000102` | CAT I | For UEM server using password authentication, the network element must use FIPS-validated SHA-2 or later protocol to protect the integrity of the password authentication process. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000174-UEM-000104` | CAT II | The UEM server must enforce a 180-day maximum password lifetime restriction. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000175-UEM-000105` | CAT II | When using PKI-based authentication for user access, the UEM server must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. | [Lab 2.28](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-228--certificate-logon-through-the-identity-provider-and-the-private-key-of-the-server) |
| UEM-S | `SRG-APP-000175-UEM-000106` | CAT II | When the UEM server cannot establish a connection to determine the validity of a certificate, the server must be configured not to have the option to accept the certificate. | [Lab 2.28](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-228--certificate-logon-through-the-identity-provider-and-the-private-key-of-the-server) |
| UEM-S | `SRG-APP-000176-UEM-000107` | CAT II | The UEM server, when using PKI-based authentication, must enforce authorized access to the corresponding private key. | [Lab 2.28](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-228--certificate-logon-through-the-identity-provider-and-the-private-key-of-the-server) |
| UEM-S | `SRG-APP-000177-UEM-000108` | CAT II | The UEM server must map the authenticated identity to the individual user or group account for PKI-based authentication. | [Lab 2.8](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-28--multifactor-logon-saml-single-sign-on-with-the-fortigate-as-identity-provider) |
| UEM-S | `SRG-APP-000178-UEM-000109` | CAT II | The UEM server must obscure feedback of authentication information during the authentication process to protect the information from possible exploitation/use by unauthorized individuals. | [Lab 2.27](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-227--input-validation-error-messages-and-hidden-passwords) |
| UEM-S | `SRG-APP-000179-UEM-000110` | CAT I | The UEM server must use FIPS-validated SHA-2 or higher hash function to protect the integrity of keyed-hash message authentication code (HMAC), Key Derivation Functions (KDFs), Random Bit Generation, and hash-only applications. | [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| UEM-S | `SRG-APP-000191-UEM-000117` | CAT II | The UEM server must be configured to provide a trusted communication channel between itself and authorized IT entities using [selection: -IPsec, -SSH, -mutually authenticated TLS, -mutually authenticated DTLS, -HTTPS]. | [Lab 2.7](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-27--directory-accounts-active-directory-389-directory-server-and-radius) |
| UEM-S | `SRG-APP-000191-UEM-000118` | CAT II | The UEM server must be configured to invoke either host-OS functionality or server functionality to provide a trusted communication channel between itself and remote administrators that provides assured identification of its endpoints and protection of the communicated data from modification and disclosure using [selection: -IPsec, -SSH, -TLS, -HTTPS]. | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| UEM-S | `SRG-APP-000191-UEM-000119` | CAT II | The UEM server must be configured to invoke either host-OS functionality or server functionality to provide a trusted communication channel between itself and managed devices that provides assured identification of its endpoints and protection of the communicated data from modification and disclosure using [selection: -TLS, -HTTPS]. | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| UEM-S | `SRG-APP-000219-UEM-000132` | CAT II | The UEM server must protect the authenticity of communications sessions. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000220-UEM-000133` | CAT II | The UEM server must invalidate session identifiers upon user logout or other session termination. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000223-UEM-000134` | CAT II | The UEM server must recognize only system-generated session identifiers. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000224-UEM-000135` | CAT I | The UEM server must generate unique session identifiers using a FIPS-validated Random Number Generator (RNG) based on the Deterministic Random Bit Generators (DRBG) algorithm. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000225-UEM-000136` | CAT II | The UEM server must fail to a secure state if system initialization fails, shutdown fails, or aborts fail. | [Lab 2.17](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-217--failure-diagnostic-logs-and-the-state-of-the-ha-cluster) |
| UEM-S | `SRG-APP-000226-UEM-000137` | CAT II | In the event of a system failure, the UEM server must preserve any information necessary to determine cause of failure and any information necessary to return to operations with least disruption to mission processes. | [Lab 2.17](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-217--failure-diagnostic-logs-and-the-state-of-the-ha-cluster) |
| UEM-S | `SRG-APP-000251-UEM-000148` | CAT II | The UEM server must check the validity of all data inputs. | [Lab 2.27](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-227--input-validation-error-messages-and-hidden-passwords) |
| UEM-S | `SRG-APP-000266-UEM-000151` | CAT II | The UEM server must generate error messages that provide information necessary for corrective actions without revealing information that could be exploited by adversaries. | [Lab 2.27](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-227--input-validation-error-messages-and-hidden-passwords) |
| UEM-S | `SRG-APP-000267-UEM-000152` | CAT II | The UEM server must reveal error messages only to the information system security manager (ISSM) and information system security officer (ISSO). | [Lab 2.27](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-227--input-validation-error-messages-and-hidden-passwords) |
| UEM-S | `SRG-APP-000275-UEM-000157` | CAT II | The application must notify the information system security manager (ISSM) and information system security officer (ISSO) of failed security verification tests. | [Lab 2.32](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-232--gaps-start-up-self-tests-the-notice-of-a-failed-test-and-old-software-components) |
| UEM-S | `SRG-APP-000291-UEM-000165` | CAT II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) when accounts are created. | [Lab 2.20](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-220--gaps-audit-records-of-account-events-privileged-functions-and-logons) |
| UEM-S | `SRG-APP-000292-UEM-000166` | CAT II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) when accounts are modified. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000293-UEM-000167` | CAT II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) for account disabling actions. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000294-UEM-000168` | CAT II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) for account removal actions. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000295-UEM-000169` | CAT II | The UEM server must automatically terminate a user session after an organization-defined period of user inactivity. | [Lab 2.6](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-26--logon-protections-session-expiration-inactive-accounts-password-age-lockout-and-the-banner) |
| UEM-S | `SRG-APP-000296-UEM-000170` | CAT II | The UEM server must provide logout capability for user-initiated communication sessions. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000297-UEM-000171` | CAT II | The UEM server must display an explicit logout message to users indicating the reliable termination of authenticated communications sessions. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000319-UEM-000192` | CAT II | The UEM server must automatically audit account-enabling actions. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000320-UEM-000193` | CAT II | The UEM server must notify system administrator (SA) and information system security officer (ISSO) of account enabling actions. | [Lab 2.30](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-230--gaps-temporary-accounts-group-authenticators-and-notices-of-account-changes) |
| UEM-S | `SRG-APP-000329-UEM-000202` | CAT II | The UEM server must be configured to have at least one user in defined administrator roles. | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000343-UEM-000216` | CAT II | The UEM server must audit the execution of privileged functions. | [Lab 2.20](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-220--gaps-audit-records-of-account-events-privileged-functions-and-logons) |
| UEM-S | `SRG-APP-000345-UEM-000218` | CAT II | The UEM server must automatically lock the account until the locked account is released by an administrator when three unsuccessful login attempts in 15 minutes are exceeded. | [Lab 2.21](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-221--gaps-a-lockout-held-until-released-and-the-signature-check-of-ems-updates) |
| UEM-S | `SRG-APP-000358-UEM-000228` | CAT II | The UEM server must be configured to transfer UEM server logs to another server for storage, analysis, and reporting. Note: UEM server logs include logs of UEM events and logs transferred to the UEM server by UEM agents of managed devices. | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| UEM-S | `SRG-APP-000374-UEM-000244` | CAT II | The UEM server must be configured to record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC) or Greenwich Mean Time (GMT). | [Lab 2.13](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-213--time-the-host-clock-and-its-time-sources) |
| UEM-S | `SRG-APP-000375-UEM-000245` | CAT II | The UEM server must be configured to record time stamps for audit records that meet a granularity of one second for a minimum degree of precision. | [Lab 2.24](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-224--content-and-integrity-of-the-audit-records) |
| UEM-S | `SRG-APP-000378-UEM-000248` | CAT II | The UEM server must prohibit user installation of software by an administrator without the appropriate assigned permission for software installation. | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| UEM-S | `SRG-APP-000378-UEM-000249` | CAT II | The UEM server must be configured to only allow enrolled devices that are compliant with UEM policies and assigned to a user in the application access group to download applications. | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| UEM-S | `SRG-APP-000380-UEM-000251` | CAT II | The UEM server must enforce access restrictions associated with changes to the server configuration. | [Lab 2.5](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-25--administrators-and-roles-who-may-change-what) |
| UEM-S | `SRG-APP-000381-UEM-000252` | CAT II | The UEM server must audit the enforcement actions used to restrict access associated with changes to the application. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000383-UEM-000254` | CAT II | The UEM server must disable organization-defined functions, ports, protocols, and services (within the application) deemed unnecessary and/or nonsecure. | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| UEM-S | `SRG-APP-000395-UEM-000266` | CAT I | Before establishing a connection to any endpoint device being managed, the UEM server must establish a trusted path between the server and endpoint that provides assured identification of the end point using a bidirectional authentication mechanism configured with a FIPS-validated Advanced Encryption Standard (AES) cipher block algorithm to authenticate with the device. | [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel) |
| UEM-S | `SRG-APP-000400-UEM-000271` | CAT II | The UEM server must prohibit the use of cached authenticators after an organization-defined time period. | [Lab 2.29](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-229--gaps-concurrent-sessions-the-session-lock-and-cached-authenticators) |
| UEM-S | `SRG-APP-000401-UEM-000272` | CAT II | The UEM server, for PKI-based authentication, must implement a local cache of revocation data to support path discovery and validation in case of the inability to access revocation information via the network. | [Lab 2.28](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-228--certificate-logon-through-the-identity-provider-and-the-private-key-of-the-server) |
| UEM-S | `SRG-APP-000412-UEM-000283` | CAT I | The UEM server must configure web management tools with FIPS-validated Advanced Encryption Standard (AES) cipher block algorithm to protect the confidentiality of maintenance and diagnostic communications for nonlocal maintenance sessions. | [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| UEM-S | `SRG-APP-000413-UEM-000284` | CAT II | The UEM server must verify remote disconnection when non-local maintenance and diagnostic sessions are terminated. | [Lab 2.22](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-222--logout-and-session-identifiers-of-the-console) |
| UEM-S | `SRG-APP-000427-UEM-000298` | CAT II | The UEM server must only allow the use of DoW PKI established certificate authorities for verification of the establishment of protected sessions. | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| UEM-S | `SRG-APP-000427-UEM-000299` | CAT II | The UEM server must be configured to use X.509v3 certificates for code signing for system software updates. | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| UEM-S | `SRG-APP-000427-UEM-000300` | CAT II | The UEM server must be configured to use X.509v3 certificates for code signing for integrity verification. | [Lab 2.15](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-215--forticlient-installers-who-may-deploy-them-and-code-signing) |
| UEM-S | `SRG-APP-000427-UEM-000500` | CAT I | The UEM server must provide digitally signed policies and policy updates to the UEM agent. | [Lab 2.19](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-219--gaps-signed-policies) |
| UEM-S | `SRG-APP-000427-UEM-000501` | CAT I | The UEM server must sign policies and policy updates using a private key associated with [selection: an X509 certificate, a public key provisioned to the agent trusted by the agent] for policy verification. | [Lab 2.19](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-219--gaps-signed-policies) |
| UEM-S | `SRG-APP-000427-UEM-000502` | CAT I | The UEM server, for each unique policy managed, must validate the policy is appropriate for an agent using [selection: a private key associated with an X509 certificate representing the agent, a token issued by the agent] associated with a policy signing key uniquely associated with the policy. | [Lab 2.19](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-219--gaps-signed-policies) |
| UEM-S | `SRG-APP-000439-UEM-000313` | CAT I | The UEM server must connect to [assignment: [list of applications]] and managed mobile devices with an authenticated and secure (encrypted) connection to protect the confidentiality and integrity of transmitted information. | [Lab 2.3](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-23--the-console-path-https-allowed-hosts-the-host-firewall-and-tls-versions) |
| UEM-S | `SRG-APP-000447-UEM-000321` | CAT II | The UEM server must be configured to write to the server event log when invalid inputs are received. | [Lab 2.27](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-227--input-validation-error-messages-and-hidden-passwords) |
| UEM-S | `SRG-APP-000454-UEM-000328` | CAT II | The UEM server must remove old software components after updated versions have been installed. | [Lab 2.32](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-232--gaps-start-up-self-tests-the-notice-of-a-failed-test-and-old-software-components) |
| UEM-S | `SRG-APP-000456-UEM-000330` | CAT I | The UEM server must install security-relevant software updates within 30 days unless the time period is directed by an authoritative source (e.g., IAVM, CTOs, DTMs, STIGs). | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| UEM-S | `SRG-APP-000472-UEM-000347` | CAT II | The UEM server must be configured with the periodicity of the following commands to the agent of six hours or less: - query connectivity status; - query the current version of the managed device firmware/software; - query the current version of installed mobile applications; - read audit logs kept by the managed device. | [Lab 2.14](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-214--endpoint-status-software-inventory-and-security-posture-tags) |
| UEM-S | `SRG-APP-000473-UEM-000348` | CAT II | The UEM server must run a suite of self-tests during initial start-up (power on) to demonstrate correct operation of the server. | [Lab 2.32](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-232--gaps-start-up-self-tests-the-notice-of-a-failed-test-and-old-software-components) |
| UEM-S | `SRG-APP-000474-UEM-000349` | CAT II | The UEM server must alert the system administrator (SA) when anomalies in the operation of security functions are discovered. | [Lab 2.11](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-211--alerts-by-email-ems-alerts-and-endpoint-alerts) |
| UEM-S | `SRG-APP-000479-UEM-000354` | CAT II | The UEM server must be configured to verify software updates to the server using a digital signature mechanism prior to installing those updates. | [Lab 2.21](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-221--gaps-a-lockout-held-until-released-and-the-signature-check-of-ems-updates) |
| UEM-S | `SRG-APP-000492-UEM-000367` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to access security objects occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000495-UEM-000370` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to modify privileges occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000496-UEM-000371` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to modify security objects occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000499-UEM-000374` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to delete privileges occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000501-UEM-000376` | CAT II | The UEM server must generate audit records when successful/unsuccessful attempts to delete security objects occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000503-UEM-000378` | CAT II | The UEM server must generate audit records when successful/unsuccessful logon attempts occur. | [Lab 2.20](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-220--gaps-audit-records-of-account-events-privileged-functions-and-logons) |
| UEM-S | `SRG-APP-000504-UEM-000379` | CAT II | The UEM server must generate audit records for privileged activities or other system-level access. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000505-UEM-000380` | CAT II | The UEM server must generate audit records showing starting and ending time for user access to the system. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000506-UEM-000381` | CAT II | The UEM server must generate audit records when concurrent logons from different workstations occur. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000507-UEM-000382` | CAT II | The UEM server must generate audit records when successful/unsuccessful accesses to objects occur. | [Lab 2.25](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-225--audit-records-of-privileges-security-objects-and-privileged-activity) |
| UEM-S | `SRG-APP-000508-UEM-000383` | CAT II | The UEM server must generate audit records for all direct access to the information system. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000509-UEM-000384` | CAT II | The UEM server must generate audit records for all account creations, modifications, disabling, and termination events. | [Lab 2.26](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-226--audit-records-of-sessions-start-up-and-the-life-of-an-account) |
| UEM-S | `SRG-APP-000514-UEM-000389` | CAT I | The UEM server must use a FIPS-validated cryptographic module to generate cryptographic hashes. | [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| UEM-S | `SRG-APP-000515-UEM-000390` | CAT II | The UEM server must, at a minimum, off-load audit logs of interconnected systems in real time and off-load standalone systems weekly. | [Lab 2.12](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-212--off-loading-logs-and-backing-up-the-database) |
| UEM-S | `SRG-APP-000516-UEM-000391` | CAT II | The UEM server must be configured in accordance with the security configuration settings based on DoW security configuration or implementation guidance, including STIGs, NSA configuration guides, CTOs, and DTMs. | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| UEM-S | `SRG-APP-000516-UEM-000392` | CAT II | The UEM server must be configured to allow authorized administrators to read all audit data from audit records on the server. | [Lab 2.10](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-210--ems-logs-level-retention-and-who-may-read-them) |
| UEM-S | `SRG-APP-000555-UEM-000393` | CAT I | The UEM server must be configured to implement FIPS 140-3 mode for all server and agent encryption. | [Lab 2.2](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-22--fips-mode-of-the-ems-server) |
| UEM-S | `SRG-APP-000560-UEM-000394` | CAT II | The UEM server must be configured to prohibit client negotiation to TLS 1.2, SSL 2.0, or SSL 3.0. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000580-UEM-000398` | CAT II | The UEM server must authenticate endpoint devices (servers) before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based. | [Lab 2.9](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-29--trusted-connections-fabric-devices-and-the-endpoint-control-channel) |
| UEM-S | `SRG-APP-000585-UEM-000399` | CAT II | If cipher suites using pre-shared keys are used for device authentication, the UEM server must have a minimum security strength of 112 bits or higher. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-000605-UEM-000401` | CAT II | The UEM server must validate certificates used for Transport Layer Security (TLS) functions by performing RFC 5280-compliant certification path validation. | [Lab 2.4](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-24--server-certificates-from-the-lab-ca) |
| UEM-S | `SRG-APP-000610-UEM-000402` | CAT I | The application must use FIPS-validated SHA-256 or higher hash function for digital signature generation and verification. | [Lab 2.23](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-223--hashes-replay-resistance-and-the-tls-versions-of-the-console) |
| UEM-S | `SRG-APP-001035-UEM-000408` | CAT I | The UEM server must be a version supported by the vendor. | [Lab 2.1](02-unified-endpoint-management-server-srg-requirement-labs.md#lab-21--the-ems-host-and-release-operating-system-stig-supported-release-and-updates) |
| UEM-A | `SRG-APP-000089-UEM-100002` | CAT II | The UEM Agent must provide an alert via the trusted channel to the UEM Server in the event of any of the following audit events: -successful application of policies to a mobile device -receiving or generating periodic reachability events -change in enrollment state -failure to install an application from the UEM Server -failure to update an application from the UEM Server. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000089-UEM-100004` | CAT II | The UEM Agent must generate a UEM Agent audit record of the following auditable events:-startup and shutdown of the UEM Agent-UEM policy updated-any modification commanded by the UEM Server. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000089-UEM-100012` | CAT II | The UEM Agent must be configured to enable the following function: read audit logs of the managed endpoint device. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000097-UEM-100005` | CAT II | The UEM Agent must record within each UEM Agent audit record the following information: -date and time of the event -type of event -subject identity -(if relevant) the outcome (success or failure) of the event. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000175-UEM-100008` | CAT II | The UEM Agent must not install policies if the policy-signing certificate is deemed invalid. | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| UEM-A | `SRG-APP-000176-UEM-100001` | CAT II | The UEM Agent must use managed endpoint device key storage for all persistent secret and private keys. | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| UEM-A | `SRG-APP-000358-UEM-100003` | CAT II | The UEM Agent must queue alerts if the trusted channel is not available. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000358-UEM-100013` | CAT II | The UEM Agent must be configured to enable the following function: transfer managed endpoint device audit logs read by the UEM Agent to an UEM server or third-party audit management server. | [Lab 3.3](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-33--agent-audit-records-local-logs-log-upload-and-alerts) |
| UEM-A | `SRG-APP-000427-UEM-100007` | CAT II | The UEM Agent must only accept policies and policy updates that are digitally signed by a certificate that has been authorized for policy updates by the UEM Server. | [Lab 3.4](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-34--gaps-signed-policies-and-fips-validated-cryptography-on-the-agent) |
| UEM-A | `SRG-APP-000427-UEM-100009` | CAT II | The UEM Agent must perform the following functions: Import the certificates to be used for authentication of UEM Agent communications. | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| UEM-A | `SRG-APP-000516-UEM-100006` | CAT II | The UEM Agent must record the reference identifier of the UEM Server during the enrollment process. | [Lab 3.2](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-32--trust-the-ems-certificate-ca-certificates-and-key-storage) |
| UEM-A | `SRG-APP-000516-UEM-100010` | CAT II | The UEM Agent must perform the following functions: -enroll in management -configure whether users can unenroll from management -configure periodicity of reachability events. | [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| UEM-A | `SRG-APP-000516-UEM-100011` | CAT II | The UEM Agent must be configured to perform one of the following actions upon an attempt to unenroll the mobile device from management: -prevent the unenrollment from occurring -wipe the device to factory default settings -wipe the work profile with all associated applications and data. | [Lab 3.1](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-31--enrollment-the-connection-key-the-disconnect-lock-and-the-keep-alive) |
| UEM-A | `SRG-APP-000555-UEM-100014` | CAT I | All UEM Agent cryptography supporting DoW functionality must be FIPS 140-3 validated. | [Lab 3.4](03-unified-endpoint-management-agent-srg-requirement-labs.md#lab-34--gaps-signed-policies-and-fips-validated-cryptography-on-the-agent) |
| VPN | `SRG-NET-000015-VPN-000010` | CAT II | The VPN Gateway must enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000018-VPN-000015` | CAT II | The VPN Gateway must enforce approved authorizations for controlling the flow of information within the network based on organization-defined information flow control policies. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000019-VPN-000040` | CAT II | The VPN Gateway must ensure inbound and outbound traffic is configured with a security policy in compliance with information flow control policies. | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| VPN | `SRG-NET-000019-VPN-002435` | CAT II | The TLS VPN must be configured to limit authenticated client sessions to initial session source IP. | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| VPN | `SRG-NET-000041-VPN-000110` | CAT II | The Remote Access VPN Gateway and/or client must display the Standard Mandatory DOD Notice and Consent Banner before granting remote access to the network. | [Lab 4.5](04-virtual-private-network-srg-requirement-labs.md#lab-45--the-notice-and-consent-banner-before-the-tunnel) |
| VPN | `SRG-NET-000042-VPN-000120` | CAT II | The Remote Access VPN Gateway and/or client must enforce a policy to retain the Standard Mandatory DOD Notice and Consent Banner on the screen until users acknowledge the usage conditions and take explicit actions to log on for further access. | [Lab 4.5](04-virtual-private-network-srg-requirement-labs.md#lab-45--the-notice-and-consent-banner-before-the-tunnel) |
| VPN | `SRG-NET-000053-VPN-000170` | CAT II | The VPN Gateway must limit the number of concurrent sessions for user accounts to 1 or to an organization-defined number. | [Lab 4.14](04-virtual-private-network-srg-requirement-labs.md#lab-414--gateway-sessions-one-session-for-each-user-a-time-limit-and-session-identifiers) |
| VPN | `SRG-NET-000062-VPN-000200` | CAT I | The TLS VPN Gateway must use TLS 1.2, at a minimum, to protect the confidentiality of sensitive data during transmission for remote access connections. | [Lab 4.11](04-virtual-private-network-srg-requirement-labs.md#lab-411--gaps-the-tls-version-of-ssl-vpn-and-the-logout-message) |
| VPN | `SRG-NET-000063-VPN-000210` | CAT II | The remote access VPN Gateway must use a digital signature generated using FIPS-validated algorithms and an approved hash function to protect the integrity of TLS remote access sessions. | [Lab 4.15](04-virtual-private-network-srg-requirement-labs.md#lab-415--tls-on-the-gateway-signatures-replay-resistance-and-old-protocol-versions) |
| VPN | `SRG-NET-000063-VPN-000220` | CAT II | The VPN Gateway must be configured to use IPsec with SHA-2 at 384 bits or greater for hashing to protect the integrity of remote access sessions. | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| VPN | `SRG-NET-000074-VPN-000250` | CAT I | The IPSec VPN must be configured to use a Diffie-Hellman (DH) Group of 16 or greater for Internet Key Exchange (IKE) Phase 1. | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000075-VPN-000260` | CAT II | If the site-to-site VPN implementation uses L2TP, L2TPv3 sessions must be authenticated prior to transporting traffic. | [Lab 4.18](04-virtual-private-network-srg-requirement-labs.md#lab-418--prohibited-tunnel-protocols-pptp-l2f-and-l2tp) |
| VPN | `SRG-NET-000077-VPN-000280` | CAT III | The VPN Gateway must generate log records containing information to establish what type of events occurred. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000078-VPN-000290` | CAT III | The VPN Gateway must generate log records containing information to establish when (date and time) the events occurred. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000079-VPN-000300` | CAT II | The VPN Gateway must generate log records containing information that establishes the identity of any individual or process associated with the event. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000088-VPN-000310` | CAT II | The VPN Gateway must generate log records containing information to establish where the events occurred. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000089-VPN-000330` | CAT III | The VPN Gateway must generate log records containing information to establish the source of the events. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000091-VPN-000350` | CAT II | The VPN Gateway must produce log records containing information to establish the outcome of the events. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000098-VPN-000370` | CAT III | The VPN Gateway must protect log information from unauthorized read access if all or some of this data is stored locally. | [Lab 4.13](04-virtual-private-network-srg-requirement-labs.md#lab-413--gateway-log-protection-the-log-failure-alert-and-the-action-on-unauthorized-activity) |
| VPN | `SRG-NET-000099-VPN-000380` | CAT II | The VPN Gateway log must protect audit information from unauthorized modification when stored locally. | [Lab 4.13](04-virtual-private-network-srg-requirement-labs.md#lab-413--gateway-log-protection-the-log-failure-alert-and-the-action-on-unauthorized-activity) |
| VPN | `SRG-NET-000100-VPN-000390` | CAT II | The VPN Gateway must protect audit information from unauthorized deletion when stored locally. | [Lab 4.13](04-virtual-private-network-srg-requirement-labs.md#lab-413--gateway-log-protection-the-log-failure-alert-and-the-action-on-unauthorized-activity) |
| VPN | `SRG-NET-000132-VPN-000450` | CAT II | The VPN Gateway must be configured to prohibit the use of all unnecessary and/or nonsecure functions, ports, protocols, and/or services, as defined in the PPSM CAL and vulnerability assessments. | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| VPN | `SRG-NET-000132-VPN-000460` | CAT II | The IPsec VPN Gateway must use IKEv2 for IPsec VPN security associations. | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000132-VPN-000470` | CAT II | The Remote Access VPN Gateway must be configured to prohibit Point-to-Point Tunneling Protocol (PPTP) and L2F. | [Lab 4.18](04-virtual-private-network-srg-requirement-labs.md#lab-418--prohibited-tunnel-protocols-pptp-l2f-and-l2tp) |
| VPN | `SRG-NET-000132-VPN-000480` | CAT II | For site-to-site VPN implementations, the L2TP protocol must be blocked or denied at the security boundary with the private network so unencrypted L2TP packets cannot traverse into the private network of the enclave. | [Lab 4.18](04-virtual-private-network-srg-requirement-labs.md#lab-418--prohibited-tunnel-protocols-pptp-l2f-and-l2tp) |
| VPN | `SRG-NET-000138-VPN-000490` | CAT II | The VPN Gateway must uniquely identify and authenticate organizational users (or processes acting on behalf of organizational users). | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| VPN | `SRG-NET-000140-VPN-000500` | CAT I | The VPN Gateway must use multifactor authentication (e.g., DoD PKI) for network access to non-privileged accounts. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000145-VPN-000510` | CAT II | The VPN Client must implement multifactor authentication for network access to nonprivileged accounts such that one of the factors is provided by a device separate from the system gaining access. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000147-VPN-000520` | CAT II | The TLS VPN must be configured to use replay-resistant authentication mechanisms for network access to nonprivileged accounts. | [Lab 4.15](04-virtual-private-network-srg-requirement-labs.md#lab-415--tls-on-the-gateway-signatures-replay-resistance-and-old-protocol-versions) |
| VPN | `SRG-NET-000147-VPN-000530` | CAT II | The IPsec VPN Gateway must use anti-replay mechanisms for security associations. | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| VPN | `SRG-NET-000148-VPN-000540` | CAT II | The VPN Gateway must uniquely identify all network-connected endpoint devices before establishing a connection. | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags) |
| VPN | `SRG-NET-000164-VPN-000560` | CAT II | The VPN Gateway, when utilizing PKI-based authentication, must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. | [Lab 4.4](04-virtual-private-network-srg-requirement-labs.md#lab-44--validation-of-the-gateway-certificate) |
| VPN | `SRG-NET-000165-VPN-000570` | CAT II | The site-to-site VPN, when using PKI-based authentication for devices, must enforce authorized access to the corresponding private key. | [Lab 4.17](04-virtual-private-network-srg-requirement-labs.md#lab-417--certificates-on-the-gateway-revocation-of-user-and-machine-certificates-the-local-cache-and-the-private-key) |
| VPN | `SRG-NET-000166-VPN-000580` | CAT II | The Remote Access VPN Gateway must use a separate authentication server (e.g., LDAP, RADIUS, TACACS+) to perform user authentication. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000166-VPN-000590` | CAT II | The VPN Gateway must map the authenticated identity to the user account for PKI-based authentication. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000168-VPN-000600` | CAT II | The VPN Gateway must use FIPS-validated SHA-2 or higher hash function to protect the integrity of hash message authentication code (HMAC), Key Derivation Functions (KDFs), Random Bit Generation, hash-only applications, and digital signature verification. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000169-VPN-000610` | CAT II | The VPN Gateway must uniquely identify and authenticate non-organizational users (or processes acting on behalf of non-organizational users). | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000205-VPN-000710` | CAT II | The VPN Gateway must be configured to route sessions to an IDPS for inspection. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000213-VPN-000720` | CAT III | The VPN Gateway must terminate all network connections associated with a communications session at the end of the session. | [Lab 4.8](04-virtual-private-network-srg-requirement-labs.md#lab-48--ending-a-session-logoff-and-disconnecting-an-endpoint-from-ems) |
| VPN | `SRG-NET-000213-VPN-000721` | CAT II | The Remote Access VPN Gateway must terminate remote access network connections after an organization-defined time period. | [Lab 4.14](04-virtual-private-network-srg-requirement-labs.md#lab-414--gateway-sessions-one-session-for-each-user-a-time-limit-and-session-identifiers) |
| VPN | `SRG-NET-000230-VPN-000770` | CAT II | The VPN Gateway must use FIPS 140-2 compliant mechanisms for authentication to a cryptographic module. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000230-VPN-000780` | CAT I | The IPSec VPN must be configured to use FIPS-validated SHA-2 at 384 bits or higher for Internet Key Exchange (IKE). | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000230-VPN-002436` | CAT II | The VPN Gateway must use Always On VPN connections for remote computing. | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| VPN | `SRG-NET-000231-VPN-000790` | CAT II | The VPN Gateway must invalidate session identifiers upon user logoff or other session termination. | [Lab 4.14](04-virtual-private-network-srg-requirement-labs.md#lab-414--gateway-sessions-one-session-for-each-user-a-time-limit-and-session-identifiers) |
| VPN | `SRG-NET-000233-VPN-000800` | CAT II | The VPN Gateway must recognize only system-generated session identifiers. | [Lab 4.14](04-virtual-private-network-srg-requirement-labs.md#lab-414--gateway-sessions-one-session-for-each-user-a-time-limit-and-session-identifiers) |
| VPN | `SRG-NET-000234-VPN-000810` | CAT II | The VPN Gateway must generate unique session identifiers using FIPS-validated Random Number Generator (RNG) based on the Deterministic Random Bit Generators (DRBG) algorithm. | [Lab 4.14](04-virtual-private-network-srg-requirement-labs.md#lab-414--gateway-sessions-one-session-for-each-user-a-time-limit-and-session-identifiers) |
| VPN | `SRG-NET-000235-VPN-000820` | CAT II | The VPN Gateway must fail to a secure state if system initialization fails, shutdown fails, or aborts fail. | [Lab 4.21](04-virtual-private-network-srg-requirement-labs.md#lab-421--secure-failure-denial-of-service-and-an-alternate-path) |
| VPN | `SRG-NET-000313-VPN-001050` | CAT II | The VPN Gateway must be configured to perform an organization-defined action if the audit reveals unauthorized activity. | [Lab 4.13](04-virtual-private-network-srg-requirement-labs.md#lab-413--gateway-log-protection-the-log-failure-alert-and-the-action-on-unauthorized-activity) |
| VPN | `SRG-NET-000314-VPN-001060` | CAT II | The VPN Gateway administrator accounts or security policy must be configured to allow the system administrator to immediately disconnect or disable remote access to devices and/or users when needed. | [Lab 4.8](04-virtual-private-network-srg-requirement-labs.md#lab-48--ending-a-session-logoff-and-disconnecting-an-endpoint-from-ems) |
| VPN | `SRG-NET-000317-VPN-001090` | CAT I | The IPsec VPN Gateway must use AES encryption for the Internet Key Exchange (IKE) proposal to protect confidentiality of remote access sessions. | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000323-VPN-001123` | CAT II | The VPN Gateway must use organization-defined security attributes associated with organization-defined information, source, and destination objects to enforce organization-defined information flow control policies as a basis for flow control decisions. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000325-VPN-001125` | CAT II | The VPN Gateway must uniquely identify and authenticate source by organization, system, application, and/or individual for information transfer. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000326-VPN-001126` | CAT II | The VPN Gateway must uniquely identify and authenticate destination by organization, system, application, and/or individual for information transfer. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000328-VPN-001128` | CAT II | The VPN Gateway, when transferring information between different security domains, must apply the same security policy filtering to metadata as it applies to data payloads. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000334-VPN-001260` | CAT II | The VPN Gateway must off-load audit records onto a different system or media than the system being audited. | [Lab 4.10](04-virtual-private-network-srg-requirement-labs.md#lab-410--off-loading-the-vpn-clients-logs) |
| VPN | `SRG-NET-000335-VPN-001270` | CAT II | The VPN Gateway must generate a log record or an SNMP trap that can be forwarded as an alert to, at a minimum, the SCA and ISSO, of all log failure events where the detection and/or prevention function is unable to write events to either local storage or the centralized server. | [Lab 4.13](04-virtual-private-network-srg-requirement-labs.md#lab-413--gateway-log-protection-the-log-failure-alert-and-the-action-on-unauthorized-activity) |
| VPN | `SRG-NET-000337-VPN-001290` | CAT II | The VPN Gateway must renegotiate the IPsec security association (SA) after eight hours or less. | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| VPN | `SRG-NET-000337-VPN-001300` | CAT II | The VPN Gateway must renegotiate the IKE security association (SA) after eight hours or less. | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000341-VPN-001350` | CAT II | The VPN Gateway must accept the Common Access Card (CAC) credential. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000342-VPN-001360` | CAT II | The VPN Gateway must electronically verify the Common Access Card (CAC) credential. | [Lab 4.6](04-virtual-private-network-srg-requirement-labs.md#lab-46--user-authentication-certificates-saml-and-a-separate-authentication-server) |
| VPN | `SRG-NET-000343-VPN-001370` | CAT II | The VPN Gateway must authenticate all network-connected endpoint devices before establishing a connection. | [Lab 4.9](04-virtual-private-network-srg-requirement-labs.md#lab-49--device-authentication-ztna-certificates-the-ems-serial-number-and-posture-tags) |
| VPN | `SRG-NET-000345-VPN-002430` | CAT II | The VPN Gateway must implement a local cache of revocation data to support path discovery and validation in case of the inability to access revocation information via the network. | [Lab 4.17](04-virtual-private-network-srg-requirement-labs.md#lab-417--certificates-on-the-gateway-revocation-of-user-and-machine-certificates-the-local-cache-and-the-private-key) |
| VPN | `SRG-NET-000352-VPN-001460` | CAT II | The VPN Gateway must use an approved Commercial Solution for Classified (CSfC) when transporting classified traffic across an unclassified network. | [Lab 4.22](04-virtual-private-network-srg-requirement-labs.md#lab-422--gaps-classified-traffic-the-csfc-program-and-nsa-approved-algorithms) |
| VPN | `SRG-NET-000355-VPN-002433` | CAT II | The VPN Gateway providing authentication intermediary services must only accept end entity certificates (user or machine) issued by DOD PKI or DOD-approved PKI Certification Authorities (CAs) for the establishment of VPN sessions. | [Lab 4.4](04-virtual-private-network-srg-requirement-labs.md#lab-44--validation-of-the-gateway-certificate) |
| VPN | `SRG-NET-000369-VPN-001620` | CAT II | The VPN Gateway must disable split-tunneling for remote clients VPNs. | [Lab 4.7](04-virtual-private-network-srg-requirement-labs.md#lab-47--traffic-flow-personal-vpns-split-tunnel-always-on-and-network-lockdown) |
| VPN | `SRG-NET-000371-VPN-001640` | CAT I | The IPsec VPN Gateway must specify Perfect Forward Secrecy (PFS) during Internet Key Exchange (IKE) negotiation. | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| VPN | `SRG-NET-000371-VPN-001650` | CAT I | The VPN Gateway and Client must be configured to protect the confidentiality and integrity of transmitted information. | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| VPN | `SRG-NET-000372-VPN-001660` | CAT II | The VPN Gateway must implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission. | [Lab 4.15](04-virtual-private-network-srg-requirement-labs.md#lab-415--tls-on-the-gateway-signatures-replay-resistance-and-old-protocol-versions) |
| VPN | `SRG-NET-000400-VPN-001940` | CAT I | For accounts using password authentication, the site-to-site VPN Gateway must use SHA-2 or later protocol to protect the integrity of the password authentication process. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000492-VPN-001980` | CAT II | The VPN Gateway must generate log records when successful and/or unsuccessful VPN connection attempts occur. | [Lab 4.12](04-virtual-private-network-srg-requirement-labs.md#lab-412--gateway-log-records-what-a-vpn-record-holds) |
| VPN | `SRG-NET-000510-VPN-002160` | CAT II | The VPN Gateway must use a FIPS-validated cryptographic module to generate cryptographic hashes. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000510-VPN-002170` | CAT II | The VPN Gateway must use a FIPS-validated cryptographic module to implement encryption services for unclassified information requiring confidentiality. | [Lab 4.1](04-virtual-private-network-srg-requirement-labs.md#lab-41--the-provisioned-ipsec-tunnel) |
| VPN | `SRG-NET-000510-VPN-002180` | CAT II | The IPsec VPN Gateway IKE must use NIST FIPS-validated cryptography to implement encryption services for unclassified VPN traffic. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000512-VPN-002220` | CAT I | The IPsec VPN Gateway must use Internet Key Exchange (IKE) for IPsec VPN Security Associations (SAs). | [Lab 4.2](04-virtual-private-network-srg-requirement-labs.md#lab-42--ike-phase-1-ikev2-diffie-hellman-group-proposal-and-key-life) |
| VPN | `SRG-NET-000518-VPN-002280` | CAT II | The VPN Client logout function must be configured to terminate the session on/with the VPN Gateway. | [Lab 4.8](04-virtual-private-network-srg-requirement-labs.md#lab-48--ending-a-session-logoff-and-disconnecting-an-endpoint-from-ems) |
| VPN | `SRG-NET-000519-VPN-002290` | CAT II | The VPN Client must display an explicit logout message to users indicating the reliable termination of authenticated communications sessions. | [Lab 4.11](04-virtual-private-network-srg-requirement-labs.md#lab-411--gaps-the-tls-version-of-ssl-vpn-and-the-logout-message) |
| VPN | `SRG-NET-000520-VPN-002295` | CAT II | The VPN Gateway must dynamically associate security attributes with organization-defined objects in accordance with organization-defined security policies as information is created and combined. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000522-VPN-002320` | CAT II | For site-to-site, VPN Gateway must be configured to store only cryptographic representations of pre-shared Keys (PSKs). | [Lab 4.20](04-virtual-private-network-srg-requirement-labs.md#lab-420--stored-pre-shared-keys-and-snmpv3-with-aes-for-the-management-system) |
| VPN | `SRG-NET-000525-VPN-002330` | CAT I | The IPsec VPN must use AES256 or greater encryption for the IPsec proposal to protect the confidentiality of remote access sessions. | [Lab 4.3](04-virtual-private-network-srg-requirement-labs.md#lab-43--ipsec-phase-2-proposal-pfs-replay-detection-and-key-life) |
| VPN | `SRG-NET-000530-VPN-002340` | CAT II | The TLS VPN Gateway that supports Government-only services must prohibit client negotiation to TLS 1.1, TLS 1.0, SSL 2.0, or SSL 3.0. | [Lab 4.11](04-virtual-private-network-srg-requirement-labs.md#lab-411--gaps-the-tls-version-of-ssl-vpn-and-the-logout-message) |
| VPN | `SRG-NET-000540-VPN-002350` | CAT II | The TLS VPN Gateway that supports citizen- or business-facing network devices must prohibit client negotiation to SSL 2.0 or SSL 3.0. | [Lab 4.15](04-virtual-private-network-srg-requirement-labs.md#lab-415--tls-on-the-gateway-signatures-replay-resistance-and-old-protocol-versions) |
| VPN | `SRG-NET-000550-VPN-002360` | CAT II | The VPN Gateway that provides a Simple Network Management Protocol (SNMP) Network Management System (NMS) must configure SNMPv3 to use FIPS-validated AES cipher block algorithm. | [Lab 4.20](04-virtual-private-network-srg-requirement-labs.md#lab-420--stored-pre-shared-keys-and-snmpv3-with-aes-for-the-management-system) |
| VPN | `SRG-NET-000565-VPN-002390` | CAT I | The VPN remote access server must be configured use cryptographic algorithms approved by NSA to protect NSS for remote access to a classified network. | [Lab 4.22](04-virtual-private-network-srg-requirement-labs.md#lab-422--gaps-classified-traffic-the-csfc-program-and-nsa-approved-algorithms) |
| VPN | `SRG-NET-000565-VPN-002400` | CAT I | The VPN gateway must use cryptographic algorithms approved by NSA to protect NSS when transporting classified traffic across an unclassified network. | [Lab 4.22](04-virtual-private-network-srg-requirement-labs.md#lab-422--gaps-classified-traffic-the-csfc-program-and-nsa-approved-algorithms) |
| VPN | `SRG-NET-000570-VPN-002400` | CAT II | The VPN Gateway must use a FIPS-validated cryptographic module to provision digital signatures. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000575-VPN-002405` | CAT II | The VPN Gateway must use a FIPS-validated cryptographic module to implement encryption services for unclassified information requiring confidentiality. | [Lab 4.16](04-virtual-private-network-srg-requirement-labs.md#lab-416--fips-validated-cryptography-of-the-gateway) |
| VPN | `SRG-NET-000580-VPN-002410` | CAT II | The VPN Gateway must validate certificates used for Transport Layer Security (TLS) functions by performing RFC 5280-compliant certification path validation. | [Lab 4.4](04-virtual-private-network-srg-requirement-labs.md#lab-44--validation-of-the-gateway-certificate) |
| VPN | `SRG-NET-000580-VPN-002431` | CAT II | The VPN Gateway must configure OCSP to ensure revoked user certificates are prohibited from establishing an allowed session. | [Lab 4.17](04-virtual-private-network-srg-requirement-labs.md#lab-417--certificates-on-the-gateway-revocation-of-user-and-machine-certificates-the-local-cache-and-the-private-key) |
| VPN | `SRG-NET-000580-VPN-002432` | CAT II | The VPN Gateway must configure OCSP to ensure revoked machine certificates are prohibited from establishing an allowed session. | [Lab 4.17](04-virtual-private-network-srg-requirement-labs.md#lab-417--certificates-on-the-gateway-revocation-of-user-and-machine-certificates-the-local-cache-and-the-private-key) |
| VPN | `SRG-NET-000705-VPN-000110` | CAT II | The VPN Gateway must employ organization-defined controls by type of denial of service (DoS) to achieve the DoS objective. | [Lab 4.21](04-virtual-private-network-srg-requirement-labs.md#lab-421--secure-failure-denial-of-service-and-an-alternate-path) |
| VPN | `SRG-NET-000715-VPN-000120` | CAT II | The VPN Gateway must implement physically or logically separate subnetworks to isolate organization-defined critical system components and functions. | [Lab 4.19](04-virtual-private-network-srg-requirement-labs.md#lab-419--authorization-and-flow-control-for-traffic-from-the-tunnel) |
| VPN | `SRG-NET-000760-VPN-000160` | CAT II | The VPN Gateway must establish organization-defined alternate communications paths for system operations organizational command and control. | [Lab 4.21](04-virtual-private-network-srg-requirement-labs.md#lab-421--secure-failure-denial-of-service-and-an-alternate-path) |

### Collecting evidence

On the EMS host, run `sudo emscli system get info` and keep the output
(EMS version, FIPS state, operating system, and kernel) with the
checklist, together with the operating system assessment of the host.
Add screenshots or exports of the panes the map cites, above all
*Administration > Admin Users*, *Administration > Admin Roles*,
*Administration > Admin User Settings*, *Administration > SAML SSO*,
*System Settings > EMS Settings* (remote HTTPS access, login banner,
lockout, user verification, code signing, and scheduled backup),
*System Settings > Logs*, *System Settings > EMS Server Certificates*, and
*System Settings > Feature Select*. Export each endpoint profile in use
(*Endpoint Profiles > Manage Profiles*) so that its XML, including the
Remote Access and System Settings profiles, is part of the evidence, and
list the endpoint policies and the groups they apply to. From
*Endpoints > All Endpoints*, export the endpoint list with the FortiClient
version and connection state of each endpoint, and keep the backup
schedule and the location of the EMS database backups.

## Validation and Troubleshooting

- **A feature in the map is missing.** Check the version column against
  both products: a FortiClient feature needs a FortiClient release and,
  usually, an EMS release that offers the setting, and many features need
  a license (ZTNA, EPP) or a FortiOS release on the FortiGate.
- **A setting is not where the map says.** EMS 7.0 and 7.2 run on Windows
  Server and have no `emscli`; some panes were renamed (Zero Trust tags
  became security posture tags in 7.4); and from 7.4.6 the SSL VPN option
  is hidden until it is enabled with `emscli feature set`. Check the
  Administration Guide of your release.
- **A setting has no field in the GUI.** Use the profile's XML
  Configuration view; the XML Reference documents settings that the GUI
  does not show, such as `endpoint_control/invalid_cert_action`.
- **Endpoints stop connecting after hardening.** Check that the endpoint
  control certificate is trusted by the endpoints and matches the EMS FQDN,
  that port 8013 is open, and that the connection key matches; with the
  invalid certificate action set to deny, an untrusted certificate blocks
  every endpoint.
- **An IPsec VPN tunnel fails after the proposals are changed.** The
  phase 1 and phase 2 proposals, Diffie-Hellman groups, and key lifetimes
  in the Remote Access profile must match the FortiGate phase 1 and phase 2
  configuration.
- **A requirement has no matching feature.** Some requirements are met by
  procedure (account reviews, hash checks), by another system (the
  identity provider, FortiAnalyzer, the FortiGate), or by the host
  operating system. Record how each requirement is met, not just which
  feature covers it.

## Security and Best Practices

- Keep FortiClient and EMS on vendor-supported releases, and install
  security updates within 30 days (UEM-S `SRG-APP-000456-UEM-000330`),
  under change control.
- Log administrators on through SAML SSO with CAC, give each a
  least-privilege admin role and trusted hosts, set the session to expire
  after 15 minutes, disable accounts after 35 days of inactivity, and enable
  the login banner.
- Run EMS in FIPS mode where required, install certificates from a
  DoD-approved CA for the web server and endpoint control, and restrict
  remote HTTPS access to the management network.
- Deploy FortiClient with a connection key and the disconnect lock, set the
  invalid EMS certificate action to deny, and sign the installers.
- Configure IPsec VPN tunnels with IKEv2, AES-256, SHA-384,
  Diffie-Hellman group 16 or higher, PFS, and replay detection; reject
  invalid gateway certificates; use smart card certificates; show the DoD
  notice as the disclaimer message; and disable personal VPNs.
- Send EMS and FortiClient logs to FortiAnalyzer or syslog, and back up
  the EMS database to another system.
- Review this map each time Fortinet publishes a FortiClient or EMS
  release or DISA updates the UEM or VPN SRGs.

## References and Knowledge Checks

**References:**

- Fortinet, *FortiClient & FortiClient EMS New Features Guide*, trains 7.0,
  7.2, 7.4, and 8.0, including the Index page of each release
  (docs.fortinet.com, FortiClient documentation).
- Fortinet, *FortiClient EMS Release Notes* (page "What's new") and
  *FortiClient (Windows) Release Notes*, releases 7.0.0 to 8.0.0.
- Fortinet, *FortiClient EMS 7.0.0 Administration Guide* and *FortiClient
  7.0.0 XML Reference* (for the core features), and *FortiClient 8.0.0 EMS
  Administration Guide*, *FortiClient 8.0.0 XML Reference*, *FortiClient
  EMS 8.0.0 CLI Reference*, *FortiClient 8.0.0 Administration Guide*, and
  *FortiClient EMS 8.0.0 Release Notes*.
- DISA Unified Endpoint Management Server SRG V2R6, Unified Endpoint
  Management Agent SRG V2R2, and Virtual Private Network SRG V3R5, from the
  October 2026 STIG Library Compilation.
- [Volume CLXXII Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md)
  (SRG-based assessment),
  [Volume CLXXII Chapter 10](../../volume-172-disa-srgs-and-stigs/chapters/10-fortinet-products-stigs-and-srg-mapping.md) (Fortinet
  products),
  [Volume CCI Chapter 01](../../volume-201-fortiswitch-stig-and-srg-mapping/chapters/01-fortiswitch-feature-version-and-srg-map.md) (the
  FortiSwitch map), and
  [Volume CCII Chapter 01](../../volume-202-fortianalyzer-stig-and-srg-mapping/chapters/01-fortianalyzer-feature-version-and-srg-map.md) (the
  FortiAnalyzer map, the model for this one).

**Knowledge checks:**

1. Why are the UEM Server and UEM Agent SRGs the closest match for EMS
   and FortiClient, and what does the VPN SRG add?
2. Which operating system STIG applies to an EMS 7.2 server, and which to
   an EMS 8.0 server?
3. Where does the version data come from, and how does the version column
   show whether a release number belongs to FortiClient or to EMS?
4. Which FortiClient settings keep an endpoint enrolled in EMS and make it
   accept configuration only from that EMS?
5. Which Remote Access profile settings must match the VPN SRG's IPsec
   requirements, and which VPN requirements are left to the FortiGate?
6. Which requirements can FortiClient and EMS not meet exactly, and how do
   you handle them?

## Summary and Completion Checklist

FortiClient and FortiClient EMS have no STIG, so they are assessed against
the UEM Server SRG for EMS, the UEM Agent SRG for the managed FortiClient
agent, and the VPN SRG for its remote access role, with the operating
system STIGs for the endpoints and the EMS host. This chapter maps
185 features to the FortiClient or EMS release that introduced them,
to 124 requirements (71 UEM-S, 14 UEM-A, and 39
VPN), and to the GUI pane, XML setting, or command that configures them.
The requirement reference also lists the 119 requirements of the UEM
Server and VPN SRGs that no feature cites, 243 in all. The features are
63 core platform features, and 122 features from the
FortiClient & FortiClient EMS 7.0 through 8.0 New Features Guides.
Operational features with no direct requirement fall under the requirement
to disable non-essential capabilities when unused, and the operating
system STIGs still apply in full to every endpoint and to the EMS host.

- [ ] Can explain why FortiClient and EMS are assessed against the UEM
  Server, UEM Agent, and VPN SRGs, and where the operating system STIGs
  apply.
- [ ] Can find the FortiClient or EMS release that introduced a feature.
- [ ] Can map a FortiClient or EMS feature to its UEM or VPN requirement.
- [ ] Can find the GUI pane, XML setting, or command that meets the
  requirement.
- [ ] Can collect the evidence and record the requirements that FortiClient
  and EMS cannot meet exactly.

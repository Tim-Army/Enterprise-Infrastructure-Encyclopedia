# Chapter 02: Unified Endpoint Management Server SRG Requirement Labs

## Learning Objectives

- Prove each Unified Endpoint Management (UEM) Server SRG requirement of this volume on the Chapter 999 lab, with a positive and a negative test.
- Harden the EMS host and console: the release, FIPS mode, the management path, and the certificates.
- Give each administrator an account, a role, and a logon that the directory or the identity provider controls.
- Produce, protect, and off-load the EMS logs, with alerts, backups, and accurate time.
- Manage the endpoints: their status, their software, their posture, and signed installers.
- Test by observation the requirements that no feature of Chapter 01 cites: sessions, audit records, input validation, and certificate logon.
- Run each lab on every host operating system of `ems-204`, and record what EMS cannot meet.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The UEM Server SRG covers a server that enrolls endpoints, pushes policy to an agent, deploys software, and queries the endpoints, and that keeps its own administrators and audit records. EMS is that server. It has no STIG, so it is assessed against this SRG, and its host is assessed against the STIG of its operating system (Chapter 01). EMS is configured in its GUI, and on the Linux-based EMS also with `emscli`, which runs with `sudo` on the host.

The labs go from the host outward. Labs 2.1 to 2.4 cover the host and its release, FIPS mode, the console path, and the certificates. Labs 2.5 to 2.8 cover the administrators: accounts and roles, logon protections, directory accounts, and multifactor logon. Lab 2.9 covers the trusted connections to the FortiGate and the endpoints. Labs 2.10 to 2.13 cover the logs, alerts, off-loading and backup, and time. Labs 2.14 to 2.16 cover the endpoints, the installers, and the features that are not needed. Lab 2.17 covers failure. Labs 2.18 to 2.21 document the requirements that EMS cannot meet.

Labs 2.22 to 2.32 cover the 66 requirements of the SRG that no feature row of Chapter 01 cites. The Fortinet guides say little about them, so most of these labs are observations: the lab does something, and the result is what EMS shows or records. Labs 2.22 and 2.23 cover sessions and the cryptography of a logon. Labs 2.24 to 2.26 cover the audit records: what one record holds, and which events have one. Lab 2.27 covers input and error messages, and Lab 2.28 covers certificate logon through the identity provider. Labs 2.29 to 2.32 document the requirements for which the guides show no setting.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 137 distinct UEM-S SRG requirements, which are all rules of the SRG. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 2.1 | 3 | Requirement lab: The EMS host and release: operating system STIG, supported release, and updates |
| 2.2 | 4 | Requirement lab: FIPS mode of the EMS server |
| 2.3 | 5 | Requirement lab: The console path: HTTPS, allowed hosts, the host firewall, and TLS versions |
| 2.4 | 3 | Requirement lab: Server certificates from the lab CA |
| 2.5 | 6 | Requirement lab: Administrators and roles: who may change what |
| 2.6 | 7 | Requirement lab: Logon protections: session expiration, inactive accounts, password age, lockout, and the banner |
| 2.7 | 2 | Requirement lab: Directory accounts: Active Directory, 389 Directory Server, and RADIUS |
| 2.8 | 3 | Requirement lab: Multifactor logon: SAML single sign-on with the FortiGate as identity provider |
| 2.9 | 2 | Requirement lab: Trusted connections: Fabric devices and the endpoint control channel |
| 2.10 | 5 | Requirement lab: EMS logs: level, retention, and who may read them |
| 2.11 | 2 | Requirement lab: Alerts by email: EMS alerts and endpoint alerts |
| 2.12 | 3 | Requirement lab: Off-loading logs and backing up the database |
| 2.13 | 2 | Requirement lab: Time: the host clock and its time sources |
| 2.14 | 2 | Requirement lab: Endpoint status, software inventory, and security posture tags |
| 2.15 | 4 | Requirement lab: FortiClient installers: who may deploy them, and code signing |
| 2.16 | 1 | Requirement lab: Nonessential capabilities: Feature Select and the services that are on by default |
| 2.17 | 2 | Requirement lab: Failure: diagnostic logs and the state of the HA cluster |
| 2.18 | 5 | Gap lab: Gaps: local administrator password rules |
| 2.19 | 3 | Gap lab: Gaps: signed policies |
| 2.20 | 5 | Gap lab: Gaps: audit records of account events, privileged functions, and logons |
| 2.21 | 2 | Gap lab: Gaps: a lockout held until released, and the signature check of EMS updates |
| 2.22 | 6 | Requirement lab: Logout and session identifiers of the console |
| 2.23 | 7 | Requirement lab: Hashes, replay resistance, and the TLS versions of the console |
| 2.24 | 10 | Requirement lab: Content and integrity of the audit records |
| 2.25 | 9 | Requirement lab: Audit records of privileges, security objects, and privileged activity |
| 2.26 | 8 | Requirement lab: Audit records of sessions, start-up, and the life of an account |
| 2.27 | 5 | Requirement lab: Input validation, error messages, and hidden passwords |
| 2.28 | 4 | Requirement lab: Certificate logon through the identity provider, and the private key of the server |
| 2.29 | 5 | Gap lab: Gaps: concurrent sessions, the session lock, and cached authenticators |
| 2.30 | 6 | Gap lab: Gaps: temporary accounts, group authenticators, and notices of account changes |
| 2.31 | 3 | Gap lab: Gaps: lowercase, numeric, and special characters in local passwords |
| 2.32 | 3 | Gap lab: Gaps: start-up self-tests, the notice of a failed test, and old software components |

A **requirement lab** configures the FortiClient and EMS setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiClient and EMS cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.

## Design Considerations

- **Run each lab once for each host operating system.** The four builds of `ems-204` take the same EMS settings, and differ in the host: its STIG, its time service, its firewall, and its cryptographic modules. The table under *Implementation and Automation* says what to compare.
- **Use a throwaway account for lockout tests.** A lockout test can lock the account you are logged on with. Run it against a local test administrator, and keep a shell on `ems-204` open.
- **Keep your own path open.** Labs 2.3 and 2.5 limit the console to allowed and trusted hosts. Run them from `admin-201`, and take the snapshot first.
- **Prove the record, not only the setting.** For the logging requirements the evidence is a record: the line in the Log Viewer, the same record on `faz-202`, or the backup file on `files-201`.
- **Some requirements are procedures.** A supported release, updates within 30 days, and the removal of installation accounts are shown by a record or a review, not by a setting alone.
- **An observation lab passes on what the product shows.** Labs 2.22 to 2.28 have no setting to configure for most rows. The positive test says what EMS must show or record, and a row whose record or behavior is missing fails. Record the EMS release with each result, because a behavior that the guides do not describe can change with a release.
- **Say what a lab CA and a lab identity provider cannot prove.** `ca-201` proves the certificate mechanics but not DoD trust, and `fgt-202` as identity provider does not enforce CAC. The labs keep those points open.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted.
The placeholders are `<ADAPTER>` and `<SERVICE>` for the adapter and the service of a host firewall rule, `<FEATURE>` for the name of an EMS feature, `<FILE>`, `<USER>`, and `<PASSWORD>` for the backup, `<INSTALLER_FILE>` for an EMS installer, and `<DOD_BANNER>` for the approved banner text. Names and addresses are those of Chapter 999. Commands are `emscli` commands, run with `sudo` on `ems-204`. A step that names a GUI pane has no command in Chapter 01. In Lab 2.28 the commands of the steps on `fgt-202` are FortiOS commands from [Volume CLXXII, Chapter 30](../../volume-172-disa-srgs-and-stigs/chapters/30-fortigate-feature-version-and-stig-map.md), with `<CA_CERT>`, `<SUBJECT>`, `<CRL_URL>`, and `<SECONDS>` for the values of `ca-201`.

### Operating systems for each lab

Run every lab of this chapter on each flavor of `ems-204` you assess: Ubuntu 24.04, Ubuntu 22.04, RHEL 9, and CentOS Stream 9 (Labs 999.2 to 999.5). The EMS steps are the same on all four. Compare these points between the flavors, and name the flavor in the evidence folder.

| Lab | What differs by host operating system | Endpoints |
| --- | --- | --- |
| 2.1 | The STIG the host is assessed against: Ubuntu 24.04 LTS, Ubuntu 22.04 LTS, or RHEL 9. CentOS Stream 9 has none | None |
| 2.2 | The FIPS state that `emscli system get info fips` reports, and the cryptographic modules of the host | None |
| 2.3 | The host firewall that `emscli execute enable-firewall` turns on, and the open ports | None |
| 2.13 | The time service of the host that points at `ntp-201a` and `ntp-201b` | None |
| 2.9, 2.14, 2.16 | Nothing on the host | Each endpoint type of the run |
| 2.15 | Nothing on the host | `fct-204w` for the signature. Code signing covers the Windows installers |
| 2.23 | The FIPS state of the host, as in Lab 2.2, and the TLS library of the host | One desktop endpoint, for the registration capture |
| 2.26 | The log of the host that records the SSH logon and the `emscli` command | None |
| 2.28 | The path, the owner, and the mode of the private key files | None |
| 2.32 | The package manager that lists the installed EMS packages | None |
| All others | Nothing that Chapter 01 names. Record any pane or command that a flavor lacks | None |

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes.

## Validation and Troubleshooting

Before each lab, confirm the baseline: the console of `ems-204` opens from `admin-201` by its name, `sudo emscli system get info` shows the release and the flavor, and *Dashboard > Status* shows an active license. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| An `emscli` command is refused | It was run without `sudo`, or the option belongs to another release | Run it with `sudo`, compare with the EMS CLI Reference of the release, and record the difference |
| The console refuses `admin-201` | The allowed hosts or the trusted hosts do not hold `10.200.0.74` | Fix the list from a shell on `ems-204`, or restore the baseline |
| A directory administrator cannot log on | EMS does not trust the certificate of `dc-204`, the bind account is wrong, or the group has no role | Check *Administration > Authentication Servers* and *Administration > Admin Users* |
| No alert email arrives | `mail-202` is unreachable, or the account or the security setting is wrong | Use *Send Test Email* under *System Settings > SMTP Server* |
| No system log reaches `faz-202` | EMS is not an authorized device on the FortiAnalyzer | Authorize it there |
| You are locked out after a lockout test | The test hit your own account | Wait for the lockout period, or restore the baseline |

## Security and Best Practices

- Run every test inside the lab network, and never point a negative test at a production EMS.
- Generate fresh secrets, keys, and passwords for each run, write them as `<SECRET>` in the evidence, and delete them in the cleanup.
- Keep a shell on `ems-204` open while you test allowed hosts, trusted hosts, and lockout.
- Open the uplink of `gw-201` for `ems-204` only for the labs that need FortiGuard, and close it again.
- Treat a negative test that fails to refuse as a finding, not as a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md) for the rows these labs prove.
- [Volume CLXXII, Chapter 30](../../volume-172-disa-srgs-and-stigs/chapters/30-fortigate-feature-version-and-stig-map.md) for the FortiOS commands of Lab 2.28.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Unified Endpoint Management Server SRG V2R6, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiClient 8.0.0 EMS Administration Guide*, *FortiClient EMS 8.0.0 CLI Reference*, and *FortiClient 8.0.0 XML Reference*, which Chapter 01 used.
- The STIG of the host operating system of `ems-204`: Ubuntu 24.04 LTS, Ubuntu 22.04 LTS, or RHEL 9.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Which STIG applies to the host of `ems-204` in each of its four builds?
2. Why must FIPS mode be decided before EMS is installed?
3. Which two lists limit who reaches the EMS console, and what does each one hold?
4. Why do the labs prefer directory and SAML administrators to local ones?
5. Which requirements can EMS not meet, and what is the compensating control for each group?
6. Why are Labs 2.22 to 2.28 observations, and what does a pass mean in them?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. `ems-204` at its `baseline-204` snapshot, on the flavor you assess. A shell on `ems-204` with `sudo`, and a browser on `admin-201`. The built-in admin, a local test administrator, the test administrators of `dc-204`, and a RADIUS test administrator. `fgt-202`, `mail-202`, `files-201`, and, for the logging labs, `faz-202`. **Cost:** none beyond the Chapter 999 lab.

### Lab 2.1 — The EMS host and release: operating system STIG, supported release, and updates

**Goal.** Show which operating system STIG the host is assessed against, that EMS runs a release the vendor supports, and how updates reach EMS and the endpoints.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000516-UEM-000391` | II | The UEM server must be configured in accordance with the security configuration settings based on DoW security configuration or implementation guidance, including STIGs, NSA configuration guides, CTOs, and DTMs. | EMS server host: Windows Server for EMS 7.0 and 7.2; Linux (Ubuntu 22.04 or 24.04, RHEL 9, CentOS Stream 9) from EMS 7.4.0; Linux-based EMS model, with RHEL 9 and CentOS 9 support; EMS as a VM image (KVM, VMware, then Hyper-V and VirtualBox); and 1 more |
| `SRG-APP-001035-UEM-000408` | I | The UEM server must be a version supported by the vendor. | Supported EMS release and EMS upgrades; Upgrade and compatibility matrix signature, and firmware maturity levels (Feature and Mature tags) |
| `SRG-APP-000456-UEM-000330` | I | The UEM server must install security-relevant software updates within 30 days unless the time period is directed by an authoritative source (e.g., IAVM, CTOs, DTMs, STIGs). | Supported EMS release and EMS upgrades; FortiClient installers and deployment to endpoints; Signature and engine updates from FortiGuard or FortiManager; and 4 more |

**Uses.** `ems-204` on each flavor, and `admin-201`.

**Configure.**

1. Record the release, the operating system, and the kernel.

   ```text
   sudo emscli system get info
   ```

2. Assess the host against the STIG of its operating system, as Chapter 01 says: the Ubuntu 24.04 LTS, Ubuntu 22.04 LTS, or RHEL 9 STIG. For CentOS Stream 9, which has no STIG, use the General Purpose Operating System SRG and record the build as a comparison.
3. Read the release under *Dashboard > Status* (System Information), and compare it with the releases Fortinet supports.
4. Decide how EMS upgrades. Where upgrades go through change control, turn *Let EMS schedule automatic upgrade* off under *System Settings > EMS Settings*.

   ```text
   sudo emscli config set autoupgrade --enable false
   ```

5. If a newer patch release exists, install it from a file you downloaded and checked.

   ```text
   sudo emscli execute upgrade ems --local.file <INSTALLER_FILE>
   ```

6. Under *System Settings > EMS Alerts*, enable *New EMS version is available for deployment*. Under *System Settings > FortiGuard Services*, turn *Enable SSL* on.

**Positive test.** The output of step 1 names a supported release and the expected operating system. After step 5 it names the new release, and the endpoints are still connected. The alert for a new EMS version is enabled.

**Negative test.** With the automatic upgrade off, EMS stays on its release although a newer patch release exists: it installs nothing by itself. Then show the procedure: a record with the release date of the newest patch and the date you installed it. More than 30 days between the two is a finding.

**Evidence.** The output of `emscli system get info` before and after, the STIG assessment of the host or its reference, the EMS Settings pane, and the update record.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.2 — FIPS mode of the EMS server

**Goal.** Show that EMS runs in FIPS mode, which is set at installation, and record that the guides cite no FIPS 140-3 validation for it.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000514-UEM-000389` | I | The UEM server must use a FIPS-validated cryptographic module to generate cryptographic hashes. | EMS FIPS mode (OpenSSL FIPS mode, set at installation); Deploying EMS with Docker Compose or on Kubernetes |
| `SRG-APP-000555-UEM-000393` | I | The UEM server must be configured to implement FIPS 140-3 mode for all server and agent encryption. | EMS FIPS mode (OpenSSL FIPS mode, set at installation) |
| `SRG-APP-000179-UEM-000110` | I | The UEM server must use FIPS-validated SHA-2 or higher hash function to protect the integrity of keyed-hash message authentication code (HMAC), Key Derivation Functions (KDFs), Random Bit Generation, and hash-only applications. | EMS FIPS mode (OpenSSL FIPS mode, set at installation) |
| `SRG-APP-000412-UEM-000283` | I | The UEM server must configure web management tools with FIPS-validated Advanced Encryption Standard (AES) cipher block algorithm to protect the confidentiality of maintenance and diagnostic communications for nonlocal maintenance sessions. | EMS FIPS mode (OpenSSL FIPS mode, set at installation); Remote HTTPS access to the EMS console, allowed hosts, and HTTP-to-HTTPS redirect |

**Uses.** `ems-204`, built with the `enable_fips` installation parameter (Lab 999.2, step 3), and `admin-201`.

**Configure.**

1. Confirm that this build of `ems-204` was installed with the `enable_fips` installation parameter. A build without it cannot be changed afterward: build it again.
2. Read the FIPS state.

   ```text
   sudo emscli system get info fips
   ```

3. Confirm the console settings under *System Settings > EMS Settings*: *Remote HTTPS Access* on, and *Redirect HTTP Request to HTTPS* on.
4. The Docker Compose and Kubernetes settings of Chapter 01 (`EMS_FIPS_ENABLED` and `fips`) are not built in this lab.

**Positive test.** The command reports FIPS mode as enabled. A TLS client on `admin-201` connects to the console with TLS 1.2 or later and an AES cipher suite with a SHA-2 hash.

**Negative test.** From `admin-201`, offer the console only a cipher suite that FIPS mode does not allow: the handshake is refused. Repeat on a build without `enable_fips` to see the difference. Then record the open point: Chapter 01 found no FIPS 140-3 validation for EMS in the guides, so ask Fortinet for the validation status of the release, and record a finding until you have it.

**Evidence.** The output of `emscli system get info fips`, the handshake results from `admin-201` on both builds, the cryptographic module state of the host operating system, and the note on the validation.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.3 — The console path: HTTPS, allowed hosts, the host firewall, and TLS versions

**Goal.** Show that the console is reached only over HTTPS with TLS 1.2 or later, only from allowed hosts, and that the host firewall leaves only the required ports open.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000142-UEM-000080` | II | The firewall protecting the UEM server platform must be configured so only DoW-approved ports, protocols, and services are enabled. (Refer to the DoW Ports, Protocols, Services Management [PPSM] Category Assurance Levels [CAL] list for DoW-approved ports, protocols, and services). | Required services and ports, and the EMS host firewall |
| `SRG-APP-000383-UEM-000254` | II | The UEM server must disable organization-defined functions, ports, protocols, and services (within the application) deemed unnecessary and/or nonsecure. | Required services and ports, and the EMS host firewall; Feature Select (features shown in EMS and enabled on endpoints) |
| `SRG-APP-000191-UEM-000118` | II | The UEM server must be configured to invoke either host-OS functionality or server functionality to provide a trusted communication channel between itself and remote administrators that provides assured identification of its endpoints and protection of the communicated data from modification and disclosure using [selection: -IPsec, -SSH, -TLS, -HTTPS]. | Remote HTTPS access to the EMS console, allowed hosts, and HTTP-to-HTTPS redirect |
| `SRG-APP-000439-UEM-000313` | I | The UEM server must connect to [assignment: [list of applications]] and managed mobile devices with an authenticated and secure (encrypted) connection to protect the confidentiality and integrity of transmitted information. | Remote HTTPS access to the EMS console, allowed hosts, and HTTP-to-HTTPS redirect; FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key; Signature and engine updates from FortiGuard or FortiManager |
| `SRG-APP-000014-UEM-000009` | II | The UEM server must use TLS 1.2, or higher, to protect the confidentiality of sensitive data during electronic dissemination using remote access. | TLS 1.0 and 1.1 for EMS file downloads |

**Uses.** `ems-204`, `admin-201`, and `nms-201` as a host that is not allowed.

**Configure.**

1. Under *System Settings > EMS Settings*, turn *Remote HTTPS Access* on and *Redirect HTTP Request to HTTPS* on.
2. Limit the console to the administrator workstation.

   ```text
   sudo emscli config set console --allowed.hosts 10.200.0.74
   ```

3. Turn the host firewall on, and deny each service that *Required services and ports* of the Administration Guide does not list for this lab.

   ```text
   sudo emscli execute enable-firewall
   sudo emscli system set firewall deny --adapter <ADAPTER> --service <SERVICE>
   ```

4. Under *System Settings > EMS Settings*, turn *Enable TLS 1.0/1.1* off.
5. Under *System Settings > FortiGuard Services*, turn *Enable SSL* on.

**Positive test.** The console opens from `admin-201` over HTTPS with TLS 1.2 or later. A request over HTTP is redirected to HTTPS. A port scan from `admin-201` finds only the ports that the Administration Guide lists.

**Negative test.** Open the console from `nms-201`: refused. Offer TLS 1.1 from `admin-201`, to the console and to the installer download address: refused. Connect to a service you denied in step 3: refused.

**Evidence.** The EMS Settings pane, the three commands with their output, the port scan, and the refused connections from `nms-201` and with TLS 1.1.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.4 — Server certificates from the lab CA

**Goal.** Show that EMS presents certificates from the lab CA to administrators and endpoints, distributes the CA certificates, and does not trust a server whose certificate does not validate.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000427-UEM-000298` | II | The UEM server must only allow the use of DoW PKI established certificate authorities for verification of the establishment of protected sessions. | EMS server certificates (web server, endpoint control, and Chromebook services); CA certificates installed on endpoints; Improved certificate UX; and 1 more |
| `SRG-APP-000191-UEM-000119` | II | The UEM server must be configured to invoke either host-OS functionality or server functionality to provide a trusted communication channel between itself and managed devices that provides assured identification of its endpoints and protection of the communicated data from modification and disclosure using [selection: -TLS, -HTTPS]. | EMS server certificates (web server, endpoint control, and Chromebook services); FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key; FortiClient and EMS persistent connection |
| `SRG-APP-000605-UEM-000401` | II | The UEM server must validate certificates used for Transport Layer Security (TLS) functions by performing RFC 5280-compliant certification path validation. | EMS server certificates (web server, endpoint control, and Chromebook services) |

**Uses.** `ems-204`, `ca-201`, `mail-202`, `admin-201`, and one endpoint.

**Configure.**

1. Upload the web server certificate and the endpoint control certificate of Lab 999.1 under *System Settings > EMS Server Certificates*.
2. Choose them under *System Settings > EMS Settings* (Webserver Certificate, Endpoint Control Certificate).
3. Upload the CA certificate of `ca-201` under *Endpoint Policy & Components > CA Certificates*, and turn *Install CA Certificate on Client* on in *Endpoint Profiles > System Settings*.
4. Under *System Settings > EMS Settings*, record the state of *Use Persistent Connections*.
5. The custom ZTNA CA certificate (*EMS CA Certificate (ZTNA)*) needs prerequisite P10, which this lab does not build.

**Positive test.** The browser on `admin-201` validates the console certificate against `ca-201` without a warning. The endpoint connects to EMS, and holds the CA certificate that EMS installed. *Send Test Email* under *System Settings > SMTP Server* succeeds, because the certificate of `mail-202` chains to a CA in the certificate store of the host.

**Negative test.** Give `mail-202` a self-signed certificate: *Send Test Email* fails, which shows that EMS validates the path. Open the console from a browser that does not trust `ca-201`: it warns. An endpoint with the invalid certificate action set to deny refuses an EMS certificate from another CA (Lab 3.2). `ca-201` stands in for the DoD PKI, so the DoD trust anchors keep a procedural check.

**Evidence.** The certificate list of EMS, the chain that the console presents, the CA certificate on the endpoint, and the failed test email with its message.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18). Put the certificate of `ca-201` back on `mail-202`.

### Lab 2.5 — Administrators and roles: who may change what

**Goal.** Show that each administrator has an account of their own with a role, that a role decides what the administrator may change, and that the accounts of the installation are reviewed.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000148-UEM-000082` | II | The UEM server must uniquely identify and authenticate organizational users (or processes acting on behalf of organizational users). | Administrator accounts: built-in admin, EMS local, Windows, and LDAP administrators, with trusted hosts; Administrator authentication through Active Directory (LDAP or LDAPS); Individual onboarding, authentication server configuration for onboarding, and group assignment by invitation code; and 1 more |
| `SRG-APP-000151-UEM-000085` | II | All UEM server local accounts created during application installation and configuration must be removed. Note: In this context local accounts refers to user and or administrator accounts on the server that use user name and password for user access and authentication. | Administrator accounts: built-in admin, EMS local, Windows, and LDAP administrators, with trusted hosts; Password recovery for EMS administrators (PasswordRecovery tool) |
| `SRG-APP-000329-UEM-000202` | II | The UEM server must be configured to have at least one user in defined administrator roles. | Administrator accounts: built-in admin, EMS local, Windows, and LDAP administrators, with trusted hosts |
| `SRG-APP-000380-UEM-000251` | II | The UEM server must enforce access restrictions associated with changes to the server configuration. | Administrator roles (super, standard, endpoint, read-only, restricted, and custom roles); Separate endpoint profiles (Remote Access, ZTNA, Web Filter, and other profile types); Automatic upgrade of EMS to the latest patch release; and 2 more |
| `SRG-APP-000133-UEM-000078` | II | The UEM server must limit privileges to change the software resident within software libraries. | Administrator roles (super, standard, endpoint, read-only, restricted, and custom roles) |
| `SRG-APP-000090-UEM-000051` | II | The UEM server must be configured to allow only specific administrator roles to select which auditable events are to be audited. | Administrator roles (super, standard, endpoint, read-only, restricted, and custom roles); EMS logs: log level and automatic clearing of logs, alerts, and events |

**Uses.** `ems-204`, `dc-204`, `admin-201`, and `nms-201` as a host that is not trusted.

**Configure.**

1. Under *Administration > Admin Roles*, create the role `lab-readonly` from the read-only role, and the role `lab-endpoint`, which may manage endpoints and may not change system settings, installers, or logs.
2. Under *Administration > Admin Users*, create one administrator for each role, turn *Restrict Login to Trusted Hosts* on with `10.200.0.74`, and keep the built-in admin as the account of last resort.
3. Assign the administrators group of `dc-204` to a role under *Administration > Admin Users* (Lab 2.7 adds the server).
4. List the accounts under *Administration > Admin Users*, and remove every local account that the installation or the setup created and that is not the built-in admin.
5. Chapter 01 names no setting for the PasswordRecovery tool: restrict root access to the host of `ems-204`.
6. Confirm that `emscli` needs `sudo`.

   ```text
   sudo emscli system get info
   ```

**Positive test.** Each administrator logs on with their own account and sees what the role allows. The list of administrators holds at least one super administrator, and no account without an owner. The `lab-endpoint` administrator can assign a policy.

**Negative test.** As `lab-readonly`, try to change a profile under *Endpoint Profiles > Manage Profiles*, to create an installer, to turn the automatic upgrade on, and to change the log level under *System Settings > Logs*: each is refused or not offered. Log on from `nms-201`: refused. Run `emscli system get info` as an operating system user without `sudo`: refused.

**Evidence.** The roles with their permissions, the list of administrators, each refusal with the Log Viewer record of it if EMS writes one, and the refused `emscli` command.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.6 — Logon protections: session expiration, inactive accounts, password age, lockout, and the banner

**Goal.** Show that an idle session ends after 15 minutes, that unused accounts are disabled and passwords expire, that three failed logons lock an account, and that the banner comes before the logon.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000295-UEM-000169` | II | The UEM server must automatically terminate a user session after an organization-defined period of user inactivity. | Session expiration, disabling of inactive administrator accounts, and password age |
| `SRG-APP-000003-UEM-000003` | II | The UEM server must initiate a session lock after a 15-minute period of inactivity. | Session expiration, disabling of inactive administrator accounts, and password age |
| `SRG-APP-000025-UEM-000014` | II | The UEM server must automatically disable accounts after a 35-day period of account inactivity. | Session expiration, disabling of inactive administrator accounts, and password age |
| `SRG-APP-000174-UEM-000104` | II | The UEM server must enforce a 180-day maximum password lifetime restriction. | Session expiration, disabling of inactive administrator accounts, and password age |
| `SRG-APP-000065-UEM-000036` | II | The UEM server must enforce the limit of three consecutive invalid logon attempts by a user during a 15-minute time period. | Administrator lockout after failed logons |
| `SRG-APP-000068-UEM-000037` | II | The UEM server must display the Standard Mandatory DoW Notice and Consent Banner before granting access to the application. | Login banner before EMS logon |
| `SRG-APP-000069-UEM-000038` | III | The UEM server must retain the access banner until the user acknowledges acceptance of the access conditions. | Login banner before EMS logon |

**Uses.** `ems-204`, `admin-201`, and a local test administrator.

**Configure.**

1. Under *Administration > Admin User Settings*, set *Expire login session after x minutes* to 15, *Disable administrators' accounts when inactive for x days* to 35, and *Change password after x days* to 180.
2. Under *System Settings > EMS Settings*, set *Admin Lockout Attempt* to 3, and set the *Admin Lockout Period*.
3. On the same pane, turn *Enable login banner* on, and enter `<DOD_BANNER>`, the Standard Mandatory DoD Notice and Consent Banner.

**Positive test.** The logon page shows the full banner first, and the logon form follows only after the administrator accepts it. A session left idle for 15 minutes ends, and the next action asks for a logon. The Admin User Settings pane shows 35 and 180 days.

**Negative test.** Enter a wrong password three times for the test administrator: the account is locked, and the correct password is refused during the lockout period. Decline the banner: no logon form. The 35-day and 180-day limits cannot be waited for in a lab: set each to one day on the test administrator's flavor, wait a day, and see the account disabled and the password change demanded, or record them as shown by the setting only.

**Evidence.** The two panes, a screenshot of the banner with its full text, the time of the last action and of the forced logon, and the refused logon during the lockout.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.7 — Directory accounts: Active Directory, 389 Directory Server, and RADIUS

**Goal.** Show that EMS takes its administrators from a directory over a trusted connection, so that an account is managed in one place, and record how a 389 Directory Server and a RADIUS server fit in.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000023-UEM-000012` | II | The UEM server must provide automated mechanisms for supporting account management functions. | Administrator authentication through Active Directory (LDAP or LDAPS); Entra ID integration (Entra ID authentication server); Assign AD and local Windows server groups to admin roles; and 2 more |
| `SRG-APP-000191-UEM-000117` | II | The UEM server must be configured to provide a trusted communication channel between itself and authorized IT entities using [selection: -IPsec, -SSH, -mutually authenticated TLS, -mutually authenticated DTLS, -HTTPS]. | Administrator authentication through Active Directory (LDAP or LDAPS); Fabric devices: FortiGate connections authorized by EMS; EMS alerts by email, and the SMTP server; and 3 more |

**Uses.** `ems-204`, `dc-204`, `ds-204`, `radius-201a`, `fgt-202`, `mail-202`, `ca-201`, and `admin-201`.

**Configure.**

1. Under *Administration > Authentication Servers*, add `dc-204` with *LDAPS connection* on, *Certificate hostname check* on, the bind account, and the certificate of `ca-201`.
2. Under *Administration > Admin Users*, assign the administrators group of `dc-204` to a role.
3. Under *Administration > RADIUS*, add `radius-201a` with the *Client Secret*, choose the *Authentication Method*, and use *Test Connection*.
4. Try to add `ds-204` under *Administration > Authentication Servers*. Chapter 01 documents only Active Directory there, so record whether EMS accepts a 389 Directory Server. If it does not, the users of `ds-204` reach EMS through `radius-201a`, which uses `ds-204` as its user store (Lab 999.8).
5. Confirm the other trusted connections: `fgt-202` is the only authorized device under *Fabric & Connectors > Fabric Devices*, and *System Settings > SMTP Server* uses *Security: SMTPS*.
6. The Entra ID server, the SCIM connection, and the AD connector of Chapter 01 are not built in this lab.

**Positive test.** A member of the administrators group of `dc-204` logs on to the console and has the role of the group. A RADIUS administrator logs on, and the log of `radius-201a` shows the request from `10.200.0.59`.

**Negative test.** Disable the account in `dc-204`: the next logon is refused, with no change in EMS. Add `dc-204` by its address, which its certificate does not hold: the connection fails the hostname check. Enter a wrong client secret for `radius-201a`: *Test Connection* fails. Then record the limit of RADIUS: Chapter 01 notes that EMS offers only PAP, CHAP, or EAP-MD5.

**Evidence.** The Authentication Servers and RADIUS panes with secrets hidden, the logons with their roles, each refusal, the log of `radius-201a`, and the result of step 4.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18). Enable the account in `dc-204` again.

### Lab 2.8 — Multifactor logon: SAML single sign-on with the FortiGate as identity provider

**Goal.** Show that an administrator logs on through SAML single sign-on and is mapped to an EMS account, and record that the lab's identity provider does not enforce a CAC.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000149-UEM-000083` | II | The UEM server must be configured to use a DoW Central Directory Service to provide multifactor authentication for network access to privileged and nonprivileged accounts. | SAML single sign-on for administrators (FortiAuthenticator, FortiGate, Entra ID, Okta, AD FS); SAML SSO enhancements for administrator logon |
| `SRG-APP-000154-UEM-000088` | II | The UEM server must be configured to use DoW PKI for multifactor authentication. This requirement is included in SRG-APP-000149. | SAML single sign-on for administrators (FortiAuthenticator, FortiGate, Entra ID, Okta, AD FS) |
| `SRG-APP-000177-UEM-000108` | II | The UEM server must map the authenticated identity to the individual user or group account for PKI-based authentication. | SAML single sign-on for administrators (FortiAuthenticator, FortiGate, Entra ID, Okta, AD FS) |

**Uses.** `ems-204`, `fgt-202` as the identity provider, `dc-204`, and `admin-201`.

**Configure.**

1. Under *Administration > SAML SSO*, configure single sign-on with `fgt-202` as the identity provider (Lab 999.9, step 6), and exchange the certificates of the two sides.
2. Map the SAML administrators to roles, as the pane offers.
3. Chapter 01 says to use an identity provider that enforces CAC. `fgt-202` authenticates the users of `dc-204` with a password in this lab, so the CAC part stays untested.

**Positive test.** The logon page of EMS sends the administrator to `fgt-202`. After the logon there, the administrator is in the console under their own name with the mapped role, and EMS never saw a password.

**Negative test.** Log on at the identity provider as a user who is not in the administrators group: EMS refuses the assertion or gives no role. Change the certificate of the identity provider that EMS holds: the logon fails. Then record the open point of `SRG-APP-000149-UEM-000083` and `SRG-APP-000154-UEM-000088`: multifactor logon with DoD PKI needs an identity provider that enforces CAC, which this lab does not have.

**Evidence.** The SAML SSO pane, the logon with the mapped name and role, each refusal, and the note on the CAC.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.9 — Trusted connections: Fabric devices and the endpoint control channel

**Goal.** Show that EMS shares data only with a FortiGate it has authorized, and accepts only endpoints that hold the connection key over a connection both sides authenticate.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000580-UEM-000398` | II | The UEM server must authenticate endpoint devices (servers) before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based. | Fabric devices: FortiGate connections authorized by EMS; FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key; FortiGate per-VDOM connection, Fabric Devices enhancements, and token (OAuth 2.0) authentication of Fabric connectors |
| `SRG-APP-000395-UEM-000266` | I | Before establishing a connection to any endpoint device being managed, the UEM server must establish a trusted path between the server and endpoint that provides assured identification of the end point using a bidirectional authentication mechanism configured with a FIPS-validated Advanced Encryption Standard (AES) cipher block algorithm to authenticate with the device. | FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key; Action on an invalid EMS certificate (allow, warn, or deny) |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and two endpoints of the run.

**Configure.**

1. Under *Fabric & Connectors > Fabric Devices*, confirm that `fgt-202` is authorized, and that no other device is.
2. Under *System Settings > EMS Settings*, set the *FortiClient Telemetry Connection Key*. Endpoints register with the FQDN `ems-204.lab204.example`.
3. In the profile `lab-system`, set the action on an invalid EMS certificate.

   ```text
   endpoint_control/invalid_cert_action=deny
   ```

**Positive test.** `fgt-202` shows the endpoints and their tags that EMS shares with it. An endpoint registers with the key, over TLS on port 8013, to an EMS whose certificate chains to `ca-201`.

**Negative test.** Deauthorize `fgt-202` under *Fabric & Connectors > Fabric Devices*: it receives no more endpoint data until you authorize it again. Register the second endpoint with a wrong key: refused. A capture on `gw-201` shows the Telemetry connection as TLS, with no profile content in clear text. The FIPS validation of the AES module is the open point of Lab 2.2.

**Evidence.** The Fabric Devices pane in both states, the endpoint list, the refused registration, and the capture.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

### Lab 2.10 — EMS logs: level, retention, and who may read them

**Goal.** Show that EMS writes its logs at a set level, keeps them for a set time, shows them in a form an administrator can read, and lets only authorized administrators read or clear them.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000089-UEM-000049` | II | The UEM server must provide audit record generation capability for DoW-defined auditable events within all application components. | EMS logs: log level and automatic clearing of logs, alerts, and events |
| `SRG-APP-000120-UEM-000070` | II | The UEM server must protect audit information from unauthorized deletion. | EMS logs: log level and automatic clearing of logs, alerts, and events |
| `SRG-APP-000516-UEM-000392` | II | The UEM server must be configured to allow authorized administrators to read all audit data from audit records on the server. | Log Viewer; Consolidated endpoint events, with EMS installed with a separate time series Elasticsearch database |
| `SRG-APP-000089-UEM-000050` | II | The UEM server must be configured to provide audit records in a manner suitable for the authorized administrators to interpret the information. | Log Viewer |
| `SRG-APP-000118-UEM-000068` | II | The UEM server must protect audit information from any type of unauthorized read access. | Log Viewer |

**Uses.** `ems-204`, `admin-201`, and the `lab-endpoint` administrator of Lab 2.5.

**Configure.**

1. Under *System Settings > Logs*, set *Log level* to Info, and set *Automatically clear logs older than* to the retention time your organization defines.
2. Open *Administration > Log Viewer* as a super administrator.
3. The *Endpoints > All Events* page of Chapter 01 needs an Elasticsearch cluster (P13), which this lab does not build.

**Positive test.** The Log Viewer shows the records of the last actions, each with a time, a level, and a message that an administrator can read without a tool. Filtering and export work for the super administrator.

**Negative test.** As the `lab-endpoint` administrator, open the Log Viewer and try to change the log level and the retention time: each is refused or not offered, if the role withholds them. As an operating system user of `ems-204` without `sudo`, try to read and to delete the EMS log files on the host: refused. Record what the role and the file permissions allow on each flavor.

**Evidence.** The Logs pane, an export of the Log Viewer, the refusals for the restricted administrator, and the file permissions of the log directory on the host.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.11 — Alerts by email: EMS alerts and endpoint alerts

**Goal.** Show that EMS sends an email when it or an endpoint reports a problem, and record whether an alert covers a failure of logging itself.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000474-UEM-000349` | II | The UEM server must alert the system administrator (SA) when anomalies in the operation of security functions are discovered. | EMS alerts by email, and the SMTP server; Endpoint alerts (malware, vulnerabilities, out-of-date signatures and software, Telemetry disconnected by the user); FortiGuard Outbreak Alerts service, and tagging of endpoints with specific vulnerabilities; and 2 more |
| `SRG-APP-000108-UEM-000062` | II | The UEM SRG must alert the information system security officer (ISSO) and system administrator (SA) (at a minimum) in the event of an audit processing failure. | EMS alerts by email, and the SMTP server |

**Uses.** `ems-204`, `mail-202`, `admin-201`, and one endpoint.

**Configure.**

1. Under *System Settings > SMTP Server*, enter `mail-202`, the account of `ems-204`, and *Security: SMTPS*, and use *Send Test Email*.
2. Under *System Settings > EMS Alerts*, enable the alerts and enter the mailboxes of the administrator and the ISSO.
3. Under *System Settings > Endpoint Alerts*, enable the alerts for malware, vulnerabilities, out-of-date signatures and software, and Telemetry disconnected by the user.
4. Open *Dashboard > Performance* and the health check under *Endpoints > All Endpoints*, which show the state that the alerts report.

**Positive test.** The test email arrives in the mailbox on `mail-202`. Cause an event that an enabled alert names, for example an endpoint whose user disconnects Telemetry: the email arrives in both mailboxes.

**Negative test.** Change the password of the account on `mail-202`: *Send Test Email* fails, and EMS shows the failure. Then read the list under *System Settings > EMS Alerts* for an alert that names a failure of logging, such as a full log store or an unreachable log server. Chapter 01 names none, so if the list has none, record a finding for `SRG-APP-000108-UEM-000062` and alert on the log server instead.

**Evidence.** The SMTP Server pane with the password hidden, the list of EMS alerts and endpoint alerts, the received emails with their headers, and the failed test.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18). Put the password of the account on `mail-202` back.

### Lab 2.12 — Off-loading logs and backing up the database

**Goal.** Show that the EMS logs and the endpoint logs go to another server as they are written, and that the database is backed up to another system at least every seven days.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000125-UEM-000074` | II | The UEM server must back up audit records at least every seven days onto a log management server. | EMS database backup and restore; Sending EMS system log messages to FortiAnalyzer; EMS scheduled backup to a remote server |
| `SRG-APP-000358-UEM-000228` | II | The UEM server must be configured to transfer UEM server logs to another server for storage, analysis, and reporting. Note: UEM server logs include logs of UEM events and logs transferred to the UEM server by UEM agents of managed devices. | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory; Logging to FortiAnalyzer Cloud, its configuration improvements, and the FortiAnalyzer Cloud entitlement for FortiClient Cloud; Sending EMS system log messages to FortiAnalyzer |
| `SRG-APP-000515-UEM-000390` | II | The UEM server must, at a minimum, off-load audit logs of interconnected systems in real time and off-load standalone systems weekly. | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory; Sending EMS system log messages to FortiAnalyzer |

**Uses.** `ems-204`, `faz-202`, `files-201`, `admin-201`, and one endpoint.

**Configure.**

1. Under *System Settings > Logs*, set *Send system log messages externally* to FortiAnalyzer with the address of `faz-202`, and authorize EMS on the FortiAnalyzer.
2. Confirm that the endpoints upload their logs, as in Lab 3.3: *Upload Logs to FortiAnalyzer/FortiManager* on, *SSL Enabled* on, and *Send OS Events* on in *Endpoint Profiles > System Settings*.
3. Back up the database to `files-201` by hand.

   ```text
   sudo emscli execute backup --remote.file <FILE> --remote.ip 10.200.0.51 --remote.user <USER> --compress.type zip --backup.password <PASSWORD>
   ```

4. Under *System Settings > EMS Settings*, configure *Scheduled Backup* with `files-201` as the *Backup Server*, weekly or more often.

**Positive test.** An action in the console appears as a record on `faz-202` within moments. The backup file of step 3 is on `files-201`, and after the scheduled time a second file is there. Chapter 01 names FortiAnalyzer as the only target for EMS system logs, so without `faz-202` record steps 1 and 2 as not run.

**Negative test.** Run the backup with a wrong account: it fails with an error, and no file is written. Block the path to `faz-202` on `gw-201`, act in the console, and open the path: record whether the records of that time arrive afterward, and record a finding if they are lost.

**Evidence.** The Logs pane, matching records in the Log Viewer and on `faz-202` with their times, the listing of `files-201` with both backup files, and the failed backup.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18). Remove the block on `gw-201`, and delete the backup files on `files-201`.

### Lab 2.13 — Time: the host clock and its time sources

**Goal.** Show that EMS takes the time of its records from the host clock, that the host clock follows the lab's time sources, and that a record time maps to UTC.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000116-UEM-000067` | II | The UEM server must use host operating system clocks to generate time stamps for audit records. | Time stamps from the EMS host clock |
| `SRG-APP-000374-UEM-000244` | II | The UEM server must be configured to record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC) or Greenwich Mean Time (GMT). | Time stamps from the EMS host clock |

**Uses.** `ems-204`, `ntp-201a`, `ntp-201b`, and `admin-201`.

**Configure.**

1. Confirm that the time service of the host points at `ntp-201a` and `ntp-201b` (Lab 999.2, step 2). This is an operating system setting, and the service differs between the flavors.
2. Synchronize the host.

   ```text
   sudo emscli execute time synch
   ```

3. Record the time zone of the host, so that a record time can be mapped to UTC.

**Positive test.** The clock of `ems-204` matches `ntp-201a`. An action in the console gives a Log Viewer record whose time, with the time zone of the host, is the UTC time of the action on `ntp-201a`.

**Negative test.** Block both NTP servers on `gw-201` and run the command of step 2: it reports that it cannot synchronize. Set the host clock wrong by hand, act in the console, and see that the record carries the wrong time, which shows that EMS uses the host clock. Open the path and synchronize: the next record is right.

**Evidence.** The time service configuration of the host for the flavor, the output of the command in both states, and the three records with the reference time.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18). Remove the block on `gw-201`.

### Lab 2.14 — Endpoint status, software inventory, and security posture tags

**Goal.** Show that EMS learns the connection state, the FortiClient version, the software, and the vulnerabilities of each endpoint at an interval of six hours or less, and that only a compliant endpoint gets access.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000472-UEM-000347` | II | The UEM server must be configured with the periodicity of the following commands to the agent of six hours or less: - query connectivity status; - query the current version of the managed device firmware/software; - query the current version of installed mobile applications; - read audit logs kept by the managed device. | Keep-alive interval and offline timeout of endpoints; Endpoint list, status, and actions (quarantine, block, deregister, scan, upload logs); Software inventory of endpoints; and 3 more |
| `SRG-APP-000378-UEM-000249` | II | The UEM server must be configured to only allow enrolled devices that are compliant with UEM policies and assigned to a user in the application access group to download applications. | Security posture (Zero Trust) tagging rules; Zero Trust tagging rule enhancements: vulnerability severity, OS comparators, macOS 14, FortiClient version, wildcard certificate subject CN; FortiGuard Outbreak Alerts service, and tagging of endpoints with specific vulnerabilities; and 6 more |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and two endpoints of the run.

**Configure.**

1. Under *System Settings > EMS Settings*, set the *Keep Alive Interval* and the *Offline Timeout*, both far below six hours.
2. Create a profile under *Endpoint Profiles > Vulnerability Scan* with a scheduled scan, and add it to the policy `lab-204`.
3. Under *Security Posture Tags > Security Posture Tagging Rules*, create a rule that tags a compliant endpoint and one that tags an endpoint with a critical vulnerability.
4. Open *Endpoints > All Endpoints*, *Dashboard > Vulnerability Scan*, *Security Posture Tags > Tag Monitor*, and, with an EPP license (P2), *Software Inventory > Applications*.

**Positive test.** The endpoint list shows each endpoint with its connection state, FortiClient version, and operating system, and the last-seen time advances at the keep-alive interval. The vulnerability dashboard shows the scan results, and the Tag Monitor shows each endpoint under its tag. Run this on each endpoint type: Chapter 01 records that iOS and Android have no Vulnerability Scan.

**Negative test.** Disconnect an endpoint from the network: EMS shows it offline after the offline timeout. Make an endpoint fail the compliance rule: it moves to the other tag, and `fgt-202` then denies it the VPN and the ZTNA destination (Lab 4.9).

**Evidence.** The EMS Settings pane, an export of the endpoint list with the last-seen times, the vulnerability dashboard, the tagging rules, and the Tag Monitor before and after.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

### Lab 2.15 — FortiClient installers: who may deploy them, and code signing

**Goal.** Show that only an administrator with the permission creates and deploys FortiClient installers, and that EMS signs the Windows installers with a certificate the organization approves.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000378-UEM-000248` | II | The UEM server must prohibit user installation of software by an administrator without the appropriate assigned permission for software installation. | FortiClient installers and deployment to endpoints; Initial FortiClient deployment changes; FortiClient agent upgrade improvements and transparent FortiClient upgrade; and 1 more |
| `SRG-APP-000427-UEM-000299` | II | The UEM server must be configured to use X.509v3 certificates for code signing for system software updates. | Code signing of Windows installers (Sign Software Packages) |
| `SRG-APP-000427-UEM-000300` | II | The UEM server must be configured to use X.509v3 certificates for code signing for integrity verification. | Code signing of Windows installers (Sign Software Packages) |
| `SRG-APP-000131-UEM-000076` | II | The UEM server must prevent the installation of patches, service packs, or application components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization. | Code signing of Windows installers (Sign Software Packages); FortiClient (Linux) and ARM installer creation, and uploading a custom FortiClient installer |

**Uses.** `ems-204`, `ca-201`, `admin-201`, `fct-204w`, and the `lab-readonly` administrator of Lab 2.5.

**Configure.**

1. Open the uplink of `gw-201` for `ems-204`, because creating an installer needs FortiGuard (P5).
2. Under *System Settings > EMS Settings*, turn *Sign Software Packages* on, and upload the code signing certificate of `ca-201` with its password. The lab has no timestamp server, so leave *Timestamp server* empty and record that timestamps are not tested.
3. Under *Deployment & Installers > FortiClient Installer*, create a Windows installer and a Linux installer.
4. Under *Deployment & Installers > Manage Deployment*, create a deployment of the Windows installer for the group of `fct-204w`.

**Positive test.** The Windows installer that EMS built carries a signature of the code signing certificate, which `fct-204w` validates against `ca-201`. The deployment installs or upgrades FortiClient on `fct-204w`.

**Negative test.** As `lab-readonly`, try to create an installer and a deployment: refused. Change one byte of a copy of the signed installer and check it on `fct-204w`: the signature is invalid. Then upload a custom installer that is not signed under *Deployment & Installers > FortiClient Installer*: record whether EMS accepts and deploys it, and record a finding for `SRG-APP-000131-UEM-000076` if it does. Chapter 01 names code signing for the Windows installers only, so record the Linux and macOS installers as not signed by this setting.

**Evidence.** The EMS Settings pane with the password hidden, the signature details of the installer on `fct-204w`, the refusals, and the result of the unsigned upload.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18). Close the uplink of `gw-201` for `ems-204`.

### Lab 2.16 — Nonessential capabilities: Feature Select and the services that are on by default

**Goal.** Show that the features and cloud services that the organization does not use are off, on the server and on the endpoints.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000141-UEM-000079` | II | The UEM server must be configured to disable nonessential capabilities. | Feature Select (features shown in EMS and enabled on endpoints); SNMP traps from EMS (community string); Multitenancy (multiple customer sites); and 69 more |

**Uses.** `ems-204`, `admin-201`, and one endpoint of each type in the run.

**Configure.**

1. Under *System Settings > Feature Select*, remove the features you do not use, such as Chromebook management, Web Filter, Sandbox, forensics, FortiPAM, and FortiEndpoint. The same from the command line, one feature at a time:

   ```text
   sudo emscli feature set --disable --name <FEATURE>
   ```

2. Confirm that SNMP traps are off, and leave them off.

   ```text
   sudo emscli config get snmp
   ```

3. Turn the cloud services off: FortiAI, and *Statistics Collection* under *System Settings > EMS Settings*.

   ```text
   sudo emscli config set ai --enable.feature false
   sudo emscli config set stats --enabled false
   ```

4. Under *System Settings > EMS Settings*, turn *Manage Multiple Customer Sites* off and *Enable ZTNA Token* off.
5. In *Endpoint Profiles > System Settings*, turn *Send Usage Statistics to Fortinet*, *FortiClient Single Sign-On Mobility Agent*, and *Privileged Access Agent* off.
6. In the Remote Access profile, turn *Enable Session Resumption* off, and keep users from saving VPN passwords.

   ```text
   vpn/ipsecvpn/connections/connection/ui/save_password=0
   ```

**Positive test.** The removed features are gone from the console menus, and after the next policy update they are gone from FortiClient on the endpoint. The SNMP output shows traps as disabled. FortiClient does not offer to save the VPN password.

**Negative test.** On the endpoint, try to use a removed feature: its tab is not there. Capture on `gw-201` with the uplink open for a while: `ems-204` sends nothing to `fortiai.forticloud.com`, and no statistics. Record any feature that a flavor of the host or an endpoint type still shows.

**Evidence.** The Feature Select pane, the output of each command, the exported profiles, a screenshot of FortiClient on each endpoint type, and the capture.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

### Lab 2.17 — Failure: diagnostic logs and the state of the HA cluster

**Goal.** Show that EMS keeps what is needed to find the cause of a failure, and that it does not serve administrators or endpoints in a half-working state.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000226-UEM-000137` | II | In the event of a system failure, the UEM server must preserve any information necessary to determine cause of failure and any information necessary to return to operations with least disruption to mission processes. | Diagnostic tool (EMS debug logs, optional database backup) |
| `SRG-APP-000225-UEM-000136` | II | The UEM server must fail to a secure state if system initialization fails, shutdown fails, or aborts fail. | EMS VM HA clusters created with the EMSCLI, with witness nodes |

**Uses.** `ems-204`, `admin-201`, one endpoint, and `ems-204b` if you built the HA cluster (P12).

**Configure.**

1. Under *Administration > Generate Diagnostic Logs*, create the diagnostic package, with the database backup if the pane offers it, and download it to `admin-201`.
2. If `ems-204b` exists, read the state of the HA cluster.

   ```text
   sudo emscli ha get status
   ```

3. Take the snapshot of `ems-204` before the negative test.

**Positive test.** The diagnostic package holds the EMS debug logs of the time before it was made. With the HA cluster, the status names both nodes and their roles.

**Negative test.** Stop the database service on `ems-204`, by the means of the host operating system. The console must refuse logons, and must not let anyone in without a check. An endpoint keeps the profile it has. Start the service: logons work again, and the logs show the failure. With the HA cluster, shut the primary node down and see the secondary take over. Record a finding if the console lets an administrator in while the database is down.

**Evidence.** The diagnostic package listing, the HA status if built, the refused logon with its message, and the log records of the failure and the return.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.18 — Gaps: local administrator password rules

**Goal.** Confirm that EMS has no setting for the length, complexity, history, or change distance of a local administrator password, apply the compensating control that Chapter 01 names, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000164-UEM-000094` | II | The UEM server must enforce a minimum 15-character password length. | Local administrator passwords |
| `SRG-APP-000166-UEM-000096` | II | The UEM server must enforce password complexity by requiring that at least one uppercase character be used. | Local administrator passwords |
| `SRG-APP-000165-UEM-000095` | II | The UEM server must prohibit password reuse for a minimum of five generations. | Local administrator passwords |
| `SRG-APP-000170-UEM-000100` | II | UEM server must require the change of at least 50 percent of the previous password's characters. | Local administrator passwords |
| `SRG-APP-000171-UEM-000101` | II | For UEM server using password authentication, the application must store only cryptographic representations of passwords. | Local administrator passwords |

**Uses.** `ems-204`, `dc-204`, `admin-201`, and a local test administrator.

**Configure.**

1. Confirm that no such setting exists. Read *Administration > Admin User Settings* and *System Settings > EMS Settings*, and keep screenshots. Chapter 01 found only the password age, *Change password after x days*.
2. Apply the compensating control: log administrators on through the directory (Lab 2.7) or through SAML (Lab 2.8), where the directory enforces the password rules, and keep the built-in admin as the only local account.
3. Give the built-in admin a password of 15 characters or more by procedure, from a password manager, and record how it is stored.
4. The guides do not say how EMS stores local passwords. Record `SRG-APP-000171-UEM-000101` as not shown, and ask Fortinet.

**Positive test.** The two panes show no rule for length, character classes, history, or changed characters. A directory administrator whose password is changed to a short one in `dc-204` is refused there, so the short password never reaches EMS.

**Negative test.** Set a short password with one character class on the local test administrator, and then set the same password again: record whether EMS accepts each. What it accepts is the gap, and it is the reason local accounts are limited to the account of last resort.

**Evidence.** The screenshots of the two panes, the refusal in `dc-204`, the accepted weak passwords on the local test administrator, and the disposition: open findings with the compensating control.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.19 — Gaps: signed policies

**Goal.** Confirm that EMS does not sign the policies and profiles it sends to the agent, apply the compensating control that Chapter 01 names, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000427-UEM-000500` | I | The UEM server must provide digitally signed policies and policy updates to the UEM agent. | Endpoint policies and profiles assigned to endpoint groups |
| `SRG-APP-000427-UEM-000501` | I | The UEM server must sign policies and policy updates using a private key associated with [selection: an X509 certificate, a public key provisioned to the agent trusted by the agent] for policy verification. | Endpoint policies and profiles assigned to endpoint groups |
| `SRG-APP-000427-UEM-000502` | I | The UEM server, for each unique policy managed, must validate the policy is appropriate for an agent using [selection: a private key associated with an X509 certificate representing the agent, a token issued by the agent] associated with a policy signing key uniquely associated with the policy. | Endpoint policies and profiles assigned to endpoint groups |

**Uses.** `ems-204`, `ca-201`, `admin-201`, and one endpoint.

**Configure.**

1. Confirm that there is no signing. Read *Endpoint Policy & Components > Manage Policies* and *Endpoint Profiles > Manage Profiles* for a signing setting, export a profile, and search its XML for a signature. Keep the result.
2. Apply the compensating control: the endpoint control certificate from `ca-201` (Lab 2.4), the connection key (Lab 2.9), and the action on an invalid EMS certificate.

   ```text
   endpoint_control/invalid_cert_action=deny
   ```

3. Record the three CAT I requirements as open findings with this mitigation, as Chapter 01 says.

**Positive test.** No pane offers a signing key or certificate for policies, and the exported profile holds no signature. With the compensating control, a profile reaches the endpoint only over the TLS connection to the EMS whose certificate the endpoint validated.

**Negative test.** There is no signature to forge. The negative test of the compensating control is the one of Lab 3.2: an EMS certificate that does not chain to `ca-201` is refused, and no profile is taken from that server.

**Evidence.** The screenshots of the two panes, the exported profile XML and the search result, the result of Lab 3.2, and the disposition.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

### Lab 2.20 — Gaps: audit records of account events, privileged functions, and logons

**Goal.** Find out which administrator actions EMS records, confirm that it has no notification of account events, apply the compensating control that Chapter 01 names, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000026-UEM-000015` | II | The UEM server must automatically audit account creation. | — |
| `SRG-APP-000027-UEM-000016` | II | The UEM server must automatically audit account modification. | — |
| `SRG-APP-000291-UEM-000165` | II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) when accounts are created. | — |
| `SRG-APP-000343-UEM-000216` | II | The UEM server must audit the execution of privileged functions. | — |
| `SRG-APP-000503-UEM-000378` | II | The UEM server must generate audit records when successful/unsuccessful logon attempts occur. | — |

**Uses.** `ems-204`, `faz-202`, `admin-201`, and a local test administrator.

**Configure.**

1. Set *Log level* to Info under *System Settings > Logs*, then do each of these and note the time: create an administrator, change its role, log on with it, fail a logon with it, and use a privileged function, such as changing an EMS setting.
2. Open *Administration > Log Viewer* and look for a record of each of the five actions. Chapter 01 found that the guides do not list which administrator actions EMS logs, so this step is the test. Keep the result for each action.
3. Read *System Settings > EMS Alerts* for an alert on account creation. Chapter 01 found none documented.
4. Apply the compensating control: send the EMS system logs to `faz-202` (Lab 2.12), and alert on account events there.

**Positive test.** For each action that EMS records, the Log Viewer shows the time, the administrator, and the action, and the same record is on `faz-202`. An alert on `faz-202` reports the creation of the account to the administrator and the ISSO.

**Negative test.** Each of the five actions that leaves no record in the Log Viewer is a gap for its requirement, and so is the missing alert in EMS. Nothing in EMS refuses or reports these actions by itself.

**Evidence.** A table of the five actions with their times and the record found or not found, the list of EMS alerts, the records and the alert on `faz-202`, and the dispositions.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.21 — Gaps: a lockout held until released, and the signature check of EMS updates

**Goal.** Confirm that an EMS lockout ends by itself and that the guides describe no signature check of an EMS installer, apply the compensating controls that Chapter 01 names, and record the dispositions.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000479-UEM-000354` | II | The UEM server must be configured to verify software updates to the server using a digital signature mechanism prior to installing those updates. | Supported EMS release and EMS upgrades |
| `SRG-APP-000345-UEM-000218` | II | The UEM server must automatically lock the account until the locked account is released by an administrator when three unsuccessful login attempts in 15 minutes are exceeded. | Administrator lockout after failed logons |

**Uses.** `ems-204`, `dc-204`, `admin-201`, and a local test administrator.

**Configure.**

1. Confirm how a lockout ends. Under *System Settings > EMS Settings*, set *Admin Lockout Attempt* to 3 and a short *Admin Lockout Period*, and look for a setting that holds the lockout until an administrator releases it. Chapter 01 found none.
2. Apply the compensating control: set a long lockout period, and let the directory or the identity provider enforce the lockout for directory and SAML administrators (Labs 2.7 and 2.8).
3. Confirm how an upgrade checks its installer. Read the output of the upgrade command for a signature check, on a copy of the baseline.

   ```text
   sudo emscli execute upgrade ems --local.file <INSTALLER_FILE>
   ```

4. Apply the compensating control: turn the automatic upgrade off, and compare the hash of each installer with the one on the Fortinet support site before you use it.

   ```text
   sudo emscli config set autoupgrade --enable false
   ```

**Positive test.** After three failed logons the test administrator is locked out, and no pane offers a release by an administrator. With the compensating control, a directory account that the directory has locked stays out of EMS until the directory releases it. The hash of the installer matches the published one.

**Negative test.** Wait for the lockout period to pass: the test administrator logs on again with no release, which is the gap. Change one byte of a copy of the installer and run the upgrade with it on a copy of the baseline: record whether EMS refuses it. If it installs or fails without naming the signature, that is the gap, and the hash comparison is the control.

**Evidence.** The EMS Settings pane, the times of the lockout and of the next logon, the output of the upgrade command with both files, the hash comparison, and the dispositions: open findings with the compensating controls.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.22 — Logout and session identifiers of the console

**Goal.** Show that an administrator can log out of the console, that the console says so, that the session identifier is of no use afterward, and that the console accepts only identifiers it issued, over an authenticated TLS session.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000296-UEM-000170` | II | The UEM server must provide logout capability for user-initiated communication sessions. | — |
| `SRG-APP-000297-UEM-000171` | II | The UEM server must display an explicit logout message to users indicating the reliable termination of authenticated communications sessions. | — |
| `SRG-APP-000220-UEM-000133` | II | The UEM server must invalidate session identifiers upon user logout or other session termination. | — |
| `SRG-APP-000223-UEM-000134` | II | The UEM server must recognize only system-generated session identifiers. | — |
| `SRG-APP-000219-UEM-000132` | II | The UEM server must protect the authenticity of communications sessions. | — |
| `SRG-APP-000413-UEM-000284` | II | The UEM server must verify remote disconnection when non-local maintenance and diagnostic sessions are terminated. | — |

**Uses.** `ems-204`, `admin-201` with a browser and its developer tools, and a local test administrator.

**Configure.**

1. Log on to the console from `admin-201` as the test administrator, over HTTPS with the server certificate of Lab 2.4. In the developer tools of the browser, record the name and the value of the session cookie, and whether it has the *Secure* and *HttpOnly* attributes. Chapter 01 has no row for the session identifier, so this step and the tests are observations.
2. Open the menu beside the user name in the banner, and choose the entry that logs out of EMS. The Administration Guide lists that entry. Record what the console shows after the logout.
3. Set *Expire login session after x minutes* to 15 under *Administration > Admin User Settings* (Lab 2.6), for the remote disconnection test.

**Positive test.** The logout returns the browser to the logon page, and the page or a message says that the session has ended. A request with a new logon gets a new session identifier, different from the recorded one. The session runs over TLS with the certificate of `ems-204`, so the browser shows no warning.

**Negative test.** After the logout, send a request with the recorded cookie: the console refuses it and asks for a logon. Send a request with an invented identifier of the same form: refused too. Close the browser without logging out, wait past 15 minutes, and send the recorded cookie of that session: refused, which shows that a diagnostic session ended on the server and not only in the browser. A console that accepts any of the three fails the requirement of that row.

**Evidence.** The cookie attributes, the page after the logout, the three refused requests with their times, and the Log Viewer records of the logon and the logout, if EMS writes them.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.23 — Hashes, replay resistance, and the TLS versions of the console

**Goal.** Show that logons to EMS in FIPS mode are protected by TLS with SHA-2, that a captured logon cannot be replayed, that old protocol versions are refused, and that certificates and signatures use SHA-256 or higher.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000156-UEM-000090` | I | The UEM server must use FIPS-validated SHA-2 or higher hash function to provide replay-resistant authentication mechanisms for network access to privileged accounts. | — |
| `SRG-APP-000157-UEM-000091` | II | The UEM server must implement replay-resistant authentication mechanisms for network access to nonprivileged accounts. | — |
| `SRG-APP-000172-UEM-000102` | I | For UEM server using password authentication, the network element must use FIPS-validated SHA-2 or later protocol to protect the integrity of the password authentication process. | — |
| `SRG-APP-000224-UEM-000135` | I | The UEM server must generate unique session identifiers using a FIPS-validated Random Number Generator (RNG) based on the Deterministic Random Bit Generators (DRBG) algorithm. | — |
| `SRG-APP-000610-UEM-000402` | I | The application must use FIPS-validated SHA-256 or higher hash function for digital signature generation and verification. | — |
| `SRG-APP-000560-UEM-000394` | II | The UEM server must be configured to prohibit client negotiation to TLS 1.2, SSL 2.0, or SSL 3.0. | — |
| `SRG-APP-000585-UEM-000399` | II | If cipher suites using pre-shared keys are used for device authentication, the UEM server must have a minimum security strength of 112 bits or higher. | — |

**Uses.** `ems-204` installed in FIPS mode (Lab 2.2), `admin-201` with a TLS test tool and a packet capture, `ca-201`, and one desktop endpoint.

**Configure.**

1. Confirm FIPS mode. The other steps count only on a server that reports it.

   ```text
   sudo emscli system get info fips
   ```

2. From `admin-201`, list the protocol versions and cipher suites that the console (port 443) and the endpoint control port (8013) accept, with a TLS test tool. Record each accepted version and suite, and mark every suite that uses a pre-shared key.
3. Read the signature algorithm of the server certificates under *System Settings > EMS Server Certificates* (Lab 2.4), and of one FortiClient installer that EMS signed (Lab 2.15).
4. Capture one administrator logon, one endpoint registration, and one logon of an endpoint user who verifies with EMS (*User Management*), on `admin-201` or on a mirror port. The endpoint user is the nonprivileged account of `SRG-APP-000157-UEM-000091`.

**Positive test.** FIPS mode is on. Both ports accept TLS 1.2 or higher with suites whose hash is SHA-256 or higher, and no suite with a pre-shared key, or only such suites of 112 bits or more. The certificates and the installer signature use SHA-256 or higher. The captures show only TLS records: no password and no hash of it in clear text. Two logons give two different session identifiers.

**Negative test.** Offer SSL 2.0, SSL 3.0, TLS 1.0, and TLS 1.1 to both ports: each handshake is refused. Replay the captured logon records to the console from another host: no session results. Offer only SHA-1 suites: refused. The title, the check text, and the fix text of `SRG-APP-000560-UEM-000394` in UEM Server SRG V2R6 all name TLS 1.2 among the versions to prohibit, while `SRG-APP-000014-UEM-000009` requires TLS 1.2 or higher. Record what the server accepts, and ask the assessor which text applies.

**Evidence.** The FIPS output, the list of accepted versions and suites for both ports, the certificate and signature algorithms, the captures, and the refused handshakes. The lab does not prove that the random number generator or a hash function is FIPS-validated. Record the module certificate that Fortinet names for the release, as Lab 2.2 does. The discussion of `SRG-APP-000172-UEM-000102` says that the rule covers authentication that belongs to the function of the product, and not the logon that configures it. So the logon of the endpoint user of step 4 is the test for that row, and the administrator logon is kept as an addition. The discussion of the two replay rows says that TLS meets them. The discussion of `SRG-APP-000560-UEM-000394` names NIST SP 800-52 as the guidance for client negotiation: give that to the assessor with the question about TLS 1.2. The check text of `SRG-APP-000156-UEM-000090` and `SRG-APP-000157-UEM-000091` says that they are not applicable when EMS uses the DoD central directory service for the logon of its administrators (Lab 2.8). Record that disposition where it holds. The result of this lab then describes the local accounts that remain, such as the built-in admin.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.24 — Content and integrity of the audit records

**Goal.** Find out what one audit record of EMS holds: the type of event, the time to the second, where it occurred, the source, the outcome, the identity, and the full text of a privileged action. Show that no administrator can change a record.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000095-UEM-000055` | II | The UEM server must be configured to produce audit records containing information to establish what type of events occurred. | — |
| `SRG-APP-000096-UEM-000056` | II | The UEM server must be configured to produce audit records containing information to establish when (date and time) the events occurred. | — |
| `SRG-APP-000097-UEM-000057` | II | The UEM server must be configured to produce audit records containing information to establish where the events occurred. | — |
| `SRG-APP-000098-UEM-000058` | II | The UEM server must be configured to produce audit records containing information to establish the source of the events. | — |
| `SRG-APP-000099-UEM-000059` | II | The UEM server must be configured to produce audit records that contain information to establish the outcome of the events. | — |
| `SRG-APP-000100-UEM-000060` | II | The UEM server must be configured to generate audit records containing information that establishes the identity of any individual or process associated with the event. | — |
| `SRG-APP-000101-UEM-000061` | II | The UEM server must be configured to generate audit records containing the full-text recording of privileged commands or the individual identities of group account users. | — |
| `SRG-APP-000375-UEM-000245` | II | The UEM server must be configured to record time stamps for audit records that meet a granularity of one second for a minimum degree of precision. | — |
| `SRG-APP-000080-UEM-000044` | II | The UEM server must protect against an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by nonrepudiation. | — |
| `SRG-APP-000119-UEM-000069` | II | The UEM server must protect audit information from unauthorized modification. | — |

**Uses.** `ems-204`, `faz-202` or `syslog-201a`, `admin-201`, a second workstation address for the source test, and two local test administrators, one with a read-only role.

**Configure.**

1. Set *Log level* to Info under *System Settings > Logs* (Lab 2.10), and send the system logs to `faz-202` (Lab 2.12).
2. As the first test administrator, do four things and note the time of each to the second: log on from `admin-201`, change one EMS setting, fail a logon, and log on from the second address.
3. Open *Administration > Log Viewer*, find the record of each action, and download the raw logs. Chapter 01 found that the guides do not list the fields of a record, so the comparison in the tests is the result of this lab.
4. Log on as the read-only administrator and open the Log Viewer.

**Positive test.** Each of the four records names the kind of event, a date and a time with seconds, the EMS server or component where it occurred, the source address, the result (success or failure), and the administrator. The record of the changed setting names the setting and the new value, which is the full text of the privileged action. Two actions of two administrators give records with two names, so an administrator cannot deny an action. The same records are on `faz-202`. There, each record also names EMS and the host `ems-204` as its source, which the discussion of `SRG-APP-000098-UEM-000058` asks for with central logging.

**Negative test.** As the read-only administrator, and then as the first administrator, try to change or remove one record in the Log Viewer: the pane offers no such action for one record. Each field that a record lacks is a finding for the requirement of that field, and the record on `faz-202` does not repair it. If time stamps have no seconds, `SRG-APP-000375-UEM-000245` fails. The discussion of `SRG-APP-000119-UEM-000069` counts the audit settings as audit information: the read-only administrator cannot change the log level or the retention time either (Lab 2.10).

**Evidence.** A table of the four actions with the fields found and not found, the raw log lines, the same lines on `faz-202`, and screenshots of the Log Viewer for both administrators.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.25 — Audit records of privileges, security objects, and privileged activity

**Goal.** Find out whether EMS writes a record when an administrator uses, changes, or removes a privilege or a security object, both when the attempt succeeds and when EMS refuses it.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000091-UEM-000052` | II | The UEM server must generate audit records when successful/unsuccessful attempts to access privileges occur. | — |
| `SRG-APP-000492-UEM-000367` | II | The UEM server must generate audit records when successful/unsuccessful attempts to access security objects occur. | — |
| `SRG-APP-000495-UEM-000370` | II | The UEM server must generate audit records when successful/unsuccessful attempts to modify privileges occur. | — |
| `SRG-APP-000496-UEM-000371` | II | The UEM server must generate audit records when successful/unsuccessful attempts to modify security objects occur. | — |
| `SRG-APP-000499-UEM-000374` | II | The UEM server must generate audit records when successful/unsuccessful attempts to delete privileges occur. | — |
| `SRG-APP-000501-UEM-000376` | II | The UEM server must generate audit records when successful/unsuccessful attempts to delete security objects occur. | — |
| `SRG-APP-000507-UEM-000382` | II | The UEM server must generate audit records when successful/unsuccessful accesses to objects occur. | — |
| `SRG-APP-000504-UEM-000379` | II | The UEM server must generate audit records for privileged activities or other system-level access. | — |
| `SRG-APP-000381-UEM-000252` | II | The UEM server must audit the enforcement actions used to restrict access associated with changes to the application. | — |

**Uses.** `ems-204`, `faz-202`, `admin-201`, a super administrator, and a test administrator with a role that may not change policies.

**Configure.**

1. Set *Log level* to Info under *System Settings > Logs*.
2. As the super administrator, do these and note the times: add an admin role under *Administration > Admin Roles*, change its permissions, assign it to the test administrator under *Administration > Admin Users*, and delete the role again. These are the privileges.
3. As the super administrator, open, change, and delete one endpoint profile, one endpoint policy, and one security posture tag. These are the security objects of EMS.
4. As the test administrator, open the same panes, and try each change that the role does not allow.
5. Find the record of each action in *Administration > Log Viewer*. The guides do not list which actions EMS logs, so this step is the test.

**Positive test.** The Log Viewer has a record for each successful action of steps 2 and 3, with the administrator, the object, and the action: access, change, and deletion. The role changes and the profile changes are privileged activities, and each has a record.

**Negative test.** Each refused attempt of step 4 leaves a record that names the test administrator, the object, and the refusal, which is the audit of an enforcement action. An action, or a refused attempt, with no record is a finding for the requirement of that row. Record which of the nine rows passed.

**Evidence.** A table of the actions and attempts with their times and the record found or not found, the raw log lines, and the same records on `faz-202`.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.26 — Audit records of sessions, start-up, and the life of an account

**Goal.** Find out whether EMS records the start and the end of each session, logons of one account from two workstations, direct access on the host, and the disabling, enabling, and removal of an account, and whether auditing starts with the server.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000092-UEM-000053` | II | The UEM server must initiate session auditing upon startup. | — |
| `SRG-APP-000505-UEM-000380` | II | The UEM server must generate audit records showing starting and ending time for user access to the system. | — |
| `SRG-APP-000506-UEM-000381` | II | The UEM server must generate audit records when concurrent logons from different workstations occur. | — |
| `SRG-APP-000508-UEM-000383` | II | The UEM server must generate audit records for all direct access to the information system. | — |
| `SRG-APP-000509-UEM-000384` | II | The UEM server must generate audit records for all account creations, modifications, disabling, and termination events. | — |
| `SRG-APP-000028-UEM-000017` | II | The UEM server must automatically audit account disabling actions. | — |
| `SRG-APP-000029-UEM-000018` | II | The UEM server must automatically audit account removal actions. | — |
| `SRG-APP-000319-UEM-000192` | II | The UEM server must automatically audit account-enabling actions. | — |

**Uses.** `ems-204`, `faz-202`, `admin-201`, a second workstation address, and a local test administrator.

**Configure.**

1. Set *Log level* to Info under *System Settings > Logs*. Restart `ems-204`, and note the time at which the console answers again.
2. Log on as the test administrator from `admin-201`, and at the same time from the second address. Log out of one session, and let the other expire (Lab 2.6).
3. Log on to the host of `ems-204` over SSH, and run one command that reads the state of EMS.

   ```text
   sudo emscli system get info
   ```

4. Set *Disable administrators' accounts when inactive for x days* to 1 under *Administration > Admin User Settings*, wait until EMS disables the test administrator, activate the account again under *Administration > Admin Users*, change its role, and then delete it.
5. Find a record of each event in *Administration > Log Viewer*, and for step 3 in the logs of the host.

**Positive test.** The first records after the restart are earlier than the first logon, so auditing started with the server. Each session has a record of its start and of its end, with times. The two logons from two addresses both have records that name the address. The SSH logon and the `emscli` command have records on the host, which the STIG of the host operating system requires. The account has a record of its creation, its change, its disabling, its activation, and its removal.

**Negative test.** An event with no record is a finding for the requirement of that row. If EMS writes no record for the disabling by inactivity, record that the only trace is the *Last login or activation* column, which the removal of the account erases.

**Evidence.** A table of the events with their times and the record found or not found, the raw log lines of EMS and of the host, and the same records on `faz-202`. The check text of the four account rows (`SRG-APP-000509-UEM-000384`, `SRG-APP-000028-UEM-000017`, `SRG-APP-000029-UEM-000018`, and `SRG-APP-000319-UEM-000192`) says that they are not applicable when EMS uses the DoD central directory service for the logon of its administrators (Lab 2.8). Record that disposition where it holds. The result of this lab then describes the local accounts that remain, such as the built-in admin.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.27 — Input validation, error messages, and hidden passwords

**Goal.** Show that the console refuses invalid input and records it, that its error messages help without giving away details, that the details are in logs only authorized administrators can read, and that a password is hidden while it is typed.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000251-UEM-000148` | II | The UEM server must check the validity of all data inputs. | — |
| `SRG-APP-000447-UEM-000321` | II | The UEM server must be configured to write to the server event log when invalid inputs are received. | — |
| `SRG-APP-000266-UEM-000151` | II | The UEM server must generate error messages that provide information necessary for corrective actions without revealing information that could be exploited by adversaries. | — |
| `SRG-APP-000267-UEM-000152` | II | The UEM server must reveal error messages only to the information system security manager (ISSM) and information system security officer (ISSO). | — |
| `SRG-APP-000178-UEM-000109` | II | The UEM server must obscure feedback of authentication information during the authentication process to protect the information from possible exploitation/use by unauthorized individuals. | — |

**Uses.** `ems-204`, `admin-201` with a browser and an HTTP test tool, and a test administrator with a role that may not read the logs.

**Configure.**

1. Set *Log level* to Info under *System Settings > Logs*.
2. In the console, enter values that a field must not take: letters in *Expire login session after x minutes*, an address that is no address in *Restrict Login to Trusted Hosts*, a name of several thousand characters for a profile, and a profile name that holds script and SQL fragments.
3. Import a profile from an XML file that is not well formed, under *Endpoint Profiles*.
4. With the HTTP test tool, send a request to the console with a malformed body and one to an address that does not exist, first without a session and then with the session of the test administrator.
5. Type a password in the logon page and in the *Change password* dialog of the user menu.

**Positive test.** Each invalid value is refused with a message that names the field and the rule. A stored name is shown as text and runs nothing. The password fields show dots, not characters. *Administration > Log Viewer* has a record of the refused input, which a super administrator can read.

**Negative test.** No message of steps 2 to 4 shows a stack trace, an SQL statement, a file path, or a software version: record each message in full. The discussion of `SRG-APP-000266-UEM-000151` names a password that is typed by mistake as the user name. Fail one logon that way: no message shows the typed value back. Read the Log Viewer record of that logon too, and record whether it holds the typed value. The test administrator, whose role may not read the logs, cannot open the Log Viewer, so the details reach only authorized administrators. The fix text of `SRG-APP-000267-UEM-000152` names the ISSM and the ISSO as the only readers: list every admin role that may read the logs (Lab 2.10), and record whether the accounts with such a role are only those of the ISSM and the ISSO. Another account with that permission is a finding for that row. A value that EMS accepts and stores, an input with no record, or a message with internal details is a finding for its row.

**Evidence.** Each input with the message it gave, the record of each refusal or its absence, the response bodies of step 4, and screenshots of the password fields.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.28 — Certificate logon through the identity provider, and the private key of the server

**Goal.** Show that a certificate logon to EMS is checked along its path to `ca-201` with the revocation status, that it fails when the status cannot be read and no cached status exists, and that only EMS can read the private key of the server.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000175-UEM-000105` | II | When using PKI-based authentication for user access, the UEM server must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. | — |
| `SRG-APP-000175-UEM-000106` | II | When the UEM server cannot establish a connection to determine the validity of a certificate, the server must be configured not to have the option to accept the certificate. | — |
| `SRG-APP-000401-UEM-000272` | II | The UEM server, for PKI-based authentication, must implement a local cache of revocation data to support path discovery and validation in case of the inability to access revocation information via the network. | — |
| `SRG-APP-000176-UEM-000107` | II | The UEM server, when using PKI-based authentication, must enforce authorized access to the corresponding private key. | — |

**Uses.** `ems-204`, `fgt-202` as SAML identity provider (Lab 2.8), `ca-201` with its CRL distribution point, `admin-201`, and two test user certificates from `ca-201`.

**Configure.**

1. EMS has no certificate logon of its own in Chapter 01. Administrators who log on with a certificate do so at the identity provider of *Administration > SAML SSO* (Lab 2.8), so the path and the revocation status are checked on `fgt-202`. Make `fgt-202` ask for a client certificate at its logon page. This step has no command in this volume.
2. On `fgt-202`, name the trusted CA and the expected subject for the test administrator. The command is from Volume CLXXII Chapter 30.

   ```text
   config user peer
       edit lab-admin-cert
           set ca <CA_CERT>
           set subject <SUBJECT>
       next
   end
   ```

3. On `fgt-202`, fetch the CRL of `ca-201` on a schedule, so that a local copy exists. The command is from Volume CLXXII Chapter 30.

   ```text
   config vpn certificate crl
       edit ca-201-crl
           set http-url <CRL_URL>
           set update-interval <SECONDS>
       next
   end
   ```

4. Revoke the second test certificate on `ca-201`, and publish the CRL.
5. On the host of `ems-204`, list the owner and the mode of the private key files of the server certificates, and read which accounts are in the group of the owner. Chapter 01 names no path, so find the files from the certificate that *System Settings > EMS Server Certificates* shows.

**Positive test.** A logon with the first certificate succeeds, and EMS maps it to the administrator (Lab 2.8). With `ca-201` unreachable from `fgt-202` and a CRL copy that is still valid, the logon still succeeds, which shows the local cache. The key files are readable only by the account that EMS runs as and by root.

**Negative test.** A logon with the revoked certificate is refused. A certificate from another CA is refused. With `ca-201` unreachable and the CRL copy removed or expired, a logon is refused and not accepted without a status: if `fgt-202` accepts it, `SRG-APP-000175-UEM-000106` fails. An ordinary account of the host cannot read a key file.

**Evidence.** The peer and CRL configuration of `fgt-202`, the refused and accepted logons with their times in the logs of `fgt-202` and of EMS, and the listing of the key files. The lab has no CAC, so the certificates are files from `ca-201`. The check text of `SRG-APP-000175-UEM-000105` and `SRG-APP-000176-UEM-000107` says that they are not applicable when EMS uses the DoD central directory service for the logon of its administrators (Lab 2.8). Record that disposition where it holds. The result of this lab then describes the local accounts that remain, such as the built-in admin. In this lab the certificate logon itself goes through the identity provider, so say in the evidence which of the two readings the assessor takes: not applicable, or tested on `fgt-202` as written here.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and `fgt-202` (Lab 999.18).

### Lab 2.29 — Gaps: concurrent sessions, the session lock, and cached authenticators

**Goal.** Confirm that EMS has no limit of concurrent sessions for an account, no session lock that a user starts or that hides the screen, and no period for cached authenticators, apply the compensating controls, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000001-UEM-000001` | II | The UEM server must limit the number of concurrent sessions per privileged user account to three or less concurrent sessions. | — |
| `SRG-APP-000002-UEM-000002` | II | The UEM server must conceal, via the session lock, information previously visible on the display with a publicly viewable image. | — |
| `SRG-APP-000004-UEM-000004` | II | The MDM server must provide the capability for users to directly initiate a session lock. | — |
| `SRG-APP-000005-UEM-000005` | II | The MDM server must retain the session lock until the user reestablishes access using established identification and authentication procedures. | — |
| `SRG-APP-000400-UEM-000271` | II | The UEM server must prohibit the use of cached authenticators after an organization-defined time period. | — |

**Uses.** `ems-204`, `dc-204`, `admin-201`, three more browser sessions, and a local test administrator.

**Configure.**

1. Confirm that no such setting exists. Read *Administration > Admin User Settings* and *System Settings > EMS Settings*, and keep screenshots. The EMS 8.0.0 Administration Guide lists three options in *Admin User Settings*: the session expiration, the inactive days, and the password age.
2. Log on as the test administrator in four browser sessions at the same time, and record how many EMS accepts.
3. Look for a lock entry in the menu beside the user name. The guide lists a password change, the logout, and the legal notices there.
4. Apply the compensating controls: set *Expire login session after x minutes* to 15 (Lab 2.6), which ends the session instead of locking it, restrict each administrator to trusted hosts (Lab 2.3), and rely on the session lock of the workstation, which the STIG of its operating system requires.
5. For cached authenticators, log administrators on through `dc-204` (Lab 2.7), disable the account in `dc-204`, and record how long EMS still accepts the logon and the open session.

**Positive test.** The panes show no limit of sessions and no lock, and EMS accepts the fourth session. With the controls, an idle session ends after 15 minutes and needs a new logon, and the locked workstation hides the console behind the image of its lock screen.

**Negative test.** The fourth session is the gap for `SRG-APP-000001-UEM-000001`. A user cannot lock the console and keep the session, which is the gap for the three session lock rows: the expiration ends the session. The time for which EMS accepts the disabled directory account is the gap for the cached authenticator, if it is longer than the organization allows.

**Evidence.** The screenshots of the two panes and of the user menu, the four sessions, the expired session, the lock screen of `admin-201`, the times of step 5, and the dispositions: open findings with the compensating controls. The check text of `SRG-APP-000400-UEM-000271` says that it is not applicable when EMS uses the DoD central directory service for the logon of its administrators (Lab 2.8). Record that disposition where it holds. The result of this lab then describes the local accounts that remain, such as the built-in admin. The check text of `SRG-APP-000001-UEM-000001` allows three sessions for a privileged account, so the fourth session is the one that counts. The discussion of the three session lock rows says that a session lock is typically done at the operating system level, and that the rows bind the application when its design makes the application the place of the lock. EMS has no lock of its own, so give the assessor the lock of the workstation with that sentence, and let the assessor decide whether the three rows stay open.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and `dc-204` (Lab 999.18).

### Lab 2.30 — Gaps: temporary accounts, group authenticators, and notices of account changes

**Goal.** Confirm that EMS has no temporary accounts, no logon with an individual authenticator before the shared built-in account, and no notice when an account is changed, disabled, removed, or enabled, apply the compensating controls, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000024-UEM-000013` | II | The UEM server must automatically remove or disable temporary user accounts after 72 hours if supported by the UEM server. | — |
| `SRG-APP-000153-UEM-000087` | II | The UEM server must ensure users are authenticated with an individual authenticator prior to using a group authenticator. | — |
| `SRG-APP-000292-UEM-000166` | II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) when accounts are modified. | — |
| `SRG-APP-000293-UEM-000167` | II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) for account disabling actions. | — |
| `SRG-APP-000294-UEM-000168` | II | The UEM server must notify system administrators (SAs) and the information system security officer (ISSO) for account removal actions. | — |
| `SRG-APP-000320-UEM-000193` | II | The UEM server must notify system administrator (SA) and information system security officer (ISSO) of account enabling actions. | — |

**Uses.** `ems-204`, `dc-204`, `faz-202`, `mail-202`, `admin-201`, and a local test administrator.

**Configure.**

1. Confirm that an account has no end date. Open the dialog for a new user under *Administration > Admin Users*, and keep a screenshot. The guide lists the user name, the role, the domain access, the trusted hosts, and a comment.
2. Confirm that EMS has no alert for an account event. Read the list under *System Settings > EMS Alerts*, as Lab 2.20 does for the creation of an account.
3. Apply the compensating control for temporary accounts: create them in `dc-204` with an expiration of 72 hours, and log them on through the directory (Lab 2.7).
4. Apply the compensating control for the shared account: keep the built-in admin as the account of last resort (Lab 2.5), store its password where its use is recorded with the name of the person, and give each administrator an account of their own.
5. Apply the compensating control for the notices: send the EMS system logs to `faz-202` (Lab 2.12), and alert there on the records of account events that Lab 2.26 found.

**Positive test.** The dialog has no end date, and the alert list has no account event. A directory account that expired in `dc-204` can no longer log on to EMS. An alert of `faz-202` reaches the administrators and the ISSO through `mail-202` when the test administrator is changed, disabled, enabled, and removed.

**Negative test.** A local account that is 72 hours old still logs on, which is the gap for `SRG-APP-000024-UEM-000013`. The built-in admin logs on with no individual logon before it, which is the gap for `SRG-APP-000153-UEM-000087`. EMS sends no notice for the four account events by itself, and an event that Lab 2.26 found no record for gets no alert on `faz-202` either: record each such row as open without a compensating control.

**Evidence.** The screenshots of the dialog and of the alert list, the refused logon of the expired directory account, the four alerts, the procedure for the built-in admin, and the dispositions. The check text of all six rows says that they are not applicable when EMS uses the DoD central directory service for the logon of its administrators (Lab 2.8). Record that disposition where it holds. The result of this lab then describes the local accounts that remain, such as the built-in admin. So step 3 does more than compensate: with every administrator in the directory, the six rows do not apply. The check text of `SRG-APP-000024-UEM-000013` also limits it to a server that supports temporary accounts, which EMS does not: record that too.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and `dc-204` (Lab 999.18).

### Lab 2.31 — Gaps: lowercase, numeric, and special characters in local passwords

**Goal.** Confirm that EMS has no setting for the character classes of a local password, find out which rules it enforces by itself, apply the compensating control of Lab 2.18, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000167-UEM-000097` | II | The UEM server must enforce password complexity by requiring that at least one lowercase character be used. | — |
| `SRG-APP-000168-UEM-000098` | II | The UEM server must enforce password complexity by requiring that at least one numeric character be used. | — |
| `SRG-APP-000169-UEM-000099` | II | The UEM server must enforce password complexity by requiring that at least one special character be used. | — |

**Uses.** `ems-204`, `dc-204`, `admin-201`, and a local test administrator.

**Configure.**

1. Confirm that no such setting exists, as step 1 of Lab 2.18 does, and keep the same screenshots.
2. Open the password change of the user menu as the test administrator. The Administration Guide says that the new password must comply with the rules that the dialog displays, and does not list them. Copy the displayed rules.
3. Try three passwords of 15 characters: one with no lowercase letter, one with no digit, and one with no special character. Record whether EMS accepts each.
4. Apply the compensating control of Lab 2.18: administrators log on through the directory or through SAML, and the built-in admin is the only local account.

**Positive test.** The displayed rules are recorded. For each character class that the rules name and EMS enforces, the password without it is refused, and that row is met by a fixed rule of the product: record it as met, with the release, because a later release can change a rule that is not documented.

**Negative test.** Each of the three passwords that EMS accepts is the gap for its row. The administrator cannot add the missing rule, which is why local accounts are limited to the account of last resort.

**Evidence.** The screenshots of the panes, the displayed rules, the three attempts with their results, and the disposition of each row.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

### Lab 2.32 — Gaps: start-up self-tests, the notice of a failed test, and old software components

**Goal.** Confirm that the guides describe no self-tests at start-up, no notice of a failed security verification, and no removal of old components after an upgrade, find out what the server does, apply the compensating controls, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000473-UEM-000348` | II | The UEM server must run a suite of self-tests during initial start-up (power on) to demonstrate correct operation of the server. | — |
| `SRG-APP-000275-UEM-000157` | II | The application must notify the information system security manager (ISSM) and information system security officer (ISSO) of failed security verification tests. | — |
| `SRG-APP-000454-UEM-000328` | II | The UEM server must remove old software components after updated versions have been installed. | — |

**Uses.** `ems-204` in FIPS mode (Lab 2.2), `mail-202`, `faz-202`, `admin-201`, and the installer of the next EMS patch release, if one exists.

**Configure.**

1. Restart `ems-204`, and read the service logs of the host and *Administration > Log Viewer* for self-tests at start-up. In FIPS mode the cryptographic module tests itself when it loads: record the lines that say so, or that none exist.

   ```text
   sudo emscli system get info fips
   ```

2. Read the alert list under *System Settings > EMS Alerts* for an alert on a failed test or a failed verification. Chapter 01 lists the alerts of EMS, and none is of this kind.
3. Before an upgrade, list the installed EMS packages and the files of the installation directory on the host. Upgrade with the command of Lab 2.1, and list them again.

   ```text
   sudo emscli execute upgrade ems --local.file <INSTALLER_FILE>
   ```

4. Apply the compensating controls: alert on `faz-202` when the start-up lines of step 1 are missing or report a failure, and remove by procedure what the upgrade left behind, after a backup (Lab 2.12). The discussion of `SRG-APP-000454-UEM-000328` also covers rollback files: they must be kept where the running server cannot easily reach or install them, and be deleted after a time the organization defines. Record where the upgrade and the backup leave such files, and the time after which the procedure deletes them.

**Positive test.** The start-up lines are recorded with their times, and the two listings show which components the upgrade replaced. The alert of `faz-202` reaches the ISSM and the ISSO through `mail-202` in a test with a start-up that is made to fail, for example on a copy of the server with a changed FIPS setting.

**Negative test.** No start-up line that reports a self-test is the gap for `SRG-APP-000473-UEM-000348`. No alert in EMS is the gap for `SRG-APP-000275-UEM-000157`. Each old component that the second listing still shows is the gap for `SRG-APP-000454-UEM-000328`.

**Evidence.** The start-up lines, the alert list, the two listings and their difference, the alert of `faz-202`, and the dispositions. Without a later patch release, record step 3 as not run.

**Return to baseline.** Restore the `baseline-204` snapshot of `ems-204` (Lab 999.18).

## Lab Verification

Complete this sign-off once Labs 2.1 to 2.32 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and from Volume CLXXII Chapter 30 and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter tests the 137 requirements of the UEM Server SRG on FortiClient EMS in 32 labs, on each of the four host operating systems of EMS 8.0. Labs 2.1 to 2.21 cover the 71 requirements that a feature of Chapter 01 cites: seventeen labs configure a setting and test it both ways, and four gap labs document the 15 requirements EMS cannot meet: rules for local administrator passwords, signed policies, audit records of account events, privileged functions, and logons, a lockout that holds until an administrator releases it, and a signature check of EMS updates. Labs 2.22 to 2.32 cover the other 66 requirements: seven labs test 49 of them by observation, and four gap labs document 17 for which the guides show no setting: concurrent sessions and the session lock, temporary accounts and notices of account changes, three character classes of local passwords, and start-up self-tests with the removal of old components. The labs also record what this lab cannot prove: FIPS 140-3 validation, and multifactor logon with a CAC.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

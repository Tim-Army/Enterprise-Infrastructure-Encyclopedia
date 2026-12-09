# Chapter 07: AAA Services SRG Requirement Labs

## Learning Objectives

- Prove all seven AAA Services SRG requirements in the crosswalk on the Chapter 999 lab.
- Explain why AAA Services requirements are met by the authentication system, with the switch as a client.
- Configure RadSec (RADIUS over TLS) on FortiSwitchOS and the RADIUS server, with certificate validation.
- Show with a capture that credentials are encrypted in transit and that an untrusted server is refused.

## Theory and Architecture

The AAA Services SRG applies to the authentication, authorization, and accounting service itself, for example a RADIUS or TACACS+ server, not to the network device that uses it. Chapters 01 and 02 decided that AAA Services is **inherited**: the authentication system is assessed on its own, and a FortiSwitch inherits its controls. Seven crosswalk requirements still land on the switch, because the switch is the client that sends credentials to the server and the authenticator for 802.1X. Two ask that credentials are encrypted in transit using FIPS-validated cryptography and with a protocol that encrypts them; FortiSwitchOS meets both with RadSec, which carries RADIUS inside a TLS session (Lab 7.1). Three ask that 802.1X identify and authenticate each endpoint before it connects, using a secure EAP type (Lab 7.2). One asks for automated account management, which RADIUS accounting supports (Lab 7.3), and one asks for a unique shared secret for each client (Lab 7.4). This chapter proves the switch side and the server side together on the lab from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

The crosswalk lists 7 distinct AAA Services SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 7.1 | 2 | Requirement lab: Encrypt RADIUS credentials with RadSec (TLS) |
| 7.2 | 3 | Requirement lab: 802.1X on the authentication server: unique identification, authentication, and EAP type |
| 7.3 | 1 | Requirement lab: Automated account management with RADIUS accounting |
| 7.4 | 1 | Requirement lab: Unique shared secret for each RADIUS and TACACS+ client |

Every requirement here has a FortiSwitch setting or a procedure behind it, so this chapter has requirement labs only. Each lab configures the setting, proves it with a positive test, and proves the control with a negative test.

## Design Considerations

- **Inherited does not mean untested.** The switch has to be configured to use the encrypted transport, and a lab proves it does.
- **Both ends matter.** RadSec needs the server to listen for TLS and require a client certificate, as well as the switch to validate the server.
- **A lab CA proves the mechanism only.** `ca-201` is not the DoD CA, so the lab cannot show DoD trust.
- **FIPS-validated crypto depends on mode.** The strong-cryptography and FIPS-CC settings in Lab 5.7 decide which algorithms the TLS session may use.

## Implementation and Automation

The lab follows Lab 999.2 (service hosts and certificates) and Lab 999.4 (RADIUS on the switch). Switch commands come from the crosswalk workbook (FortiSwitchOS 7.6.7 syntax). Save evidence in `evidence/<lab>/<date>/` on `admin-201`.

## Validation and Troubleshooting

Before the lab, confirm that a UDP RADIUS login works (Lab 999.4). After it, restore the baseline.

| Symptom | Cause | Fix |
| --- | --- | --- |
| The TLS session never starts | The server is not listening on 2083, or the firewall policy blocks it | Check `ss -ltn` and add port 2083 to the gateway policy |
| The switch rejects the server | The name in `radsec-cert-cn-dns` does not match the certificate, or the CA is not imported | Match the name and import the CA |
| The server rejects the switch | The client certificate is missing or issued by another CA | Import the client certificate and check the CA file on the server |
| The login works over UDP but not TLS | The user is fine; the transport is the problem | Check the handshake in a capture |

## Security and Best Practices

- Never reuse a lab certificate or private key outside the lab.
- Keep private keys on the issuing host only, and delete them in the cleanup step.
- Treat a successful UDP fallback as a finding.
- Record the TLS version and cipher from the capture.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortiswitch-feature-version-and-srg-map.md) and [Chapter 02](02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md) for the AAA decision and the RadSec row.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network and services.
- [Chapter 05](05-network-device-management-srg-requirement-labs.md), Lab 5.7 and Lab 5.8, for cryptography and authentication servers.
- AAA Services SRG (DISA, V2R3 as compared with a third-party mirror; confirm against DISA's own file).
- FortiSwitchOS 7.6.7 CLI Reference, `config user radius`.

**Knowledge checks:**

1. Why is the AAA Services SRG inherited by the switch, and which seven requirements still apply to it?
2. What does RadSec add to RADIUS?
3. What does the switch validate about the server, and what does the server validate about the switch?
4. What can the lab CA prove, and what can it not?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999, the RADIUS servers from Lab 999.2, and the certificate authority `ca-201`. `tcpdump` on `radius-201a`. **Cost:** none beyond the Chapter 999 lab.

![Shared lab network from Chapter 999. Two FortiSwitches, sw-648f-1 and sw-2048f-1, are joined by routed link L5 and each has an 802.1Q trunk to a hypervisor that hosts the gateway, service hosts, certificate authority, DHCP server, administrator workstation, and two routing peers. Routed links L1 to L4 join each switch to each peer, an out-of-band management network joins the switch management ports to the gateway, and test endpoints connect directly to the switches.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-999-shared-lab-topology.svg)

### Lab 7.1 — Encrypt RADIUS credentials with RadSec (TLS)

**Goal.** Show that the switch sends authentication traffic to the RADIUS servers inside a TLS session with certificate validation, and refuses a server it cannot validate.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000172-AAA-000520` | I | AAA Services must be configured to encrypt transmitted credentials using a FIPS-validated cryptographic module. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p289 |
| `SRG-APP-000142-AAA-000020` | I | AAA Services must be configured to use protocols that encrypt credentials when authenticating clients, as defined in the PPSM CAL and vulnerability assessments. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p289 |

**Uses.** `sw-648f-1`, `radius-201a` with a RadSec (TLS) listener, `ca-201` (P3) to issue the server and client certificates, `syslog-201a` for the switch log.

AAA Services requirements are met by the authentication system, not by the switch alone. The switch side proves that it speaks RadSec and validates the server; the RADIUS server side proves that it accepts only TLS from the switch. The lab CA stands in for the DoD CA, so the lab proves the mechanism and not DoD trust.

**Configure.**

1. Issue a server certificate for `radius-201a` (name `radius-201a`) and a client certificate for the switch from `ca-201`. On the switch, import the CA certificate (see P3) and the client certificate.

2. On `radius-201a`, add a RadSec listener to FreeRADIUS: in `/etc/freeradius/3.0/sites-available/tls`, define a `listen` section with `proto = tcp`, `type = auth+acct`, `port = 2083`, and a `tls` block that names the server certificate, the private key, and the CA file, and that requires a client certificate. Enable the site, restart `freeradius`, and confirm with `ss -ltn` that port 2083 is listening.

3. Point the switch at the server using TLS, validate the server certificate, and require TLS 1.2 or later. Use the RadSec port and the client certificate.

   ```text
   config user radius
       edit radius-201
           set transport-type TLS
           set radsec-tls-min-ver TLSv1-2
           set radsec-cert-validate enable
   end
   ```

   `radius-201` is the entry of Lab 999.4 step 1, with `radius-201a` as its primary server.

4. Add the CA and the client certificate names to the same `config user radius` entry with `set radsec-server-ca-cert <CA_CERT>` and `set radsec-client-cert <CLIENT_CERT>`, and set `set radsec-cert-cn-dns radius-201a`.

**Positive test.** Log in with a RADIUS administrator. `tcpdump -n port 2083` on `radius-201a` shows a TLS handshake and encrypted application data, and no clear-text RADIUS on UDP 1812. The FreeRADIUS log shows the request arrived over TLS.

**Negative test.** Replace the server certificate with one signed by a different CA: the switch rejects the server and the login fails. Set `radsec-tls-min-ver TLSv1` on the server side only for a moment and confirm the switch still refuses anything below TLS 1.2. Send the switch's request over UDP 1812 with `transport-type UDP` to see the credentials in a capture, then restore TLS, which shows the difference the setting makes.

**Evidence.** The `config user radius` entry, the handshake capture, the FreeRADIUS TLS log, and the refused-server log line.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 7.2 — 802.1X on the authentication server: unique identification, authentication, and EAP type

**Goal.** Show that the switch and the RADIUS service identify each endpoint uniquely and authenticate it before any connection is established, and that the server accepts only a secure EAP method (EAP-TLS, EAP-TTLS, or PEAP).

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000158-AAA-000420` | II | AAA Services used for 802.1x must be configured to uniquely identify network endpoints (supplicants) before the authenticator establishes any connection. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p127 |
| `SRG-APP-000394-AAA-000430` | II | AAA Services used for 802.1x must be configured to authenticate network endpoint devices (supplicants) before the authenticator establishes any connection. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p127 |
| `SRG-APP-000516-AAA-000440` | II | AAA Services used for 802.1x must be configured to use secure Extensible Authentication Protocol (EAP), such as EAP-TLS, EAP-TTLS, and PEAP. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p127 |

**Uses.** `sw-648f-1`, `radius-201a` and `radius-201b` (P1, P2), `ca-201` (P3) for the server and client certificates, a laptop with a supplicant on `<PORT_EP1>`, and a second host on `<PORT_EP2>` for the MAC-based test. Workbook prerequisites: P1, P2 (P1 Reachable RADIUS or TACACS+ servers; P2 User group that lists the authentication servers).

The authenticator (the switch) and the authentication server (FreeRADIUS) share these requirements. Lab 4.1 proves the port behavior; this lab proves the server side and the choice of EAP method. `eap-passthru` lets the switch pass the EAP exchange to the server, which then decides the method. The lab CA stands in for the DoD CA, so the lab proves the mechanism and not DoD trust.

**Configure.**

1. Enable 802.1X port mode on the supplicant port, so no traffic passes until authentication succeeds.

   ```text
   config switch interface
       edit <PORT_EP1>
           config port-security
               set port-security-mode 802.1X
           end
           set security-groups lab-radius
   end
   ```

2. Enable MAC-based mode on the second port, so each endpoint is identified by its own address and a second device on the same port authenticates separately.

   ```text
   config switch interface
       edit <PORT_EP2>
           config port-security
               set port-security-mode 802.1X-mac-based
           end
           set security-groups lab-radius
   end
   ```

3. Let the switch pass the EAP exchange to the server.

   ```text
   config switch interface
       edit <PORT_EP1>
           config port-security
               set eap-passthru enable
           end
   end
   ```

4. On `radius-201a` and `radius-201b`, permit only secure EAP types: in `/etc/freeradius/3.0/mods-enabled/eap`, set `default_eap_type = tls`, keep the `tls-config`, `ttls`, and `peap` blocks, and remove or comment the `md5`, `leap`, and `gtc` blocks. Restart `freeradius`.

5. Issue a client certificate for the laptop from `ca-201` and set up the supplicant (`wpa_supplicant` with `eap=TLS`, or the operating system's 802.1X settings) to use it. On Windows, the Wired AutoConfig service (`dot3svc`) has to run, as in Lab 4.1 step 5.

**Positive test.** Connect the laptop. `diagnose switch 802-1x status` lists the port as authorized only after the exchange, the FreeRADIUS log shows `EAP-TLS` and an Access-Accept, and the laptop receives a DHCP address. Before authentication, `ping` from the laptop to any host fails. On the MAC-based port, connect two hosts through a small switch: each is listed under its own MAC address.

**Negative test.** Configure a supplicant for EAP-MD5 or LEAP: the server rejects the method and the port stays unauthorized. Present a certificate from a different CA: Access-Reject. Connect a host without a supplicant: no traffic passes. Before any of these, confirm with a capture that no frame other than EAPOL reaches the network.

**Evidence.** `diagnose switch 802-1x status` before and after, the FreeRADIUS lines for the accepted and rejected methods, the EAPOL-only capture, and the list of EAP blocks that remain enabled.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 7.3 — Automated account management with RADIUS accounting

**Goal.** Show that the switch sends accounting records to the RADIUS server, so the server can record when remote accounts are used, and that account creation and removal happen on the server and take effect on the switch without a manual step.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000023-AAA-000030` | II | AAA Services must be configured to provide automated account management functions. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p289 |

**Uses.** `sw-648f-1`, `radius-201a` and `radius-201b` (P1), `syslog-201a`. Workbook prerequisites: P1 (P1 Reachable RADIUS or TACACS+ servers).

Account management is automated on the server: a user created, disabled, or removed in the directory behind RADIUS takes effect at the next logon with no change on the switch. The switch side proves that it sends the accounting records.

**Configure.**

1. Add the accounting server to the RADIUS entry.

   ```text
   config user radius
       edit radius-201
           config acct-server
               edit 1
                   set status enable
                   set server 10.200.0.42
                   set secret <SECRET>
           end
   end
   ```

   **FIPS-CC:** type the `set secret` line and its confirmation by hand, as in Lab 999.4.

2. On `radius-201a`, confirm that the detail accounting file is on (`/var/log/freeradius/radacct/<switch-ip>/detail-<date>`).

**Positive test.** Log in as a RADIUS administrator. The Accounting-Start record appears in the detail file with the user name and the switch address, and the Accounting-Stop record appears after logout. Create a new user on the server and log in with it with no change on the switch.

**Negative test.** Disable the new user on the server: the next logon fails, with no change on the switch. Stop `freeradius` accounting and log in again: the switch records no accounting for that session, which shows the server holds the record.

**Evidence.** The accounting detail records for one session, the user created and then disabled on the server, and the switch configuration unchanged between the two.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 7.4 — Unique shared secret for each RADIUS and TACACS+ client

**Goal.** Show that each switch uses its own shared secret with the authentication servers, and that one switch's secret does not work for another.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000516-AAA-000640` | II | AAA Services must be configured to use a unique shared secret for communication (i.e. RADIUS, TACACS+) with clients requesting authentication services. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p289 |

**Uses.** `sw-648f-1`, `sw-2048f-1`, `radius-201a` (P1, P2), and the secret rule from Chapter 999 (one key per lab, never reused). Workbook prerequisites: P1, P2 (P1 Reachable RADIUS or TACACS+ servers; P2 User group that lists the authentication servers).

**Configure.**

1. Generate two different secrets, one per switch. On `radius-201a`, add each switch as a separate client in `clients.conf`, each with its own `secret`.

   ```text
   openssl rand -base64 24
   ```

2. On each switch, set that switch's secret on the RADIUS entry and then use the entry for administrator logins. The entry `radius-201` of Lab 999.4 holds both servers, so the switch's secret goes into `secret` and `secondary-secret`, and `radius-201b` needs the same client entry as `radius-201a`:

   ```text
   config user radius
       edit radius-201
           set server 10.200.0.42
           set secret <SECRET>
           set secondary-server 10.200.0.43
           set secondary-secret <SECRET>
       next
   end
   diagnose test authserver radius radius-201 pap labtest <PASSWORD>
   ```

   **FIPS-CC:** type the `set secret` and `set secondary-secret` lines and their confirmations by hand. The confirmation prints the secret in the terminal, and `diagnose test authserver` takes the password on the command line, so treat both values as seen and replace them before the baseline is taken again (Lab 999.6 step 1).

3. Bind remote administrator logins to the server group.

   ```text
   config system admin
       edit admin-lab
           set remote-auth enable
           set remote-group lab-radius
   end
   ```

   **FIPS-CC:** the build refuses an administrator without a local password even with `remote-auth enable` (`password must be set`), so type `set password <PASSWORD>` and its confirmation by hand before you leave the entry.

**Positive test.** Log in with a RADIUS administrator on both switches. The FreeRADIUS log shows each request under its own client name.

**Negative test.** Copy `sw-648f-1`'s secret to `sw-2048f-1` and log in: the server answers with a message authenticator error and the login fails. Set the same secret for both clients in `clients.conf` and note that the server cannot tell which switch is which, so the requirement is not met; restore the unique secrets.

**Evidence.** The two `clients.conf` entries with the secrets masked, the log lines for each client, and the failed login with the wrong secret.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

## Lab Verification

Complete this sign-off once Labs 7.1 to 7.4 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from the workbook's CLI-checked syntax and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

**The benchmark of this chapter is archived (2026-12-09).** The AAA Services SRG applies to the AAA server, not to the switch, and DISA's Cisco IOS XE Switch package has NDM, L2S, and RTR STIGs only. So the *EIE FortiSwitch AAA Lab Benchmark* below is in neither the FortiSwitch benchmark package (`EIE_FortiSwitch_Y26M12_STIG`) nor the FortiSwitch checklist. It is kept in `checklists/EIE_FortiSwitch_archive/`, and `make-ckl.py --include-archived` adds it back to a checklist. The labs of this chapter still test the client side of AAA on the switch.

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiSwitch AAA Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FSW-AA-000040 — SRG-APP-000172-AAA-000520

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000172-AAA-000520 |
| Rule ID | SV-FSW-APP-000172-AAA-000520r1 |
| STIG ID | FSW-AA-000040 |
| SRG ID | SRG-APP-000172-AAA-000520 |
| Severity | CAT I |
| Legacy IDs | SV-204672, V-204672 |
| Classification | Unclassified |

**Rule Title:** AAA Services must be configured to encrypt transmitted credentials using a FIPS-validated cryptographic module.

**Discussion:**

Passwords need to be protected at all times and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

AAA Services can accomplish this by making direct function calls to encryption modules or by leveraging operating system encryption capabilities.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.1](#lab-71--encrypt-radius-credentials-with-radsec-tls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.1](#lab-71--encrypt-radius-credentials-with-radsec-tls).

**CCIs:**

**CCI-000197**: For password-based authentication, transmit passwords only over cryptographically-protected channels.

- NIST SP 800-53 :: IA-5 (1) (c)
- NIST SP 800-53A :: IA-5 (1).1 (v)
- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)
- NIST SP 800-53 Revision 5 :: IA-5 (1) (c)

### FSW-AA-000020 — SRG-APP-000142-AAA-000020

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000142-AAA-000020 |
| Rule ID | SV-FSW-APP-000142-AAA-000020r1 |
| STIG ID | FSW-AA-000020 |
| SRG ID | SRG-APP-000142-AAA-000020 |
| Severity | CAT I |
| Legacy IDs | SV-204658, V-204658 |
| Classification | Unclassified |

**Rule Title:** AAA Services must be configured to use protocols that encrypt credentials when authenticating clients, as defined in the PPSM CAL and vulnerability assessments.

**Discussion:**

Authentication protection of the client credentials (specifically the password or shared secret) prevents unauthorized access to resources. The RADIUS protocol encrypts the password field in the access-request packet, from the client to the AAA server. The remainder of the packet is unencrypted. Other information, such as username, authorized services, and accounting, can be captured by a third-party. TACACS+ encrypts the entire body of the packet but leaves a standard TACACS+ header. Within the header is a field that indicates whether the body is encrypted or not. Other protocols have similar protections. When unencrypted credentials are passed, adversaries can gain access to resources.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.1](#lab-71--encrypt-radius-credentials-with-radsec-tls). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.1](#lab-71--encrypt-radius-credentials-with-radsec-tls).

**CCIs:**

**CCI-000382**: Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7
- NIST SP 800-53A :: CM-7.1 (iii)
- NIST SP 800-53 Revision 4 :: CM-7 b
- NIST SP 800-53 Revision 5 :: CM-7 b

### FSW-AA-000030 — SRG-APP-000158-AAA-000420

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000158-AAA-000420 |
| Rule ID | SV-FSW-APP-000158-AAA-000420r1 |
| STIG ID | FSW-AA-000030 |
| SRG ID | SRG-APP-000158-AAA-000420 |
| Severity | CAT II |
| Legacy IDs | SV-204663, V-204663 |
| Classification | Unclassified |

**Rule Title:** AAA Services used for 802.1x must be configured to uniquely identify network endpoints (supplicants) before the authenticator establishes any connection.

**Discussion:**

Without identifying devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

For distributed architectures (e.g., service-oriented architectures), the decisions regarding the validation of identification claims may be made by services separate from the services acting on those decisions. In such situations, it is necessary to provide the identification decisions (as opposed to the actual identifiers) to the services that need to act on those decisions.

This requirement applies to applications that connect either locally, remotely, or through a network to an endpoint device (including but not limited to workstations, printers, servers [outside a datacenter], VoIP phones, VTC CODECs). Gateways and SOA applications are examples of where this requirement would apply.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type).

**CCIs:**

**CCI-000778**: Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3
- NIST SP 800-53A :: IA-3.1 (ii)
- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-AA-000050 — SRG-APP-000394-AAA-000430

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000394-AAA-000430 |
| Rule ID | SV-FSW-APP-000394-AAA-000430r1 |
| STIG ID | FSW-AA-000050 |
| SRG ID | SRG-APP-000394-AAA-000430 |
| Severity | CAT II |
| Legacy IDs | SV-204693, V-204693 |
| Classification | Unclassified |

**Rule Title:** AAA Services used for 802.1x must be configured to authenticate network endpoint devices (supplicants) before the authenticator establishes any connection.

**Discussion:**

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

For distributed architectures (e.g., service-oriented architectures), the decisions regarding the validation of authentication claims may be made by services separate from the services acting on those decisions. In such situations, it is necessary to provide authentication decisions (as opposed to the actual authenticators) to the services that need to act on those decisions.

This requirement applies to applications that connect either locally, remotely, or through a network to an endpoint device (including but not limited to workstations, printers, servers [outside a datacenter], VoIP phones, VTC CODECs). Gateways and SOA applications are examples of where this requirement would apply.

Device authentication is a solution enabling an organization to manage devices. It is an additional layer of authentication ensuring only specific pre-authorized devices can access the system.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type).

**CCIs:**

**CCI-001958**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-AA-000060 — SRG-APP-000516-AAA-000440

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-AAA-000440 |
| Rule ID | SV-FSW-APP-000516-AAA-000440r1 |
| STIG ID | FSW-AA-000060 |
| SRG ID | SRG-APP-000516-AAA-000440 |
| Severity | CAT II |
| Legacy IDs | SV-204698, V-204698 |
| Classification | Unclassified |

**Rule Title:** AAA Services used for 802.1x must be configured to use secure Extensible Authentication Protocol (EAP), such as EAP-TLS, EAP-TTLS, and PEAP.

**Discussion:**

Additional new EAP methods/types are still being proposed. However, the three being considered secure are EAP-TLS, EAP-TTLS, and PEAP. PEAP is the preferred EAP type to be used in DoW for its ability to support a greater number of operating systems and its capability to transmit statement of health information, per NSA NAC study.

Lightweight EAP (LEAP) is a CISCO proprietary protocol providing an easy-to-deploy one-password authentication. LEAP is vulnerable to dictionary attacks. A "man in the middle" can capture traffic, identify a password, and then use it to access a WLAN. LEAP is inappropriate and does not provide sufficient security for use on DoW networks.

EAP-MD5 is functionally similar to CHAP and is susceptible to eavesdropping because the password credentials are sent as a hash (not encrypted). In addition, server administrators would be required to store unencrypted passwords on their servers violating other security policies. EAP-MD5 is inappropriate and does not provide sufficient security for use on DoW networks.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.2](#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-AA-000010 — SRG-APP-000023-AAA-000030

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000023-AAA-000030 |
| Rule ID | SV-FSW-APP-000023-AAA-000030r1 |
| STIG ID | FSW-AA-000010 |
| SRG ID | SRG-APP-000023-AAA-000030 |
| Severity | CAT II |
| Legacy IDs | SV-204636, V-204636 |
| Classification | Unclassified |

**Rule Title:** AAA Services must be configured to provide automated account management functions.

**Discussion:**

Enterprise environments make account management challenging and complex. A manual process for account management functions adds the risk of a potential oversight or other error. A comprehensive account management process that includes automation helps to ensure accounts designated as requiring attention are consistently and promptly addressed. Examples include, but are not limited to, using automation to disable inactive accounts after a specified time period, or to lock accounts after a specified number of unsuccessful attempts at logon.

AAA Services must be configured to automatically provide account management functions, and these functions must immediately enforce the organization's current account policy. The automated mechanisms may reside within AAA Services or may be directory services providing automated account management externally. Automated mechanisms may be composed of differing technologies that when placed together contain an overall automated mechanism supporting an organization's automated account management requirements.

Account management functions include assignment of role membership; identifying account type; specifying user access authorizations (i.e., privileges); account removal, update, or termination; and administrative alerts. The use of automated mechanisms can include, for example, using email or text messaging to automatically notifying account managers when users are terminated or transferred; using the information system to monitor account usage; and using automated telephonic notification to report atypical system account usage.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.3](#lab-73--automated-account-management-with-radius-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.3](#lab-73--automated-account-management-with-radius-accounting).

**CCIs:**

**CCI-000015**: Support the management of system accounts using organization-defined automated mechanisms.

- NIST SP 800-53 :: AC-2 (1)
- NIST SP 800-53A :: AC-2 (1).1
- NIST SP 800-53 Revision 4 :: AC-2 (1)
- NIST SP 800-53 Revision 5 :: AC-2 (1)

### FSW-AA-000070 — SRG-APP-000516-AAA-000640

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-AAA-000640 |
| Rule ID | SV-FSW-APP-000516-AAA-000640r1 |
| STIG ID | FSW-AA-000070 |
| SRG ID | SRG-APP-000516-AAA-000640 |
| Severity | CAT II |
| Legacy IDs | SV-204701, V-204701 |
| Classification | Unclassified |

**Rule Title:** AAA Services must be configured to use a unique shared secret for communication (i.e. RADIUS, TACACS+) with clients requesting authentication services.

**Discussion:**

Using standardized authentication protocols such as RADIUS, TACACS+, and Kerberos, an authentication server provides centralized and robust authentication services for the management of network components. An authentication server is very scalable as it supports many user accounts and authentication sessions with the network components.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 7.4](#lab-74--unique-shared-secret-for-each-radius-and-tacacs-client). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 7.4](#lab-74--unique-shared-secret-for-each-radius-and-tacacs-client).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the seven AAA Services SRG requirements that land on a FortiSwitch: RADIUS over TLS with certificate validation and a capture that shows the credentials are encrypted, 802.1X with a secure EAP type, RADIUS accounting for automated account management, and a unique shared secret for each client.

- [ ] Has a working RadSec login.
- [ ] Has a capture showing no clear-text RADIUS.
- [ ] Has shown the switch rejecting an untrusted server.
- [ ] Knows what the lab CA does not prove.

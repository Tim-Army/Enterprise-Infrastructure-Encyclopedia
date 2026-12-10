# Chapter 03: Central Log Server SRG Requirement Labs

## Learning Objectives

- Prove each Central Log Server SRG requirement that this volume's tables cite on the Chapter 999 lab, with a positive and a negative test.
- Give each administrator an account, a role, and an ADOM, and limit management to the admin network.
- Set the logon, password, and certificate rules, and read the log server's own audit records.
- Receive logs from a FortiGate and a syslog source over TLS, and protect, retain, forward, and back up the stored logs.
- Alert on full storage and silent devices, and use the analysis and report tools the SRG lists.
- Record what FortiAnalyzer 7.6 cannot meet, and the compensating control for each.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Central Log Server SRG covers a system that receives, stores, analyzes, and reports on the log records of other devices. FortiAnalyzer is that system for a Fortinet environment, and it has no STIG, so it is assessed against this SRG. The SRG has two kinds of requirement. About half are about the log server's own management plane: who may log on, how, and what the server records about itself. The rest are about its job: receiving records without loss or change, keeping them for the right time, sending them on, alerting when something stops, and letting authorized people search and report.

The labs follow that order. Labs 3.1 to 3.7 secure the unit itself: access, logon behavior, passwords, certificates, its own audit records, cryptography, and time. Labs 3.8 to 3.11 follow a log record through the server: it arrives, it is stored and protected, it is kept for the retention period, and it is forwarded and backed up. Labs 3.12 and 3.13 use the records: alerts, correlation, search, and reports. Lab 3.14 covers the software release. Lab 3.15 documents the requirement that the lab unit cannot meet, account inactivity, and sets the SHA-2 signatures of SAML.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 60 distinct Central Log Server SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 3.1 | 5 | Requirement lab: Administrator access control: roles, ADOMs, individual accounts, trusted hosts, and services |
| 3.2 | 4 | Requirement lab: Logon protections: lockout, banner, and session timeout |
| 3.3 | 4 | Requirement lab: Password policy: length, character classes, change distance, and lifetime |
| 3.4 | 5 | Requirement lab: Certificates and multifactor authentication: PKI administrators, trust anchors, and revocation |
| 3.5 | 3 | Requirement lab: The log server's own audit records: accounts, logons, and event types |
| 3.6 | 2 | Requirement lab: Cryptography and key protection: FIPS-CC mode, strong ciphers, and private data encryption |
| 3.7 | 3 | Requirement lab: Time: authenticated NTP and receipt time stamps |
| 3.8 | 5 | Requirement lab: Receiving logs: authorized sources, TLS, TCP, source identity, and record attributes |
| 3.9 | 5 | Requirement lab: Protecting stored logs: integrity, reading, modification, deletion, and the analysis tools |
| 3.10 | 3 | Requirement lab: Retention and storage: data policy, automatic deletion, and the 75 percent alert |
| 3.11 | 4 | Requirement lab: Off-loading and backup: log forwarding, weekly backup, and aggregation |
| 3.12 | 4 | Requirement lab: Alerting: silent devices, attacks on several devices, event severity, and incidents |
| 3.13 | 8 | Requirement lab: Analysis and reporting: correlation, FortiView, Log View, audit reduction, and reports |
| 3.14 | 3 | Requirement lab: Software: supported release, security updates, and signed firmware |
| 3.15 | 2 | Gap lab: Gap: account inactivity, and SHA-2 signatures for SAML |

A **requirement lab** configures the FortiAnalyzer setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers a requirement that FortiAnalyzer cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition. Lab 3.15 also sets one requirement that the unit meets from 7.6.8.

## Design Considerations

- **The lab unit runs FortiAnalyzer 7.6.8 or a later 7.6 patch.** Chapter 01 checked its commands against the FortiAnalyzer 8.0.0 CLI Reference. The 7.6.9 CLI Reference shows that two settings of this chapter reach the 7.6 line before 8.0.0: SHA-256 keys for NTP in 7.6.7 (Lab 3.7) and SHA-2 signatures for SAML in 7.6.8 (Lab 3.15). If the release rejects any other option, type `set ?` in that context, use what the release offers, and record the difference as a finding.
- **Use a throwaway account for lockout and password tests.** A lockout test can lock the account you are logged on with. Run it against a local test account, and keep the console of `faz-202` open.
- **Prove the record, not only the setting.** For the audit, alert, and forwarding requirements the evidence is a record: the event log line, the alert email on `mail-202`, or the forwarded record on `syslog-201a`.
- **Test with real log sources.** A receiving or alerting lab needs logs that arrive. `fgt-202` sends FortiGate logs, and `admin-201` sends syslog over TLS.
- **Run the FIPS-CC step last.** FIPS-CC mode can be enabled only from the console and changes how the unit works, so take the snapshot first and restore the baseline afterward.
- **Some requirements are procedures.** Running a supported release and installing updates within 30 days are shown by a record of dates, not by a setting.
- **Say what a lab CA cannot prove.** `ca-201` proves the certificate mechanics but not DoD trust, so the CAC and DoD PKI requirements keep a procedural check.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-fortianalyzer-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted, and, where a lab says so, from the CLI Reference.

The placeholders are:

- `<LAB_ADMIN>` for the test administrator of `radius-201a` (Lab 999.1, step 2).
- `<ADMIN>` for your own administrator account (Lab 999.2, step 6).
- `<SECRET>` for the RADIUS secret that `radius-201a` shares with the unit (Lab 999.1, step 2), and `<PASSWORD>` for a password you generate for the run, and, in the `sftp` backup commands, the password of the account `<USER>` on `files-201` (Lab 999.1, step 7).
- `<ID>` and `<KEY>` in the NTP commands for the key ID and the SHA-256 key made on `ntp-201a` and `ntp-201b` (Lab 999.1, step 4).
- `<IDP_ENTITY_ID>`, `<IDP_SSO_URL>`, and `<IDP_CERT>` for the settings of the SAML identity provider of the program (P5 of Chapter 01), `<FAZ_ADDRESS>` for the address of `faz-202` that the identity provider reaches, `<SP_CERT>` for the local certificate with which the unit signs its SAML requests, made in Lab 3.15, step 4, and `<SSO_ADMIN>` for the name that the identity provider gives the test administrator (Lab 3.15, step 4).
- `<ENCRYPTION_PASSWORD>` for the password that protects a configuration backup.
- `<USER>` for the account on `files-201` that takes the backups (Lab 999.1, step 7), `<FILE>` for the name of a backup file, `<DIRECTORY>` for the folder on `files-201` that takes the logs, and `<IMAGE_PATH>` for the path of the image on `files-201`.
- `<PORT>` for the management port of `faz-202`.
- `<DEVICE>` for the name that `fgt-202` has in Device Manager.
- `<MAIL_USER>`, `<MAIL_PASSWORD>`, and `<FAZ_EMAIL>` for the account that `faz-202` has on `mail-202` (Lab 999.3, step 4) and the address of that account.
- `<SA_EMAIL>` and `<ISSO_EMAIL>` for the addresses of the two mailboxes that Lab 999.3, step 4 makes.
- `<CERT_SUBJECT>` for the subject of the certificate that `ca-201` issues to the administrator of Lab 3.4, as the certificate gives it. A subject can have spaces, so the command puts it in quotation marks (CLI Reference, Entering spaces in strings).
- `<SYSLOG_CN>` for the common name in the certificate of `syslog-201a` (Lab 999.1, step 5).
- `<DISK_ALERT_TEXT>` and `<NO_LOG_TEXT>` for a phrase of a record that the unit writes. Lab 3.10, step 3, and Lab 3.12, step 2, say where to read it. A phrase has spaces, so the two commands put it in quotation marks (CLI Reference, Entering spaces in strings).

Addresses are those of Chapter 999. A step that names a GUI pane has no CLI command in Chapter 01.

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes. The **Evidence** lines take the settings from `show`. From the root prompt it lists the whole configuration, and inside a `config` shell it lists that shell, in both cases only what differs from the default (CLI Reference, `show`). So `show` leaves out a value that equals the default, also one that a lab sets. Where such a value is evidence, the **Evidence** line names `get`: in an edit shell, or with a path such as `get system global`, it lists every variable with its value.

## Validation and Troubleshooting

Before each lab, confirm the baseline: `get system status` on `faz-202` shows the release, `diagnose dvm device list` shows `fgt-202` as authorized, and `faz-202` answers a ping from `admin-201`. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A command is rejected | The option belongs to a later release than 7.6 | Type `set ?` in that context, use what the release offers, and record the difference |
| The RADIUS administrator cannot log on | `faz-202` is not a client of `radius-201a`, the secret differs, the server does not take RADIUS over TLS on TCP port 2083, the entry on `faz-202` names another port or no CA certificate, or the server asks for a client certificate that the unit does not have | Check the client entry, the secret, and the listener on `radius-201a`, and the protocol, the port, and the certificates under `config system admin radius` |
| No logs arrive from `fgt-202` | The device is not authorized, or it sends without encryption | Authorize it in Device Manager and check `diagnose dvm device list` |
| No syslog arrives from `admin-201` | The sender uses UDP or plain TCP, `faz-202` still takes syslog over TLS on port 514, its default, `faz-202` does not hold the CA certificate of `ca-201`, the certificate of the sender is not from `ca-201`, no trusted-client entry matches that certificate, or `admin-201` is not authorized as a log source | Send over TLS to port 6514 with the client certificate from Lab 999.1, set `syslog-over-tls-port 6514` under `config system log settings`, check that `config system certificate ca` holds the CA certificate of `ca-201`, compare the name in the client certificate with the entry under `config trusted-client`, and authorize `admin-201` in Device Manager. Steps 3, 5, and 7 of Lab 3.8 do this |
| No alert email arrives | `mail-202` is unreachable, the account or the STARTTLS setting is wrong, the alert names no mail entry, or the text of the alert entry is not in the record that the unit wrote | Check `config system mail`, `set smtp-name` and `set generic-text` under `config system alert-event`, the record itself, and the mail log on `mail-202` |
| You are locked out after a lockout or trusted-host test | The test hit your own account or address | Use the console of `faz-202`, or restore the baseline |

## Security and Best Practices

- Run every test inside the lab network, and never point a negative test at a production FortiAnalyzer.
- Generate fresh passwords for each run, and keep the secrets and keys that Lab 999.1 shared with the servers. Write every secret, key, and password as `<SECRET>` in the evidence, and delete the passwords you generated in the cleanup.
- Keep the console of `faz-202` open while you test lockout, trusted hosts, and FIPS-CC mode.
- Record the release and the build of `faz-202` with every result, because behavior differs between releases.
- Treat a negative test that fails to refuse as a finding, not as a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortianalyzer-feature-version-and-srg-map.md) and [Chapter 02](02-fortianalyzer-and-cisco-stig-crosswalk.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Central Log Server SRG V3R5, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiAnalyzer 8.0.0 CLI Reference* and the *FortiAnalyzer New Features Guides* for 7.0 to 8.0, which Chapter 01 used, and the *FortiAnalyzer Administration Guide* of your release for the GUI steps. The *FortiAnalyzer 7.6.9 CLI Reference* gives the 7.6 patch of the NTP key type and of the SAML signature options.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Why does a lockout lab need a throwaway account and an open console?
2. Which two settings together keep an administrator from reading logs outside their ADOM?
3. Why does a log source have to be authorized before the unit stores its logs?
4. Why is a forwarded record on `syslog-201a` better evidence of off-loading than the forwarding configuration?
5. Which two requirements can the lab unit not meet, and what is the compensating control for each?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. The `baseline-202` snapshot of `faz-202`, `fgt-202`, and `mail-202`. The hypervisor console of `faz-202`. A local test account, a RADIUS administrator, and an SSH client and a browser on `admin-201`. **Cost:** none beyond the Chapter 999 lab. A firmware image is needed only if you choose to run the upgrade in Lab 3.14.

### Lab 3.1 — Administrator access control: roles, ADOMs, individual accounts, trusted hosts, and services

**Goal.** Show that each administrator has an account of their own with a role and an ADOM, that management is reachable only from the admin network over HTTPS and SSH, and that unused modules are off.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000033-AU-001610` | I | Enforce approved authorizations (roles) for access to the log server and its data. | Equivalent requirement | Device registration and authorization; Administrative domains (ADOMs); Administrator profiles (role-based access); and 12 more |
| `SRG-APP-000148-AU-002270` | I | Uniquely identify and authenticate every user. | No Cisco STIG counterpart | Individual administrator accounts; RADIUS administrator authentication; TACACS+ administrator authentication; and 6 more |
| `SRG-APP-000815-AU-000260` | II | Authenticate users individually before access to shared accounts. | No Cisco STIG counterpart | Individual administrator accounts; SAML SSO wildcard admin user to match all users on IdP server |
| `SRG-APP-000516-AU-000410` | II | Analysis and viewing functions meet DoD trusted path and access rules. | No Cisco STIG counterpart | Trusted hosts for administrators; Interface administrative access; Local-in policies; and 2 more |
| `SRG-APP-000141-AU-000090` | II | Disable non-essential capabilities. | No Cisco STIG counterpart | Interface administrative access; High availability (HA); Disable unused analytics modules; and 87 more |

**Uses.** `faz-202`, `admin-201`, `radius-201a`, and `ca-201` for the second step. For the negative test, a lab host outside the admin network, for example `nms-201`.

**Configure.**

1. Enable ADOMs and create a read-only profile. Create the ADOM `lab-202` in the GUI, because Chapter 01 has no command for it.

   ```text
   config system global
       set adom-status enable
   end
   config system admin profile
       edit lab-readonly
           set log-viewer read
           set report-viewer read
           set system-setting none
   end
   ```

2. Point the unit at the RADIUS server, and give each person an account of their own with a profile and an ADOM. `set protocol tls` needs RADIUS over TLS on `radius-201a` (Lab 999.1, step 2). First install the CA certificate of `ca-201` with the commands of Lab 3.4, step 1: `ca-201` issued the certificate of `radius-201a`, and the baseline holds no CA certificate of `ca-201`. The server takes RADIUS over TLS on TCP port 2083, and the default of `set port` is 1812, so set the port. `set ca-cert` names the CA certificate. The CLI Reference has both under `admin radius`, and `set client-cert` too: if the listener asks the client for a certificate, give the unit one: generate a certificate request on the unit by the steps that the CLI Reference gives under `certificate local`, have `ca-201` sign it with client authentication among its key usages, install the signed certificate, and name it with `set client-cert`.

   ```text
   config system admin radius
       edit radius-201a
           set server 10.200.0.42
           set secret <SECRET>
           set protocol tls
           set port 2083
           set ca-cert lab-ca-201
           set message-authenticator require
   end
   config system admin user
       edit <LAB_ADMIN>
           set user_type radius
           set radius_server radius-201a
           set profileid lab-readonly
           set adom lab-202
   end
   ```

3. Limit where the administrator may connect from, and what reaches the management port.

   ```text
   config system admin user
       edit <LAB_ADMIN>
           set trusthost1 10.200.0.64 255.255.255.240
   end
   config system local-in-policy
       edit 1
           set intf <PORT>
           set src 10.200.0.64 255.255.255.240
           set dport 443
           set action accept
   end
   ```

4. Allow only HTTPS and SSH on the management port, and turn off the modules the lab does not use.

   ```text
   config system interface
       edit <PORT>
           set allowaccess https ssh
   end
   config system global
       set disable-module <MODULES>
   end
   ```

**Positive test.** From `admin-201`, `<LAB_ADMIN>` logs on to the GUI over HTTPS. The administrator sees only the ADOM `lab-202`, can read its logs and reports, and cannot open the system settings. Then try a logon of `<LAB_ADMIN>` over SSH, and record the result: the CLI Reference puts CLI access under the permission `system-setting`, which the profile sets to `none`, so the unit may refuse this logon. A logon of your own account over SSH shows that the port takes SSH.

**Negative test.** From `nms-201`, HTTPS and SSH to `faz-202` are refused, because the address is outside the trusted host. From `admin-201`, HTTP and Telnet are refused, because the port does not allow them. A logon with a name that has no account of its own is refused. `<LAB_ADMIN>` cannot change a system setting or see another ADOM.

**Evidence.** The profile, the CA certificate, the RADIUS entry with its port and the name of its CA certificate, the administrator account, the interface, and the local-in policy from `show`, the refused connections from `nms-201`, the event log lines for the allowed and the refused logons, and the result of the logon of `<LAB_ADMIN>` over SSH. The lab tests no SAML setting: Lab 3.15 tests SAML against an identity provider of the program (Chapter 999, P5), and records it as not tested without one.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4).

### Lab 3.2 — Logon protections: lockout, banner, and session timeout

**Goal.** Show that repeated failures lock an account, that the DoD notice is shown before logon, and that idle sessions end.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000065-AU-000240` | II | Limit logons to three consecutive failures in 15 minutes. | Equivalent requirement | Administrator lockout |
| `SRG-APP-000345-AU-000400` | II | Keep an account locked until an administrator releases it after three failures in 15 minutes. | No Cisco STIG counterpart | — |
| `SRG-APP-000068-AU-000035` | III | Show the DoD Notice and Consent Banner before logon. | Equivalent requirement | Pre-login banner |
| `SRG-APP-000295-AU-000190` | II | End user sessions after organization-defined conditions. | No Cisco STIG counterpart | Idle session timeout |

**Uses.** `faz-202` and `admin-201`. Use a local test account, so that a lockout does not block the RADIUS administrator.

**Configure.**

1. Lock an account after three failed logons. The SRG also asks that the account stay locked until an administrator releases it. `admin-lockout-duration` unlocks after a set time, so Chapter 01 says to set a long duration and to document the release procedure.

   ```text
   config system global
       set admin-lockout-threshold 3
       set admin-lockout-duration <SECONDS>
   end
   ```

2. Show the DoD Notice and Consent Banner before logon.

   The text is DISA's Standard Mandatory DoD Notice and Consent Banner, as the Cisco STIGs give it (CISC-ND-000160, NDM V3R7), word for word. Put it in place of the placeholder, inside the quotation marks:

   ```text
   You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

   By using this IS (which includes any device attached to this IS), you consent to the following conditions:

   -The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

   -At any time, the USG may inspect and seize data stored on this IS.

   -Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

   -This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

   -Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details.
   ```

   Whether the CLI takes this multi-line text inside the quotation marks was not tested on a unit; after setting it, log out and confirm that the whole text appears before logon.

   The text has spaces, so the command puts it in quotation marks (CLI Reference, Entering spaces in strings).

   ```text
   config system global
       set pre-login-banner enable
       set pre-login-banner-message "<DOD_BANNER>"
   end
   ```

3. End idle sessions.

   ```text
   config system admin setting
       set idle_timeout <MINUTES>
   end
   ```

**Positive test.** Open an SSH session and the GUI logon page from `admin-201`: the banner appears before the password prompt. Leave a session idle for the time you set: the unit ends it.

**Negative test.** Fail three logons for the test account: the fourth attempt, even with the right password, is refused. Read the lockout in the event log. The account stays refused for the duration you set. Record that the unit releases it by time and not by an administrator's action, which is the difference from `SRG-APP-000345-AU-000400` that Chapter 01 documents.

**Evidence.** The settings of steps 1 to 3 from `show system global` and `show system admin setting`, and from `get system global` the lockout threshold, because 3 is its default, the banner in the SSH client transcript and on the GUI logon page, the lockout lines of the event log with their times, the idle-timeout disconnect, and the written release procedure.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4).

### Lab 3.3 — Password policy: length, character classes, change distance, and lifetime

**Goal.** Show that the unit refuses passwords that are too short or too simple, and that the policy sets a lifetime of 180 days.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000164-AU-002480` | II | Require passwords of at least 15 characters. | Equivalent requirement | Password policy |
| `SRG-APP-000166-AU-002490` | III | Require at least one uppercase character in passwords. | Equivalent requirement | Password policy |
| `SRG-APP-000170-AU-002530` | III | Require at least eight changed characters when a password changes. | Equivalent requirement | Password policy |
| `SRG-APP-000174-AU-002570` | III | Limit password lifetime to 180 days. | No Cisco STIG counterpart | Password policy |

**Uses.** `faz-202` and `admin-201`, with a local test account.

**Configure.**

1. Turn on the password policy.

   ```text
   config system password-policy
       set status enable
       set minimum-length 15
       set must-contain upper-case-letter lower-case-letter number non-alphanumeric
       set change-4-characters enable
       set expire 180
   end
   ```

2. Note the limit that Chapter 01 documents. `change-4-characters` requires four changed characters, and `SRG-APP-000170-AU-002530` requires eight. Chapter 01 says to use remote authentication, so that the authentication server enforces the rule.

**Positive test.** Give the test account a password of 15 characters with an uppercase letter, a lowercase letter, a number, and a special character: the unit accepts it.

**Negative test.** Try a password of 14 characters, then one with no uppercase letter, then one that changes fewer than four characters of the old password: the unit refuses each. Then try one that changes four to seven characters: the unit accepts it, although the SRG asks for eight. Record that as the finding.

**Evidence.** The policy from `show`, and its `status` from `get`, because `enable` is the default, the refusal message for each bad password, the accepted password change that shows the finding, and the `expire 180` value. The lab cannot wait 180 days, so the lifetime is shown by the setting.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4).

### Lab 3.4 — Certificates and multifactor authentication: PKI administrators, trust anchors, and revocation

**Goal.** Show that an administrator logs on with a certificate of the lab PKI, that the unit trusts only the lab CA, and that it refuses a revoked certificate.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000149-AU-002280` | II | Use multifactor authentication for network access to privileged accounts. | Equivalent requirement | PKI (certificate) administrator authentication; Two-factor authentication (FortiToken Cloud) |
| `SRG-APP-000175-AU-002630` | I | Validate PKI certificates to a trust anchor, including revocation status. | No Cisco STIG counterpart | PKI (certificate) administrator authentication; CA certificates and CRLs |
| `SRG-APP-000391-AU-002290` | II | Accept the DoD CAC credential. | No Cisco STIG counterpart | PKI (certificate) administrator authentication |
| `SRG-APP-000427-AU-000040` | II | Trust only DoD PKI certificate authorities for protected sessions. | No Cisco STIG counterpart | PKI (certificate) administrator authentication |
| `SRG-APP-000910-AU-000390` | II | Keep only approved trust anchors in certificate stores. | Equivalent requirement | CA certificates and CRLs |

**Uses.** `faz-202`, `ca-201`, and `admin-201`. `ca-201` stands in for the DoD PKI, and a certificate file on `admin-201` stands in for the CAC.

**Configure.**

1. Install the CA certificate of `ca-201` and its certificate revocation list.

   ```text
   config system certificate ca
       edit lab-ca-201
           set ca <CERTIFICATE>
   end
   config system certificate crl
       edit lab-crl-201
           set http-url <CRL_URL>
   end
   ```

2. Create an administrator that logs on with a certificate, and ask every client for a certificate.

   ```text
   config system admin user
       edit <LAB_PKI_ADMIN>
           set user_type pki-auth
           set subject "<CERT_SUBJECT>"
           set ca lab-ca-201
   end
   config system global
       set clt-cert-req enable
   end
   ```

3. Read the list under `config system certificate ca` and keep only the trust anchors your organization approves. In the lab that is `lab-ca-201` and the certificates the unit ships with and needs.
4. Chapter 01 also lists FortiToken Cloud as a second factor (`set two-factor-auth ftc-ftm`). It needs a FortiToken Cloud subscription, which this lab does not have, so the lab proves the certificate logon only. On a CAC the PIN unlocks the private key, which makes the logon multifactor. The certificate file of the lab does not prove that part.

**Positive test.** From `admin-201`, open the GUI with the certificate of `<LAB_PKI_ADMIN>`: the logon succeeds, and the event log names the administrator.

**Negative test.** Connect with no certificate: the unit refuses the session. Connect with a certificate that another CA issued, for example a self-signed one: refused. Revoke the administrator's certificate on `ca-201`, publish the list, and wait until the unit has fetched it: the logon is refused.

**Evidence.** The CA, the revocation list, and the administrator from `show`, the event log lines for the successful and the refused logons, and the revocation list with the revoked serial number.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4). The certificate that the negative test revoked on `ca-201` stays revoked: issue a new one for the test administrator before you run this lab again.

### Lab 3.5 — The log server's own audit records: accounts, logons, and event types

**Goal.** Show that the unit records account creation and logons in its own event log, and that each record names the type of event.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000026-AU-000580` | II | Audit the creation of accounts on the log server. | Equivalent requirement | FortiAnalyzer event log (own audit records) |
| `SRG-APP-000095-AU-000680` | III | The log server's own audit records show what type of event occurred. | Equivalent requirement | FortiAnalyzer event log (own audit records); Event log easier to read; Generate system event log when daemon crashes; and 2 more |
| `SRG-APP-000503-AU-000280` | II | Audit successful and unsuccessful logons. | Equivalent requirement | FortiAnalyzer event log (own audit records) |

**Uses.** `faz-202` and `admin-201`.

**Configure.**

1. Turn on the local event log at the information level.

   ```text
   config system locallog disk setting
       set status enable
       set severity information
   end
   ```

**Positive test.** Create a local test account, log on with it, and log off. The event log has a record for the account creation and one each for the logon and the logoff. Each record names the type of event, the administrator, and the time. Fail one logon with a wrong password: the event log records the failed attempt too.

**Negative test.** Set the status of the local event log to `disable`, create a second test account, and confirm that no record is written. This shows that the records depend on the setting. Enable the log again.

**Evidence.** The event log records for the account creation, the successful logon, the failed logon, and the logoff, and the setting from `show`, with its `status` from `get`, because `enable` is the default.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4).

### Lab 3.6 — Cryptography and key protection: FIPS-CC mode, strong ciphers, and private data encryption

**Goal.** Show that management sessions use only strong protocols and ciphers, that stored keys are encrypted, and that the unit can run in FIPS-CC mode.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000514-AU-002890` | I | Use FIPS-validated cryptography for signatures, hashes, and encryption. | No Cisco STIG counterpart | HTTPS and SSH management encryption; FIPS-CC mode |
| `SRG-APP-000915-AU-000400` | II | Protect stored cryptographic keys. | No Cisco STIG counterpart | Private data encryption |

**Uses.** `faz-202` with its hypervisor console, and `admin-201`.

**Configure.**

1. Allow only TLS 1.2 and strong ciphers for management.

   ```text
   config system global
       set global-ssl-protocol tlsv1.2
       set ssl-low-encryption disable
       set enc-algorithm high
   end
   ```

2. Encrypt the private data the unit stores, such as keys and passwords. If the unit asks for an encryption key, generate one for the run and record it as `<SECRET>`.

   ```text
   config system global
       set private-data-encryption enable
   end
   ```

3. Enable FIPS-CC mode last, from the console, after you have taken a snapshot. Chapter 01 records that the mode can be enabled only there.

   ```text
   config system fips
       set status enable
   end
   ```

**Positive test.** From `admin-201`, an HTTPS session with TLS 1.2 and a strong cipher succeeds, and an SSH session with a current client succeeds. After step 3, the unit reports that FIPS-CC mode is enabled.

**Negative test.** From `admin-201`, try TLS 1.0 and TLS 1.1 against port 443, and then a low-strength cipher, for example with `openssl s_client`: the unit refuses each handshake. Try step 3 over SSH instead of the console: the unit does not offer the option.

**Evidence.** The settings from `show`, and from `get system global` the values of `global-ssl-protocol`, `ssl-low-encryption`, and `enc-algorithm`, which step 1 sets to their defaults, the transcripts of the accepted and the refused handshakes, and the status output that shows FIPS-CC mode.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4). After FIPS-CC mode this is required, not optional.

### Lab 3.7 — Time: authenticated NTP and receipt time stamps

**Goal.** Show that `faz-202` takes authenticated time from the lab's NTP servers, the same sources its log sources use, and that it stamps each record on receipt.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000920-AU-000410` | II | Synchronize system clocks within and between systems. | Equivalent requirement | NTP server; FortiAnalyzer supports NTPv4 with SHA-256 encryption |
| `SRG-APP-000086-AU-000030` | III | Keep log time stamps within one second, using the same NTP source as the devices. | Log-source counterpart only | Log receipt time stamps; NTP server; Time zone settings per ADOMs/Reports |
| `SRG-APP-000374-AU-000290` | III | Time-stamp records on receipt in a form that maps to UTC. | Equivalent requirement | Log receipt time stamps |

**Uses.** `faz-202`, `ntp-201a`, `ntp-201b`, and `fgt-202`.

**Configure.**

1. Use `ntp-201a` with authentication and a SHA-256 key. `set key-type` arrives in 7.6.7, and its default is `md5`, so set it (7.6.9 CLI Reference, `ntp`). The key of Lab 999.1, step 4 is ASCII, which matches `key-fmt ascii`, the default: that option also arrives in 7.6.7. A key in hex needs `set key-fmt hex`. The key has at most 63 characters.

   ```text
   config system ntp
       set status enable
       config ntpserver
           edit 1
               set server 10.200.0.47
               set authentication enable
               set key-type sha256
               set key-id <ID>
               set key <KEY>
           end
   end
   ```

2. Add `ntp-201b` (`10.200.0.48`) as server 2 in the same way.
3. Check that `fgt-202` takes its time from the same two servers.

**Positive test.** The time that `get system status` shows on `faz-202` is within one second of `ntp-201a`. A log from `fgt-202` arrives with a receipt time stamp that maps to UTC and is within one second of the time the device gave the record.

**Negative test.** Change the key on `faz-202` to a wrong value: the unit no longer takes time from that server. Record how the unit shows it. Then stop NTP on `fgt-202` and set its clock several minutes off: the device time and the receipt time of its next record differ, which is why both must use the same source. Put both settings back.

**Evidence.** The NTP settings from `show`, and the `status` from `get`, because `enable` is the default, the two time comparisons, one record with its device time and its receipt time, and the key type `sha256`.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` and `fgt-202` (Lab 999.4).

### Lab 3.8 — Receiving logs: authorized sources, TLS, TCP, source identity, and record attributes

**Goal.** Show that `faz-202` accepts logs only from authorized sources, only over TLS on TCP, and that it keeps the source and the fields of each record.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000086-AU-000020` | III | Aggregate log records from the devices and hosts in scope. | Log-source counterpart only | Log collection from Fortinet devices (OFTP); Syslog collection from third-party devices; Model device support for central logging; and 19 more |
| `SRG-APP-000516-AU-000330` | II | Keep the identity of the original source host in each record. | Log-source counterpart only | Log collection from Fortinet devices (OFTP); Device registration and authorization; Model device support for central logging; and 4 more |
| `SRG-APP-000516-AU-000340` | II | Use TCP to receive and transmit log records. | Log-source counterpart only | Log collection from Fortinet devices (OFTP); Syslog collection from third-party devices; Log forwarding to syslog, CEF, or another FortiAnalyzer |
| `SRG-APP-000439-AU-004310` | I | Protect the confidentiality and integrity of transmitted information, including logs. | No Cisco STIG counterpart | Log collection from Fortinet devices (OFTP); Syslog collection from third-party devices; Log forwarding to syslog, CEF, or another FortiAnalyzer; and 7 more |
| `SRG-APP-000089-AU-000400` | II | Keep the DoD-defined attributes of the records the devices send. | Log-source counterpart only | Support parsing and addition of third-party application logs to the SIEM DB; Support parsing and addition of third-party application logs to the SIEM DB in JSON format; FortiAnalyzer supports packet header information for FortiWeb traffic log; and 5 more |

**Uses.** `faz-202`, `fgt-202`, `admin-201` as the syslog source, and `ca-201`.

**Configure.**

1. Use TLS 1.2 and strong ciphers for the logs of Fortinet devices.

   ```text
   config system global
       set oftp-ssl-protocol tlsv1.2
       set enc-algorithm high
   end
   ```

2. Give an unknown device no service until an administrator authorizes it.

   ```text
   config system admin setting
       set unreg_dev_opt add_no_service
   end
   ```

3. Install the CA certificate of `ca-201` and its certificate revocation list, with the commands of Lab 3.4, step 1. Prerequisite P6 of Chapter 01 names both for the certificates of log sources. The baseline holds neither, because Lab 3.4 installs them and then restores the baseline.
4. On `ca-201`, issue one more client certificate for `admin-201`, with a name that the trusted-client entry of the next step does not match. The third negative test sends with it. The certificate of `<LAB_PKI_ADMIN>`, the test administrator of Lab 3.4, cannot serve for that test, because Lab 3.4 revokes it.
5. Take syslog only over TLS, and only from senders that the unit trusts by name. In `strict` mode the unit accepts a sender only when its certificate matches an entry under `config trusted-client`: a certificate, or a domain name that the certificate carries as its CN or SAN. `<SENDER_DOMAIN>` is the name in the client certificate that `ca-201` issued to `admin-201` in Lab 999.1. The CLI Reference gives the forms `xyz.example.com` and `*.example.com` for the name. `set tls-port 6514` applies the mode to the syslog port only. Its default, `both`, also covers port 514, which carries the logs of Fortinet devices.

   ```text
   config system log settings
       set syslog-over-tls-port 6514
       set unencrypted-logging-tcp disable
       set unencrypted-logging-udp disable
       config client-cert-auth
           set mode strict
           set tls-port 6514
           config trusted-client
               edit 1
                   set type domain
                   set domain <SENDER_DOMAIN>
               next
           end
       end
   end
   ```

6. Authorize `fgt-202` in the GUI under Device Manager, and check it with `diagnose dvm device list`.
7. From `admin-201`, send one syslog message over TLS to port 6514 with the client certificate from Lab 999.1. After step 2, the unit adds a sender that it does not know as an unregistered device and denies it service (CLI Reference, `unreg_dev_opt`). Authorize `admin-201` in the GUI under Device Manager, put it in the ADOM `lab-202`, and check it with `diagnose dvm device list`. Prerequisite P1 of Chapter 01 names syslog devices among the log sources that are authorized.
8. In the GUI under Log View, give the syslog source a log parser, so that the fields of its records are kept. Chapter 01 lists log parsers as 7.4.0 and later.

**Positive test.** Cause a log on `fgt-202`, for example with a logon: the record appears in Log View with `fgt-202` as its source. From `admin-201`, send a new syslog message over TLS to port 6514 with the client certificate from Lab 999.1, which the trusted-client entry names: the record is stored with `admin-201` as its source and with its fields parsed.

**Negative test.** From `admin-201`, send syslog over UDP port 514 and then over plain TCP: neither message is stored. Send over TLS with no certificate, then with a certificate of another CA, and then with the certificate from step 4, which `ca-201` issued and which is valid, but which no trusted-client entry matches: the unit refuses all three. The third refusal is what separates `strict` mode from `basic` mode, the default, which the CLI Reference describes as verifying the client certificate by a trusted CA. Point a device that is not authorized at `faz-202`: it is listed as unauthorized, and none of its logs is stored.

**Evidence.** The settings from `show`, with the CA certificate, the revocation list, and the trusted-client entry, and from `get system global` and `get system log settings` the values that the lab sets to their defaults (`oftp-ssl-protocol`, `enc-algorithm`, `unencrypted-logging-tcp`, and `unencrypted-logging-udp`), the output of `diagnose dvm device list`, one stored record of each source with its source and fields, and the refused attempts with their times.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` and `fgt-202` (Lab 999.4). The snapshot does not cover the hosts of Volume CCI: on `ca-201`, revoke the certificate of step 4, and delete it with its key from `admin-201`. Delete from `admin-201` also the certificate of another CA that the negative test used.

### Lab 3.9 — Protecting stored logs: integrity, reading, modification, deletion, and the analysis tools

**Goal.** Show that stored logs carry an integrity check, that only authorized roles can read them or reach the analysis tools, and that deleting a device does not delete its logs.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000080-AU-000010` | II | Protect received log data from alteration that would break attribution. | No Cisco STIG counterpart | Log file integrity (hash and authentication code); SAML assertions and SAML requests can be now signed to better support third-party IdPs |
| `SRG-APP-000118-AU-000100` | II | Protect stored log data from unauthorized reading. | No Cisco STIG counterpart | Administrative domains (ADOMs); Administrator profiles (role-based access); Data masking for administrators; and 3 more |
| `SRG-APP-000119-AU-000110` | II | Protect stored log data from unauthorized modification. | Equivalent requirement | Log file integrity (hash and authentication code); Administrator profiles (role-based access) |
| `SRG-APP-000120-AU-000120` | II | Protect stored log data from unauthorized deletion. | Equivalent requirement | Keep logs after a device is deleted; Administrator profiles (role-based access) |
| `SRG-APP-000121-AU-000130` | II | Protect the log analysis tools from unauthorized access. | No Cisco STIG counterpart | Administrator profiles (role-based access) |

**Uses.** `faz-202`, `fgt-202`, and `admin-201`.

**Configure.**

1. Record a checksum for each log file. Chapter 01 documents that the checksum is MD5-based, which is not a FIPS-approved hash, so enable it for tamper detection and record the finding.

   ```text
   config system global
       set log-checksum md5-auth
   end
   ```

2. Give the reviewers a profile that can read and cannot change, a second profile that reads with sensitive fields masked, and, for the negative test, a third profile with no log viewer and no report viewer. A new profile grants nothing until a setting grants it (CLI Reference, `admin profile`). Give each profile a local test account in the ADOM `lab-202`, because the baseline holds no account with these profiles, and the tests log on with them.

   ```text
   config system admin profile
       edit lab-readonly
           set log-viewer read
           set report-viewer read
           set system-setting none
   end
   config system admin profile
       edit lab-masked
           set log-viewer read
           set datamask enable
           set datamask-fields <FIELDS>
   end
   config system admin profile
       edit lab-nolog
           set log-viewer none
           set report-viewer none
   end
   config system admin user
       edit <LAB_READER>
           set password <PASSWORD>
           set profileid lab-readonly
           set adom lab-202
       next
       edit <LAB_MASKED>
           set password <PASSWORD>
           set profileid lab-masked
           set adom lab-202
       next
       edit <LAB_NOLOG>
           set password <PASSWORD>
           set profileid lab-nolog
           set adom lab-202
   end
   ```

3. Keep the logs of a device after the device is deleted.

   ```text
   config system log settings
       set keep-dev-logs enable
   end
   ```

**Positive test.** After the logs of `fgt-202` have rolled into a file, `execute log-integrity <DEVICE> <VDOM> <LOG_FILE>` reports that the file is intact. `<LAB_READER>`, with the profile `lab-readonly`, reads the logs and the reports. `<LAB_MASKED>`, with the profile `lab-masked`, sees the masked fields hidden.

**Negative test.** `<LAB_READER>` cannot delete logs and cannot change a log setting. `<LAB_NOLOG>`, whose profile does not grant the log viewer, cannot open Log View, FortiView, or the reports. Delete `fgt-202` from Device Manager: its logs remain. Add the device again. The unit gives an administrator no way to edit a stored log file, so note in the evidence that an altered file was not tested.

**Evidence.** The settings from `show`, the output of `execute log-integrity`, the refused actions of each profile, and the logs of `fgt-202` that remain after the device was deleted. The lab tests no SAML setting: Lab 3.15 tests SAML against an identity provider of the program (Chapter 999, P5), and records it as not tested without one.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` and `fgt-202` (Lab 999.4).

### Lab 3.10 — Retention and storage: data policy, automatic deletion, and the 75 percent alert

**Goal.** Show that only an appointed role sets what is kept and for how long, that old logs are deleted by policy, and that the unit warns when storage fills.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000090-AU-000070` | III | Only the ISSM, or roles the ISSM appoints, select which events are retained. | Log-source counterpart only | Data policy (log retention by ADOM) |
| `SRG-APP-000095-AU-000050` | III | Configure log retention by criticality, event type, or retention period. | No Cisco STIG counterpart | Data policy (log retention by ADOM); Automatic deletion of logs, reports, and archives; Time-base retention is configurable for the task monitor and event log |
| `SRG-APP-000359-AU-000120` | III | Alert the SA and ISSO when log storage reaches 75 percent. | No Cisco STIG counterpart | Per-ADOM disk quota; Per-device disk quota; Disk-full alerting; and 1 more |

**Uses.** `faz-202`, `fgt-202`, `mail-202`, and `admin-201`.

**Configure.**

1. In the GUI under System Settings, open the data policy of the ADOM `lab-202` and set the Analytics and the Archive retention to the periods your organization defines. For the test, give the ADOM a small disk quota. If the pane of your release offers the level at which the unit alerts, set it to 75 percent. If it does not, record the level the unit uses.
2. Delete old logs automatically.

   ```text
   config system auto-delete
       config log-auto-deletion
           set status enable
           set retention months
           set value <MONTHS>
       end
   end
   ```

3. Send an alert by email when the disk fills. `mail-202` requires an account (Lab 999.3, step 4), so the mail entry gives the account of `faz-202`, and the alert names the mail entry and the address that it sends from. The CLI Reference has `set user` and `set passwd` under `mail`, and `set from` and `set smtp-name` under `alert-event`. The requirement names the SA and the ISSO, and `set to` takes one address, so the alert has a destination for each. An alert entry reports a log message that matches it, by its level or by a text in it, and both criteria are off by default (CLI Reference, `alert-event`). So the entry names a text. The FortiAnalyzer 7.4 New Features Guide shows the record that the unit writes when an ADOM nears its quota, in the Application log of the unit under Log View: its description is `Disk quota warning`, and its message begins with `Disk usage for Adom`. Read the record of your release, and use a phrase of its message as `<DISK_ALERT_TEXT>`. One record with the text is enough, because `num-events` is 1 by default. The reference also says that `alert-event` left the GUI in release 5.0.3 and stays in the CLI for customers who configured it before, and it does not say whether the entry reads this record. If the unit writes the record and sends no email, record that as the result of the lab.

   ```text
   config system locallog setting
       set log-interval-disk-full <MINUTES>
   end
   config system mail
       edit mail-202
           set server 10.200.0.57
           set secure-option starttls
           set auth enable
           set user <MAIL_USER>
           set passwd <MAIL_PASSWORD>
   end
   config system alert-event
       edit lab-disk-alert
           set enable-generic-text enable
           set generic-text "<DISK_ALERT_TEXT>"
           config alert-destination
               edit 1
                   set type mail
                   set from <FAZ_EMAIL>
                   set to <SA_EMAIL>
                   set smtp-name mail-202
               next
               edit 2
                   set type mail
                   set from <FAZ_EMAIL>
                   set to <ISSO_EMAIL>
                   set smtp-name mail-202
               end
   end
   ```

4. For the negative test, make the profile `lab-readonly` and its local test account `<LAB_READER>` in the ADOM `lab-202`, with the commands of Lab 3.9, step 2. The baseline holds neither: Lab 3.1 and Lab 3.9 make the profile, and each restores the baseline at its end.

**Positive test.** Send logs from `fgt-202` until the ADOM passes 75 percent of its quota: the unit writes the disk quota record, and an alert email arrives in the mailbox of the SA and in the mailbox of the ISSO on `mail-202`. If you did not know `<DISK_ALERT_TEXT>` before, set it from that record now, and wait for the next record or pass the level again. The retention periods you set are shown in the data policy.

**Negative test.** Log on as `<LAB_READER>`, whose profile `lab-readonly` grants no system setting: the data policy cannot be opened or changed, so only the appointed role selects what is kept. While the ADOM is below the level, no alert is sent.

**Evidence.** The data policy, the `auto-delete`, `locallog`, `mail`, and `alert-event` settings from `show`, the disk quota record, the alert email in each of the two mailboxes with its time, the storage level at that time, and the refused change of the read-only administrator.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202`, `fgt-202`, and `mail-202` (Lab 999.4).

### Lab 3.11 — Off-loading and backup: log forwarding, weekly backup, and aggregation

**Goal.** Show that collected logs are forwarded in real time to a different system over TLS, that they are backed up to another system, and that a second log server aggregates to the first.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000358-AU-000100` | II | Off-load log records to a different system or media. | No Cisco STIG counterpart | Log backup to another system; Log forwarding to syslog, CEF, or another FortiAnalyzer; Sending FortiAnalyzer event logs to a syslog server; and 5 more |
| `SRG-APP-000515-AU-000110` | III | Off-load records in real time (interconnected systems) or weekly (standalone). | Equivalent requirement | Log forwarding to syslog, CEF, or another FortiAnalyzer; Log forwarding enhancement |
| `SRG-APP-000125-AU-000300` | III | Back up the log repository at least weekly to another system. | No Cisco STIG counterpart | Log backup to another system; New API to restore logs; Backup strategy and configuration setup added to the FortiAnalyzer setup wizard |
| `SRG-APP-000086-AU-000390` | II | Where several log servers exist, aggregate them to a central repository. | No Cisco STIG counterpart | Log aggregation (collector to analyzer); Log fetching between FortiAnalyzer units; New management extension - FortiSIEM Collector; and 12 more |

**Uses.** `faz-202`, `fgt-202`, `syslog-201a`, `ca-201` for the first step, and `files-201`. The aggregation step also needs `faz-202b`, which is optional.

**Configure.**

1. Forward the collected logs to `syslog-201a` in real time, over TCP with TLS. First install the CA certificate of `ca-201` with the commands of Lab 3.4, step 1: `ca-201` issued the certificate of `syslog-201a` (Lab 999.1, step 5), and the baseline holds no CA certificate of `ca-201`. The server takes TLS on TCP port 6514 (Volume CCI, Lab 999.2), and the default of `set server-port` is 514 (CLI Reference, `log-forward`), so set the port. The reference lists `set peer-cert-cn` under `log-forward` too, without a description. Under `syslog` it is the common name of the certificate of the server (Chapter 04, Lab 4.2). Set it to `<SYSLOG_CN>`, and record whether your release takes the line.

   ```text
   config system log-forward
       edit 1
           set mode forwarding
           set fwd-server-type syslog
           set server-addr 10.200.0.45
           set server-port 6514
           set fwd-reliable enable
           set fwd-secure enable
           set peer-cert-cn <SYSLOG_CN>
           set fwd-max-delay realtime
   end
   ```

2. Back up the logs of the device to `files-201`. The SRG asks for a backup at least weekly. Chapter 01 gives this command and no schedule for it, so run it weekly by procedure and keep the dated files as the record.

   ```text
   execute backup logs <DEVICE> sftp 10.200.0.51 <USER> <PASSWORD> <DIRECTORY>
   ```

3. If the lab has `faz-202b`, make it a collector that aggregates to `faz-202`. On `faz-202b`:

   ```text
   config system global
       set log-mode collector
   end
   config system log-forward
       edit 1
           set mode aggregation
           set server-addr 10.200.0.54
   end
   ```

   On `faz-202`:

   ```text
   config system log-forward-service
       set accept-aggregation enable
   end
   ```

   If the lab has one FortiAnalyzer, the requirement to aggregate several log servers does not apply to it. Record that, and skip this step.

**Positive test.** A log caused on `fgt-202` appears on `syslog-201a` within seconds, received over TLS on TCP. The backup files appear in the directory on `files-201`. With `faz-202b`, logs that it collected appear on `faz-202`.

**Negative test.** A capture on `syslog-201a` shows no log from `faz-202` over UDP or in clear text. Run the backup with a wrong password: it fails, the unit reports the failure, and the earlier backup files remain.

**Evidence.** The forwarding settings and the CA certificate from `show`, one record on `faz-202` and the same record on `syslog-201a` with both times, the capture of the negative test, the list of backup files on `files-201` with their dates, and the failed backup.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` and `fgt-202` (Lab 999.4), and delete the test backup files from `files-201`.

### Lab 3.12 — Alerting: silent devices, attacks on several devices, event severity, and incidents

**Goal.** Show that the unit alerts when a device stops sending logs, raises an event when the same activity is seen on several devices, gives the event the severity you define, and opens an incident for it.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000360-AU-000130` | III | Alert the SA and ISSO in real time on audit failures, such as devices that stop sending logs. | Equivalent requirement | No-logging detection for devices; Event handlers and alerts; Alert email (SMTP); and 5 more |
| `SRG-APP-000516-AU-000350` | II | Notify the SA and ISSO when an attack is seen on multiple devices. | Log-source counterpart only | Event handlers and alerts; Indicators of compromise (IOC); Event correlation across devices; and 25 more |
| `SRG-APP-000516-AU-000380` | II | Configure the defined severity of each event the devices send. | Log-source counterpart only | Event handlers and alerts; FortiClient event handler update; FortiDeceptor default handler; and 6 more |
| `SRG-APP-000516-AU-000360` | II | Create trouble tickets automatically for defined threats, within seconds. | No Cisco STIG counterpart | Incidents; Attach FortiMail connector actions to incidents; Assign events for alert triage; and 12 more |

**Uses.** `faz-202`, `fgt-202`, `admin-201` as the second log source, `ca-201` for the first step, and `mail-202`.

**Configure.**

1. Let `faz-202` take syslog from `admin-201`: carry out steps 2, 3, 5, 7, and 8 of Lab 3.8. The baseline cannot take it: it holds no CA certificate of `ca-201`, and it takes syslog over TLS on port 514, its default, while the sender of Lab 999.3 uses port 6514.
2. Detect a device that stops logging, and send the alert by email. The baseline holds no mail entry and no alert entry, because Lab 3.10 restores the baseline at its end. Make both as Lab 3.10, step 3 does: the mail entry with the account of `faz-202`, and an alert entry with a destination for the SA and one for the ISSO. The alert entry names a text here too. The sources of this volume do not show the record that the unit writes for a silent device, so let the threshold pass once, read the record in the event log, and use a phrase of its message as `<NO_LOG_TEXT>`. `log-interval-dev-no-logging` is the interval at which the unit logs that event (CLI Reference, `locallog setting`), so the next record follows after it.

   ```text
   config system locallog setting
       set no-log-detection-threshold <MINUTES>
       set log-interval-dev-no-logging <MINUTES>
   end
   config system mail
       edit mail-202
           set server 10.200.0.57
           set secure-option starttls
           set auth enable
           set user <MAIL_USER>
           set passwd <MAIL_PASSWORD>
   end
   config system alert-event
       edit lab-silent-alert
           set enable-generic-text enable
           set generic-text "<NO_LOG_TEXT>"
           config alert-destination
               edit 1
                   set type mail
                   set from <FAZ_EMAIL>
                   set to <SA_EMAIL>
                   set smtp-name mail-202
               next
               edit 2
                   set type mail
                   set from <FAZ_EMAIL>
                   set to <ISSO_EMAIL>
                   set smtp-name mail-202
               end
   end
   ```

3. In the GUI under Incidents & Events, create an event handler that matches a test event from more than one device. Give it the severity your organization defines for that event, and add an email notification to the SA and the ISSO. This handler does not send the alert about a silent device. The alert entry of step 2 does, and the CLI Reference does not say which records an alert entry reads (Lab 3.10, step 3). If the unit writes the record of the silent device and sends no email, record that as the result of the lab. If your release has an event handler for the unit's own event log, it is a second path for this alert: try it, and record which path sent the email.
4. In the same pane, open an incident for the event. If the handler of your release can create the incident itself, use that, and record the time between the event and the incident.
5. Chapter 01 also lists indicators of compromise for this requirement (`config system log ioc`). The service needs a license, which this lab does not have, so the lab leaves it out and records that.

**Positive test.** Stop the logs of `fgt-202` for longer than the threshold: the event log records that the device is silent. If you did not know `<NO_LOG_TEXT>` before, set it from that record, and keep the device silent. With the next record, an alert email arrives in the mailbox of the SA and in the mailbox of the ISSO on `mail-202`. Cause the test event on `fgt-202` and on `admin-201`: the handler raises one event with the severity you set, the email arrives, and an incident exists for it.

**Negative test.** While `fgt-202` logs normally, no alert about a silent device is sent. An event that does not match the handler raises nothing. Cause the test event on one device only, if your handler requires several: no event is raised.

**Evidence.** The `locallog`, `mail`, and `alert-event` settings from `show`, the handler, the record of the silent device, the alert emails about the silent device and about the event, in both mailboxes, with their times, the event with its severity, and the incident with its time.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202`, `fgt-202`, and `mail-202` (Lab 999.4).

### Lab 3.13 — Analysis and reporting: correlation, FortiView, Log View, audit reduction, and reports

**Goal.** Show that authorized users can correlate, search, reduce, and report on the records of several devices in one place.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000111-AU-000150` | III | Analyze log records across multiple devices for review by authorized users. | No Cisco STIG counterpart | FortiView; Event correlation across devices; SIEM correlation and analysis; and 3 more |
| `SRG-APP-000115-AU-000160` | III | Filter log records on demand for events of interest. | No Cisco STIG counterpart | Log View: search and filter; Manage subnets; Filter syntax enhancement; and 2 more |
| `SRG-APP-000516-AU-000370` | II | Aggregate events that show account actions on the devices in scope. | Log-source counterpart only | Event correlation across devices; Central UEBA table for custom reporting and widgets; New charts in the Asset Identity Center; and 6 more |
| `SRG-APP-000745-AU-000120` | II | Review and analyze audit records from many components centrally. | No Cisco STIG counterpart | FortiView; Data sources tuning; Asset and Identity Dashboards; and 19 more |
| `SRG-APP-000750-AU-000130` | II | Provide audit reduction for on-demand review. | No Cisco STIG counterpart | SQL database for analytics |
| `SRG-APP-000770-AU-000170` | II | Generate reports on demand. | No Cisco STIG counterpart | Reports and report templates; FortiDeceptor report; Central UEBA table for custom reporting and widgets; and 39 more |
| `SRG-APP-000775-AU-000180` | II | Generate reports for after-the-fact incident investigations. | No Cisco STIG counterpart | Reports and report templates; Incidents; IPS signature lookup; and 13 more |
| `SRG-APP-000790-AU-000210` | II | Process, sort, and search records by defined audit fields. | No Cisco STIG counterpart | Log View: search and filter; Filter syntax enhancement; Search by object names; and 3 more |

**Uses.** `faz-202` with the logs of `fgt-202` and `admin-201`, `ca-201` for the first step, and `admin-201` as the reviewer's workstation.

**Configure.**

1. Let `faz-202` take syslog from `admin-201`: carry out steps 2, 3, 5, 7, and 8 of Lab 3.8. The baseline cannot take it: it holds no CA certificate of `ca-201`, and it takes syslog over TLS on port 514, its default, while the sender of Lab 999.3 uses port 6514.
2. Use the local SQL database for analytics.

   ```text
   config system sql
       set status local
   end
   ```

3. The other steps are in the GUI, because Chapter 01 names a pane for them and no command:

   - **Log View:** filter the records by device, user, and time, and sort them by a field.
   - **FortiView:** open a view that shows the records of both log sources together.
   - **Incidents & Events, Handlers:** add a correlation rule that matches an account action, such as an administrator logon, on both log sources.
   - **Reports:** run a report on demand. The report for an incident comes in the positive test, because the baseline holds no incident, and the event for one comes only there.

4. For the negative test, make the profiles `lab-readonly` and `lab-nolog` with the commands of Lab 3.9, step 2, and two local test accounts: `<LAB_OTHER_ADOM>` with the profile `lab-readonly` in the ADOM `root`, and `<LAB_NOLOG>` with the profile `lab-nolog` in the ADOM `lab-202`. The baseline holds none of them.

**Positive test.** In Log View, a filter by device, user, and time returns the matching records, and a sort by a field orders them. FortiView shows both sources in one view. The correlation rule raises one event for the account action on both sources. A report runs on demand. Open an incident for that event, as step 4 of Lab 3.12 does for its event, and run a report for it: the report lists the records behind it.

**Negative test.** A filter for an event that did not happen returns nothing. `<LAB_OTHER_ADOM>`, an administrator of another ADOM, sees none of these records. `<LAB_NOLOG>`, whose profile does not grant the report viewer, cannot run a report.

**Evidence.** The `sql` setting from `show`, the filtered and sorted Log View, the FortiView view, the correlated event, and the two reports.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` and `fgt-202` (Lab 999.4).

### Lab 3.14 — Software: supported release, security updates, and signed firmware

**Goal.** Show that `faz-202` runs a release the vendor supports, that updates are installed within 30 days by a recorded procedure, and that the unit installs only a valid firmware image.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-001035-AU-000430` | I | Run a release the vendor supports. | Equivalent requirement | Firmware upgrade; Prevent FortiAnalyzers with an expired support contract from upgrading to a major or minor firmware release; FortiAnalyzer introduces OS firmware levels Feature(F) and Mature(M) |
| `SRG-APP-000456-AU-000270` | I | Install security-relevant updates within 30 days. | No Cisco STIG counterpart | Firmware upgrade; FortiAnalyzer HA graceful upgrade; Check for new MEA versions using CLI; and 4 more |
| `SRG-APP-000810-AU-000250` | II | Install only software and firmware with a verified, approved signature. | No Cisco STIG counterpart | Firmware upgrade |

**Uses.** `faz-202`, `files-201`, and `admin-201`.

**Configure.**

1. Record the release with `get system status`, and compare it with the vendor's list of supported releases. Check the support contract with `diagnose fmupdate dbcontract` and `diagnose license list`.
2. Keep a patch record: for each security update, the date the vendor released it and the date you installed it. The requirement is met by this record, not by a setting.
3. To install a release, take the snapshot and a configuration backup first. The last argument of the backup command is the password that protects the content of the file (CLI Reference, `backup`). Download the image from the vendor with your own account, put it on `files-201`, and load it.

   ```text
   execute backup all-settings sftp 10.200.0.51 <FILE> <USER> <PASSWORD> <ENCRYPTION_PASSWORD>
   execute restore image sftp <IMAGE_PATH> 10.200.0.51 <USER> <PASSWORD>
   ```

**Positive test.** The release of `faz-202` is on the vendor's list of supported releases, and the patch record shows each security update installed within 30 days. If you run step 3, the unit installs the vendor's image and starts on the new release.

**Negative test.** Change one byte of a copy of the image and try to load the copy: the unit refuses it. If the unit accepts an altered image, record that as a finding. A release that is no longer on the vendor's list is a finding, whatever the settings are.

**Evidence.** The output of `get system status` and of the two `diagnose` commands, the vendor's list with its date, the patch record, and the refused image.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4), unless the upgrade is meant to stay. In that case take a new baseline.

### Lab 3.15 — Gap: account inactivity, and SHA-2 signatures for SAML

**Goal.** Confirm that FortiAnalyzer has no setting that disables an account after 35 days of inactivity, apply the nearest compensating control, and record the disposition. Then set the SHA-2 signatures of SAML, which arrive in 7.6.8, and record how far the lab can test them.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000163-AU-002470` | II | Disable accounts after 35 days of inactivity. | No Cisco STIG counterpart | — |
| `SRG-APP-000610-AU-000050` | I | Use SHA-2 or stronger for digital signatures. | No Cisco STIG counterpart | SAML SSO supports SHA-256 and SHA-512 for both IdP and SP |

**Uses.** `faz-202`, `radius-201a`, `ca-201` for the second step and for `<SP_CERT>` in step 4, `admin-201`, and, for step 4 and the SAML tests, the SAML identity provider of the program (P5), if there is one.

**Configure.**

1. Confirm that no setting disables an inactive account. In the CLI, enter each of these contexts and type `set ?`, and search the output for an inactivity option. Keep the output. Under `config system admin user`, look at your own account, `<ADMIN>`, and leave with `abort`, which saves nothing: a name that the unit does not hold would make a new account (CLI Reference, `admin user`). The reference says that `abort` leaves the edit shell, and that every `config` is closed with `end`. So look at the prompt after `abort`: if it still shows the shell of `config system admin user`, type `end`. Nothing was set, so nothing is saved.

   ```text
   config system admin setting
       set ?
   end
   config system password-policy
       set ?
   end
   config system admin user
       edit <ADMIN>
           set ?
   abort
   ```

2. Apply the compensating control that Chapter 01 names: let the authentication server disable inactive accounts. Make every administrator a RADIUS account. The baseline holds no CA certificate of `ca-201`, no profile `lab-readonly`, and no RADIUS entry. So install the CA certificate with the commands of Lab 3.4, step 1, make the profile with the commands of Lab 3.1, step 1, and then use the commands of Lab 3.1, step 2, which make the RADIUS entry and the account `<LAB_ADMIN>`. Keep one local account for emergencies, and review it by a documented procedure.
3. Find the SAML signature options. From 7.6.8, `config system saml` has `signature-algorithm` and `digest-method` for the unit as service provider, and `idp-signature-algorithm` and `idp-digest-method` for the unit as identity provider. Their defaults are `rsa-sha256` and `sha256`. They act only on signed messages, and the unit as service provider neither asks for signed assertions nor signs its requests by default: `want-assertions-signed` and `auth-request-signed` are `disable` (7.6.9 CLI Reference, `saml`). Each option appears only in the role it serves: `role` only when `status` is `enable`, `signature-algorithm` and `digest-method` only when `role` is `SP`, and the two `idp-` options only when `role` is `IDP`. Type `set ?` in the context and keep the output. On the baseline, where SAML is off, it may list none of the four: record that. Then type `set status enable` and `set ?` again: `role` defaults to `SP`, so it lists `signature-algorithm` and `digest-method`. `abort` leaves the context without saving, so SAML stays off.

   ```text
   config system saml
       set ?
       set status enable
       set ?
   abort
   ```

4. If the program has a SAML identity provider (P5 of Chapter 01), make `<SP_CERT>` first: generate a certificate request on the unit by the steps that Lab 3.1, step 2 names (CLI Reference, `certificate local`), have `ca-201` or the CA of the identity provider sign it, install it, and give the identity provider its certificate, so that it can check the signed requests. Then enter the commands of P5. They set `status enable`, `role SP`, the address of the unit (`server-address`), from which the unit derives the ACS URL and the entity ID that the identity provider registers, the certificate with which the unit signs its requests (`cert`), and the settings of the identity provider. Make an account for the test administrator with the command of the Chapter 01 row *SAML SSO wildcard admin user to match all users on IdP server*: `config system admin user; edit <SSO_ADMIN>; set user_type sso; set wildcard disable; end`. Without the account, every SAML logon is refused, and the tests show nothing about signatures. Then add these settings, and type `set ?` again: it lists `signature-algorithm` and `digest-method`. The lab of this volume builds no identity provider (Chapter 999, P5).

   ```text
   config system saml
       set want-assertions-signed enable
       set auth-request-signed enable
       set signature-algorithm rsa-sha256
       set digest-method sha256
   end
   ```

5. Without an identity provider, apply the compensating control: leave SAML single sign-on off, and authenticate administrators with certificates (Lab 3.4) or RADIUS (Lab 3.1). The unit then makes and checks no SAML signature.

**Positive test.** The `set ?` output of the first three contexts shows no inactivity option. With `status enable` (step 3, and step 4 if it runs), `set ?` in `config system saml` lists `signature-algorithm` and `digest-method`. `<LAB_ADMIN>` logs on to the GUI. Disable that administrator on `radius-201a`: the next logon to `faz-202` is refused, which is how the inactivity rule is enforced. With an identity provider, `<SSO_ADMIN>` logs on through SAML with an assertion signed with RSA-SHA256, and the identity provider records a signed request with a SHA-256 signature.

**Negative test.** The unit never disables the local emergency account, however long it is idle. The lab cannot wait 35 days, so record this from the absence of the setting. With an identity provider, and after the positive test has shown that `<SSO_ADMIN>` logs on with a correctly signed assertion, so that a refusal shows the signature check and not a missing account, make it send an assertion without a signature: the unit refuses the logon. Then make it sign the assertion with RSA-SHA1, and record whether the unit refuses the logon: the CLI Reference has no option for the algorithm that the unit accepts on an assertion, so if it accepts the logon, the verification side of the requirement stays an open finding. Without an identity provider, the lab has no negative test for SAML: record that.

**Evidence.** The `set ?` output of the four contexts and of SAML on in step 3, the refused logon of the disabled RADIUS administrator, the review procedure for the local account, if SAML is used, the SAML settings and the account `<SSO_ADMIN>` from `show`, from `get system saml` the values of `signature-algorithm` and `digest-method`, which step 4 sets to their defaults, and the `set ?` output of step 4, and the two dispositions: an open finding with a compensating control for inactivity, and, for SAML signatures, met for the unit's requests by the settings of step 4, met for assertions only if the unit refused the SHA-1 assertion, or not applicable while SAML is off.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4), and enable the test administrator on `radius-201a` again.

## Lab Verification

Complete this sign-off once Labs 3.1 to 3.15 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and, where a lab says so, from the CLI Reference, and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiAnalyzer CLS Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FAZ-AU-000020 — SRG-APP-000033-AU-001610

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000033-AU-001610 |
| Rule ID | SV-FAZ-APP-000033-AU-001610r1 |
| STIG ID | FAZ-AU-000020 |
| SRG ID | SRG-APP-000033-AU-001610 |
| Severity | CAT I |
| Legacy IDs | SV-206447, V-206447 |
| Classification | Unclassified |

**Rule Title:** Enforce approved authorizations (roles) for access to the log server and its data.

**Discussion:**

To mitigate the risk of unauthorized access to sensitive information by entities that have been issued certificates by DoW-approved PKIs, all DoW systems (e.g., networks, web servers, and web portals) must be properly configured to incorporate access control methods that do not rely solely on the possession of a certificate for access. Successful authentication must not automatically give an entity access to an asset or security boundary. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization. Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset. Information systems use access control policies and enforcement mechanisms to implement this requirement.

Access control policies include identity-based policies, role-based policies, and attribute-based policies. Access enforcement mechanisms include access control lists, access control matrices, and cryptography. These policies and mechanisms must be employed by the application to control access between users (or processes acting on behalf of users) and objects (e.g., devices, files, records, processes, programs, and domains) in the information system.

This requirement also applies to Zero Trust initiatives.

This requirement is applicable to access control enforcement applications (e.g., authentication servers) and other applications that perform information and system access control functions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services).

**CCIs:**

**CCI-000213**: Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3
- NIST SP 800-53A :: AC-3.1
- NIST SP 800-53 Revision 4 :: AC-3
- NIST SP 800-53 Revision 5 :: AC-3

### FAZ-AU-000210 — SRG-APP-000148-AU-002270

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000148-AU-002270 |
| Rule ID | SV-FAZ-APP-000148-AU-002270r1 |
| STIG ID | FAZ-AU-000210 |
| SRG ID | SRG-APP-000148-AU-002270 |
| Severity | CAT I |
| Legacy IDs | SV-206460, V-206460 |
| Classification | Unclassified |

**Rule Title:** Uniquely identify and authenticate every user.

**Discussion:**

To assure accountability and prevent unauthenticated access, organizational users must be identified and authenticated to prevent potential misuse and compromise of the system.

Organizational users include organizational employees or individuals the organization deems to have equivalent status of employees (e.g., contractors). Organizational users (and any processes acting on behalf of users) must be uniquely identified and authenticated for all accesses.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services).

**CCIs:**

**CCI-000764**: Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2
- NIST SP 800-53A :: IA-2.1
- NIST SP 800-53 Revision 4 :: IA-2
- NIST SP 800-53 Revision 5 :: IA-2

### FAZ-AU-000560 — SRG-APP-000815-AU-000260

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000815-AU-000260 |
| Rule ID | SV-FAZ-APP-000815-AU-000260r1 |
| STIG ID | FAZ-AU-000560 |
| SRG ID | SRG-APP-000815-AU-000260 |
| Severity | CAT II |
| Legacy IDs | SV-263572, V-263572 |
| Classification | Unclassified |

**Rule Title:** Authenticate users individually before access to shared accounts.

**Discussion:**

Individual authentication prior to shared group authentication mitigates the risk of using group accounts or authenticators.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services).

**CCIs:**

**CCI-004045**: Require users to be individually authenticated before granting access to the shared accounts or resources.

- NIST SP 800-53 Revision 5 :: IA-2 (5)

### FAZ-AU-000480 — SRG-APP-000516-AU-000410

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000410 |
| Rule ID | SV-FAZ-APP-000516-AU-000410r1 |
| STIG ID | FAZ-AU-000480 |
| SRG ID | SRG-APP-000516-AU-000410 |
| Severity | CAT II |
| Legacy IDs | SV-206518, V-206518 |
| Classification | Unclassified |

**Rule Title:** Analysis and viewing functions meet DoD trusted path and access rules.

**Discussion:**

Analysis, viewing, and indexing functions, services, and applications, such as analysis tools and other vendor-provided applications, must be secured. Software used to perform additional functions, which resides on the server, must also be secured or could provide a vector for unauthorized access to the events repository.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000200 — SRG-APP-000141-AU-000090

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000141-AU-000090 |
| Rule ID | SV-FAZ-APP-000141-AU-000090r1 |
| STIG ID | FAZ-AU-000200 |
| SRG ID | SRG-APP-000141-AU-000090 |
| Severity | CAT II |
| Legacy IDs | SV-221920, V-221920 |
| Classification | Unclassified |

**Rule Title:** Disable non-essential capabilities.

**Discussion:**

It is detrimental for applications to provide, or install by default, functionality exceeding requirements or mission objectives. These unnecessary capabilities or services are often overlooked and therefore may remain unsecured. They increase the risk to the platform by providing additional attack vectors.

Applications are capable of providing a wide variety of functions and services. Some of the functions and services, provided by default, may not be necessary to support essential organizational operations (e.g., key missions, functions).

Examples of non-essential capabilities include, but are not limited to, advertising software or browser plug-ins not related to requirements or providing a wide array of functionality not required for every mission, but cannot be disabled.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.1](#lab-31--administrator-access-control-roles-adoms-individual-accounts-trusted-hosts-and-services).

**CCIs:**

**CCI-000381**: Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7
- NIST SP 800-53A :: CM-7.1 (ii)
- NIST SP 800-53 Revision 4 :: CM-7 a
- NIST SP 800-53 Revision 5 :: CM-7 a

### FAZ-AU-000030 — SRG-APP-000065-AU-000240

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000065-AU-000240 |
| Rule ID | SV-FAZ-APP-000065-AU-000240r1 |
| STIG ID | FAZ-AU-000030 |
| SRG ID | SRG-APP-000065-AU-000240 |
| Severity | CAT II |
| Legacy IDs | SV-221904, V-221904 |
| Classification | Unclassified |

**Rule Title:** Limit logons to three consecutive failures in 15 minutes.

**Discussion:**

By limiting the number of failed login attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute forcing, is reduced. Limits are imposed by locking the account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-000044**: Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a
- NIST SP 800-53A :: AC-7.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-7 a
- NIST SP 800-53 Revision 5 :: AC-7 a

### FAZ-AU-000300 — SRG-APP-000345-AU-000400

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000345-AU-000400 |
| Rule ID | SV-FAZ-APP-000345-AU-000400r1 |
| STIG ID | FAZ-AU-000300 |
| SRG ID | SRG-APP-000345-AU-000400 |
| Severity | CAT II |
| Legacy IDs | SV-221925, V-221925 |
| Classification | Unclassified |

**Rule Title:** Keep an account locked until an administrator releases it after three failures in 15 minutes.

**Discussion:**

By limiting the number of failed login attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute forcing, is reduced. Limits are imposed by locking the account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-002238**: Automatically lock the account or node for either an organization-defined time period, until the locked account or node is released by an administrator, or delays the next logon prompt according to the organization-defined delay algorithm when the maximum number of unsuccessful logon attempts is exceeded.

- NIST SP 800-53 Revision 4 :: AC-7 b
- NIST SP 800-53 Revision 5 :: AC-7 b

### FAZ-AU-000040 — SRG-APP-000068-AU-000035

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000068-AU-000035 |
| Rule ID | SV-FAZ-APP-000068-AU-000035r1 |
| STIG ID | FAZ-AU-000040 |
| SRG ID | SRG-APP-000068-AU-000035 |
| Severity | CAT III |
| Legacy IDs | SV-221905, V-221905 |
| Classification | Unclassified |

**Rule Title:** Show the DoD Notice and Consent Banner before logon.

**Discussion:**

Display of the DoW-approved use notification before granting access to the application ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users and are not required when such human interfaces do not exist.

The banner must be formatted in accordance with DTM-08-060. Use the following verbiage for applications that can accommodate banners of 1300 characters:

"You are accessing a U.S. Government (USG) Information System (IS) that is provided for USG-authorized use only.

By using this IS (which includes any device attached to this IS), you consent to the following conditions:

-The USG routinely intercepts and monitors communications on this IS for purposes including, but not limited to, penetration testing, COMSEC monitoring, network operations and defense, personnel misconduct (PM), law enforcement (LE), and counterintelligence (CI) investigations.

-At any time, the USG may inspect and seize data stored on this IS.

-Communications using, or data stored on, this IS are not private, are subject to routine monitoring, interception, and search, and may be disclosed or used for any USG-authorized purpose.

-This IS includes security measures (e.g., authentication and access controls) to protect USG interests--not for your personal benefit or privacy.

-Notwithstanding the above, using this IS does not constitute consent to PM, LE or CI investigative searching or monitoring of the content of privileged communications, or work product, related to personal representation or services by attorneys, psychotherapists, or clergy, and their assistants. Such communications and work product are private and confidential. See User Agreement for details."

Use the following verbiage for operating systems that have severe limitations on the number of characters that can be displayed in the banner:

"I've read & consent to terms in IS user agreem't."

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-000048**: Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a
- NIST SP 800-53A :: AC-8.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-8 a
- NIST SP 800-53 Revision 5 :: AC-8 a

### FAZ-AU-000290 — SRG-APP-000295-AU-000190

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000295-AU-000190 |
| Rule ID | SV-FAZ-APP-000295-AU-000190r1 |
| STIG ID | FAZ-AU-000290 |
| SRG ID | SRG-APP-000295-AU-000190 |
| Severity | CAT II |
| Legacy IDs | SV-221922, V-221922 |
| Classification | Unclassified |

**Rule Title:** End user sessions after organization-defined conditions.

**Discussion:**

Automatic session termination addresses the termination of user-initiated logical sessions in contrast to the termination of network connections that are associated with communications sessions (i.e., network disconnect). A logical session (for local, network, and remote access) is initiated whenever a user (or process acting on behalf of a user) accesses an organizational information system. Such user sessions can be terminated (and thus terminate user access) without terminating network sessions.

Session termination terminates all processes associated with a user's logical session except those processes that are specifically created by the user (i.e., session owner) to continue after the session is terminated.

Conditions or trigger events requiring automatic session termination can include, for example, organization-defined periods of user inactivity, targeted responses to certain types of incidents, and time-of-day restrictions on information system use.

This capability is typically reserved for specific application system functionality where the system owner, data owner, or organization requires additional assurance. Based upon requirements and events specified by the data or application owner, the application developer must incorporate logic into the application that will provide a control mechanism that disconnects users upon the defined event trigger. The methods for incorporating this requirement will be determined and specified on a case by case basis during the application design and development stages.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.2](#lab-32--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-002361**: Automatically terminate a user session after organization-defined conditions or trigger events requiring session disconnect.

- NIST SP 800-53 Revision 4 :: AC-12
- NIST SP 800-53 Revision 5 :: AC-12

### FAZ-AU-000240 — SRG-APP-000164-AU-002480

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000164-AU-002480 |
| Rule ID | SV-FAZ-APP-000164-AU-002480r1 |
| STIG ID | FAZ-AU-000240 |
| SRG ID | SRG-APP-000164-AU-002480 |
| Severity | CAT II |
| Legacy IDs | SV-206467, V-206467 |
| Classification | Unclassified |

**Rule Title:** Require passwords of at least 15 characters.

**Discussion:**

The shorter the password, the lower the number of possible combinations that need to be tested before the password is compromised.

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password. The shorter the password, the lower the number of possible combinations that need to be tested before the password is compromised.

Use of more characters in a password helps to exponentially increase the time and/or resources required to compromise the password.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FAZ-AU-000250 — SRG-APP-000166-AU-002490

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000166-AU-002490 |
| Rule ID | SV-FAZ-APP-000166-AU-002490r1 |
| STIG ID | FAZ-AU-000250 |
| SRG ID | SRG-APP-000166-AU-002490 |
| Severity | CAT III |
| Legacy IDs | SV-206469, V-206469 |
| Classification | Unclassified |

**Rule Title:** Require at least one uppercase character in passwords.

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password is, the greater the number of possible combinations that need to be tested before the password is compromised.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FAZ-AU-000260 — SRG-APP-000170-AU-002530

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000170-AU-002530 |
| Rule ID | SV-FAZ-APP-000170-AU-002530r1 |
| STIG ID | FAZ-AU-000260 |
| SRG ID | SRG-APP-000170-AU-002530 |
| Severity | CAT III |
| Legacy IDs | SV-206473, V-206473 |
| Classification | Unclassified |

**Rule Title:** Require at least eight changed characters when a password changes.

**Discussion:**

If the application allows the user to consecutively reuse extensive portions of passwords, this increases the chances of password compromise by increasing the window of opportunity for attempts at guessing and brute-force attacks.

The number of changed characters refers to the number of changes required with respect to the total number of positions in the current password. In other words, characters may be the same within the two passwords; however, the positions of the like characters must be different.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FAZ-AU-000270 — SRG-APP-000174-AU-002570

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000174-AU-002570 |
| Rule ID | SV-FAZ-APP-000174-AU-002570r1 |
| STIG ID | FAZ-AU-000270 |
| SRG ID | SRG-APP-000174-AU-002570 |
| Severity | CAT III |
| Legacy IDs | SV-206477, V-206477 |
| Classification | Unclassified |

**Rule Title:** Limit password lifetime to 180 days.

**Discussion:**

Any password, no matter how complex, can eventually be cracked. Therefore, passwords need to be changed at specific intervals.

One method of minimizing this risk is to use complex passwords and periodically change them. If the application does not limit the lifetime of passwords and force users to change their passwords, there is the risk that the system and/or application passwords could be compromised.

This requirement does not include emergency administration accounts that are meant for access to the application in case of failure. These accounts are not required to have maximum password lifetime restrictions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.3](#lab-33--password-policy-length-character-classes-change-distance-and-lifetime).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FAZ-AU-000220 — SRG-APP-000149-AU-002280

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000149-AU-002280 |
| Rule ID | SV-FAZ-APP-000149-AU-002280r1 |
| STIG ID | FAZ-AU-000220 |
| SRG ID | SRG-APP-000149-AU-002280 |
| Severity | CAT II |
| Legacy IDs | SV-206461, V-206461 |
| Classification | Unclassified |

**Rule Title:** Use multifactor authentication for network access to privileged accounts.

**Discussion:**

Without the use of multifactor authentication, the ease of access to privileged functions is greatly increased.

Multifactor authentication requires using two or more factors to achieve authentication.

Factors include:
(i) something a user knows (e.g., password/PIN);
(ii) something a user has (e.g., cryptographic identification device, token); or
(iii) something a user is (e.g., biometric).

A privileged account is defined as an information system account with authorizations of a privileged user.

Network access is defined as access to an information system by a user (or a process acting on behalf of a user) communicating through a network (e.g., local area network, wide area network, or the Internet).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation).

**CCIs:**

**CCI-000765**: Implement multifactor authentication for access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)
- NIST SP 800-53A :: IA-2 (1).1
- NIST SP 800-53 Revision 4 :: IA-2 (1)
- NIST SP 800-53 Revision 5 :: IA-2 (1)

### FAZ-AU-000280 — SRG-APP-000175-AU-002630

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000175-AU-002630 |
| Rule ID | SV-FAZ-APP-000175-AU-002630r1 |
| STIG ID | FAZ-AU-000280 |
| SRG ID | SRG-APP-000175-AU-002630 |
| Severity | CAT I |
| Legacy IDs | SV-206478, V-206478 |
| Classification | Unclassified |

**Rule Title:** Validate PKI certificates to a trust anchor, including revocation status.

**Discussion:**

Without path validation, an informed trust decision by the relying party cannot be made when presented with any certificate not already explicitly trusted.

A trust anchor is an authoritative entity represented via a public key and associated data. It is used in the context of public key infrastructures, X.509 digital certificates, and DNSSEC.

When there is a chain of trust, usually the top entity to be trusted becomes the trust anchor; it can be, for example, a Certification Authority (CA). A certification path starts with the subject certificate and proceeds through a number of intermediate certificates up to a trusted root certificate, typically issued by a trusted CA.

This requirement verifies that a certification path to an accepted trust anchor is used to for certificate validation and that the path includes status information. Path validation is necessary for a relying party to make an informed trust decision when presented with any certificate not already explicitly trusted. Status information for certification paths includes certificate revocation lists or online certificate status protocol responses. Validation of the certificate status information is out of scope for this requirement.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation).

**CCIs:**

**CCI-000185**: For public key-based authentication, validate certificates by constructing and verifying a certification path to an accepted trust anchor including checking certificate status information.

- NIST SP 800-53 :: IA-5 (2)
- NIST SP 800-53A :: IA-5 (2).1
- NIST SP 800-53 Revision 4 :: IA-5 (2) (a)
- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (1)

### FAZ-AU-000350 — SRG-APP-000391-AU-002290

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000391-AU-002290 |
| Rule ID | SV-FAZ-APP-000391-AU-002290r1 |
| STIG ID | FAZ-AU-000350 |
| SRG ID | SRG-APP-000391-AU-002290 |
| Severity | CAT II |
| Legacy IDs | SV-206506, V-206506 |
| Classification | Unclassified |

**Rule Title:** Accept the DoD CAC credential.

**Discussion:**

The use of Personal Identity Verification (PIV) credentials facilitates standardization and reduces the risk of unauthorized access.

DoW has mandated the use of the CAC to support identity management and personal authentication for systems covered under HSPD 12, as well as a primary component of layered protection for national security systems.

If the application cannot meet this requirement, the risk may be mitigated through use of an authentication server.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation).

**CCIs:**

**CCI-001953**: Accept Personal Identity Verification-compliant credentials.

- NIST SP 800-53 Revision 4 :: IA-2 (12)
- NIST SP 800-53 Revision 5 :: IA-2 (12)

### FAZ-AU-000360 — SRG-APP-000427-AU-000040

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000427-AU-000040 |
| Rule ID | SV-FAZ-APP-000427-AU-000040r1 |
| STIG ID | FAZ-AU-000360 |
| SRG ID | SRG-APP-000427-AU-000040 |
| Severity | CAT II |
| Legacy IDs | SV-221927, V-221927 |
| Classification | Unclassified |

**Rule Title:** Trust only DoD PKI certificate authorities for protected sessions.

**Discussion:**

Untrusted Certificate Authorities (CA) can issue certificates, but they may be issued by organizations or individuals that seek to compromise DoW systems or by organizations with insufficient security controls. If the CA used for verifying the certificate is not a DoW-approved CA, trust of this CA has not been established.

The DoW will only accept PKI certificates obtained from a DoW-approved internal or external certificate authority. Reliance on CAs for the establishment of secure sessions includes, for example, the use of TLS certificates.

This requirement focuses on communications protection for the application session rather than for the network packet.

This requirement applies to applications that utilize communications sessions. This includes, but is not limited to, web-based applications and Service-Oriented Architectures (SOA).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation).

**CCIs:**

**CCI-002470**: Only allow the use of organization-defined certificate authorities for verification of the establishment of protected sessions.

- NIST SP 800-53 Revision 4 :: SC-23 (5)
- NIST SP 800-53 Revision 5 :: SC-23 (5)

### FAZ-AU-000570 — SRG-APP-000910-AU-000390

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000910-AU-000390 |
| Rule ID | SV-FAZ-APP-000910-AU-000390r1 |
| STIG ID | FAZ-AU-000570 |
| SRG ID | SRG-APP-000910-AU-000390 |
| Severity | CAT II |
| Legacy IDs | SV-263582, V-263582 |
| Classification | Unclassified |

**Rule Title:** Keep only approved trust anchors in certificate stores.

**Discussion:**

Public key infrastructure (PKI) certificates are certificates with visibility external to organizational systems and certificates related to the internal operations of systems, such as application-specific time services. In cryptographic systems with a hierarchical structure, a trust anchor is an authoritative source (i.e., a certificate authority) for which trust is assumed and not derived. A root certificate for a PKI system is an example of a trust anchor. A trust store or certificate store maintains a list of trusted root certificates.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.4](#lab-34--certificates-and-multifactor-authentication-pki-administrators-trust-anchors-and-revocation).

**CCIs:**

**CCI-004909**: Include only approved trust anchors in trust stores or certificate stores managed by the organization.

- NIST SP 800-53 Revision 5 :: SC-17 b

### FAZ-AU-000010 — SRG-APP-000026-AU-000580

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000026-AU-000580 |
| Rule ID | SV-FAZ-APP-000026-AU-000580r1 |
| STIG ID | FAZ-AU-000010 |
| SRG ID | SRG-APP-000026-AU-000580 |
| Severity | CAT II |
| Legacy IDs | SV-221900, V-221900 |
| Classification | Unclassified |

**Rule Title:** Audit the creation of accounts on the log server.

**Discussion:**

Once an attacker establishes access to a system, the attacker often attempts to create a persistent method of re-establishing access. One way to accomplish this is for the attacker to simply create a new account. Auditing of account creation is one method for mitigating this risk. A comprehensive account management process will ensure an audit trail documents the creation of application user accounts and, as required, notifies administrators and/or application owners exists. Such a process greatly reduces the risk that accounts will be surreptitiously created and provides logging that can be used for forensic purposes.

To address access requirements, many application developers choose to integrate their applications with enterprise-level authentication/access/auditing mechanisms meeting or exceeding access control policy requirements. Such integration allows the application developer to off-load those access control functions and focus on core application features and functionality.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types).

**CCIs:**

**CCI-000018**: Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FAZ-AU-000120 — SRG-APP-000095-AU-000680

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000095-AU-000680 |
| Rule ID | SV-FAZ-APP-000095-AU-000680r1 |
| STIG ID | FAZ-AU-000120 |
| SRG ID | SRG-APP-000095-AU-000680 |
| Severity | CAT III |
| Legacy IDs | SV-221908, V-221908 |
| Classification | Unclassified |

**Rule Title:** The log server's own audit records show what type of event occurred.

**Discussion:**

Without establishing what type of event occurred, it would be difficult to establish, correlate, and investigate the events relating to an incident, or identify those responsible for one.

Audit record content that may be necessary to satisfy the requirement of this policy includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

Associating event types with detected events in the application and audit logs provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured application.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types).

**CCIs:**

**CCI-000130**: Ensure that audit records contain information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 a

### FAZ-AU-000390 — SRG-APP-000503-AU-000280

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000503-AU-000280 |
| Rule ID | SV-FAZ-APP-000503-AU-000280r1 |
| STIG ID | FAZ-AU-000390 |
| SRG ID | SRG-APP-000503-AU-000280 |
| Severity | CAT II |
| Legacy IDs | SV-221928, V-221928 |
| Classification | Unclassified |

**Rule Title:** Audit successful and unsuccessful logons.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident, or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.5](#lab-35--the-log-servers-own-audit-records-accounts-logons-and-event-types).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FAZ-AU-000400 — SRG-APP-000514-AU-002890

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000514-AU-002890 |
| Rule ID | SV-FAZ-APP-000514-AU-002890r1 |
| STIG ID | FAZ-AU-000400 |
| SRG ID | SRG-APP-000514-AU-002890 |
| Severity | CAT I |
| Legacy IDs | SV-206510, V-206510 |
| Classification | Unclassified |

**Rule Title:** Use FIPS-validated cryptography for signatures, hashes, and encryption.

**Discussion:**

FIPS 140-2/140-3 precludes the use of unvalidated cryptography for the cryptographic protection of sensitive or valuable data within Federal systems. Unvalidated cryptography is viewed by NIST as providing no protection to the information or data. In effect, the data would be considered unprotected plaintext. If the agency specifies that the information or data be cryptographically protected, then FIPS 140-2/140-3 is applicable. In essence, if cryptography is required, it must be validated. Cryptographic modules that have been approved for classified use may be used in lieu of modules that have been validated against the FIPS 140-2/140-3 standard.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.6](#lab-36--cryptography-and-key-protection-fips-cc-mode-strong-ciphers-and-private-data-encryption). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.6](#lab-36--cryptography-and-key-protection-fips-cc-mode-strong-ciphers-and-private-data-encryption).

**CCIs:**

**CCI-002450**: Implement organization-defined types of cryptography for each specified cryptography use.

- NIST SP 800-53 Revision 4 :: SC-13
- NIST SP 800-53 Revision 5 :: SC-13 b

### FAZ-AU-000580 — SRG-APP-000915-AU-000400

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000915-AU-000400 |
| Rule ID | SV-FAZ-APP-000915-AU-000400r1 |
| STIG ID | FAZ-AU-000580 |
| SRG ID | SRG-APP-000915-AU-000400 |
| Severity | CAT II |
| Legacy IDs | SV-263583, V-263583 |
| Classification | Unclassified |

**Rule Title:** Protect stored cryptographic keys.

**Discussion:**

A Trusted Platform Module (TPM) is an example of a hardware-protected data store that can be used to protect cryptographic keys.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.6](#lab-36--cryptography-and-key-protection-fips-cc-mode-strong-ciphers-and-private-data-encryption). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.6](#lab-36--cryptography-and-key-protection-fips-cc-mode-strong-ciphers-and-private-data-encryption).

**CCIs:**

**CCI-004910**: Provide protected storage for cryptographic keys with organization-defined safeguards and/or hardware protected key store.

- NIST SP 800-53 Revision 5 :: SC-28 (3)

### FAZ-AU-000590 — SRG-APP-000920-AU-000410

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000920-AU-000410 |
| Rule ID | SV-FAZ-APP-000920-AU-000410r1 |
| STIG ID | FAZ-AU-000590 |
| SRG ID | SRG-APP-000920-AU-000410 |
| Severity | CAT II |
| Legacy IDs | SV-263584, V-263584 |
| Classification | Unclassified |

**Rule Title:** Synchronize system clocks within and between systems.

**Discussion:**

Time synchronization of system clocks is essential for the correct execution of many system services, including identification and authentication processes that involve certificates and time-of-day restrictions as part of access control. Denial of service or failure to deny expired credentials may result without properly synchronized clocks within and between systems and system components. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC. The granularity of time measurements refers to the degree of synchronization between system clocks and reference clocks, such as clocks synchronizing within hundreds of milliseconds or tens of milliseconds. Organizations may define different time granularities for system components. Time service can be critical to other security capabilities such as access control and identification and authentication depending on the nature of the mechanisms used to support the capabilities.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps).

**CCIs:**

**CCI-004922**: Synchronize system clocks within and between systems or system components.

- NIST SP 800-53 Revision 5 :: SC-45

### FAZ-AU-000070 — SRG-APP-000086-AU-000030

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000086-AU-000030 |
| Rule ID | SV-FAZ-APP-000086-AU-000030r1 |
| STIG ID | FAZ-AU-000070 |
| SRG ID | SRG-APP-000086-AU-000030 |
| Severity | CAT III |
| Legacy IDs | SV-206450, V-206450 |
| Classification | Unclassified |

**Rule Title:** Keep log time stamps within one second, using the same NTP source as the devices.

**Discussion:**

If the application is not configured to collate records based on the time when the events occurred, the ability to perform forensic analysis and investigations across multiple components is significantly degraded. If the SIEM or other Central Log Server is out of sync with the host and devices for which it stores event logs, this may impact the accuracy of the records stored.

Log records are time correlated if the time stamps in the individual log records can be reliably related to the time stamps in other log records to achieve a time ordering of the records within an organization-defined level of tolerance.

This requirement applies only to applications that compile system-wide log records for multiple systems or system components.

Note: The actual configuration and security requirements for NTP is handled in the host OS or NDM STIGs that are also required as part of a Central Log Server review.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps).

**CCIs:**

**CCI-000174**: Compile audit records from organization-defined information system components into a system-wide (logical or physical) audit trail that is time-correlated to within an organization-defined level of tolerance for relationship between time stamps of individual records in the audit trail.

- NIST SP 800-53 :: AU-12 (1)
- NIST SP 800-53A :: AU-12 (1).1 (iii and v)
- NIST SP 800-53 Revision 4 :: AU-12 (1)
- NIST SP 800-53 Revision 5 :: AU-12 (1)

### FAZ-AU-000340 — SRG-APP-000374-AU-000290

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000374-AU-000290 |
| Rule ID | SV-FAZ-APP-000374-AU-000290r1 |
| STIG ID | FAZ-AU-000340 |
| SRG ID | SRG-APP-000374-AU-000290 |
| Severity | CAT III |
| Legacy IDs | SV-206504, V-206504 |
| Classification | Unclassified |

**Rule Title:** Time-stamp records on receipt in a form that maps to UTC.

**Discussion:**

If time stamps are not consistently applied and there is no common time reference, it is difficult to perform forensic analysis.

Time stamps generated by the application include date and time. Time is commonly expressed in UTC, a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.7](#lab-37--time-authenticated-ntp-and-receipt-time-stamps).

**CCIs:**

**CCI-001890**: Record time stamps for audit records that use Coordinated Universal Time, have a fixed local time offset from Coordinated Universal Time, or that include the local time offset as part of the time stamp.

- NIST SP 800-53 Revision 4 :: AU-8 b
- NIST SP 800-53 Revision 5 :: AU-8 b

### FAZ-AU-000060 — SRG-APP-000086-AU-000020

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000086-AU-000020 |
| Rule ID | SV-FAZ-APP-000086-AU-000020r1 |
| STIG ID | FAZ-AU-000060 |
| SRG ID | SRG-APP-000086-AU-000020 |
| Severity | CAT III |
| Legacy IDs | SV-206449, V-206449 |
| Classification | Unclassified |

**Rule Title:** Aggregate log records from the devices and hosts in scope.

**Discussion:**

If the application is not configured to collate records based on the time when the events occurred, the ability to perform forensic analysis and investigations across multiple components is significantly degraded. Centralized log aggregation must also include logs from databases and servers (e.g., Windows) that do not natively send logs using the syslog protocol.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes).

**CCIs:**

**CCI-000174**: Compile audit records from organization-defined information system components into a system-wide (logical or physical) audit trail that is time-correlated to within an organization-defined level of tolerance for relationship between time stamps of individual records in the audit trail.

- NIST SP 800-53 :: AU-12 (1)
- NIST SP 800-53A :: AU-12 (1).1 (iii and v)
- NIST SP 800-53 Revision 4 :: AU-12 (1)
- NIST SP 800-53 Revision 5 :: AU-12 (1)

### FAZ-AU-000420 — SRG-APP-000516-AU-000330

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000330 |
| Rule ID | SV-FAZ-APP-000516-AU-000330r1 |
| STIG ID | FAZ-AU-000420 |
| SRG ID | SRG-APP-000516-AU-000330 |
| Severity | CAT II |
| Legacy IDs | SV-206512, V-206512 |
| Classification | Unclassified |

**Rule Title:** Keep the identity of the original source host in each record.

**Discussion:**

In this case the information producer is the device based on IP address or some other identifier of the device producing the information. The source of the record must be bound to the record using cryptographic means.

Some events servers allow the administrator to retain only portions of the record sent by devices and hosts.

This requirement applies to log aggregation servers with the role of fulfilling the DoW requirement for a central log repository. The syslog, SIEM, or other event servers must retain this information with each log record to support incident investigations.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000430 — SRG-APP-000516-AU-000340

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000340 |
| Rule ID | SV-FAZ-APP-000516-AU-000340r1 |
| STIG ID | FAZ-AU-000430 |
| SRG ID | SRG-APP-000516-AU-000340 |
| Severity | CAT II |
| Legacy IDs | SV-206513, V-206513 |
| Classification | Unclassified |

**Rule Title:** Use TCP to receive and transmit log records.

**Discussion:**

If the default UDP protocol is used for communication between the hosts and devices to the Central Log Server, then log records that do not reach the log server are not detected as a data loss. The use of TCP to transport log records to the log servers improves delivery reliability, adds data integrity, and gives the option to encrypt the traffic if the log server communication is not protected using a management network (preferred) or VPN based on mission requirements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000370 — SRG-APP-000439-AU-004310

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000439-AU-004310 |
| Rule ID | SV-FAZ-APP-000439-AU-004310r1 |
| STIG ID | FAZ-AU-000370 |
| SRG ID | SRG-APP-000439-AU-004310 |
| Severity | CAT I |
| Legacy IDs | SV-206509, V-206509 |
| Classification | Unclassified |

**Rule Title:** Protect the confidentiality and integrity of transmitted information, including logs.

**Discussion:**

Without protection of the transmitted information, confidentiality and integrity may be compromised as unprotected communications can be intercepted and read or altered.

This requirement applies only to applications that are either distributed or can allow access to data nonlocally, for example, forwarding to SIEM systems. When transmitting data, applications need to leverage transmission protection mechanisms, such as TLS, SSL VPNs, or IPSEC.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes).

**CCIs:**

**CCI-002418**: Protect the confidentiality and/or integrity of transmitted information.

- NIST SP 800-53 Revision 4 :: SC-8
- NIST SP 800-53 Revision 5 :: SC-8

### FAZ-AU-000090 — SRG-APP-000089-AU-000400

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000089-AU-000400 |
| Rule ID | SV-FAZ-APP-000089-AU-000400r1 |
| STIG ID | FAZ-AU-000090 |
| SRG ID | SRG-APP-000089-AU-000400 |
| Severity | CAT II |
| Legacy IDs | SV-206453, V-206453 |
| Classification | Unclassified |

**Rule Title:** Keep the DoD-defined attributes of the records the devices send.

**Discussion:**

Log records can be generated from various components within the application (e.g., process, module). Certain specific application functionalities may be audited as well. The list of audited events is the set of events for which audits are to be generated. This set of events is typically a subset of the list of all events for which the system is capable of generating log records.

DoW has defined a list of information or attributes that must be included in the log record, including date, time, source, destination, module, severity level (category of information), etc. Other log record content that may be necessary to satisfy the requirement of this policy includes, for example, time stamps, source and destination addresses, user/process identifiers, event descriptions, success/fail indications, filenames involved, and access control or flow control rules invoked.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.8](#lab-38--receiving-logs-authorized-sources-tls-tcp-source-identity-and-record-attributes).

**CCIs:**

**CCI-000169**: Provide audit record generation capability for the event types the system is capable of auditing as defined in AU-2 a on organization-defined information system components.

- NIST SP 800-53 :: AU-12 a
- NIST SP 800-53A :: AU-12.1 (ii)
- NIST SP 800-53 Revision 4 :: AU-12 a
- NIST SP 800-53 Revision 5 :: AU-12 a

### FAZ-AU-000050 — SRG-APP-000080-AU-000010

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000080-AU-000010 |
| Rule ID | SV-FAZ-APP-000080-AU-000010r1 |
| STIG ID | FAZ-AU-000050 |
| SRG ID | SRG-APP-000080-AU-000010 |
| Severity | CAT II |
| Legacy IDs | SV-206448, V-206448 |
| Classification | Unclassified |

**Rule Title:** Protect received log data from alteration that would break attribution.

**Discussion:**

Without non-repudiation, it is impossible to positively attribute an action to an individual (or process acting on behalf of an individual).

The records stored by the Central Log Server must be protected against such alteration as removing the identifier. A hash is one way of performing this function. The server must not allow the removal of identifiers or date/time, or it must severely restrict the ability to do so. Additionally, the log administrator access and activity with the user account information.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools).

**CCIs:**

**CCI-000166**: Provide irrefutable evidence that an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by non-repudiation.

- NIST SP 800-53 :: AU-10
- NIST SP 800-53A :: AU-10.1
- NIST SP 800-53 Revision 4 :: AU-10
- NIST SP 800-53 Revision 5 :: AU-10

### FAZ-AU-000150 — SRG-APP-000118-AU-000100

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000118-AU-000100 |
| Rule ID | SV-FAZ-APP-000118-AU-000100r1 |
| STIG ID | FAZ-AU-000150 |
| SRG ID | SRG-APP-000118-AU-000100 |
| Severity | CAT II |
| Legacy IDs | SV-221914, V-221914 |
| Classification | Unclassified |

**Rule Title:** Protect stored log data from unauthorized reading.

**Discussion:**

If audit data were to become compromised, then competent forensic analysis and discovery of the true source of potentially malicious system activity is difficult if not impossible to achieve. In addition, access to audit records provides information an attacker could potentially use to his or her advantage.

To ensure the veracity of audit data, the information system and/or the application must protect audit information from any and all unauthorized access. This includes read, write, and copy access.

This requirement can be achieved through multiple methods which will depend upon system architecture and design. Commonly employed methods for protecting audit information include least privilege permissions as well as restricting the location and number of log file repositories.

Additionally, applications with user interfaces to audit records should not allow for the unfettered manipulation of or access to those records via the application. If the application provides access to the audit data, the application becomes accountable for ensuring audit information is protected from unauthorized access.

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools).

**CCIs:**

**CCI-000162**: Protect audit information from unauthorized access.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FAZ-AU-000160 — SRG-APP-000119-AU-000110

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000119-AU-000110 |
| Rule ID | SV-FAZ-APP-000119-AU-000110r1 |
| STIG ID | FAZ-AU-000160 |
| SRG ID | SRG-APP-000119-AU-000110 |
| Severity | CAT II |
| Legacy IDs | SV-221915, V-221915 |
| Classification | Unclassified |

**Rule Title:** Protect stored log data from unauthorized modification.

**Discussion:**

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the information system and/or the application must protect audit information from unauthorized modification.

This requirement can be achieved through multiple methods, which will depend upon system architecture and design. Some commonly employed methods include ensuring log files receive the proper file system permissions, and limiting log data locations.

Applications providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights that the user enjoys in order to make access decisions regarding the modification of audit data.

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools).

**CCIs:**

**CCI-000163**: Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FAZ-AU-000170 — SRG-APP-000120-AU-000120

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000120-AU-000120 |
| Rule ID | SV-FAZ-APP-000120-AU-000120r1 |
| STIG ID | FAZ-AU-000170 |
| SRG ID | SRG-APP-000120-AU-000120 |
| Severity | CAT II |
| Legacy IDs | SV-221916, V-221916 |
| Classification | Unclassified |

**Rule Title:** Protect stored log data from unauthorized deletion.

**Discussion:**

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the information system and/or the application must protect audit information from unauthorized deletion. This requirement can be achieved through multiple methods, which will depend upon system architecture and design.

Some commonly employed methods include: ensuring log files receive the proper file system permissions utilizing file system protections, restricting access, and backing up log data to ensure log data is retained.

Applications providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights the user enjoys in order make access decisions regarding the deletion of audit data.

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity. Audit information may include data from other applications or be included with the audit application itself.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools).

**CCIs:**

**CCI-000164**: Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FAZ-AU-000180 — SRG-APP-000121-AU-000130

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000121-AU-000130 |
| Rule ID | SV-FAZ-APP-000121-AU-000130r1 |
| STIG ID | FAZ-AU-000180 |
| SRG ID | SRG-APP-000121-AU-000130 |
| Severity | CAT II |
| Legacy IDs | SV-221917, V-221917 |
| Classification | Unclassified |

**Rule Title:** Protect the log analysis tools from unauthorized access.

**Discussion:**

Protecting audit data also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit data.

Applications providing tools to interface with audit data will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user enjoys in order make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.9](#lab-39--protecting-stored-logs-integrity-reading-modification-deletion-and-the-analysis-tools).

**CCIs:**

**CCI-001493**: Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FAZ-AU-000100 — SRG-APP-000090-AU-000070

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000090-AU-000070 |
| Rule ID | SV-FAZ-APP-000090-AU-000070r1 |
| STIG ID | FAZ-AU-000100 |
| SRG ID | SRG-APP-000090-AU-000070 |
| Severity | CAT III |
| Legacy IDs | SV-206454, V-206454 |
| Classification | Unclassified |

**Rule Title:** Only the ISSM, or roles the ISSM appoints, select which events are retained.

**Discussion:**

Without restricting which roles and individuals can select which events are audited, unauthorized personnel may be able to prevent the auditing of critical events. Misconfigured audits may degrade the system's performance by overwhelming the audit log. Misconfigured audits may also make it more difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

The list of audited events is the set of events for which audits are to be generated. This set of events is typically a subset of the list of all events for which the system is capable of generating log records.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert).

**CCIs:**

**CCI-000171**: Allow organization-defined personnel or roles to select the event types that are to be logged by specific components of the system.

- NIST SP 800-53 :: AU-12 b
- NIST SP 800-53A :: AU-12.1 (iii)
- NIST SP 800-53 Revision 4 :: AU-12 b
- NIST SP 800-53 Revision 5 :: AU-12 b

### FAZ-AU-000110 — SRG-APP-000095-AU-000050

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000095-AU-000050 |
| Rule ID | SV-FAZ-APP-000095-AU-000050r1 |
| STIG ID | FAZ-AU-000110 |
| SRG ID | SRG-APP-000095-AU-000050 |
| Severity | CAT III |
| Legacy IDs | SV-241819, V-241819 |
| Classification | Unclassified |

**Rule Title:** Configure log retention by criticality, event type, or retention period.

**Discussion:**

If authorized individuals do not have the ability to modify auditing parameters in response to a changing threat environment, the organization may not be able to respond effectively and important forensic information may be lost.

The organization must define and document log retention requirements for each device and host and then configure the Central Log Sever to comply with the required retention period.

This requirement enables organizations to extend or limit auditing as necessary to meet organizational requirements. Auditing that is limited to conserve information system resources may be extended to address certain threat situations. In addition, auditing may be limited to a specific set of events to facilitate audit reduction, analysis, and reporting. Organizations can establish time thresholds in which audit actions are changed; for example, in near real time, within minutes, or within hours.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert).

**CCIs:**

**CCI-001914**: Provide the capability for organization-defined individuals or roles to change the logging to be performed on organization-defined system components based on organization-defined selectable event criteria within organization-defined time thresholds.

- NIST SP 800-53 Revision 4 :: AU-12 (3)
- NIST SP 800-53 Revision 5 :: AU-12 (3)

**CCI-000130**: Ensure that audit records contain information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 a

### FAZ-AU-000320 — SRG-APP-000359-AU-000120

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000359-AU-000120 |
| Rule ID | SV-FAZ-APP-000359-AU-000120r1 |
| STIG ID | FAZ-AU-000320 |
| SRG ID | SRG-APP-000359-AU-000120 |
| Severity | CAT III |
| Legacy IDs | SV-206492, V-206492 |
| Classification | Unclassified |

**Rule Title:** Alert the SA and ISSO when log storage reaches 75 percent.

**Discussion:**

If security personnel are not notified immediately upon storage volume utilization reaching 75 percent, they are unable to plan for storage capacity expansion.

Although this may be part of the operating system function, for the enterprise events management system, this is most often a function managed through the application since it is a critical function and requires the use of a large amount of external storage.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.10](#lab-310--retention-and-storage-data-policy-automatic-deletion-and-the-75-percent-alert).

**CCIs:**

**CCI-001855**: Provide a warning to organization-defined personnel, roles, and/or locations within an organization-defined time period when allocated audit log storage volume reaches an organization-defined percentage of repository maximum audit log storage capacity.

- NIST SP 800-53 Revision 4 :: AU-5 (1)
- NIST SP 800-53 Revision 5 :: AU-5 (1)

### FAZ-AU-000310 — SRG-APP-000358-AU-000100

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000358-AU-000100 |
| Rule ID | SV-FAZ-APP-000358-AU-000100r1 |
| STIG ID | FAZ-AU-000310 |
| SRG ID | SRG-APP-000358-AU-000100 |
| Severity | CAT II |
| Legacy IDs | SV-206491, V-206491 |
| Classification | Unclassified |

**Rule Title:** Off-load log records to a different system or media.

**Discussion:**

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity. Although this may be part of the operating system function, for the enterprise events management system, this is most often a function managed through the application since it is a critical function and requires the use of a large amount of external storage.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FAZ-AU-000410 — SRG-APP-000515-AU-000110

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000515-AU-000110 |
| Rule ID | SV-FAZ-APP-000515-AU-000110r1 |
| STIG ID | FAZ-AU-000410 |
| SRG ID | SRG-APP-000515-AU-000110 |
| Severity | CAT III |
| Legacy IDs | SV-206511, V-206511 |
| Classification | Unclassified |

**Rule Title:** Off-load records in real time (interconnected systems) or weekly (standalone).

**Discussion:**

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity. Although this may be part of the operating system function, for the enterprise events management system, this is most often a function managed through the application since it is a critical function and requires the use of a large amount of external storage.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FAZ-AU-000190 — SRG-APP-000125-AU-000300

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000125-AU-000300 |
| Rule ID | SV-FAZ-APP-000125-AU-000300r1 |
| STIG ID | FAZ-AU-000190 |
| SRG ID | SRG-APP-000125-AU-000300 |
| Severity | CAT III |
| Legacy IDs | SV-206458, V-206458 |
| Classification | Unclassified |

**Rule Title:** Back up the log repository at least weekly to another system.

**Discussion:**

Protection of log data includes ensuring log data is not accidentally lost or deleted. Backing up log records to a different system or onto separate media than the system being audited on an organizationally defined frequency helps to ensure that in the event of a catastrophic system failure, the log records will be retained.

This helps to ensure that a compromise of the information system being audited does not also result in a compromise of the log records.

This requirement only applies to applications that have a native backup capability for log records. Operating system backup requirements cover applications that do not provide native backup functions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation).

**CCIs:**

**CCI-001348**: Store audit records on an organization-defined frequency in a repository that is part of a physically different system or system component than the system or component being audited.

- NIST SP 800-53 :: AU-9 (2)
- NIST SP 800-53A :: AU-9 (2).1 (iii)
- NIST SP 800-53 Revision 4 :: AU-9 (2)
- NIST SP 800-53 Revision 5 :: AU-9 (2)

### FAZ-AU-000080 — SRG-APP-000086-AU-000390

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000086-AU-000390 |
| Rule ID | SV-FAZ-APP-000086-AU-000390r1 |
| STIG ID | FAZ-AU-000080 |
| SRG ID | SRG-APP-000086-AU-000390 |
| Severity | CAT II |
| Legacy IDs | SV-206451, V-206451 |
| Classification | Unclassified |

**Rule Title:** Where several log servers exist, aggregate them to a central repository.

**Discussion:**

Log servers (e.g., syslog servers) are often used on network segments to consolidate from the devices and hosts on that network segment. However, this does not achieve compliance with the DoW requirement for a centralized enclave log server.

To comply with this requirement, create a central log server that aggregates multiple log servers or use another method to ensure log analysis and management is centrally managed and available to enterprise forensics and analysis tools. This server is often called a log aggregator, SIEM, or events server.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.11](#lab-311--off-loading-and-backup-log-forwarding-weekly-backup-and-aggregation).

**CCIs:**

**CCI-000174**: Compile audit records from organization-defined information system components into a system-wide (logical or physical) audit trail that is time-correlated to within an organization-defined level of tolerance for relationship between time stamps of individual records in the audit trail.

- NIST SP 800-53 :: AU-12 (1)
- NIST SP 800-53A :: AU-12 (1).1 (iii and v)
- NIST SP 800-53 Revision 4 :: AU-12 (1)
- NIST SP 800-53 Revision 5 :: AU-12 (1)

### FAZ-AU-000330 — SRG-APP-000360-AU-000130

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000360-AU-000130 |
| Rule ID | SV-FAZ-APP-000360-AU-000130r1 |
| STIG ID | FAZ-AU-000330 |
| SRG ID | SRG-APP-000360-AU-000130 |
| Severity | CAT III |
| Legacy IDs | SV-206493, V-206493 |
| Classification | Unclassified |

**Rule Title:** Alert the SA and ISSO in real time on audit failures, such as devices that stop sending logs.

**Discussion:**

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without a real-time alert, security personnel may be unaware of an impending failure of the audit function and application operation may be adversely affected.

Alerts provide organizations with urgent messages. Real-time alerts provide these messages immediately (i.e., the time from event detection to alert occurs in seconds or less). User-configurable controls on the Central Log Server help avoid generating excessive numbers of alert messages. Define realistic alerting limits and thresholds to avoid creating excessive numbers of alerts for noncritical events.

This requirement must be mapped to the severity levels used by the system to denote a failure, active attack, attack involving multiple systems, and other critical notifications, at a minimum. However, note that the IDS/IDPS and other monitoring systems may already be configured for direct notification of many types of critical security alerts.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents).

**CCIs:**

**CCI-001858**: Provide an alert in an organization-defined real-time-period to organization-defined personnel, roles, and/or locations when organization-defined audit failure events requiring real-time alerts occur.

- NIST SP 800-53 Revision 4 :: AU-5 (2)
- NIST SP 800-53 Revision 5 :: AU-5 (2)

### FAZ-AU-000440 — SRG-APP-000516-AU-000350

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000350 |
| Rule ID | SV-FAZ-APP-000516-AU-000350r1 |
| STIG ID | FAZ-AU-000440 |
| SRG ID | SRG-APP-000516-AU-000350 |
| Severity | CAT II |
| Legacy IDs | SV-206514, V-206514 |
| Classification | Unclassified |

**Rule Title:** Notify the SA and ISSO when an attack is seen on multiple devices.

**Discussion:**

Notification may be configured to be sent by the device, SNMP server, or Central Log Server. The best practice is for these notifications to be sent by a robust events management server.

This is a function provided by most enterprise-level SIEMs. If the Central Log Server does not provide this function, it must forward the log records to a log server that does.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000470 — SRG-APP-000516-AU-000380

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000380 |
| Rule ID | SV-FAZ-APP-000516-AU-000380r1 |
| STIG ID | FAZ-AU-000470 |
| SRG ID | SRG-APP-000516-AU-000380 |
| Severity | CAT II |
| Legacy IDs | SV-206517, V-206517 |
| Classification | Unclassified |

**Rule Title:** Configure the defined severity of each event the devices send.

**Discussion:**

This supports prioritization functions, which is a major reason why centralized management is a requirement in DoW. This includes different features that help highlight the important events over less critical security events. This may be accomplished by correlating security events with vulnerability data or other asset information. Prioritization algorithms often use severity information provided by the original log source as well. The criticality levels used by the site and the actions that are taken based on the levels established for each system are documented in the SSP. These levels and actions can only be leveraged for alerts, notifications, and reports which correlate asset information if they are configured in the Central Log Server.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000450 — SRG-APP-000516-AU-000360

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000360 |
| Rule ID | SV-FAZ-APP-000516-AU-000360r1 |
| STIG ID | FAZ-AU-000450 |
| SRG ID | SRG-APP-000516-AU-000360 |
| Severity | CAT II |
| Legacy IDs | SV-206515, V-206515 |
| Classification | Unclassified |

**Rule Title:** Create trouble tickets automatically for defined threats, within seconds.

**Discussion:**

In most Central Log Server products today, log review (threat detection), can be automated by creating correlation content matching the organizational-defined Events of Interest (e.g., account change actions, privilege command use, and other AU and AC family controls) to automatically notify or automatically create trouble tickets for threats as they are detected in real time. Auditors have repeatedly expressed a strong preference for automated ticketing. They are also more likely to follow up on the threat and action items needed to address the detected issues if the ticketing process is automated.

This is a function provided by most enterprise-level SIEMs. If the Central Log Server does not provide this function, it must forward the log records to a log server that does.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.12](#lab-312--alerting-silent-devices-attacks-on-several-devices-event-severity-and-incidents).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000130 — SRG-APP-000111-AU-000150

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000111-AU-000150 |
| Rule ID | SV-FAZ-APP-000111-AU-000150r1 |
| STIG ID | FAZ-AU-000130 |
| SRG ID | SRG-APP-000111-AU-000150 |
| Severity | CAT III |
| Legacy IDs | SV-206455, V-206455 |
| Classification | Unclassified |

**Rule Title:** Analyze log records across multiple devices for review by authorized users.

**Discussion:**

Successful incident response and auditing relies on timely, accurate system information and analysis to allow the organization to identify and respond to potential incidents in a proficient manner. If the application does not provide the ability to centrally review the application logs, forensic analysis is negatively impacted.

Segregation of logging data to multiple disparate computer systems is counterproductive and makes log analysis and event notification difficult to implement and manage, particularly when the system or application has multiple logging components written to different locations or systems.

Automated mechanisms for centralized reviews and analyses include, for example, Security Information and Event Management (SIEM) products.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-000154**: Provide the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 :: AU-6 (4)
- NIST SP 800-53A :: AU-6 (4).1
- NIST SP 800-53 Revision 4 :: AU-6 (4)
- NIST SP 800-53 Revision 5 :: AU-6 (4)

### FAZ-AU-000140 — SRG-APP-000115-AU-000160

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000115-AU-000160 |
| Rule ID | SV-FAZ-APP-000115-AU-000160r1 |
| STIG ID | FAZ-AU-000140 |
| SRG ID | SRG-APP-000115-AU-000160 |
| Severity | CAT III |
| Legacy IDs | SV-206456, V-206456 |
| Classification | Unclassified |

**Rule Title:** Filter log records on demand for events of interest.

**Discussion:**

The ability to specify the event criteria that are of interest provides the persons reviewing the logs with the ability to quickly isolate and identify these events without having to review entries that are of little or no consequence to the investigation. Without this capability, forensic investigations are impeded.

Events of interest can be identified by the content of specific log record fields including, for example, identities of individuals, event types, event locations, event times, event dates, system resources involved, IP addresses involved, or information objects accessed. Organizations may define audit event criteria to any degree of granularity required; for example, locations selectable by general networking location (e.g., by network or subnetwork) or by specific information system component. This requires applications to be configured to customize log record reports based on organization-defined criteria.

Summary reports provide oversight for security devices, helping to identify when a device is not detecting or blocking to the extent one would expect. A simple “top 10” list of what was detected and blocked, with a count by severity, can help prioritize security responses. Operational reports detailing the source hosts for any given malware can then direct remediation responses.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-000158**: Provide the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

- NIST SP 800-53 :: AU-7 (1)
- NIST SP 800-53A :: AU-7 (1).1
- NIST SP 800-53 Revision 4 :: AU-7 (1)
- NIST SP 800-53 Revision 5 :: AU-7 (1)

### FAZ-AU-000460 — SRG-APP-000516-AU-000370

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-AU-000370 |
| Rule ID | SV-FAZ-APP-000516-AU-000370r1 |
| STIG ID | FAZ-AU-000460 |
| SRG ID | SRG-APP-000516-AU-000370 |
| Severity | CAT II |
| Legacy IDs | SV-206516, V-206516 |
| Classification | Unclassified |

**Rule Title:** Aggregate events that show account actions on the devices in scope.

**Discussion:**

If the Central Log Server is configured to filter or remove account log records transmitted by devices and hosts within its scope of coverage, forensic analysis tools will be less effective at detecting and reporting on important attack vectors. A comprehensive account management process must include capturing log records for the creation of user accounts and notification of administrators and/or application owners. Such a process greatly reduces the risk that accounts will be surreptitiously created and provides logging that can be used for forensic purposes.

This requirement addresses the concern that the Central Log Server may be configured to filter out certain levels of information, which may result in the discarding of DoW-required accounting actions addressed in the AC-2 (4) controls such as creation, modification, deletion, and removal of privileged accounts.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FAZ-AU-000500 — SRG-APP-000745-AU-000120

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000745-AU-000120 |
| Rule ID | SV-FAZ-APP-000745-AU-000120r1 |
| STIG ID | FAZ-AU-000500 |
| SRG ID | SRG-APP-000745-AU-000120 |
| Severity | CAT II |
| Legacy IDs | SV-263558, V-263558 |
| Classification | Unclassified |

**Rule Title:** Review and analyze audit records from many components centrally.

**Discussion:**

Automated mechanisms for centralized reviews and analyses include security information and event management products.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-003821**: Implement the capability to centrally review and analyze audit records from multiple components within the system.

- NIST SP 800-53 Revision 5 :: AU-6 (4)

### FAZ-AU-000510 — SRG-APP-000750-AU-000130

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000750-AU-000130 |
| Rule ID | SV-FAZ-APP-000750-AU-000130r1 |
| STIG ID | FAZ-AU-000510 |
| SRG ID | SRG-APP-000750-AU-000130 |
| Severity | CAT II |
| Legacy IDs | SV-263559, V-263559 |
| Classification | Unclassified |

**Rule Title:** Provide audit reduction for on-demand review.

**Discussion:**

Audit record reduction is a process that manipulates collected audit log information and organizes it into a summary format that is more meaningful to analysts. Audit record reduction and report generation capabilities do not always emanate from the same system or from the same organizational entities that conduct audit logging activities. The audit record reduction capability includes modern data mining techniques with advanced data filters to identify anomalous behavior in audit records. The report generation capability provided by the system can generate customizable reports. Time ordering of audit records can be an issue if the granularity of the timestamp in the record is insufficient.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-003822**: Implement an audit reduction capability that supports on-demand audit review and analysis.

- NIST SP 800-53 Revision 5 :: AU-7 a

### FAZ-AU-000520 — SRG-APP-000770-AU-000170

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000770-AU-000170 |
| Rule ID | SV-FAZ-APP-000770-AU-000170r1 |
| STIG ID | FAZ-AU-000520 |
| SRG ID | SRG-APP-000770-AU-000170 |
| Severity | CAT II |
| Legacy IDs | SV-263563, V-263563 |
| Classification | Unclassified |

**Rule Title:** Generate reports on demand.

**Discussion:**

Audit record reduction is a process that manipulates collected audit log information and organizes it into a summary format that is more meaningful to analysts. Audit record reduction and report generation capabilities do not always emanate from the same system or from the same organizational entities that conduct audit logging activities. The audit record reduction capability includes modern data mining techniques with advanced data filters to identify anomalous behavior in audit records. The report generation capability provided by the system can generate customizable reports. Time ordering of audit records can be an issue if the granularity of the timestamp in the record is insufficient.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-003826**: Implement a report generation capability that supports on-demand reporting requirements.

- NIST SP 800-53 Revision 5 :: AU-7 a

### FAZ-AU-000530 — SRG-APP-000775-AU-000180

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000775-AU-000180 |
| Rule ID | SV-FAZ-APP-000775-AU-000180r1 |
| STIG ID | FAZ-AU-000530 |
| SRG ID | SRG-APP-000775-AU-000180 |
| Severity | CAT II |
| Legacy IDs | SV-263564, V-263564 |
| Classification | Unclassified |

**Rule Title:** Generate reports for after-the-fact incident investigations.

**Discussion:**

Audit record reduction is a process that manipulates collected audit log information and organizes it into a summary format that is more meaningful to analysts. Audit record reduction and report generation capabilities do not always emanate from the same system or from the same organizational entities that conduct audit logging activities. The audit record reduction capability includes modern data mining techniques with advanced data filters to identify anomalous behavior in audit records. The report generation capability provided by the system can generate customizable reports. Time ordering of audit records can be an issue if the granularity of the timestamp in the record is insufficient.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-003827**: Implement a report generation capability that supports after-the-fact investigations of incidents.

- NIST SP 800-53 Revision 5 :: AU-7 a

### FAZ-AU-000540 — SRG-APP-000790-AU-000210

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000790-AU-000210 |
| Rule ID | SV-FAZ-APP-000790-AU-000210r1 |
| STIG ID | FAZ-AU-000540 |
| SRG ID | SRG-APP-000790-AU-000210 |
| Severity | CAT II |
| Legacy IDs | SV-263567, V-263567 |
| Classification | Unclassified |

**Rule Title:** Process, sort, and search records by defined audit fields.

**Discussion:**

Events of interest can be identified by the content of audit records, including system resources involved, information objects accessed, identities of individuals, event types, event locations, event dates and times, Internet Protocol addresses involved, or event success or failure. Organizations may define event criteria to any degree of granularity required, such as locations selectable by a general networking location or by specific system component.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.13](#lab-313--analysis-and-reporting-correlation-fortiview-log-view-audit-reduction-and-reports).

**CCIs:**

**CCI-003830**: Implement the capability to process, sort, and search audit records for events of interest based on organization-defined audit fields within audit records.

- NIST SP 800-53 Revision 5 :: AU-7 (1)

### FAZ-AU-000600 — SRG-APP-001035-AU-000430

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-001035-AU-000430 |
| Rule ID | SV-FAZ-APP-001035-AU-000430r1 |
| STIG ID | FAZ-AU-000600 |
| SRG ID | SRG-APP-001035-AU-000430 |
| Severity | CAT I |
| Legacy IDs | SV-278989, V-278989 |
| Classification | Unclassified |

**Rule Title:** Run a release the vendor supports.

**Discussion:**

Unsupported software and systems should not be used because fixes to newly identified bugs will not be implemented by the vendor. The lack of support can result in potential vulnerabilities.

Software and systems at unsupported servicing levels or releases will not receive security updates for new vulnerabilities, which leaves them subject to exploitation.

When maintenance updates and patches are no longer available, software is no longer considered supported and should be upgraded or decommissioned.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-003376**: Replace system components when support for the components is no longer available from the developer, vendor, or manufacturer.

- NIST SP 800-53 Revision 4 :: SA-22 a
- NIST SP 800-53 Revision 5 :: SA-22 a

### FAZ-AU-000380 — SRG-APP-000456-AU-000270

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000456-AU-000270 |
| Rule ID | SV-FAZ-APP-000456-AU-000270r1 |
| STIG ID | FAZ-AU-000380 |
| SRG ID | SRG-APP-000456-AU-000270 |
| Severity | CAT I |
| Legacy IDs | SV-278988, V-278988 |
| Classification | Unclassified |

**Rule Title:** Install security-relevant updates within 30 days.

**Discussion:**

Security flaws with software applications are discovered daily. Vendors are constantly updating and patching their products to address newly discovered security vulnerabilities. Organizations (including any contractor to the organization) are required to promptly install security-relevant software updates (e.g., patches, service packs, and hot fixes). Flaws discovered during security assessments, continuous monitoring, incident response activities, or information system error handling must also be addressed expeditiously.

Organization-defined time periods for updating security-relevant software may vary based on a variety of factors including, for example, the security category of the information system or the criticality of the update (i.e., severity of the vulnerability related to the discovered flaw).

This requirement will apply to software patch management solutions that are used to install patches across the enclave and also to applications themselves that are not part of that patch management solution. For example, many browsers today provide the capability to install their own patch software. Patch criticality, as well as system criticality will vary. Therefore, the tactical situations regarding the patch management process will also vary. This means that the time period used must be a configurable parameter. Time frames for application of security-relevant software updates may be dependent upon the Information Assurance Vulnerability Management (IAVM) process.

The application will be configured to check for and install security-relevant software updates within an identified time period from the availability of the update. The specific time period will be defined by an authoritative source (e.g. IAVM, CTOs, DTMs, and STIGs).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-002605**: Install security-relevant software updates within an organization-defined time period of the release of the updates.

- NIST SP 800-53 Revision 4 :: SI-2 c
- NIST SP 800-53 Revision 5 :: SI-2 c

### FAZ-AU-000550 — SRG-APP-000810-AU-000250

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000810-AU-000250 |
| Rule ID | SV-FAZ-APP-000810-AU-000250r1 |
| STIG ID | FAZ-AU-000550 |
| SRG ID | SRG-APP-000810-AU-000250 |
| Severity | CAT II |
| Legacy IDs | SV-263571, V-263571 |
| Classification | Unclassified |

**Rule Title:** Install only software and firmware with a verified, approved signature.

**Discussion:**

Software and firmware components prevented from installation unless signed with recognized and approved certificates include software and firmware version updates, patches, service packs, device drivers, and basic input/output system updates. Organizations can identify applicable software and firmware components by type, by specific items, or a combination of both. Digital signatures and organizational verification of such signatures is a method of code authentication.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.14](#lab-314--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-003992**: Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

### FAZ-AU-000230 — SRG-APP-000163-AU-002470

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000163-AU-002470 |
| Rule ID | SV-FAZ-APP-000163-AU-002470r1 |
| STIG ID | FAZ-AU-000230 |
| SRG ID | SRG-APP-000163-AU-002470 |
| Severity | CAT II |
| Legacy IDs | SV-206466, V-206466 |
| Classification | Unclassified |

**Rule Title:** Disable accounts after 35 days of inactivity.

**Discussion:**

Inactive identifiers pose a risk to systems and applications. Attackers that are able to exploit an inactive identifier can potentially obtain and maintain undetected access to the application. Owners of inactive accounts will not notice if unauthorized access to their user account has been obtained.

Applications need to track periods of inactivity and disable application identifiers after 35 days of inactivity.

Management of user identifiers is not applicable to shared information system accounts (e.g., guest and anonymous accounts). It is commonly the case that a user account is the name of an information system account associated with an individual.

To avoid having to build complex user management capabilities directly into their application, wise developers leverage the underlying OS or other user account management infrastructure (AD, LDAP) already in place within the organization that meets organizational user account management requirements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.15](#lab-315--gap-account-inactivity-and-sha-2-signatures-for-saml). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.15](#lab-315--gap-account-inactivity-and-sha-2-signatures-for-saml).

**CCIs:**

**CCI-003627**: Disable accounts when the accounts have expired.

- NIST SP 800-53 Revision 5 :: AC-2 (3) (a)

### FAZ-AU-000490 — SRG-APP-000610-AU-000050

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000610-AU-000050 |
| Rule ID | SV-FAZ-APP-000610-AU-000050r1 |
| STIG ID | FAZ-AU-000490 |
| SRG ID | SRG-APP-000610-AU-000050 |
| Severity | CAT I |
| Legacy IDs | SV-221929, V-221929 |
| Classification | Unclassified |

**Rule Title:** Use SHA-2 or stronger for digital signatures.

**Discussion:**

Without cryptographic integrity protections, information can be altered by unauthorized users without detection.

To protect the integrity of the authenticator and authentication mechanism used for the cryptographic module used by the network device, the application, operating system, or protocol must be configured to use one of the following hash functions for hashing the password or other authenticator in accordance with SP 800-131Ar1: SHA-224, SHA-256, SHA-384, SHA-512, SHA-512/224, SHA-512/256, SHA3-224, SHA3-256, SHA3-384, and SHA3-512.

For digital signature verification, SP800-131Ar1 allows SHA-1 for legacy use where needed.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 3.15](#lab-315--gap-account-inactivity-and-sha-2-signatures-for-saml). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 3.15](#lab-315--gap-account-inactivity-and-sha-2-signatures-for-saml).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the 60 Central Log Server SRG requirements of FortiAnalyzer in fifteen labs, on a FortiAnalyzer-VM that runs release 7.6.8 or a later 7.6 patch. Fourteen labs configure a setting and test it both ways. Lab 3.15 documents the requirement the lab unit cannot meet: it has no setting that disables an inactive account. It also sets the SHA-2 signatures of SAML, which arrive in 7.6.8, and which the lab can test only with a SAML identity provider. The labs also record three requirements that the unit meets only in part: a lockout that ends by time, a password change of four characters, and a log checksum that is MD5-based.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

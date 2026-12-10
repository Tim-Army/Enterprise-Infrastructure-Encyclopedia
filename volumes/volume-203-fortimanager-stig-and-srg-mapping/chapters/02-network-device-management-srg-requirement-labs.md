# Chapter 02: Network Device Management SRG Requirement Labs

## Learning Objectives

- Prove each Network Device Management SRG requirement of this volume on the Chapter 999 lab, with a positive and a negative test.
- Give each administrator a role and an ADOM, and limit the management path to the admin network.
- Set the logon, password, authentication server, and certificate rules.
- Produce, protect, store, and off-load the audit records the SRG lists, with accurate time.
- Control who may change a managed device, and how a change is approved, recorded, and backed up.
- Record what FortiManager 7.6 cannot meet, and the compensating control for it.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Network Device Management SRG covers how an administrator reaches, authenticates to, and is held accountable on a network device. FortiManager has no STIG, so it is assessed against this SRG. It is not an ordinary device, though. A FortiManager administrator can change every device it manages, so the requirements for access control, auditing, and change control carry more weight here than on a single device, as Chapter 01 explains.

The labs follow an administrator's work. Labs 2.1 and 2.2 decide who may connect, from where, and with what role. Labs 2.3 to 2.6 cover the logon: its protections, the password rules, the authentication servers, and certificates. Labs 2.7 to 2.11 produce the audit records, show what each one holds, record changes and privileged commands, protect and store the records, and send them away. Labs 2.12 and 2.13 cover time and cryptography. Lab 2.14 covers the part that is specific to FortiManager: who may change a managed device, and how. Labs 2.15 and 2.16 cover backup and the software release. Lab 2.17 documents the one requirement that FortiManager cannot meet.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 79 distinct Network Device Management SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 2.1 | 5 | Requirement lab: Roles and ADOMs: who may see and change what |
| 2.2 | 6 | Requirement lab: The management path: trusted hosts, local-in policy, services, and sessions |
| 2.3 | 4 | Requirement lab: Logon protections: lockout, banners, and session timeout |
| 2.4 | 6 | Requirement lab: Password policy: length, character classes, and change distance |
| 2.5 | 3 | Requirement lab: Authentication servers and the account of last resort |
| 2.6 | 7 | Requirement lab: Certificates and multifactor authentication: PKI administrators, revocation, and trust anchors |
| 2.7 | 9 | Requirement lab: Audit events: accounts, logons, and privileges |
| 2.8 | 6 | Requirement lab: Audit record content: what, when, where, source, outcome, and who |
| 2.9 | 5 | Requirement lab: Audit of changes and privileged commands: event log filters, revisions, and TACACS+ accounting |
| 2.10 | 6 | Requirement lab: Protecting and storing audit records: access, capacity, and alerts |
| 2.11 | 2 | Requirement lab: Off-loading the event log: syslog and FortiAnalyzer |
| 2.12 | 5 | Requirement lab: Time: authenticated NTP and time stamps |
| 2.13 | 5 | Requirement lab: Cryptography: strong ciphers, SNMPv3, and FIPS-CC mode |
| 2.14 | 2 | Requirement lab: Change control for managed devices: device authorization, the FGFM tunnel, workspace, and workflow |
| 2.15 | 2 | Requirement lab: Configuration backup: scheduled, on demand, and encrypted |
| 2.16 | 5 | Requirement lab: Software: supported release, security updates, and signed firmware |
| 2.17 | 1 | Gap lab: Gaps: passwords checked against a list of compromised passwords |

A **requirement lab** configures the FortiManager setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiManager cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.

## Design Considerations

- **The lab unit runs FortiManager 7.6.8 or a later 7.6 patch.** Chapter 01 checked its commands against the FortiManager 8.0.1 CLI Reference. That reference lists three options of the labs as added after 7.6.0: NTP authentication with SHA-256 (8.0.0, Lab 2.12), the age limit of the event log (8.0.0, Lab 2.10), and TLS for TACACS+ (8.0.1, Lab 2.5). The 7.6.9 CLI Reference shows that two of them reach the 7.6 line in a patch: SHA-256 keys for NTP in 7.6.7 and TLS for TACACS+ in 7.6.8. Lab 2.12 sets the first, and Labs 2.5 and 2.9 set the second where `tacacs-201` takes TLS. The age limit of the event log is not in 7.6, and Lab 2.10 says what to do. If the release rejects any other option, type `set ?` in that context, use what the release offers, and record the difference as a finding.
- **The texts do not settle everything.** No lab of this chapter has been run on a unit, and every command rests on the CLI Reference of 8.0.1, or of 7.6.9 where a lab says so, and on the New Features Guides. Where those texts do not say what a 7.6 build does, a step asks you to record what your build does. That record is part of the evidence.
- **The baseline holds no test account.** Chapter 999 builds the unit with your own administrator account and nothing more: no test account, no profile of the labs, no authentication server entry, and no CA certificate of `ca-201`. A lab that needs one of them makes it, and the restore at its end removes it again.
- **Use a throwaway account for lockout and password tests.** A lockout test can lock the account you are logged on with. Run it against a local test account, and keep the console of `fmg-203` open.
- **Test with a managed device.** The change control labs need a device to change. `fgt-202`, the FortiGate-VM of Volume CCII, is managed by `fmg-203` in this lab. Lab 2.14 also needs a FortiGate that no administrator added. It uses `fgt-202` for that too, after its deletion from Device Manager, so the lab needs no second FortiGate.
- **Prove the record, not only the setting.** For the audit requirements the evidence is a record: the event log line, the accounting record on `tacacs-201`, or the forwarded record on `syslog-201a` and `syslog-201b`.
- **Run the FIPS-CC step last.** FIPS-CC mode can be enabled only from the console and changes how the unit works, so take the snapshot first and restore the baseline afterward.
- **Some requirements are procedures.** One local account only, a supported release, and updates within 30 days are shown by a record or a review, not by a setting alone.
- **Say what a lab CA cannot prove.** `ca-201` proves the certificate mechanics but not DoD trust, so the DoD PKI requirements keep a procedural check.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-fortimanager-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted. A test command, and an option that a step adds to a command of Chapter 01, come from the FortiManager 8.0.1 CLI Reference itself. Labs 2.5, 2.9, and 2.12 also cite the FortiManager 7.6.9 CLI Reference, for the 7.6 patch that added an option. The one exception is `config system alert-event`, which Lab 2.10, step 5 only tries: the FortiAnalyzer 8.0.0 CLI Reference documents that command for the sister product.

The placeholders are:

- `<ADMIN>` for your own administrator account (Lab 999.2, step 6).
- `<LAB_ADMIN>` for the test administrator of the RADIUS servers, and `<LAB_ADMIN_T>` for the test administrator of `tacacs-201` (Lab 999.1, steps 2 and 3).
- `<LAB_LOCAL>`, `<LAB_READER>`, `<LAB_AUDITOR>`, `<LAB_EDITOR>`, and `<APPROVER>` for local test accounts. The lab that uses one makes it.
- `<EMERGENCY_ADMIN>` for the local account of last resort (Lab 2.5).
- `<SECRET>` for the RADIUS secret of Lab 999.1, step 2, and `<KEY>` for the TACACS+ key of Lab 999.1, step 3 (Labs 2.5 and 2.9) or the NTP key of Lab 999.1, step 4 (Lab 2.12, at most 63 characters). `<PASSWORD>` for a password you generate for the run, and, in the `sftp` backup commands, the password of the account `<USER>` on `files-201` (Lab 999.1, step 7).
- `<PORT>` for the management port of `fmg-203`.
- `<DOD_BANNER>` for the approved banner text. The text has spaces, so the two commands put it in quotation marks (CLI Reference, Entering spaces in strings).
- `<MAIL_USER>`, `<MAIL_PASSWORD>`, and `<FMG_EMAIL>` for the account that `fmg-203` has on `mail-202` and the address of that account, and `<APPROVER_EMAIL>` and `<ISSO_EMAIL>` for the addresses of the two mailboxes there (Lab 999.3, step 6).
- `<DEVICE>` for the name that `fgt-202` has in Device Manager.
- `<SNMP_USER>` for the SNMPv3 user that Lab 999.1, step 6 planned.
- `<SYSLOG_CN>` and `<SYSLOG_CN_B>` for the common names in the certificates of `syslog-201a` and `syslog-201b` (Lab 999.1, step 5).
- `<USER>` for the account on `files-201` that takes the backups (Lab 999.1, step 7), and `<FILE>` for the name of a backup file.

The name of any other placeholder says what it stands for, and a step explains it where the name is not enough. Addresses are those of Chapter 999. A step that names a GUI pane has no CLI command in Chapter 01.

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes. The **Evidence** lines take the settings from `show`. From the root prompt it lists the whole configuration, inside a `config` shell it lists that shell, and with a path, such as `show system global`, it lists that part. In each case it lists only what differs from the default (CLI Reference, `show`). So `show` leaves out a value that equals the default, also one that a lab sets. Where such a value is evidence, the **Evidence** line names `get`: with the same path, it lists every setting with its value.

## Validation and Troubleshooting

Before each lab, confirm the baseline: `get system status` on `fmg-203` shows the release, `diagnose dvm device list` shows `fgt-202` as managed, and `fmg-203` answers a ping from `admin-201`. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A command is rejected | The option belongs to a later release or a later 7.6 patch than the one on `fmg-203` | Type `set ?` in that context, use what the release offers, and record the difference |
| `<LAB_ADMIN>` cannot log on | `fmg-203` is not a client of the RADIUS server, the secret differs, the server does not take RADIUS over TLS on TCP port 2083, the entry on `fmg-203` names another port or no CA certificate, the server asks for a client certificate that the unit does not have, or no account on `fmg-203` names the entry | Check the client entry, the secret, and the listener on `radius-201a` and `radius-201b`, the protocol, the port, and the certificates under `config system admin radius`, and the account under `config system admin user` |
| `<LAB_ADMIN>` cannot log on while `radius-201a` is stopped | `radius-201b` does not hold that administrator, the password differs between the two servers, or the entry on `fmg-203` has no `set secondary-server` or a wrong `set secondary-secret` | Add the administrator to `radius-201b` with the same password (Lab 999.1, step 2), and check the entry under `config system admin radius` |
| `<LAB_ADMIN_T>` cannot log on | `fmg-203` is not a client of `tacacs-201`, the key differs, the server does not hold the administrator, the server gives no authorization, which `set authorization enable` asks for, or no account on `fmg-203` names the entry. With TLS: the server has no TLS listener, the listener uses another port than the entry (default 49), the entry names no CA certificate or one that did not issue the server certificate, or the server asks for a client certificate that the unit does not give | Check the client entry, the key, and the administrator on `tacacs-201`, the TLS listener and its port on `tacacs-201` (Lab 999.1, step 3), the entry under `config system admin tacacs` with its protocol, port, and certificates, and the account under `config system admin user`. If the logon works with `set authorization disable`, record that |
| No record arrives on `syslog-201a` | The server does not take TLS on TCP port 6514, the entry on `fmg-203` names another port, the unit checks the certificate of the server against a CA certificate that it does not hold (the CLI Reference does not say whether it checks), `set peer-cert-cn` does not give the name in the certificate of the server, or the record is below the level of `set severity` | Check the listener on `syslog-201a`, the CA certificate under `config system certificate ca`, the port and the name under `config system syslog`, and the level under `config system locallog syslogd setting` |
| `fgt-202` does not appear in Device Manager | The FortiGate does not point at `10.200.0.58`, the unit does not allow a virtual machine on the tunnel (7.6.3 and later), or unknown devices are refused and the device was not added first | Check central management on the FortiGate and `fgfm-allow-vm` on the unit (Lab 999.3), and add the device in Device Manager |
| An install to `fgt-202` is refused | The ADOM or the policy package is locked by another session, or the change is waiting for approval | Unlock it, or approve the change (Lab 2.14) |
| No approval email arrives | `mail-202` is unreachable, the account or the STARTTLS setting is wrong, the account of the approver has no email address, or the approval matrix names the mail server in a form that the build does not take | Send a test message with `diagnose test connection mailserver` (Lab 2.14), and check `config system mail`, the `email-address` of the approver, the value of `set mail-server` in the approval matrix (Lab 2.14, step 5), and the mail log on `mail-202` |
| No email arrives for a full log disk or for a refused access to the event log | The CLI Reference documents no setting that sends one, and the build may not take the alert entry of Lab 2.10, step 5 | Alert from the SNMP manager, which receives the trap `disk_low`, or from the central log servers, which receive the event log (Lab 2.11), and record what the build sends |
| You are locked out after a lockout, trusted-host, or local-in policy test | The test hit your own account or address, or a drop entry of the local-in policy matched `admin-201` | Use the console of `fmg-203`, or restore the baseline |

## Security and Best Practices

- Run every test inside the lab network, and never point a negative test at a production FortiManager or at a production device it manages.
- Generate fresh passwords for each run, and keep the secrets and keys that Lab 999.1 shared with the servers. Write every secret, key, and password as `<SECRET>` in the evidence, and delete the passwords you generated in the cleanup.
- Keep the console of `fmg-203` open while you test lockout, trusted hosts, the local-in policy, and FIPS-CC mode.
- Install to `fgt-202` only. A lab that pushes configuration must not have a second, real device in its ADOM.
- Treat a negative test that fails to refuse as a finding, not as a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortimanager-feature-version-and-srg-map.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Network Device Management SRG V5R5, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiManager 8.0.1 CLI Reference* and the *FortiManager New Features Guides* for 7.0 to 8.0, which Chapter 01 used, the *FortiManager 7.6.9 CLI Reference* for the options added in 7.6 patches, and the *FortiManager Administration Guide* of your release for the GUI steps.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Why do access control and change control carry more weight on a FortiManager than on one managed device?
2. Which two settings together keep an administrator from installing a policy package?
3. Why does the full text of a privileged command need a TACACS+ server?
4. What is the difference between workspace mode and workflow mode, and which requirement does each help meet?
5. Which requirement can FortiManager not meet, and what is the compensating control?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. The `baseline-203` snapshot of `fmg-203`, with `fgt-202` managed by it. The hypervisor console of `fmg-203`. The test administrators that Lab 999.1 made on `radius-201a`, `radius-201b`, and `tacacs-201`, and an SSH client and a browser on `admin-201`. The baseline holds no test account on the unit: a lab that needs one makes it. **Cost:** none beyond the Chapter 999 lab. A firmware image is needed only if you choose to run the upgrade in Lab 2.16.

### Lab 2.1 — Roles and ADOMs: who may see and change what

**Goal.** Show that each administrator has an account of their own with a profile and an ADOM, and that a profile decides what the administrator may read, change, and install.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000033-NDM-000212` | I | Assign a role or access level to each authenticated administrator. | Individual administrator accounts; Administrator profiles (role-based access); Administrative domains (ADOMs); and 29 more |
| `SRG-APP-000153-NDM-000249` | II | Authenticate each administrator before granting privileges by group or role. | Individual administrator accounts; TACACS+ administrator authentication; SAML SSO wildcard admin user to match all users on IdP server; and 1 more |
| `SRG-APP-000329-NDM-000287` | II | Enforce role-based access control over the defined subjects and objects. | Administrator profiles (role-based access); Access permission for the IPS Admin using the Restricted Admin profile gives granular access to a selected list of ADOMs; New firewall admin role with no RW permission on IPS objects; and 7 more |
| `SRG-APP-000340-NDM-000288` | I | Keep non-privileged users from privileged functions and from changing safeguards. | Administrator profiles (role-based access); Policy packages and installation to devices; CLI and TCL scripts; and 3 more |
| `SRG-APP-000231-NDM-000271` | I | Let only authorized administrators view or change the configuration and stored files. | Private data encryption; Administrator profiles (role-based access); TPM hardware module; and 4 more |

**Uses.** `fmg-203`, `fgt-202`, `admin-201`, `radius-201a`, and `ca-201` for the third step.

**Configure.**

1. Confirm that ADOMs are enabled and that the ADOM `lab-203` holds `fgt-202`. The baseline has both (Labs 999.2 and 999.3). Chapter 01 has no command that creates an ADOM, so that part was done in the GUI.

   ```text
   config system global
       set adom-status enable
   end
   ```

2. Create a profile that can read the devices and the policy, and can neither change the system nor install. A new profile grants nothing until a setting grants it (CLI Reference, `admin profile`), so the two `none` lines only say what the profile must not get. `adom-policy-packages` is the sub-setting of `policy-objects` for the policy packages.

   ```text
   config system admin profile
       edit lab-readonly
           set system-setting none
           set device-manager read
           set policy-objects read
           set adom-policy-packages read
           set deploy-management none
   end
   ```

3. Point the unit at the RADIUS server, and give each person an account of their own with a profile and an ADOM. `set protocol tls` needs RADIUS over TLS on `radius-201a` (Lab 999.1, step 2). First install the CA certificate of `ca-201` with the `config system certificate ca` command of Lab 2.6, step 1: `ca-201` issued the certificate of `radius-201a`, and the baseline holds no CA certificate of `ca-201`. The server takes RADIUS over TLS on TCP port 2083, and the default of `set port` is 1812, so set the port. `set ca-cert` names the CA certificate. The CLI Reference has both under `admin radius`, and `set client-cert` too: if the listener asks the client for a certificate, give the unit one: make a request on the unit and install the certificate that `ca-201` signs, as Lab 2.6, steps 3 and 4 do for the request and the installation (without the `admin_server_cert` line), with a name of its own and with client authentication among its key usages, and name it with `set client-cert`. An administrator who logs on through RADIUS is an account under `config system admin user` that names its server entry (CLI Reference, `admin user`). `<LAB_ADMIN>` is the test administrator of Lab 999.1, step 2.

   ```text
   config system admin radius
       edit radius-201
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
           set radius_server radius-201
           set profileid lab-readonly
           set adom lab-203
   end
   ```

4. Encrypt the private data the unit stores, such as the passwords and keys of the managed devices. If the unit asks for an encryption key, generate one for the run and record it as `<SECRET>`.

   ```text
   config system global
       set private-data-encryption enable
   end
   ```

**Positive test.** `<LAB_ADMIN>` logs on to the GUI from `admin-201`, and the log of `radius-201a` shows the request. The administrator sees only the ADOM `lab-203`, and can read the configuration of `fgt-202` and its policy package.

**Negative test.** `<LAB_ADMIN>` cannot open the system settings, cannot change a policy, and cannot install to `fgt-202`: each action is refused or not offered. The administrator cannot open another ADOM, such as the root ADOM: the unit offers only `lab-203`. A logon with a name that `radius-201a` holds and that has no account on the unit is refused.

**Evidence.** The profile, the CA certificate, the RADIUS entry, and the administrator account from `show`, the line of the log of `radius-201a` for the logon, the refused actions of `<LAB_ADMIN>`, and the event log lines for the logon and the refused actions.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.2 — The management path: trusted hosts, local-in policy, services, and sessions

**Goal.** Show that management is reachable only from the admin network, only over HTTPS and SSH, and that an administrator account has a limit on its sessions.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000038-NDM-000213` | II | Control the flow of management information by approved policy. | Trusted hosts for administrators; Administrative domains (ADOMs); JSON API administrators; and 8 more |
| `SRG-APP-000408-NDM-000314` | II | Restrict maintenance functions to authorized personnel. | Interface administrative access; Trusted hosts for administrators; Terminal (CLI) access to managed devices; and 7 more |
| `SRG-APP-000880-NDM-000290` | II | Separate nonlocal maintenance sessions from other network sessions. | Trusted hosts for administrators |
| `SRG-APP-000142-NDM-000245` | I | Prohibit unnecessary or nonsecure functions, ports, protocols, and services. | Interface administrative access; Debug tool; SNMP v1 and v2c communities; and 214 more |
| `SRG-APP-000435-NDM-000315` | II | Protect the unit against known kinds of denial-of-service attack. | Administrative access to FortiManager controlled by IPv4/IPv6 local-in policy |
| `SRG-APP-000001-NDM-000200` | II | Limit the concurrent sessions of each administrator account. | Concurrent administrator sessions |

**Uses.** `fmg-203` with its hypervisor console, `fgt-202`, and `admin-201`. For the negative test, a lab host outside the admin network, for example `nms-201`.

**Configure.**

1. Make a local test account, because the baseline holds none, and limit where it may connect from. `Restricted_User` is a predefined access profile (CLI Reference, `admin profile`), so the baseline holds it. Run the first part of the negative test right after this step, before step 2: it needs a unit without a local-in policy.

   ```text
   config system admin user
       edit <LAB_LOCAL>
           set password <PASSWORD>
           set profileid Restricted_User
           set adom lab-203
           set trusthost1 10.200.0.64 255.255.255.240
   end
   ```

2. Limit what reaches the management port with a local-in policy. The lab accepts HTTPS and SSH from the Admin segment, with one entry for each port. From 7.6.4 one entry takes more than one port (Chapter 01). The lab keeps one entry for each port, so that the block does not depend on the build and the tests can name the entry of each port. The CLI Reference gives the source address in the form of the block, an address and the length of its prefix. If the build refuses that form, type `set src ?`, and record the form that it takes. The reference does not say what the unit does with traffic that matches no entry, nor in which order it reads the entries. The negative test records both.

   ```text
   config system local-in-policy
       edit 1
           set intf <PORT>
           set src 10.200.0.64/28
           set dport 443
           set protocol tcp
           set action accept
       next
       edit 2
           set intf <PORT>
           set src 10.200.0.64/28
           set dport 22
           set protocol tcp
           set action accept
   end
   ```

3. Allow only HTTPS and SSH on the port, and turn off the debug tool.

   ```text
   config system interface
       edit <PORT>
           set allowaccess https ssh
   end
   config system global
       set debug-tool disable
   end
   ```

4. Limit the concurrent sessions, for the unit and for one account. `<NUMBER>` is the limit of your organization for the unit, from 1 to 256. Keep it above the number of sessions that you hold open yourself. The test account gets a limit of two. DISA leaves the number to the organization; its example for CISC-ND-000010 uses `session-limit 2`.

   ```text
   config system admin setting
       set admin-login-max <NUMBER>
   end
   config system admin user
       edit <LAB_LOCAL>
           set login-max 2
   end
   ```

**Positive test.** From `admin-201`, `<LAB_LOCAL>` logs on to the GUI over HTTPS, and a second session of the account is accepted while the first is open. A logon of your own account `<ADMIN>` over SSH from `admin-201` shows that the port and entry 2 of the local-in policy take SSH.

**Negative test.** The first part comes between step 1 and step 2, while the unit has no local-in policy. From `nms-201`, `<LAB_LOCAL>` tries to log on to the GUI over HTTPS: the unit refuses the logon, and the same logon succeeds from `admin-201`, so the trusted host of step 1 decides. After step 2 the policy stands in front of the trusted host, and this test could no longer tell the two apart. The rest comes after step 4. From `nms-201`, try HTTPS and SSH to `fmg-203` with your own account `<ADMIN>`. If `<ADMIN>` has no trusted host, as in the baseline of Chapter 999, only the local-in policy can keep `nms-201` from its logon: when the two connections get no answer, the unit drops what no entry accepts. If the unit answers them, record that, and add entries 3 and 4, which are entries 1 and 2 with `set src 0.0.0.0/0` and `set action drop`. Then try again from both hosts: `nms-201` gets no answer, and `admin-201` still connects if the unit reads the entries in the order of their numbers. If `admin-201` is cut off too, delete entries 3 and 4 from the console, and record that. A unit that drops what no entry accepts may also cut the FGFM tunnel of `fgt-202`: the policy accepts nothing from the Lab-Services segment, and the New Features Guide for 7.0 names port 541 for the `fgfm` daemon of the unit. So read `diagnose dvm device list` again after step 2, and record whether the tunnel stays up. If it goes down, a deployment with such a policy needs an entry for its managed devices. From `admin-201`, HTTP and Telnet are refused, because the port does not allow them. A third session of `<LAB_LOCAL>` is refused while two are open.

**Evidence.** The administrator account, the local-in policy, and the interface from `show`, the values of `debug-tool` and `admin-login-max` from `get system global` and `get system admin setting`, because `show` leaves a default out, the accepted second session and the SSH logon, the logon of `<LAB_LOCAL>` that the unit refused from `nms-201` and accepted from `admin-201` before step 2, what `nms-201` got with `<ADMIN>`, before and after entries 3 and 4 if you added them, the state of `fgt-202` in `diagnose dvm device list` before the lab and after step 2, the refused HTTP and Telnet connections, the refused third session, and the event log lines for each.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.3 — Logon protections: lockout, banners, and session timeout

**Goal.** Show that repeated failures lock an account for 15 minutes, that the DoD notice is shown before logon and must be accepted, and that idle sessions end after five minutes.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000065-NDM-000214` | II | Block logons for 15 minutes after three consecutive failed attempts. | Administrator lockout |
| `SRG-APP-000068-NDM-000215` | II | Show the DoD Notice and Consent Banner before granting access. | Pre-login banner; Post-login access banner |
| `SRG-APP-000069-NDM-000216` | II | Keep the banner on screen until the administrator accepts it. | Pre-login banner |
| `SRG-APP-000190-NDM-000267` | I | End a management session when it closes or after five minutes of inactivity. | Idle session timeout |

**Uses.** `fmg-203` and `admin-201`. The lockout test uses a local test account, so that it does not block your own account.

**Configure.**

1. Block logons for 15 minutes after three failed attempts.

   ```text
   config system global
       set admin-lockout-threshold 3
       set admin-lockout-duration 900
       set admin-lockout-method user
   end
   ```

2. Show the DoD Notice and Consent Banner before logon, and again after logon until the administrator accepts it.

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

   ```text
   config system global
       set pre-login-banner enable
       set pre-login-banner-message "<DOD_BANNER>"
   end
   config system admin setting
       set access-banner enable
       set banner-message "<DOD_BANNER>"
   end
   ```

3. End idle sessions after five minutes, in the CLI, the GUI, and the API.

   ```text
   config system admin setting
       set idle_timeout 300
       set idle_timeout_gui 300
       set idle_timeout_api 300
   end
   ```

4. Make the local test account for the lockout test, because the baseline holds none. `Restricted_User` is a predefined access profile, so the baseline holds it.

   ```text
   config system admin user
       edit <LAB_LOCAL>
           set password <PASSWORD>
           set profileid Restricted_User
           set adom lab-203
   end
   ```

**Positive test.** Open an SSH session and the GUI logon page from `admin-201`: the banner appears before the password prompt. After the logon to the GUI, the banner stays on screen until you accept it. Leave a session idle for five minutes: the unit ends it.

**Negative test.** Fail three logons for `<LAB_LOCAL>`: the fourth attempt, even with the right password, is refused for 15 minutes. Read the lockout in the event log. Decline the banner after logon: the session does not open.

**Evidence.** The settings of steps 1 to 3 from `show system global` and `show system admin setting`, and from `get` where a value is the default, the account `<LAB_LOCAL>` from `show`, the banner in the SSH client transcript and on the GUI logon page, the banner after the logon and the session that did not open when you declined it, the lockout lines of the event log with their times, and the idle-timeout disconnect.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.4 — Password policy: length, character classes, and change distance

**Goal.** Show that the unit refuses passwords that are too short or that lack a character class, and record how many characters must change.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000164-NDM-000252` | II | Require passwords of at least 15 characters. | Password policy |
| `SRG-APP-000166-NDM-000254` | II | Require at least one uppercase character. | Password policy |
| `SRG-APP-000167-NDM-000255` | II | Require at least one lowercase character. | Password policy |
| `SRG-APP-000168-NDM-000256` | II | Require at least one numeric character. | Password policy |
| `SRG-APP-000169-NDM-000257` | II | Require at least one special character. | Password policy |
| `SRG-APP-000170-NDM-000329` | II | Require at least eight changed positions when a password changes. | Password policy |

**Uses.** `fmg-203` and `admin-201`, with a local test account.

**Configure.**

1. Turn on the password policy.

   ```text
   config system password-policy
       set status enable
       set minimum-length 15
       set must-contain upper-case-letter lower-case-letter number non-alphanumeric
       set change-4-characters enable
   end
   ```

2. Note the limit that Chapter 01 documents. `change-4-characters` requires four changed characters, and `SRG-APP-000170-NDM-000329` requires eight. Chapter 01 says to use remote authentication, so that the authentication server enforces the rule.

**Positive test.** Make the local test account `<LAB_LOCAL>` with the commands of Lab 2.3, step 4, because the baseline holds none, and give it a password of 15 characters with an uppercase letter, a lowercase letter, a number, and a special character: the unit accepts it.

**Negative test.** Change the password of `<LAB_LOCAL>`. Try a password of 14 characters, then one that lacks each character class in turn, then one that changes fewer than four characters of the old password: the unit refuses each. Then try one that changes four to seven characters: the unit accepts it, although the SRG asks for eight. Record that as the finding.

**Evidence.** The policy from `show`, and its `status` from `get system password-policy`, because `enable` is the default, the refusal message for each bad password, and the accepted password change that shows the finding.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.5 — Authentication servers and the account of last resort

**Goal.** Show that administrators are authenticated by the lab's servers, that a second server answers when the first is stopped, and that the unit has one local account for emergencies.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000516-NDM-000336` | I | Authenticate administrators through at least one authentication server (two for boundary devices). | RADIUS administrator authentication; TACACS+ administrator authentication; LDAP administrator authentication; and 2 more |
| `SRG-APP-000156-NDM-000250` | II | Use replay-resistant authentication for network access to privileged accounts. | RADIUS administrator authentication; SAML assertions and SAML requests can be now signed to better support third-party IdPs |
| `SRG-APP-000148-NDM-000346` | II | Keep only one local account, the account of last resort. | Account of last resort |

**Uses.** `fmg-203` with its hypervisor console, `radius-201a`, `radius-201b`, `tacacs-201`, `ca-201` for the certificates of steps 1 and 2, and `admin-201`.

**Configure.**

1. Use the two RADIUS servers over TLS, which also makes the logon replay-resistant. `set protocol tls` needs RADIUS over TLS on the servers (Lab 999.1, step 2). First install the CA certificate of `ca-201` with the `config system certificate ca` command of Lab 2.6, step 1: `ca-201` issued the certificates of both servers, and the baseline holds no CA certificate of `ca-201`. The servers take RADIUS over TLS on TCP port 2083, and the default of `set port` is 1812, so set the port, and name the CA certificate with `set ca-cert`. The CLI Reference has both under `admin radius`, and `set client-cert` too: if a listener asks the client for a certificate, give the unit one: make a request on the unit and install the certificate that `ca-201` signs, as Lab 2.6, steps 3 and 4 do for the request and the installation (without the `admin_server_cert` line), with a name of its own and with client authentication among its key usages, and name it with `set client-cert`. `set secondary-secret` takes the secret that `radius-201b` shares with the unit. The reference does not say when the unit asks the secondary server, nor whether the port, the protocol, and the CA certificate of the entry hold for it too. Both servers of the lab take RADIUS over TLS on TCP port 2083 with a certificate from `ca-201`, so the same values fit both.

   ```text
   config system admin radius
       edit radius-201
           set server 10.200.0.42
           set secret <SECRET>
           set secondary-server 10.200.0.43
           set secondary-secret <SECRET>
           set protocol tls
           set port 2083
           set ca-cert lab-ca-201
           set message-authenticator require
   end
   ```

2. Add the TACACS+ server. Lab 2.9 makes the same entry for accounting. The 7.6.9 CLI Reference lists three options of the entry as added in 7.6.8: `protocol`, `ca-cert`, and `client-cert`. It has the two certificate options only when the protocol is `tls`. If `tacacs-201` takes TACACS+ over TLS with a certificate from `ca-201` (Lab 999.1, step 3), keep the last two lines of the block: `set ca-cert lab-ca-201` names the CA certificate of step 1. Add `set client-cert` too if the server asks the client for a certificate, with the certificate of the unit that step 1 says how to get, and set the port if the listener does not use 49, the default of `set port`. If the server does not take TLS, leave the two lines out: the TACACS+ traffic then goes over TCP with the protection of the protocol only. Keep it on the Lab-Services segment, and record the limit. It concerns `SRG-APP-000172-NDM-000259` (CAT I, Lab 2.13), which asks that a password crosses the network only in encrypted form, and the assessor judges it.

   ```text
   config system admin tacacs
       edit tacacs-201
           set server 10.200.0.44
           set key <KEY>
           set authorization enable
           set protocol tls
           set ca-cert lab-ca-201
   end
   ```

3. Make an administrator account on the unit for each kind of server. An administrator who logs on through RADIUS or TACACS+ is an account under `config system admin user` that names its server entry (CLI Reference, `admin user`), and the baseline holds none. The names are those of the test administrators of Lab 999.1, steps 2 and 3. `<LAB_ADMIN>` logs on through the entry `radius-201`, which has `radius-201b` as its secondary server, so both servers hold that administrator. `Restricted_User` is a predefined access profile, so the baseline holds it.

   ```text
   config system admin user
       edit <LAB_ADMIN>
           set user_type radius
           set radius_server radius-201
           set profileid Restricted_User
           set adom lab-203
       next
       edit <LAB_ADMIN_T>
           set user_type tacacs-plus
           set tacacs-plus-server tacacs-201
           set profileid Restricted_User
           set adom lab-203
   end
   ```

4. Keep one local account as the account of last resort, and make every other administrator a remote account. The built-in account `admin` cannot be deleted (CLI Reference, `admin user`), and the reference gives no command that disables or renames an account, so the lab makes `admin` that one account: `<EMERGENCY_ADMIN>` is `admin`. The check of the SRG asks that a default account is disabled, removed, or renamed where possible, and that the name and the password of the account of last resort lie in a sealed envelope in a safe. The reference gives no way to do any of the three for `admin`, so give the account a new, long password that a password manager generates, and a trusted host. By the reference a trusted host limits the GUI and SSH, and not the console. Record where the envelope with the name and the password is kept, not what it holds. Nothing in FortiManager limits the number of local accounts, so review the list by a documented procedure. If your own account `<ADMIN>` of Lab 999.2 is another local account, it is the working account of the lab: record it, and replace it with a remote account in a deployment.

   ```text
   config system admin user
       edit <EMERGENCY_ADMIN>
           set user_type local
           set password <PASSWORD>
           set profileid Super_User
           set trusthost1 10.200.0.64 255.255.255.240
   end
   ```

**Positive test.** `<LAB_ADMIN>` logs on to the GUI, and the log of `radius-201a` shows the request. `<LAB_ADMIN_T>` logs on through `tacacs-201`, and the log of `tacacs-201` shows the request. Stop `radius-201a`: `<LAB_ADMIN>` still logs on, and the log of `radius-201b` shows the request, so the second server took over. If the event log of the unit names the server of a logon, keep those lines too. Stop both RADIUS servers and the TACACS+ server: `<EMERGENCY_ADMIN>` logs on from the console.

**Negative test.** Start the servers again. A logon of `<LAB_ADMIN>` with a wrong password is refused. Then change `set secret` and `set secondary-secret` of the entry `radius-201` to wrong values: a unit that uses the secrets refuses the logon of `<LAB_ADMIN>`. The CLI Reference does not say whether the unit uses them when the protocol is `tls`, so record what your release does. List the administrators: a local account other than `<EMERGENCY_ADMIN>` is a finding in a deployment, and in the lab the list may also hold your working account `<ADMIN>`. A capture of a RADIUS logon on `radius-201a` shows TLS and no password in clear text. A capture of the logon of `<LAB_ADMIN_T>` on `tacacs-201` shows TLS. If the server does not take TLS, it shows the TACACS+ protocol over TCP: that is the limit of step 2, not a fault of the lab.

**Evidence.** The CA certificate and the `radius`, `tacacs`, and administrator settings from `show`, and from `get` in the edit shell of each account its profile, because `Restricted_User` is the default, the lines of the logs of `radius-201a`, `radius-201b`, and `tacacs-201` that show the request of each logon, the event log lines of the unit for each allowed and each refused logon, what the unit did with the wrong secrets, the list of local accounts with the review record, a note of where the name and the password of the account of last resort are kept, and the two captures, with a note whether `tacacs-201` took TLS or the record of the limit of step 2. The lab has no SAML identity provider (Chapter 999, P8) and tests no SAML setting: record the Chapter 01 row *SAML assertions and SAML requests can be now signed to better support third-party IdPs* as not tested in the lab, to be tested on the assessed deployment with an SSO administrator account.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), and confirm that the servers you stopped run again.

### Lab 2.6 — Certificates and multifactor authentication: PKI administrators, revocation, and trust anchors

**Goal.** Show that an administrator logs on with a certificate of the lab PKI that maps to one account, that the unit trusts only the lab CA, that it refuses a revoked certificate, and that its own HTTPS certificate comes from that CA.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000149-NDM-000247` | I | Use DoD PKI as multifactor authentication for interactive logons. | PKI (certificate) administrator authentication |
| `SRG-APP-000820-NDM-000170` | II | Implement multifactor authentication for access to privileged accounts. | FortiManager supports MFA with FortiToken Cloud |
| `SRG-APP-000177-NDM-000263` | I | Map each validated certificate to a unique user account. | PKI (certificate) administrator authentication |
| `SRG-APP-000175-NDM-000262` | I | Validate certificates with DoD-approved OCSP responders or CRLs. | PKI (certificate) administrator authentication; CA certificates and CRLs |
| `SRG-APP-000875-NDM-000280` | II | Check certificate revocation for public key-based authentication. | PKI (certificate) administrator authentication; CA certificates and CRLs |
| `SRG-APP-000910-NDM-000300` | II | Keep only approved trust anchors in the certificate stores. | CA certificates and CRLs |
| `SRG-APP-000516-NDM-000344` | II | Obtain public key certificates from an approved service provider. | Management (HTTPS) server certificate; Certificate/Certificate Template integrated to the SD-WAN Overlay Template; Certificate Template supports Enrollment over Secure Transport (EST) method; and 3 more |

**Uses.** `fmg-203`, `ca-201`, and `admin-201`. `ca-201` stands in for the DoD PKI, and a certificate file on `admin-201` stands in for the CAC.

**Configure.**

1. Install the CA certificate of `ca-201` and import its certificate revocation list. Chapter 01 documents that the list is imported and that the CLI Reference has no setting for OCSP or for fetching the list, so keep it current by procedure.

   ```text
   config system certificate ca
       edit lab-ca-201
           set ca <CERTIFICATE>
   end
   config system certificate crl
       edit lab-crl-201
           set crl <CRL>
   end
   ```

2. Create an administrator that logs on with a certificate. The subject maps the certificate to this one account.

   ```text
   config system admin user
       edit <LAB_PKI_ADMIN>
           set user_type pki-auth
           set subject <CERT_SUBJECT>
           set ca lab-ca-201
   end
   ```

3. Ask `ca-201` for a certificate for the HTTPS server of the unit. The baseline holds none: Lab 999.1, step 8 only planned it. The CLI Reference gives the way under `certificate local`: generate a certificate request on the unit, have the CA sign it, and install the signed certificate. `<DOD_ISSUED_CERT>` is the name that the request and the certificate have on the unit. The address of the unit is the subject, and 2048 is the largest key size that the reference lists for a request. The reference gives the three values in this order. Type `?` in the command to see what the build asks for next.

   ```text
   execute certificate local generate <DOD_ISSUED_CERT> 10.200.0.58 2048
   ```

4. Take the request to `ca-201`, sign it there, and install the signed certificate under the name of the request. The reference has `execute certificate local export`, which sends a request to a TFTP server, and the lab has none. The entry of the request under `config system certificate local` has a `csr` value, so show the entry and copy the request from it. If the build does not show the request there, take the way of the Administration Guide of your release, and record it. `<SIGNED_CERTIFICATE>` is the signed certificate in PEM format. Then name the certificate for the HTTPS server.

   ```text
   config system certificate local
       edit <DOD_ISSUED_CERT>
           set certificate <SIGNED_CERTIFICATE>
   end
   config system admin setting
       set admin_server_cert <DOD_ISSUED_CERT>
   end
   ```

5. Now ask every client of the GUI for a certificate. The step comes this late for a reason: by the CLI Reference the option requires a client certificate for a logon to the GUI, and your own account `<ADMIN>` holds no certificate of `ca-201`. From here on, work with `<ADMIN>` over SSH.

   ```text
   config system global
       set clt-cert-req enable
   end
   ```

6. Read the list under `config system certificate ca` and keep only the trust anchors your organization approves.
7. Chapter 01 also lists FortiToken Cloud as a second factor (`set two-factor-auth ftc-ftm`). It needs a FortiToken Cloud subscription, which this lab does not have, so the lab proves the certificate logon only. On a CAC the PIN unlocks the private key, which makes the logon multifactor. The certificate file of the lab does not prove that part.

**Positive test.** From `admin-201`, open the GUI with the certificate of `<LAB_PKI_ADMIN>`: the browser shows the server certificate that `ca-201` issued, the logon succeeds, and the event log names the administrator.

**Negative test.** Connect with no certificate: the unit refuses the session. Connect with a certificate that `ca-201` did not issue, for example a self-signed one with the subject of `<LAB_PKI_ADMIN>`, which you make on `admin-201`: refused. Revoke the administrator's certificate on `ca-201`, import the new list, and try again: refused. Before the new list is imported the revoked certificate still works, which is the limit that Chapter 01 documents. Record how old the list may get under your procedure.

**Evidence.** The CA, the revocation list, the administrator, and the `clt-cert-req` and `admin_server_cert` settings from `show`, the output of `get system certificate local <DOD_ISSUED_CERT>`, which names the issuer, how the request left the unit, the event log lines for the successful and the refused logons, and the date of the imported list.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.7 — Audit events: accounts, logons, and privileges

**Goal.** Show that the unit records account changes, privilege changes, logons, and the start and end of each session in its own event log, from startup.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000026-NDM-000208` | II | Audit the creation of accounts. | Individual administrator accounts; FortiManager event log (own audit records); ADOM Scoped Admin is a new admin profile to permit ADOM users to manage their own admin accounts within the ADOM |
| `SRG-APP-000027-NDM-000209` | II | Audit the modification of accounts. | FortiManager event log (own audit records) |
| `SRG-APP-000028-NDM-000210` | II | Audit the disabling of accounts. | FortiManager event log (own audit records) |
| `SRG-APP-000029-NDM-000211` | II | Audit the removal of accounts. | FortiManager event log (own audit records) |
| `SRG-APP-000495-NDM-000318` | II | Audit attempts to modify administrator privileges. | FortiManager event log (own audit records) |
| `SRG-APP-000091-NDM-000223` | II | Audit successful and unsuccessful attempts to access privileges. | FortiManager event log (own audit records) |
| `SRG-APP-000503-NDM-000320` | II | Audit successful and unsuccessful logon attempts. | FortiManager event log (own audit records); TACACS+ accounting of CLI commands, configuration changes, and logins |
| `SRG-APP-000505-NDM-000322` | II | Record the start and end time of each administrator session. | FortiManager event log (own audit records) |
| `SRG-APP-000092-NDM-000224` | II | Start session auditing at startup. | FortiManager event log (own audit records) |

**Uses.** `fmg-203` and `admin-201`.

**Configure.**

1. Turn on the local event log at the information level.

   ```text
   config system locallog disk setting
       set status enable
       set severity information
   end
   ```

**Positive test.** Make a local test account, `<LAB_LOCAL>`, with the commands of Lab 2.3, step 4. Change its profile from `Restricted_User` to `Standard_User`, which is another predefined profile, and back. Log on with it, and try a function that its profile does not grant, for example System Settings. A profile hides what it does not grant (CLI Reference, `admin profile`), so the unit may offer nothing to try: record what the build shows and what it logs. Then try to change privileges with that account, because `SRG-APP-000495-NDM-000318` asks for a record of an attempt that fails as well as of one that succeeds. Look for the list of administrators in the GUI, and over SSH type `config system admin user` and try to give `<LAB_LOCAL>` the profile `Super_User`. The reference puts CLI access under the permission for the system settings, so the unit may refuse the SSH logon itself: record how far the account gets. Log off, fail one logon with a wrong password, and delete the account. The event log has a record for the creation of the account, for each change of its profile, and for its removal, and a record for the successful logon, the failed logon, and the logoff. Read what it holds for the attempt of `<LAB_LOCAL>` to change a profile. If the account reached the command or the pane and the unit refused the change without a record, that is a finding. For the disabling of an account (`SRG-APP-000028-NDM-000210`), the syntax of `admin user` in the CLI Reference has no option that disables an account. Look for one in the GUI of your build. If the build has one, disable an account and read the record. If it has none, record that an account is disabled on the authentication server, which then holds the record of it. Restart `fmg-203`: the event log has records from the start of the unit.

**Negative test.** Set the status of the local event log to `disable`, make the account `<LAB_LOCAL>` again with the commands of Lab 2.3, step 4, and confirm that no record is written. This shows that the records depend on the setting. Enable the log again.

**Evidence.** The event log records for each action, with their times, what the build offered for the function that the profile does not grant, for the attempt to change a profile, and for disabling an account, the records after the restart, what the event log held for the account that the negative test made, and the setting from `get system locallog disk setting`. Both values of step 1 are defaults in the CLI Reference, and `show` leaves a default out.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.8 — Audit record content: what, when, where, source, outcome, and who

**Goal.** Show that one event log record holds everything the SRG lists: what happened, when, where, from which source, with what outcome, and by whom.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000095-NDM-000225` | II | Records show what type of event occurred. | FortiManager event log (own audit records); Event log easier to read; CLI option enables JSON API event log for both request and response |
| `SRG-APP-000096-NDM-000226` | II | Records show when the event occurred. | FortiManager event log (own audit records) |
| `SRG-APP-000097-NDM-000227` | II | Records show where the event occurred. | FortiManager event log (own audit records) |
| `SRG-APP-000098-NDM-000228` | II | Records show the source of the event. | FortiManager event log (own audit records) |
| `SRG-APP-000099-NDM-000229` | II | Records show the outcome of the event. | FortiManager event log (own audit records) |
| `SRG-APP-000100-NDM-000230` | II | Records identify the person or process behind the event. | FortiManager event log (own audit records); Firewall policy creator exposed; Per-admin mode: sync page shows administrator name and timestamp; and 1 more |

**Uses.** `fmg-203` and `admin-201`.

**Configure.**

1. Keep the local event log on at the information level, as in Lab 2.7.

   ```text
   config system locallog disk setting
       set status enable
       set severity information
   end
   ```

2. Open the event log in the GUI under System Settings, cause one successful and one failed action, for example a policy change with your own account and a logon with a wrong password, and read the two records field by field.

**Positive test.** Each of the two records shows the type of event, the date and time, the part of the unit where it occurred, the source address, the outcome, and the administrator. In the GUI under Policy & Objects, the Last Modified field of the policy that you changed names `<ADMIN>` with the time of the change, and its Created Time field names who created it, by the New Features Guide for 7.2. A policy of the baseline came from the import of Lab 999.3, step 5, so record what that field holds for it, and create a new policy if you want to see your own name there.

**Negative test.** Look for a record that lacks one of the six items, among the records of this lab and of Lab 2.7. A record without one of them is a finding: note the event type and the missing item.

**Evidence.** The two records with each of the six items marked, the two fields of the changed policy, and any record that lacks an item.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.9 — Audit of changes and privileged commands: event log filters, revisions, and TACACS+ accounting

**Goal.** Show that every configuration change and every privileged command is recorded with its author, on the unit and on a system the administrator cannot change.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000080-NDM-000220` | II | Protect against an administrator falsely denying an action. | Event log filters for configuration changes; Device configuration revision history and revert; Workspace mode (ADOM and policy package locking); and 6 more |
| `SRG-APP-000343-NDM-000289` | II | Audit the execution of privileged functions. | Event log filters for configuration changes; TACACS+ accounting of CLI commands, configuration changes, and logins; CLI option enables JSON API event log for both request and response |
| `SRG-APP-000504-NDM-000321` | II | Audit privileged activities and other system-level access. | Event log filters for configuration changes |
| `SRG-APP-000381-NDM-000305` | II | Audit the enforcement of access restrictions on changes. | Event log filters for configuration changes; Device configuration revision history and revert; ADOM revision history; and 30 more |
| `SRG-APP-000101-NDM-000231` | II | Record the full text of privileged commands. | TACACS+ accounting of CLI commands, configuration changes, and logins |

**Uses.** `fmg-203`, `fgt-202`, `tacacs-201`, `ca-201`, and `admin-201`.

**Configure.**

1. Record configuration changes of every kind in the event log.

   ```text
   config system locallog disk filter
       set event enable
       set devcfg enable
       set dm enable
       set dvm enable
       set objcfg enable
       set scply enable
       set system enable
   end
   ```

2. Keep the revision history of each device, and let no ordinary profile revert or delete a revision. `<NUMBER>` is the number of revisions that the unit keeps for a device, from 1 to 250, and the reference gives 100 as the default. For the negative test, make the profile `lab-editor` and a local test account that holds it, because the baseline holds neither. A new profile grants nothing until a setting grants it (CLI Reference, `admin profile`). The profile can lock the ADOM and change the devices and the policy packages, and it can neither install nor revert or delete a revision. The reference calls those three permissions sub-settings of `device-manager`, so the block grants the Device Manager first and then withholds the three. Type `get` in the edit shell of the profile and keep the output: it lists every permission with its value.

   ```text
   config system dm
       set max-revs <NUMBER>
   end
   config system admin profile
       edit lab-editor
           set adom-lock read-write
           set device-manager read-write
           set policy-objects read-write
           set adom-policy-packages read-write
           set deploy-management none
           set config-revert none
           set device-revision-deletion none
   end
   config system admin user
       edit <LAB_EDITOR>
           set password <PASSWORD>
           set profileid lab-editor
           set adom lab-203
   end
   ```

3. Send the full text of CLI commands, the configuration changes, and the logons to the TACACS+ server. The accounting setting names an entry of `config system admin tacacs` (CLI Reference, `locallog tacacs+accounting setting`), and the baseline holds none, so make the entry first, as Lab 2.5, step 2 does. If `tacacs-201` takes TLS, the entry needs the CA certificate of `ca-201`, which the baseline does not hold: install it first with the `config system certificate ca` command of Lab 2.6, step 1. If the TACACS+ listener asks for a client certificate, make one as Lab 2.5, step 1 says, and add `set client-cert`. Set the port as Lab 2.5, step 2 says. If the server does not take TLS, leave out the last two lines of the entry, as Lab 2.5, step 2 says. Chapter 01 documents that the event log records configuration changes, and that the full command text comes from TACACS+ accounting.

   ```text
   config system admin tacacs
       edit tacacs-201
           set server 10.200.0.44
           set key <KEY>
           set authorization enable
           set protocol tls
           set ca-cert lab-ca-201
   end
   config system locallog tacacs+accounting setting
       set status enable
       set tacacs-name tacacs-201
   end
   config system locallog tacacs+accounting filter
       set cli-cmd-audit enable
       set config-change-audit enable
       set login-audit enable
   end
   ```

**Positive test.** Change an object, change a policy, and install to `fgt-202`. The event log has a record for each, with the administrator. The revision history of `fgt-202` has a new revision with its author. Enter three CLI commands with your own account `<ADMIN>`: `tacacs-201` has an accounting record with the full text of each. The CLI Reference does not say whether accounting covers an administrator whom the TACACS+ server did not authenticate. If no record arrives for `<ADMIN>`, record that, and make the account `<LAB_ADMIN_T>` with its lines of Lab 2.5, step 3, but with the profile `Super_User`, because the reference puts CLI access under the permission for the system settings. Log on with it over SSH, and enter the three commands again.

**Negative test.** Log on as `<LAB_EDITOR>`, and try to revert `fgt-202` to an earlier revision and to delete a revision: the unit refuses both or does not offer them. Read what the event log records for the attempts. Then set `config-revert read-write` and `device-revision-deletion read-write` in the profile, and log on again: the unit now offers both, which shows that these two settings decide. Stop `tacacs-201` and enter a CLI command: the event log still records the change, and the full command text is missing on the server. Record that as the reason the server must be available.

**Evidence.** The filter, the `dm`, the profile and the account of step 2, the TACACS+ entry with the CA certificate if you installed it, and the accounting settings from `show`, and from `get` where a value is the default, the account `<LAB_ADMIN_T>` from `show` if you made it, the event log records, the revision history of `fgt-202`, what `<LAB_EDITOR>` was refused and was later offered, and the accounting records on `tacacs-201`, with the account that each names, and a note whether the entry used TLS or the record of the limit of Lab 2.5, step 2.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), and start `tacacs-201` again.

### Lab 2.10 — Protecting and storing audit records: access, capacity, and alerts

**Goal.** Show that only an auditor's role can reach the event log, that the log has a defined size and a set action for a full log disk, that a trap and a message of the unit reach the SNMP manager and the mail server, and what the unit writes and sends when access to the event log is refused.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000119-NDM-000236` | II | Protect audit information from unauthorized modification. | Event log access restriction |
| `SRG-APP-000120-NDM-000237` | II | Protect audit information from unauthorized deletion. | Event log access restriction |
| `SRG-APP-000121-NDM-000238` | II | Protect audit tools from unauthorized access. | Event log access restriction |
| `SRG-APP-000357-NDM-000293` | II | Allocate audit record storage to meet the organization's requirements. | Event log storage and disk-full alerting; Time-base retention is configurable for the task monitor and event log |
| `SRG-APP-000360-NDM-000295` | II | Alert in real time on audit failure events. | Event log storage and disk-full alerting; Alert email (SMTP) |
| `SRG-APP-000795-NDM-000130` | II | Alert the defined roles when audit information is accessed, modified, or deleted without authorization. | Alert email (SMTP) |

**Uses.** `fmg-203`, `mail-202`, `nms-201`, and `admin-201`.

**Configure.**

1. Keep the system settings, which hold the event log, away from every profile except the auditors' and the security administrators'. The baseline holds neither a profile of the labs nor a test account, so make two profiles and a local test account for each. A new profile grants nothing until a setting grants it (CLI Reference, `admin profile`). `lab-readonly` is the profile of Lab 2.1, which reads the devices and the policy and gets no system setting. `lab-auditor` reads the system settings and gets nothing else. The event log belongs to the unit and not to one ADOM, so the account of the auditor has access to all ADOMs.

   ```text
   config system admin profile
       edit lab-readonly
           set system-setting none
           set device-manager read
           set policy-objects read
           set adom-policy-packages read
           set deploy-management none
       next
       edit lab-auditor
           set system-setting read
   end
   config system admin user
       edit <LAB_READER>
           set password <PASSWORD>
           set profileid lab-readonly
           set adom lab-203
       next
       edit <LAB_AUDITOR>
           set password <PASSWORD>
           set profileid lab-auditor
           set adom-access all
   end
   ```

2. Give the event log a quota, and set the level at which the log disk counts as full and what the unit does then. The CLI Reference gives the quota in GB, from 0 to 50, where 0 means no limit. It gives the level in percent, from 50 to 90, with 80 as the default. `set diskfull overwrite` is the default: the unit writes over the oldest records. With `nolog` it stops logging instead. `log-interval-disk-full` is the number of minutes between two event log records that say the disk is full. Take `<GB>`, `<PERCENT>`, and `<MINUTES>` from the storage requirement of your organization.

   ```text
   config system locallog disk setting
       set log-disk-quota <GB>
       set log-disk-full-percentage <PERCENT>
       set diskfull overwrite
   end
   config system locallog setting
       set log-interval-disk-full <MINUTES>
   end
   ```

3. On 8.0.0 and later only, also limit the age of the records. Chapter 01 lists `log-max-days` as 8.0.0 and later, so release 7.6 does not have it. There the quota alone limits the local log, and the central log servers of Lab 2.11 keep the records for the required time. `<DAYS>` is the number of days that your organization keeps a record on the unit.

   ```text
   config system locallog disk setting
       set log-max-days <DAYS>
   end
   ```

4. Let the warnings reach someone who can act. The CLI Reference names two warnings for a full log disk. One is the event log record of step 2, which leaves the unit with the rest of the event log (Lab 2.11). The other is the SNMP trap `disk_low`, which says that the log disk is getting close to being full. Enable the SNMP agent, and give the unit the SNMPv3 user and the two passwords that Lab 999.1, step 6 planned on `nms-201`. A new user has every trap event enabled.

   ```text
   config system snmp sysinfo
       set status enable
   end
   config system snmp user
       edit <SNMP_USER>
           set security-level auth-priv
           set auth-proto sha256
           set auth-pwd <PASSWORD>
           set priv-proto aes256
           set priv-pwd <PASSWORD>
           set notify-hosts 10.200.0.49
   end
   ```

5. Give the unit its settings for email, and try an alert entry. The FortiManager 8.0.1 CLI Reference has `config system mail` for the mail servers of the unit and `config system alertemail` for the SMTP settings of alert email. It documents no command that says which event sends an email or who receives it. Its list of table sizes (`get system tablesize`) does name a table `system.alert-event` with a sub-table `alert-destination`, and the FortiAnalyzer 8.0.0 CLI Reference documents the command of that name for the sister product: an entry of `config system alert-event` reports a log message that matches it, by its level or by a text in it, to a destination of the type `mail`, `snmp`, or `syslog` (Volume CCII, Chapter 03, Lab 3.10, step 3). No text at hand says whether a FortiManager on release 7.6 takes that command. So enter the two commands below, and then type `config system alert-event`. If the build takes it, make an entry as that lab does, with `<FMG_EMAIL>` as the sender, `<ISSO_EMAIL>` as the recipient, `mail-202` as the mail server, and a text to match that you take from the record of the negative test. Both references tie alert email to DNS. The FortiManager CLI Reference says under `dns` that sending alert email uses DNS. The FortiAnalyzer reference says under `alert-event` that an alert email needs at least one DNS server, because the unit looks up the name of the SMTP server, and it makes no exception for a server that an entry names by its address, as the entries of this step do. Chapter 999 sets no DNS server on the unit. Volume CCI names the gateway, `10.200.0.33`, as the DNS server of the lab, and it has no step that sets up a name service there. So record the output of `get system dns` before you make the entry. If your network has a name server that `fmg-203` reaches, set it with `set primary` under `config system dns`, and record that too. Type `set ?` at each level, and record every line that the build refuses. If the build does not take the command, record that. The reference says that all variables of `alertemail` are required when authentication is enabled, so the block also sets the name of the sender, and the port keeps its default, 25. The reference names no TLS option under `alertemail`. If `mail-202` refuses a logon without STARTTLS, record that too.

   ```text
   config system mail
       edit mail-202
           set server 10.200.0.57
           set secure-option starttls
           set auth enable
           set user <MAIL_USER>
           set passwd <MAIL_PASSWORD>
   end
   config system alertemail
       set authentication enable
       set fromaddress <FMG_EMAIL>
       set fromname fmg-203
       set smtpserver 10.200.0.57
       set smtpuser <MAIL_USER>
       set smtppassword <MAIL_PASSWORD>
   end
   ```

**Positive test.** `get system locallog disk setting` shows the quota, the level, and the action. `<LAB_AUDITOR>` logs on and opens the event log under System Settings. `diagnose test connection mailserver mail-202 <FMG_EMAIL> <ISSO_EMAIL>` sends a test message, and it arrives in the mailbox of the ISSO on `mail-202`, so the unit can send mail. Then test the path of a trap. The lab does not fill the log disk: the level cannot be set below 50 percent of the disk, and the events of a lab do not come near it. Type `diagnose test application snmpd ?`. The CLI Reference lists test traps there, one of them for a log alert. Send the test trap that the build offers, and read it on `nms-201`.

**Negative test.** `<LAB_READER>` logs on: the unit does not offer the system settings, so the administrator cannot open the event log, clear it, or change its settings. A profile hides what it does not grant (CLI Reference, `admin profile`), so try to reach the event log another way: with the address of the pane that `<LAB_AUDITOR>` had open, and over SSH, because the reference puts CLI access under `system-setting` too. Record each attempt, and what the event log of the unit writes for it. `<LAB_AUDITOR>` can read the event log and cannot change a log setting, because the profile grants `read` only. While the log disk is below the level, `nms-201` receives no `disk_low` trap. Chapter 01 maps the alert on unauthorized access to audit information to the alert email, and the CLI Reference documents no setting for it. So record what leaves the unit when a refused attempt occurs: any email on `mail-202`, and any trap on `nms-201`. If the build took the alert entry of step 5, give it a phrase of the record of the refused attempt as its text, repeat the attempt, and look for the email in the mailbox of the ISSO. If an alert email arrives, record from the log of the SMTP server on `mail-202` whether the unit used STARTTLS for it: an entry of `config system mail` has an option for that, and `config system alertemail` has none in the CLI Reference. If the entry sends no email while the unit has no name server that answers (step 5), record both, and do not take the missing email as proof that the build sends none. If nothing but the record leaves the unit, the alert to the administrators and the ISSO must come from the central log server or from the SNMP manager. Record that as the result.

**Evidence.** The two profiles, the two accounts, and the `locallog`, `snmp`, `mail`, and `alertemail` settings from `show`, the output of `get system locallog disk setting`, of `get system alertemail`, and of `get system dns`, the test message on `mail-202` and the test trap on `nms-201` with their times, what the build did with `config system alert-event`, the refused attempts with the event log records for them, a note of what the build wrote and sent when access was refused, and for an alert email the line of the mail log that shows whether it came with STARTTLS.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

### Lab 2.11 — Off-loading the event log: syslog and FortiAnalyzer

**Goal.** Show that the unit's own event log reaches a central log server over TCP with TLS, and a FortiAnalyzer if the lab has one.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000515-NDM-000325` | II | Off-load audit records to a different system or media. | Sending FortiManager event logs to a syslog server; Sending FortiManager event logs to FortiAnalyzer; TACACS+ accounting of CLI commands, configuration changes, and logins; and 1 more |
| `SRG-APP-000516-NDM-000350` | I | Send log data to at least one central log server (two for boundary devices). | Sending FortiManager event logs to a syslog server; Sending FortiManager event logs to FortiAnalyzer; Add TLS-SSL support for local log SYSLOG forwarding; and 1 more |

**Uses.** `fmg-203`, `syslog-201a`, `syslog-201b`, `ca-201` for the first step, and `admin-201`. The FortiAnalyzer step also needs `faz-202` of Volume CCII, which is optional here.

**Configure.**

1. Send the event log to `syslog-201a` over TCP with TLS. `ca-201` issued the certificate of `syslog-201a` (Lab 999.1, step 5), and the baseline holds no CA certificate of `ca-201`. The syslog entry has no option that names a CA certificate (CLI Reference, `syslog`), and the reference does not say whether the unit checks the certificate of the server against the CA certificates under `config system certificate ca`. So install the CA certificate of `ca-201` first, with the `config system certificate ca` command of Lab 2.6, step 1, so that a unit that checks can do so. The negative test records what your release does. The server takes TLS on TCP port 6514 (Volume CCI, Lab 999.2), and the default of `set port` is 514, so set the port. `set peer-cert-cn` gives the common name of the certificate of the syslog server. The CLI Reference has both under `syslog`. `<SYSLOG_CN>` is that name in the certificate of `syslog-201a`. The unit sends its own messages at the level of `set severity` and above, and the default is `notification` (CLI Reference, `locallog syslogd setting`). The reference does not give the level of the logon and logoff records, so set `information`.

   ```text
   config system syslog
       edit syslog-201a
           set ip 10.200.0.45
           set port 6514
           set reliable enable
           set secure-connection enable
           set peer-cert-cn <SYSLOG_CN>
   end
   config system locallog syslogd setting
       set status enable
       set syslog-name syslog-201a
       set severity information
   end
   ```

2. Send it to `syslog-201b` as well, with port 6514 and with the common name of its own certificate, `<SYSLOG_CN_B>`. Use the second of the three settings that the CLI Reference names: `syslogd`, `syslogd2`, and `syslogd3`. The 7.6.9 CLI Reference has all three in every 7.6 patch (memo risk R11), but no lab has run them, so confirm that your build takes `syslogd2`. If it does not, record that the unit sends its own log to one syslog server, and use `faz-202` as the second destination (step 3).

   ```text
   config system syslog
       edit syslog-201b
           set ip 10.200.0.46
           set port 6514
           set reliable enable
           set secure-connection enable
           set peer-cert-cn <SYSLOG_CN_B>
   end
   config system locallog syslogd2 setting
       set status enable
       set syslog-name syslog-201b
       set severity information
   end
   ```

3. If the lab has `faz-202`, send the event log to it in real time as well, and authorize `fmg-203` on it as a log source. The default of `set severity` is `notification` here too (CLI Reference, `locallog fortianalyzer setting`), so set `information`, as for the syslog servers.

   ```text
   config system locallog fortianalyzer setting
       set status realtime
       set server 10.200.0.54
       set severity information
       set secure-connection enable
       set reliable enable
   end
   ```

**Positive test.** Run `diagnose test connection syslogserver syslog-201a`, and the same for `syslog-201b`, and keep the output. Log on and log off: the records appear on `syslog-201a` and on `syslog-201b` within seconds, received over TLS on TCP port 6514, with `fmg-203` as their source. With `faz-202`, the same records appear in its Log View.

**Negative test.** Give `syslog-201a` a certificate that `ca-201` did not issue, for example a self-signed one with the same common name, which you make on the server: a unit that checks the certificate of the server sends nothing to it, and a capture on `syslog-201a` shows no record from `fmg-203` in clear text or over UDP. The CLI Reference does not say how the unit checks that certificate, so record what your release does. Then give the server its own certificate back, set a wrong name with `set peer-cert-cn`, and record whether the unit still sends. The records reach `syslog-201b` all the while, which is what the second server is for.

**Evidence.** The CA certificate and the `syslog` and `locallog` settings from `show`, the output of the two connection tests, one record on `fmg-203` and the same record on `syslog-201a` and on `syslog-201b` with their times, and what the unit and the capture showed while `syslog-201a` had the other certificate and while the name was wrong.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), and give `syslog-201a` its own certificate back.

### Lab 2.12 — Time: authenticated NTP and time stamps

**Goal.** Show that `fmg-203` takes authenticated time from the lab's NTP servers, keeps comparing its clock with them, and stamps its records with a time that maps to UTC.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000920-NDM-000320` | II | Synchronize system clocks within and between systems. | NTP server |
| `SRG-APP-000925-NDM-000330` | II | Compare the internal clock with an authoritative time source at a defined frequency. | NTP server |
| `SRG-APP-000395-NDM-000347` | II | Authenticate NTP sources cryptographically. | NTP server; FortiManager supports NTPv4 with SHA-256 encryption |
| `SRG-APP-000116-NDM-000234` | II | Use the internal system clock for the time stamps of audit records. | NTP server |
| `SRG-APP-000374-NDM-000299` | II | Record time stamps that map to UTC. | NTP server |

**Uses.** `fmg-203`, `ntp-201a`, `ntp-201b`, and `admin-201`.

**Configure.**

1. Use `ntp-201a` with authentication and a SHA-256 key. `<ID>` and `<KEY>` are the key ID and the key that Lab 999.1, step 4 noted. The 7.6.9 CLI Reference lists the option `key-type` as added in 7.6.7, with `md5` as its default, so set it. The option `key-fmt`, from the same patch, says whether `<KEY>` is ASCII or hexadecimal. Its default is `ascii`, which matches the key of Lab 999.1, step 4, and the key has at most 63 characters. Set it all the same. `show` leaves it out because it is the default, so confirm with `get` in the server entry that it shows `sha256` and `ascii`. `minpoll` and `maxpoll` say how often the unit asks the server. Each is a power of 2 in seconds, and the defaults are 6 and 10, which is every 64 to 1,024 seconds. Keep the defaults, as the block does, or set the two values that give the frequency your organization defines.

   ```text
   config system ntp
       set status enable
       config ntpserver
           edit 1
               set server 10.200.0.47
               set authentication enable
               set key-type sha256
               set key-fmt ascii
               set key-id <ID>
               set key <KEY>
               set minpoll 6
               set maxpoll 10
           end
   end
   ```

2. Add `ntp-201b` (`10.200.0.48`) as server 2 in the same way.

**Positive test.** The time that `get system status` shows on `fmg-203` is within one second of `ntp-201a`. `get` in each server entry shows `minpoll` and `maxpoll`, which give the frequency at which the unit compares its clock with the server. Set the clock of `fmg-203` a few minutes off by hand: the unit corrects it from the server. An event log record written afterward carries a time that maps to UTC.

**Negative test.** Change the key on `fmg-203` to a wrong value: the unit no longer takes time from that server. Record how the unit shows it. Stop `ntp-201a`: the unit keeps time from `ntp-201b`.

**Evidence.** The NTP settings from `show`, the `status` from `get system ntp`, because `enable` is the default, the output of `get` in each server entry with the two poll intervals, the time comparisons, one event log record with its time, and the key type `sha256` and the key format `ascii` from `get` in each server entry.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), and start `ntp-201a` again.

### Lab 2.13 — Cryptography: strong ciphers, SNMPv3, and FIPS-CC mode

**Goal.** Show that management sessions use only strong protocols and ciphers, so that no password crosses the network in clear text, that SNMP is authenticated and encrypted, and that the unit can run in FIPS-CC mode.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000172-NDM-000259` | I | Transmit only encrypted representations of passwords. | HTTPS and SSH management encryption |
| `SRG-APP-000411-NDM-000330` | I | Protect the integrity of nonlocal maintenance sessions with a FIPS-validated HMAC. | HTTPS and SSH management encryption; FIPS-CC mode; FortiGate-to-FortiManager (FGFM) management tunnel; and 1 more |
| `SRG-APP-000412-NDM-000331` | I | Protect the confidentiality of remote maintenance sessions with FIPS-approved algorithms. | HTTPS and SSH management encryption; FIPS-CC mode; FortiGate-to-FortiManager (FGFM) management tunnel; and 6 more |
| `SRG-APP-000179-NDM-000265` | I | Use FIPS 140-2 approved algorithms for authentication to a cryptographic module. | HTTPS and SSH management encryption; FIPS-CC mode; SAML SSO supports SHA-256 and SHA-512 for both IdP and SP |
| `SRG-APP-000395-NDM-000310` | II | Authenticate SNMP messages with a FIPS-validated HMAC. | SNMPv3; Support higher authentication and encryption for SNMP v3 |

**Uses.** `fmg-203` with its hypervisor console, `nms-201`, and `admin-201`.

**Configure.**

1. Allow only TLS 1.2 and strong ciphers for HTTPS and SSH.

   ```text
   config system global
       set global-ssl-protocol tlsv1.2
       set ssl-low-encryption disable
       set enc-algorithm high
       set ssh-enc-algo aes256-ctr aes256-gcm@openssh.com
       set ssh-mac-algo hmac-sha2-256 hmac-sha2-512
   end
   ```

2. Enable the SNMP agent, and create an SNMPv3 user with SHA-2 authentication and AES privacy, for queries and notifications from `nms-201`. Chapter 01 lists these stronger choices as 7.6.0 and later. The CLI Reference gives the agent as off by default, and it lists `snmp` among the access types of a port, so the port needs it for a query. Use the user and the two passwords that Lab 999.1, step 6 planned on `nms-201`.

   ```text
   config system snmp sysinfo
       set status enable
   end
   config system snmp user
       edit <SNMP_USER>
           set security-level auth-priv
           set auth-proto sha256
           set auth-pwd <PASSWORD>
           set priv-proto aes256
           set priv-pwd <PASSWORD>
           set notify-hosts 10.200.0.49
           set queries enable
   end
   config system interface
       edit <PORT>
           set allowaccess https ssh snmp
   end
   ```

3. Enable FIPS-CC mode last, from the console, after you have taken a snapshot. Chapter 01 records that the mode can be enabled only there.

   ```text
   config system fips
       set status enable
   end
   ```

**Positive test.** From `admin-201`, an HTTPS session with TLS 1.2 and a strong cipher succeeds, and an SSH session with a current client succeeds. From `nms-201`, an SNMPv3 query with the user, SHA-256 authentication, and AES-256 privacy is answered. After step 3, the unit reports that FIPS-CC mode is enabled.

**Negative test.** From `admin-201`, try TLS 1.0 and TLS 1.1 against port 443, a low-strength cipher, and an SSH client limited to an old cipher, for example with `openssl s_client` and the options of your SSH client: the unit refuses each. A capture of a logon shows no password in clear text. From `nms-201`, a query with an SNMPv2c community, and one with a wrong authentication key, get no answer.

**Evidence.** The settings from `show`, and from `get system global` the values of `global-ssl-protocol`, `ssl-low-encryption`, and `enc-algorithm`, which step 1 sets to their defaults, the transcripts of the accepted and the refused handshakes, the SNMP queries, the capture, and the status output that shows FIPS-CC mode. The lab has no SAML identity provider (Chapter 999, P8) and tests no SAML setting: record the Chapter 01 row *SAML SSO supports SHA-256 and SHA-512 for both IdP and SP* as not tested in the lab, to be tested on the assessed deployment with an SSO administrator account.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4). After FIPS-CC mode this is required, not optional.

### Lab 2.14 — Change control for managed devices: device authorization, the FGFM tunnel, workspace, and workflow

**Goal.** Show that only an authorized device can be managed, that only an authorized administrator can change and install its configuration, and that a change is locked, approved, verified, and recorded.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000380-NDM-000304` | II | Enforce access restrictions on changes to the device configuration. | Administrator profiles (role-based access); Administrative domains (ADOMs); Device registration and authorization; and 165 more |
| `SRG-APP-000516-NDM-000335` | II | Enforce access restrictions on changes to the system components. | FortiGate-to-FortiManager (FGFM) management tunnel; Device registration and authorization; More secure request authorization with OAuth protocol; and 4 more |

**Uses.** `fmg-203`, `fgt-202`, `mail-202`, and `admin-201`, with two test administrators: an editor, who makes a change, and an approver. The registration test needs a FortiGate that no administrator added. The lab uses `fgt-202` for it, after its deletion from Device Manager. A second FortiGate serves as well, if you have one.

**Configure.**

1. Protect the tunnel to the managed devices, and refuse a device that was not added first. `fgt-202` is a virtual machine, so `fgfm-allow-vm` stays at `enable`, as Lab 999.3 set it. Chapter 01 lists that option for 7.6.3 and later, so leave the line out on an earlier build. A unit that manages hardware only keeps the default, `disable`.

   ```text
   config system global
       set fgfm-ssl-protocol tlsv1.2
       set fgfm-cert-exclusive enable
       set fgfm-deny-unknown enable
       set fgfm-allow-vm enable
   end
   config system admin setting
       set allow_register disable
       set unreg_dev_opt add_no_service
   end
   ```

2. Separate who may edit from who may install, and make the two test administrators, because the baseline holds neither a profile of the labs nor a test account. A new profile grants nothing until a setting grants it (CLI Reference, `admin profile`). The profile `lab-editor` can lock the ADOM and change the devices and the policy packages, and it can neither install nor revert or delete a revision. The reference calls `deploy-management` the permission for Install to Devices and a sub-setting of `device-manager`, so the block grants the Device Manager first and then withholds the install. Type `get` in the edit shell of the profile and keep the output: it lists every permission with its value. `<LAB_EDITOR>` holds that profile. `<APPROVER>` is the administrator name of the approver, who holds the predefined profile `Super_User` and so can install.

   ```text
   config system admin profile
       edit lab-editor
           set adom-lock read-write
           set device-manager read-write
           set policy-objects read-write
           set adom-policy-packages read-write
           set deploy-management none
           set config-revert none
           set device-revision-deletion none
   end
   config system admin user
       edit <LAB_EDITOR>
           set password <PASSWORD>
           set profileid lab-editor
           set adom lab-203
       next
       edit <APPROVER>
           set password <PASSWORD>
           set profileid Super_User
           set adom-access all
   end
   ```

3. Lock what an administrator changes, with workspace mode. The CLI Reference lists `workspace-mode` among the options that 8.0.1 changed, so type `set workspace-mode ?` first and record the values that your build offers. Run the tests of this mode before step 5: the lock test of the positive test, and the two install tests and the lock test of the negative test.

   ```text
   config system global
       set workspace-mode normal
   end
   ```

4. Give the unit the mail server for the notifications of the workflow, and give the account of the approver an email address. Then send a test message to the mailbox of the approver.

   ```text
   config system mail
       edit mail-202
           set server 10.200.0.57
           set secure-option starttls
           set auth enable
           set user <MAIL_USER>
           set passwd <MAIL_PASSWORD>
   end
   config system admin user
       edit <APPROVER>
           set email-address <APPROVER_EMAIL>
   end
   diagnose test connection mailserver mail-202 <FMG_EMAIL> <APPROVER_EMAIL>
   ```

5. For approval of changes, switch the unit to workflow mode, and give the ADOM an approval matrix with the approver, the mail server, and the administrator to notify. The CLI Reference describes `mail-server` as the address or the host name of the mail server. The lab uses the name of the entry of step 4, which is also the name of the host. A host name needs a name server that knows it, and Chapter 999 gives the unit none. So if the unit refuses the name, or if no approval email arrives in the positive test, use `10.200.0.57`, and record which form the build takes.

   ```text
   config system global
       set workspace-mode workflow
   end
   config system workflow approval-matrix
       edit lab-203
           set mail-server mail-202
           set notify <APPROVER>
           config approver
               edit 1
                   set member <APPROVER>
               end
   end
   ```

6. Leave install verification on. Chapter 01 gives `set verify-install enable` under `config system dm`, and the CLI Reference gives that value as the default. Show it with `get`, because `show` leaves a default out.

   ```text
   get system dm
   ```

**Positive test.** In workspace mode (step 3), `<LAB_EDITOR>` locks the ADOM, changes a policy, saves, and unlocks. In workflow mode (step 5), `<LAB_EDITOR>` locks the ADOM, changes a policy, and submits the change for approval. `<APPROVER>` receives the notification on `mail-202`, approves, and installs the change to `fgt-202`. Read the installation log of that task, and record what it says about the verification of the installation against the configuration of the device. The event log and the revision history name both administrators.

**Negative test.** In workspace mode, before step 5, `<LAB_EDITOR>` tries to install: the unit refuses it or does not offer it. Still in that mode, set `deploy-management read-write` in the profile: the same administrator can now install, which shows that this one setting decides. Set `none` again. In each mode, `<APPROVER>` tries to change the ADOM that `<LAB_EDITOR>` holds locked: refused. In workflow mode, a change that the approver rejects is not installed. Run the registration test last, with your own account `<ADMIN>`, because it removes the managed device. Lock the ADOM `lab-203` first: the New Features Guide for 8.0 says that an administrator needed the lock to add a device in workspace mode until 8.0.0 added an option for it. The guide does not speak of a deletion, so record whether the build asks for the lock, and whether workflow mode asks for an approval of the deletion. On 7.6.3 and later, first set `fgfm-allow-vm disable` while `fgt-202` is still managed, record from `diagnose dvm device list` whether its tunnel stays up, and set `enable` again. Then delete `fgt-202` from Device Manager, in the GUI or with `diagnose dvm device delete lab-203 <DEVICE>`. The FortiGate still names `10.200.0.58` as its central management and tries to register, and its serial number is now unknown to the unit: `fmg-203` refuses it, and Device Manager lists no unauthorized device. Then set `fgfm-deny-unknown disable`. By the CLI Reference the FortiGate now appears as an unauthorized device, which shows that it was trying. With `unreg_dev_opt add_no_service` the unit adds such a device and denies its service requests, by the same reference: record what the event log of `fmg-203` and the central management status on `fgt-202` show for it. Delete that entry. On 7.6.3 and later, set `fgfm-allow-vm disable` as well. By the New Features Guides a new FortiGate-VM cannot register then, although unknown devices may. Record what the build does in each of the three cases.

**Evidence.** The `global`, `admin setting`, profile, administrator, `mail`, and approval matrix settings from `show`, the output of `get` for the profile and of `get system dm`, the values of `fgfm-ssl-protocol` and `allow_register` from `get system global` and `get system admin setting`, because the lab sets them to their defaults, the test message, the refused install and change, the install that the changed profile allowed, the notification and its approval, the installation log, the revision history of `fgt-202`, and, for each case of the registration test, the list of unauthorized devices and what the unit and the FortiGate showed.

**Return to baseline.** Restore the `baseline-203` snapshots of `fmg-203` and of `fgt-202` (Lab 999.4).

### Lab 2.15 — Configuration backup: scheduled, on demand, and encrypted

**Goal.** Show that the configuration is backed up to another system on a schedule and after a change, and that the backup is encrypted.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000516-NDM-000340` | II | Back up system-level information when changes occur. | Scheduled configuration backup; On-demand configuration backup; Device configuration revision history and revert; and 12 more |
| `SRG-APP-000516-NDM-000341` | II | Back up the system documentation when changes occur. | Scheduled configuration backup |

**Uses.** `fmg-203`, `files-201`, and `admin-201`.

**Configure.**

1. Schedule an encrypted backup to `files-201`. `<WEEK_DAYS>` is the days of the week of the backup, and `<HH:MM:SS>` is its time of day.

   ```text
   config system backup all-settings
       set status enable
       set protocol sftp
       set server 10.200.0.51
       set user <USER>
       set passwd <PASSWORD>
       set crptpasswd <ENCRYPTION_PASSWORD>
       set week_days <WEEK_DAYS>
       set time <HH:MM:SS>
   end
   ```

2. The SRG asks for a backup when changes occur. After a change, run the backup at once. The last argument is the password that protects the content of the file (`<crptpasswd>` in the CLI Reference, `backup`). The example of the reference leaves it out. For the scheduled backup the reference says that a password for the backup file is mandatory, and the FortiManager 7.4 New Features Guide says that from release 7.4.2 a backup with no password is not possible. So give the password here too.

   ```text
   execute backup all-settings sftp 10.200.0.51 <FILE> <USER> <PASSWORD> <ENCRYPTION_PASSWORD>
   ```

3. Keep the documents that describe the unit, such as the security plan and this lab's notes, with the backup files. No setting covers that part of the requirement.

**Positive test.** Change a setting and run the backup of step 2: a dated file appears on `files-201`. At the scheduled time, a second file appears. The negative test shows that both are encrypted.

**Negative test.** Run the backup of step 2 with a wrong password for `<USER>`: it fails, and the unit reports the failure. Open each of the two backup files without the encryption password: its content cannot be read. If the content of a file can be read, record that as a finding.

**Evidence.** The `backup` settings from `show`, and the `protocol` from `get system backup all-settings`, because `sftp` is the default, the list of backup files on `files-201` with their dates, the failed backup, what each of the two files showed when it was opened without the encryption password, and the place where the documents are kept.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), and delete the test backup files from `files-201`.

### Lab 2.16 — Software: supported release, security updates, and signed firmware

**Goal.** Show that `fmg-203` runs a release the vendor supports, that updates are installed within 30 days by a recorded procedure, that only a privileged administrator can install, and that the unit installs only a valid image.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-001035-NDM-000340` | I | Run hardware and software that the vendor supports. | FortiManager firmware upgrade; FortiManager introduces OS firmware levels Feature(F) and Mature(M); FortiManager firmware upgrade enhancements |
| `SRG-APP-000457-NDM-000352` | II | Install security-relevant firmware updates within 30 days. | FortiManager firmware upgrade; FortiManager setup wizard improvement with optional firmware upgrade step; FortiManager introduces OS firmware levels Feature(F) and Mature(M); and 1 more |
| `SRG-APP-000131-NDM-000243` | II | Install only patches and components with a verified digital signature. | FortiManager firmware upgrade |
| `SRG-APP-000133-NDM-000244` | II | Limit the privilege to change the software on the unit. | FortiManager firmware upgrade |
| `SRG-APP-000378-NDM-000302` | II | Prohibit software installation without explicit privileged status. | FortiManager firmware upgrade |

**Uses.** `fmg-203`, `files-201`, and `admin-201`.

**Configure.**

1. Record the release with `get system status`, and compare it with the vendor's list of supported releases. In the GUI under Firmware Management, choose a Mature (M) release where possible. Check the support contract with `diagnose fmupdate dbcontract` and `diagnose license list`.
2. Keep a patch record: for each security update, the date the vendor released it and the date you installed it. The requirement is met by this record, not by a setting.
3. To install a release, take the snapshot and a configuration backup first. The last argument of the backup command is the password that protects the content of the file (Lab 2.15, step 2). Download the image from the vendor with your own account, put it on `files-201`, and load it.

   ```text
   execute backup all-settings sftp 10.200.0.51 <FILE> <USER> <PASSWORD> <ENCRYPTION_PASSWORD>
   execute restore image sftp <IMAGE_PATH> 10.200.0.51 <USER> <PASSWORD>
   ```

4. For the negative test, make the profile `lab-readonly` and its local test account `<LAB_READER>` with their lines of the commands of Lab 2.10, step 1. The baseline holds neither. Leave the lines of `lab-auditor` and `<LAB_AUDITOR>` out: this lab does not use them.

**Positive test.** The release of `fmg-203` is on the vendor's list of supported releases, and the patch record shows each security update installed within 30 days. If you run step 3 as a privileged administrator, the unit installs the vendor's image and starts on the new release.

**Negative test.** `<LAB_READER>`, whose profile `lab-readonly` grants no system setting, cannot upgrade the unit: the upgrade is refused or not offered. Change one byte of a copy of the image and try to load the copy: the unit refuses it. If the unit accepts an altered image, record that as a finding.

**Evidence.** The output of `get system status` and of the two `diagnose` commands, the vendor's list with its date, the patch record, the profile and the account of step 4 from `show`, the refused upgrade, and the refused image.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4), unless the upgrade is meant to stay. In that case delete the account `<LAB_READER>` and then the profile `lab-readonly`, with `delete` in the shells of `config system admin user` and `config system admin profile`. Confirm with `show` that no test account and no profile of the labs is left, and take a new baseline (Lab 999.4). In both cases, delete the altered copy of the image from `files-201`. Delete the backup file and the image of step 3 there as well, unless the upgrade stays and your procedure keeps them.

### Lab 2.17 — Gaps: passwords checked against a list of compromised passwords

**Goal.** Confirm that FortiManager has no setting that checks a new password against a list of commonly used or compromised passwords, apply the compensating control, and record the disposition.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000845-NDM-000220` | II | Check new passwords against a list of commonly used, expected, or compromised passwords. | — |

**Uses.** `fmg-203`, `radius-201a`, `ca-201` for the second step, and `admin-201`.

**Configure.**

1. Confirm that no such setting exists. In the CLI, enter each of these contexts and type `set ?`, and search the output for an option that names a password list or a dictionary. Keep the output.

   ```text
   config system password-policy
       set ?
   end
   config system admin setting
       set ?
   end
   ```

2. Apply the compensating control that Chapter 01 names: meet the requirement on the authentication server. Make every administrator a RADIUS account. The baseline holds no CA certificate of `ca-201`, no profile `lab-readonly`, and no RADIUS entry, so use the commands of Lab 2.1, steps 2 and 3, which install the CA certificate and make the profile, the RADIUS entry, and the account `<LAB_ADMIN>`. The password of that administrator now lies on the authentication server, and the check against a list is the work of the system that holds the passwords there. `radius-201a` keeps its test administrators in a file of the server, where an operator writes each password (Volume CCI, Chapter 999), and nothing there checks a password against a list. So the lab shows where the password lies, and it cannot show the check. Name the system that holds the passwords of the administrators in your deployment, and take the proof of its list check from that system.
3. The one local account of last resort has no such check. Give it a long random password that a password manager generates, and record how it is stored.

**Positive test.** The `set ?` output shows no option for a password list. `<LAB_ADMIN>` logs on through `radius-201a`, and the log of the server shows the request, so the unit asked the server to check the password. If the system that holds the passwords in your deployment checks them against a list, change a password there to a listed one, and keep the refusal. The lab server has no such check, so with it this part stays open: record that.

**Negative test.** Make a local test account, `<LAB_LOCAL>`, with the commands of Lab 2.3, step 4, and give it a commonly used password of 15 characters that would meet the policy of Lab 2.4: `fmg-203` accepts it. That is the gap, and it is the reason local accounts are limited to the account of last resort.

**Evidence.** The `set ?` output of the two contexts, the CA certificate, the profile, the RADIUS entry, and the account of step 2 from `show`, the line of the log of `radius-201a` for the logon, the refusal on the system that holds the passwords, or a note that the lab server has no list check, the accepted common password on the local test account, and the disposition: an open finding with the compensating control.

**Return to baseline.** Restore the `baseline-203` snapshot of `fmg-203` (Lab 999.4).

## Lab Verification

Complete this sign-off once Labs 2.1 to 2.17 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and from the CLI Reference and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiManager NDM Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FMG-ND-000060 — SRG-APP-000033-NDM-000212

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000033-NDM-000212 |
| Rule ID | SV-FMG-APP-000033-NDM-000212r1 |
| STIG ID | FMG-ND-000060 |
| SRG ID | SRG-APP-000033-NDM-000212 |
| Severity | CAT I |
| Legacy IDs | SV-202017, V-202017 |
| Classification | Unclassified |

**Rule Title:** Assign a role or access level to each authenticated administrator.

**Discussion:**

Successful identification and authentication must not automatically give an entity full access to a network device or security domain. The lack of authorization-based access control could result in the immediate compromise and unauthorized access to sensitive information. All DOD systems must be properly configured to incorporate access control methods that do not rely solely on authentication for authorized access.

Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset or set of resources. Information systems use access control policies and enforcement mechanisms to implement this requirement. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization.

Some network devices are pre-configured with security groups. Other network devices enable operators to create custom security groups with custom permissions. For example, an ISSM may require read-only access to audit the network device. Operators may create an audit security group, define permissions and access levels for members of the group, and then assign the ISSM’s user persona to the audit security group. This is still considered privileged access, but the ISSM’s security group is more restrictive than the network administrator’s security group.

Network devices that rely on AAA brokers for authentication and authorization services may need to identify the available security groups or access levels available on the network devices and convey that information to the AAA operator. Once the AAA broker identifies the user persona on the centralized directory service, the user’s security group memberships can be retrieved. The AAA operator may need to create a mapping that links target security groups from the directory service to the appropriate security groups or access levels on the network device. Once these mappings are configured, authorizations can happen dynamically, based on each user’s directory service group membership.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what).

**CCIs:**

**CCI-000213**: Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3
- NIST SP 800-53A :: AC-3.1
- NIST SP 800-53 Revision 4 :: AC-3
- NIST SP 800-53 Revision 5 :: AC-3

### FMG-ND-000300 — SRG-APP-000153-NDM-000249

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000153-NDM-000249 |
| Rule ID | SV-FMG-APP-000153-NDM-000249r1 |
| STIG ID | FMG-ND-000300 |
| SRG ID | SRG-APP-000153-NDM-000249 |
| Severity | CAT II |
| Legacy IDs | SV-202054, V-202054 |
| Classification | Unclassified |

**Rule Title:** Authenticate each administrator before granting privileges by group or role.

**Discussion:**

To ensure individual accountability and prevent unauthorized access, administrators must be individually identified and authenticated.

Individual accountability mandates that each administrator is uniquely identified. A group authenticator is a shared account or some other form of authentication that allows multiple unique individuals to access the network device using a single account.

If a device allows or provides for group authenticators, it must first individually authenticate administrators prior to implementing group authenticator functionality.

Some devices may not have the need to provide a group authenticator; this is considered a matter of device design. In those instances where the device design includes the use of a group authenticator, this requirement will apply. This requirement applies to accounts created and managed on or by the network device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what).

**CCIs:**

**CCI-004045**: Require users to be individually authenticated before granting access to the shared accounts or resources.

- NIST SP 800-53 Revision 5 :: IA-2 (5)

### FMG-ND-000440 — SRG-APP-000329-NDM-000287

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000329-NDM-000287 |
| Rule ID | SV-FMG-APP-000329-NDM-000287r1 |
| STIG ID | FMG-ND-000440 |
| SRG ID | SRG-APP-000329-NDM-000287 |
| Severity | CAT II |
| Legacy IDs | SV-202092, V-202092 |
| Classification | Unclassified |

**Rule Title:** Enforce role-based access control over the defined subjects and objects.

**Discussion:**

Organizations can create specific roles based on job functions and the authorizations (i.e., privileges) to perform needed operations on organizational information systems associated with the organization-defined roles. When administrators are assigned to the organizational roles, they inherit the authorizations or privileges defined for those roles. RBAC simplifies privilege administration for organizations because privileges are not assigned directly to every administrator (which can be a significant number of individuals for mid- to large-size organizations) but are instead acquired through role assignments. RBAC can be implemented either as a mandatory or discretionary form of access control.

The RBAC policies and the subjects and objects are defined uniquely for each network device, so they cannot be specified in the requirement.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what).

**CCIs:**

**CCI-002169**: Enforce a role-based access control policy over defined subjects and objects based upon organization-defined roles and users authorized to assume such roles.

- NIST SP 800-53 Revision 4 :: AC-3 (7)
- NIST SP 800-53 Revision 5 :: AC-3 (7)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FMG-ND-000450 — SRG-APP-000340-NDM-000288

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000340-NDM-000288 |
| Rule ID | SV-FMG-APP-000340-NDM-000288r1 |
| STIG ID | FMG-ND-000450 |
| SRG ID | SRG-APP-000340-NDM-000288 |
| Severity | CAT I |
| Legacy IDs | SV-202093, V-202093 |
| Classification | Unclassified |

**Rule Title:** Keep non-privileged users from privileged functions and from changing safeguards.

**Discussion:**

Preventing non-privileged users from executing privileged functions mitigates the risk that unauthorized individuals or processes may gain unnecessary access to information or privileges.

Privileged functions include, for example, establishing accounts, performing system integrity checks, or administering cryptographic key management activities. Non-privileged users are individuals that do not possess appropriate authorizations.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what).

**CCIs:**

**CCI-002235**: Prevent non-privileged users from executing privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (10)
- NIST SP 800-53 Revision 5 :: AC-6 (10)

### FMG-ND-000430 — SRG-APP-000231-NDM-000271

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000231-NDM-000271 |
| Rule ID | SV-FMG-APP-000231-NDM-000271r1 |
| STIG ID | FMG-ND-000430 |
| SRG ID | SRG-APP-000231-NDM-000271 |
| Severity | CAT I |
| Legacy IDs | SV-202078, V-202078 |
| Classification | Unclassified |

**Rule Title:** Let only authorized administrators view or change the configuration and stored files.

**Discussion:**

This requirement is intended to address the confidentiality and integrity of system information at rest (e.g., network device rule sets) when it is located on a storage device within the network device or as a component of the network device. This protection is required to prevent unauthorized alteration, corruption, or disclosure of information when not stored directly on the network device.

Files on the network device or on removable media used by the device must have their permissions set to allow read or write access to those accounts that are specifically authorized to access or change them.  Note that different administrative accounts or roles will have varying levels of access.

File permissions must be set so that only authorized administrators can read or change their contents.  Whenever files are written to removable media and the media removed from the device, the media must be handled appropriately for the classification and sensitivity of the data stored on the device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.1](#lab-21--roles-and-adoms-who-may-see-and-change-what).

**CCIs:**

**CCI-001199**: Protects the confidentiality and/or integrity of organization-defined information at rest.

- NIST SP 800-53 :: SC-28
- NIST SP 800-53A :: SC-28.1
- NIST SP 800-53 Revision 4 :: SC-28
- NIST SP 800-53 Revision 5 :: SC-28

### FMG-ND-000070 — SRG-APP-000038-NDM-000213

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000038-NDM-000213 |
| Rule ID | SV-FMG-APP-000038-NDM-000213r1 |
| STIG ID | FMG-ND-000070 |
| SRG ID | SRG-APP-000038-NDM-000213 |
| Severity | CAT II |
| Legacy IDs | SV-202018, V-202018 |
| Classification | Unclassified |

**Rule Title:** Control the flow of management information by approved policy.

**Discussion:**

A mechanism to detect and prevent unauthorized communication flow must be configured or provided as part of the system design. If management information flow is not enforced based on approved authorizations, the network device may become compromised. Information flow control regulates where management information is allowed to travel within a network device. The flow of all management information must be monitored and controlled so it does not introduce any unacceptable risk to the network device or data.

Application-specific examples of enforcement occur in systems that employ rule sets or establish configuration settings that restrict information system services or message-filtering capability based on message content (e.g., implementing key word searches or using document characteristics).

Applications providing information flow control must be able to enforce approved authorizations for controlling the flow of management information within the system in accordance with applicable policy.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FMG-ND-000550 — SRG-APP-000408-NDM-000314

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000408-NDM-000314 |
| Rule ID | SV-FMG-APP-000408-NDM-000314r1 |
| STIG ID | FMG-ND-000550 |
| SRG ID | SRG-APP-000408-NDM-000314 |
| Severity | CAT II |
| Legacy IDs | SV-202116, V-202116 |
| Classification | Unclassified |

**Rule Title:** Restrict maintenance functions to authorized personnel.

**Discussion:**

There are security-related issues arising from software brought into the network device specifically for diagnostic and repair actions (e.g., a software packet sniffer installed on a device in order to troubleshoot system traffic, or a vendor installing or running a diagnostic application in order to troubleshoot an issue with a vendor-supported device). If maintenance tools are used by unauthorized personnel, they may accidentally or intentionally damage or compromise the system.

This requirement addresses security-related issues associated with maintenance tools used specifically for diagnostic and repair actions on organizational network devices. Maintenance tools can include hardware, software, and firmware items. Maintenance tools are potential vehicles for transporting malicious code, either intentionally or unintentionally, into a facility and subsequently into organizational information systems. Maintenance tools can include, for example, hardware/software diagnostic test equipment and hardware/software packet sniffers. This requirement does not cover hardware/software components that may support information system maintenance yet are a part of the system (e.g., the software implementing "ping," "ls," "ipconfig," or the hardware and software implementing the monitoring port of an Ethernet switch).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-002883**: Restrict the use of maintenance tools to authorized personnel only.

- NIST SP 800-53 Revision 4 :: MA-3 (4)
- NIST SP 800-53 Revision 5 :: MA-3 (4)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FMG-ND-000750 — SRG-APP-000880-NDM-000290

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000880-NDM-000290 |
| Rule ID | SV-FMG-APP-000880-NDM-000290r1 |
| STIG ID | FMG-ND-000750 |
| SRG ID | SRG-APP-000880-NDM-000290 |
| Severity | CAT II |
| Legacy IDs | SV-264304, V-264304 |
| Classification | Unclassified |

**Rule Title:** Separate nonlocal maintenance sessions from other network sessions.

**Discussion:**

Nonlocal maintenance and diagnostic activities are conducted by individuals who communicate through either an external or internal network. Communications paths can be logically separated using encryption.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-004192**: Protect nonlocal maintenance sessions by separating the maintenance session from other network sessions with the system by logically separated communications paths.

- NIST SP 800-53 Revision 5 :: MA-4 (4) (b) (2)

### FMG-ND-000270 — SRG-APP-000142-NDM-000245

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000142-NDM-000245 |
| Rule ID | SV-FMG-APP-000142-NDM-000245r1 |
| STIG ID | FMG-ND-000270 |
| SRG ID | SRG-APP-000142-NDM-000245 |
| Severity | CAT I |
| Legacy IDs | SV-202049, V-202049 |
| Classification | Unclassified |

**Rule Title:** Prohibit unnecessary or nonsecure functions, ports, protocols, and services.

**Discussion:**

In order to prevent unauthorized connection of devices, unauthorized transfer of information, or unauthorized tunneling (i.e., embedding of data types within data types), organizations must disable unused or unnecessary physical and logical ports/protocols on information systems.

Network devices are capable of providing a wide variety of functions and services. Some of the functions and services provided by default may not be necessary to support essential organizational operations. Additionally, it is sometimes convenient to provide multiple services from a single component (e.g., email and web services); however, doing so increases risk over limiting the services provided by any one component.

To support the requirements and principles of least functionality, the network device must support the organizational requirements providing only essential capabilities and limiting the use of ports, protocols, and/or services to only those required, authorized, and approved. Some network devices have capabilities enabled by default; if these capabilities are not necessary, they must be disabled. If a particular capability is used, then it must be documented and approved.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-000382**: Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7
- NIST SP 800-53A :: CM-7.1 (iii)
- NIST SP 800-53 Revision 4 :: CM-7 b
- NIST SP 800-53 Revision 5 :: CM-7 b

### FMG-ND-000580 — SRG-APP-000435-NDM-000315

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000435-NDM-000315 |
| Rule ID | SV-FMG-APP-000435-NDM-000315r1 |
| STIG ID | FMG-ND-000580 |
| SRG ID | SRG-APP-000435-NDM-000315 |
| Severity | CAT II |
| Legacy IDs | SV-202119, V-202119 |
| Classification | Unclassified |

**Rule Title:** Protect the unit against known kinds of denial-of-service attack.

**Discussion:**

DoS is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

This requirement addresses the configuration of network devices to mitigate the impact of DoS attacks that have occurred or are ongoing on device availability. For each network device, known and potential DoS attacks must be identified and solutions for each type implemented. A variety of technologies exist to limit or, in some cases, eliminate the effects of DoS attacks (e.g., limiting processes or restricting the number of sessions the device opens at one time). Employing increased capacity and bandwidth, combined with service redundancy, may reduce the susceptibility to some DoS attacks.

The security safeguards cannot be defined at the DoD level because they vary according to the capabilities of the individual network devices and the security controls applied on the adjacent networks (for example, firewalls performing packet filtering to block DoS attacks).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FMG-ND-000010 — SRG-APP-000001-NDM-000200

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000001-NDM-000200 |
| Rule ID | SV-FMG-APP-000001-NDM-000200r1 |
| STIG ID | FMG-ND-000010 |
| SRG ID | SRG-APP-000001-NDM-000200 |
| Severity | CAT II |
| Legacy IDs | SV-202140, V-202140 |
| Classification | Unclassified |

**Rule Title:** Limit the concurrent sessions of each administrator account.

**Discussion:**

Device management includes the ability to control the number of administrators and management sessions that manage a device. Limiting the number of allowed administrators and sessions per administrator based on account type, role, or access type is helpful in limiting risks related to DoS attacks.

This requirement addresses concurrent sessions for administrative accounts and does not address concurrent sessions by a single administrator via multiple administrative accounts. The maximum number of concurrent sessions should be defined based upon mission needs and the operational environment for each system. At a minimum, limits must be set for SSH, HTTPS, account of last resort, and root account sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.2](#lab-22--the-management-path-trusted-hosts-local-in-policy-services-and-sessions).

**CCIs:**

**CCI-000054**: Limit the number of concurrent sessions for each organization-defined account and/or account type to an organization-defined number.

- NIST SP 800-53 :: AC-10
- NIST SP 800-53A :: AC-10.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-10
- NIST SP 800-53 Revision 5 :: AC-10

### FMG-ND-000080 — SRG-APP-000065-NDM-000214

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000065-NDM-000214 |
| Rule ID | SV-FMG-APP-000065-NDM-000214r1 |
| STIG ID | FMG-ND-000080 |
| SRG ID | SRG-APP-000065-NDM-000214 |
| Severity | CAT II |
| Legacy IDs | SV-202019, V-202019 |
| Classification | Unclassified |

**Rule Title:** Block logons for 15 minutes after three consecutive failed attempts.

**Discussion:**

By limiting the number of failed login attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout).

**CCIs:**

**CCI-000044**: Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a
- NIST SP 800-53A :: AC-7.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-7 a
- NIST SP 800-53 Revision 5 :: AC-7 a

### FMG-ND-000090 — SRG-APP-000068-NDM-000215

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000068-NDM-000215 |
| Rule ID | SV-FMG-APP-000068-NDM-000215r1 |
| STIG ID | FMG-ND-000090 |
| SRG ID | SRG-APP-000068-NDM-000215 |
| Severity | CAT II |
| Legacy IDs | SV-202020, V-202020 |
| Classification | Unclassified |

**Rule Title:** Show the DoD Notice and Consent Banner before granting access.

**Discussion:**

Display of the DoD-approved use notification before granting access to the network device ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout).

**CCIs:**

**CCI-000048**: Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a
- NIST SP 800-53A :: AC-8.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-8 a
- NIST SP 800-53 Revision 5 :: AC-8 a

### FMG-ND-000100 — SRG-APP-000069-NDM-000216

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000069-NDM-000216 |
| Rule ID | SV-FMG-APP-000069-NDM-000216r1 |
| STIG ID | FMG-ND-000100 |
| SRG ID | SRG-APP-000069-NDM-000216 |
| Severity | CAT II |
| Legacy IDs | SV-202021, V-202021 |
| Classification | Unclassified |

**Rule Title:** Keep the banner on screen until the administrator accepts it.

**Discussion:**

The banner must be acknowledged by the administrator prior to the device allowing the administrator access to the network device. This provides assurance that the administrator has seen the message and accepted the conditions for access. If the consent banner is not acknowledged by the administrator, DoD will not be in compliance with system use notifications required by law.

To establish acceptance of the network administration policy, a click-through banner at management session logon is required. The device must prevent further activity until the administrator executes a positive action to manifest agreement.

In the case of CLI access using a terminal client, entering the username and password when the banner is presented is considered an explicit action of acknowledgement. Entering the username, viewing the banner, then entering the password is also acceptable.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout).

**CCIs:**

**CCI-000050**: Retain the notification message or banner on the screen until users acknowledge the usage conditions and take explicit actions to log on to or further access the system.

- NIST SP 800-53 :: AC-8 b
- NIST SP 800-53A :: AC-8.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-8 b
- NIST SP 800-53 Revision 5 :: AC-8 b

### FMG-ND-000420 — SRG-APP-000190-NDM-000267

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000190-NDM-000267 |
| Rule ID | SV-FMG-APP-000190-NDM-000267r1 |
| STIG ID | FMG-ND-000420 |
| SRG ID | SRG-APP-000190-NDM-000267 |
| Severity | CAT I |
| Legacy IDs | SV-202074, V-202074 |
| Classification | Unclassified |

**Rule Title:** End a management session when it closes or after five minutes of inactivity.

**Discussion:**

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, de-allocating associated TCP/IP address/port pairs at the operating system level, or de-allocating networking assignments at the application level if multiple application sessions are using a single, operating system-level network connection. This does not mean that the device terminates all sessions or network access; it only ends the inactive session and releases the resources associated with that session.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.3](#lab-23--logon-protections-lockout-banners-and-session-timeout).

**CCIs:**

**CCI-001133**: Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10
- NIST SP 800-53A :: SC-10.1 (ii)
- NIST SP 800-53 Revision 4 :: SC-10
- NIST SP 800-53 Revision 5 :: SC-10

### FMG-ND-000320 — SRG-APP-000164-NDM-000252

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000164-NDM-000252 |
| Rule ID | SV-FMG-APP-000164-NDM-000252r1 |
| STIG ID | FMG-ND-000320 |
| SRG ID | SRG-APP-000164-NDM-000252 |
| Severity | CAT II |
| Legacy IDs | SV-202057, V-202057 |
| Classification | Unclassified |

**Rule Title:** Require passwords of at least 15 characters.

**Discussion:**

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password.

The shorter the password, the lower the number of possible combinations that must be tested before the password is compromised. Use of more characters in a password helps to increase exponentially the time and/or resources required to compromise the password.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000330 — SRG-APP-000166-NDM-000254

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000166-NDM-000254 |
| Rule ID | SV-FMG-APP-000166-NDM-000254r1 |
| STIG ID | FMG-ND-000330 |
| SRG ID | SRG-APP-000166-NDM-000254 |
| Severity | CAT II |
| Legacy IDs | SV-202059, V-202059 |
| Classification | Unclassified |

**Rule Title:** Require at least one uppercase character.

**Discussion:**

Use of a complex passwords helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password is, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000340 — SRG-APP-000167-NDM-000255

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000167-NDM-000255 |
| Rule ID | SV-FMG-APP-000167-NDM-000255r1 |
| STIG ID | FMG-ND-000340 |
| SRG ID | SRG-APP-000167-NDM-000255 |
| Severity | CAT II |
| Legacy IDs | SV-202060, V-202060 |
| Classification | Unclassified |

**Rule Title:** Require at least one lowercase character.

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000350 — SRG-APP-000168-NDM-000256

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000168-NDM-000256 |
| Rule ID | SV-FMG-APP-000168-NDM-000256r1 |
| STIG ID | FMG-ND-000350 |
| SRG ID | SRG-APP-000168-NDM-000256 |
| Severity | CAT II |
| Legacy IDs | SV-202061, V-202061 |
| Classification | Unclassified |

**Rule Title:** Require at least one numeric character.

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000360 — SRG-APP-000169-NDM-000257

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000169-NDM-000257 |
| Rule ID | SV-FMG-APP-000169-NDM-000257r1 |
| STIG ID | FMG-ND-000360 |
| SRG ID | SRG-APP-000169-NDM-000257 |
| Severity | CAT II |
| Legacy IDs | SV-202062, V-202062 |
| Classification | Unclassified |

**Rule Title:** Require at least one special character.

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000370 — SRG-APP-000170-NDM-000329

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000170-NDM-000329 |
| Rule ID | SV-FMG-APP-000170-NDM-000329r1 |
| STIG ID | FMG-ND-000370 |
| SRG ID | SRG-APP-000170-NDM-000329 |
| Severity | CAT II |
| Legacy IDs | SV-202063, V-202063 |
| Classification | Unclassified |

**Rule Title:** Require at least eight changed positions when a password changes.

**Discussion:**

If the application allows the user to consecutively reuse extensive portions of passwords, this increases the chances of password compromise by increasing the window of opportunity for attempts at guessing and brute-force attacks.

The number of changed characters refers to the number of changes required with respect to the total number of positions in the current password. In other words, characters may be the same within the two passwords; however, the positions of the like characters must be different.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.4](#lab-24--password-policy-length-character-classes-and-change-distance).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FMG-ND-000660 — SRG-APP-000516-NDM-000336

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000336 |
| Rule ID | SV-FMG-APP-000516-NDM-000336r1 |
| STIG ID | FMG-ND-000660 |
| SRG ID | SRG-APP-000516-NDM-000336 |
| Severity | CAT I |
| Legacy IDs | SV-202132, V-202132 |
| Classification | Unclassified |

**Rule Title:** Authenticate administrators through at least one authentication server (two for boundary devices).

**Discussion:**

Centralized management of authentication settings increases the security of remote and nonlocal access methods. This control is particularly important protection against the insider threat. With robust centralized management, audit records for administrator account access to the organization's network devices can be more readily analyzed for trends and anomalies. The alternative method of defining administrator accounts on each device exposes the device configuration to remote access authentication attacks and system administrators with multiple authenticators for each network device.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second authentication server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort).

**CCIs:**

**CCI-000370**: Manage configuration settings for organization-defined system components using organization-defined automated mechanisms.

- NIST SP 800-53 :: CM-6 (1)
- NIST SP 800-53A :: CM-6 (1).1
- NIST SP 800-53 Revision 4 :: CM-6 (1)
- NIST SP 800-53 Revision 5 :: CM-6 (1)

### FMG-ND-000310 — SRG-APP-000156-NDM-000250

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000156-NDM-000250 |
| Rule ID | SV-FMG-APP-000156-NDM-000250r1 |
| STIG ID | FMG-ND-000310 |
| SRG ID | SRG-APP-000156-NDM-000250 |
| Severity | CAT II |
| Legacy IDs | SV-202055, V-202055 |
| Classification | Unclassified |

**Rule Title:** Use replay-resistant authentication for network access to privileged accounts.

**Discussion:**

A replay attack may enable an unauthorized user to gain access to the application. Authentication sessions between the authenticator and the application validating the user credentials must not be vulnerable to a replay attack.

An authentication process resists replay attacks if it is impractical to achieve a successful authentication by recording and replaying a previous authentication message.

Techniques used to address this include protocols using nonces (e.g., numbers generated for a specific one-time use) or challenges (e.g., TLS, WS_Security). Additional techniques include time-synchronous or challenge-response one-time authenticators.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort).

**CCIs:**

**CCI-001941**: Implement replay-resistant authentication mechanisms for access to privileged accounts and/or non-privileged accounts.

- NIST SP 800-53 Revision 4 :: IA-2 (8)
- NIST SP 800-53 Revision 5 :: IA-2 (8)

### FMG-ND-000280 — SRG-APP-000148-NDM-000346

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000148-NDM-000346 |
| Rule ID | SV-FMG-APP-000148-NDM-000346r1 |
| STIG ID | FMG-ND-000280 |
| SRG ID | SRG-APP-000148-NDM-000346 |
| Severity | CAT II |
| Legacy IDs | SV-202051, V-202051 |
| Classification | Unclassified |

**Rule Title:** Keep only one local account, the account of last resort.

**Discussion:**

Authentication for administrative (privileged level) access to the device is required at all times. An account can be created on the device's local database for use when the authentication server is down or connectivity between the device and the authentication server is not operable. This account is referred to as the account of last resort since it is intended to be used as a last resort and when immediate administrative access is absolutely necessary.

The account of last resort logon credentials must be stored in a sealed envelope and kept in a safe. The safe must be periodically audited to verify the envelope remains sealed. The signature of the auditor and the date of the audit should be added to the envelope as a record. Administrators should secure the credentials and disable the root account (if possible) when not needed for system administration functions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.5](#lab-25--authentication-servers-and-the-account-of-last-resort).

**CCIs:**

**CCI-001358**: Establish privileged user accounts in accordance with a role-based access scheme; or an attribute-based access scheme.

- NIST SP 800-53 :: AC-2 (7) (a)
- NIST SP 800-53A :: AC-2 (7).1 (i)
- NIST SP 800-53 Revision 4 :: AC-2 (7) (a)
- NIST SP 800-53 Revision 5 :: AC-2 (7) (a)

**CCI-002111**: The organization identifies and selects the organization-defined information system account types of information system accounts which support organizational missions/business functions.

- NIST SP 800-53 Revision 4 :: AC-2 a

### FMG-ND-000290 — SRG-APP-000149-NDM-000247

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000149-NDM-000247 |
| Rule ID | SV-FMG-APP-000149-NDM-000247r1 |
| STIG ID | FMG-ND-000290 |
| SRG ID | SRG-APP-000149-NDM-000247 |
| Severity | CAT I |
| Legacy IDs | SV-237779, V-237779 |
| Classification | Unclassified |

**Rule Title:** Use DoD PKI as multifactor authentication for interactive logons.

**Discussion:**

Multi-factor authentication (MFA) is when two or more factors are used to confirm the identity of an individual who is requesting access to digital information resources. Valid factors include something the individual knows (e.g., username and password), something the individual has (e.g., a smartcard or token), or something the individual is (e.g., a fingerprint or biometric). Legacy information system environments only use a single factor for authentication, typically a username and password combination. Although two pieces of data are used in a username and password combination, this is still considered single factor because an attacker can obtain access simply by learning what the user knows. Common attacks against single-factor authentication are attacks on user passwords. These attacks include brute force password guessing, password spraying, and password credential stuffing. MFA, along with strong user account hygiene, helps mitigate against the threat of having account passwords discovered by an attacker. Even in the event of a password compromise, with MFA implemented and required for interactive login, the attacker still needs to acquire something the user has or replicate a piece of user’s biometric digital presence.

Private industry recognizes and uses a wide variety of MFA solutions. However, DoD public key infrastructure (PKI) is the only prescribed method approved for DoD organizations to implement MFA. For authentication purposes, centralized DoD certificate authorities (CA) issue PKI certificate key pairs (public and private) to individuals using the prescribed x.509 format. The private certificates that have been generated by the issuing CA are downloaded and saved to smartcards which, within DoD, are referred to as common access cards (CAC) or personal identity verification (PIV) cards. This happens at designated DoD badge facilities. The CA maintains a record of the corresponding public keys for use with PKI-enabled environments. Privileged user smartcards, or “alternate tokens”, function in the same manner, so this requirement applies to all interactive user sessions (authorized and privileged users).

Note: This requirement is used in conjunction with the use of a centralized authentication server (e.g., AAA, RADIUS, LDAP), a separate but equally important requirement. The MFA configuration of this requirement provides identification and the first phase of authentication (the challenge and validated response, thereby confirming the PKI certificate that was presented by the user). The centralized authentication server will provide the second phase of authentication (the digital presence of the PKI ID as a valid user in the requested security domain) and authorization. The centralized authentication server will map validated PKI identities to valid user accounts and determine access levels for authenticated users based on security group membership and role.  In cases where the centralized authentication server is not utilized by the network device for user authorization, the network device must map the authenticated identity to the user account for PKI-based authentication.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-000765**: Implement multifactor authentication for access to privileged accounts.

- NIST SP 800-53 :: IA-2 (1)
- NIST SP 800-53A :: IA-2 (1).1
- NIST SP 800-53 Revision 4 :: IA-2 (1)
- NIST SP 800-53 Revision 5 :: IA-2 (1)

### FMG-ND-000720 — SRG-APP-000820-NDM-000170

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000820-NDM-000170 |
| Rule ID | SV-FMG-APP-000820-NDM-000170r1 |
| STIG ID | FMG-ND-000720 |
| SRG ID | SRG-APP-000820-NDM-000170 |
| Severity | CAT II |
| Legacy IDs | SV-264294, V-264294 |
| Classification | Unclassified |

**Rule Title:** Implement multifactor authentication for access to privileged accounts.

**Discussion:**

The purpose of requiring a device that is separate from the system to which the user is attempting to gain access for one of the factors during multifactor authentication is to reduce the likelihood of compromising authenticators or credentials stored on the system. Adversaries may be able to compromise such authenticators or credentials and subsequently impersonate authorized users. Implementing one of the factors on a separate device (e.g., a hardware token), provides a greater strength of mechanism and an increased level of assurance in the authentication process.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-004046**: Implement multi-factor authentication for local; network; and/or remote access to privileged accounts; and/or non-privileged accounts such that one of the factors is provided by a device separate from the system gaining access.

- NIST SP 800-53 Revision 5 :: IA-2 (6) (a)

### FMG-ND-000400 — SRG-APP-000177-NDM-000263

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000177-NDM-000263 |
| Rule ID | SV-FMG-APP-000177-NDM-000263r1 |
| STIG ID | FMG-ND-000400 |
| SRG ID | SRG-APP-000177-NDM-000263 |
| Severity | CAT I |
| Legacy IDs | SV-237781, V-237781 |
| Classification | Unclassified |

**Rule Title:** Map each validated certificate to a unique user account.

**Discussion:**

Without mapping the PKI certificate to a unique user account, the ability to determine the identities of individuals or the status of their non-repudiation is considerably impacted during forensic analysis. A strength of using PKI as MFA is that it can help ensure only the assigned individual is using their associated user account. This can only be accomplished if the network device is configured to enforce the relationship which binds PKI certificates to unique user accounts.

Local accounts (accounts created, stored, and maintained locally on the network device) should be avoided in lieu of using a centrally managed directory service. Local accounts empower the same workgroup who will be operating the network infrastructure to also control and manipulate access methods, thus creating operational autonomy. This undesirable approach breaks the concept of separation of duties. Additionally, local accounts are susceptible to poor cyber hygiene because they create another user database that must be maintained by the operator, whose primary focus is on running the network. Such examples of poor hygiene include dormant accounts that are not disabled or deleted, employees who have left the organization but whose accounts are still present, periodic password and hash rotation, password complexity shortcomings, increased exposure to insider threat, etc. For reasons such as this, local users on network devices are frequently the targets of cyber-attacks. Instead, organizations should explore examples of centrally managed account services. These examples include the implementation of AAA concepts like the use of external RADIUS and LDAP directory service brokers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-000187**: For public key-based authentication, map the authenticated identity to the account of the individual or group.

- NIST SP 800-53 :: IA-5 (2)
- NIST SP 800-53A :: IA-5 (2).1
- NIST SP 800-53 Revision 4 :: IA-5 (2) (c)
- NIST SP 800-53 Revision 5 :: IA-5 (2) (a) (2)

**CCI-000764**: Uniquely identify and authenticate organizational users and associate that unique identification with processes acting on behalf of those users.

- NIST SP 800-53 :: IA-2
- NIST SP 800-53A :: IA-2.1
- NIST SP 800-53 Revision 4 :: IA-2
- NIST SP 800-53 Revision 5 :: IA-2

**CCI-000166**: Provide irrefutable evidence that an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by non-repudiation.

- NIST SP 800-53 :: AU-10
- NIST SP 800-53A :: AU-10.1
- NIST SP 800-53 Revision 4 :: AU-10
- NIST SP 800-53 Revision 5 :: AU-10

### FMG-ND-000390 — SRG-APP-000175-NDM-000262

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000175-NDM-000262 |
| Rule ID | SV-FMG-APP-000175-NDM-000262r1 |
| STIG ID | FMG-ND-000390 |
| SRG ID | SRG-APP-000175-NDM-000262 |
| Severity | CAT I |
| Legacy IDs | SV-237780, V-237780 |
| Classification | Unclassified |

**Rule Title:** Validate certificates with DoD-approved OCSP responders or CRLs.

**Discussion:**

Once issued by a DoD certificate authority (CA), public key infrastructure (PKI) certificates are typically valid for 3 years or shorter within the DoD. However, there are many reasons a certificate may become invalid before the prescribed expiration date. For example, an employee may leave or be terminated and still possess the smartcard on which the PKI certificates were stored. Another example is that a smartcard containing PKI certificates may become lost or stolen. A more serious issue could be that the CA or server which issued the PKI certificates has become compromised, thereby jeopardizing every certificate keypair that was issued by the CA. These examples of revocation use cases and many more can be researched further using Internet cybersecurity resources.

PKI user certificates presented as part of the identification and authentication criteria (e.g., DoD PKI as multi-factor authentication [MFA]) must be checked for validity by network devices. For example, valid PKI certificates are digitally signed by a trusted DoD certificate authority (CA). Additionally, valid PKI certificates are not expired, and valid certificates have not been revoked by a DoD CA.

Network devices can verify the validity of PKI certificates by checking with an authoritative CA. One method of checking the status of PKI certificates is to query databases referred to as certificate revocation lists (CRL). These are lists which are published, updated, and maintained by authoritative DoD CAs. For example, once certificates are expired or revoked, issuing CAs place the certificates on a certificate revocation list (CRL). Organizations can download these lists periodically (i.e. daily or weekly) and store them locally on the devices themselves or even onto another nearby local enclave resource. Storing them locally ensures revocation status can be checked even if Internet connectivity is severed at the enclave’s point of presence (PoP). However, CRLs can be rather large in storage size and further, the use of CRLs can be rather taxing on some computing resources.

Another method of validating certificate status is to use the online certificate status protocol (OCSP). Using OCSP, a requestor (i.e. the network device which the user is trying to authenticate to) sends a request to an authoritative CA challenging the validity of a certificate that has been presented for identification and authentication. The CA receives the request and sends a digitally signed response indicating the status of the user’s certificate as valid, revoked, or unknown. Network devices should only allow access for responses that indicate the certificates presented by the user were considered valid by an approved DoD CA. OCSP is the preferred method because it is fast, provides the most current status, and is lightweight.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-000185**: For public key-based authentication, validate certificates by constructing and verifying a certification path to an accepted trust anchor including checking certificate status information.

- NIST SP 800-53 :: IA-5 (2)
- NIST SP 800-53A :: IA-5 (2).1
- NIST SP 800-53 Revision 4 :: IA-5 (2) (a)
- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (1)

### FMG-ND-000740 — SRG-APP-000875-NDM-000280

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000875-NDM-000280 |
| Rule ID | SV-FMG-APP-000875-NDM-000280r1 |
| STIG ID | FMG-ND-000740 |
| SRG ID | SRG-APP-000875-NDM-000280 |
| Severity | CAT II |
| Legacy IDs | SV-264303, V-264303 |
| Classification | Unclassified |

**Rule Title:** Check certificate revocation for public key-based authentication.

**Discussion:**

Public key cryptography is a valid authentication mechanism for individuals, machines, and devices. For PKI solutions, status information for certification paths includes certificate revocation lists or certificate status protocol responses like OCSP. For PIV cards, certificate validation involves the construction and verification of a certification path to the Common Policy Root trust anchor, which includes certificate policy processing. Implementing a local cache of revocation data to support path discovery and validation also supports system availability in situations where organizations are unable to access revocation information via the network.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-004068**: For public key-based authentication, implement a local cache of revocation data to support path discovery and validation.

- NIST SP 800-53 Revision 5 :: IA-5 (2) (b) (2)

### FMG-ND-000760 — SRG-APP-000910-NDM-000300

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000910-NDM-000300 |
| Rule ID | SV-FMG-APP-000910-NDM-000300r1 |
| STIG ID | FMG-ND-000760 |
| SRG ID | SRG-APP-000910-NDM-000300 |
| Severity | CAT II |
| Legacy IDs | SV-264305, V-264305 |
| Classification | Unclassified |

**Rule Title:** Keep only approved trust anchors in the certificate stores.

**Discussion:**

Public key infrastructure (PKI) certificates are certificates with visibility external to organizational systems and certificates related to the internal operations of systems, such as application-specific time services. In cryptographic systems with a hierarchical structure, a trust anchor is an authoritative source (i.e., a certificate authority) for which trust is assumed and not derived. A root certificate for a PKI system is an example of a trust anchor. A trust store or certificate store maintains a list of trusted root certificates.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-004909**: Include only approved trust anchors in trust stores or certificate stores managed by the organization.

- NIST SP 800-53 Revision 5 :: SC-17 b

### FMG-ND-000690 — SRG-APP-000516-NDM-000344

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000344 |
| Rule ID | SV-FMG-APP-000516-NDM-000344r1 |
| STIG ID | FMG-ND-000690 |
| SRG ID | SRG-APP-000516-NDM-000344 |
| Severity | CAT II |
| Legacy IDs | SV-202139, V-202139 |
| Classification | Unclassified |

**Rule Title:** Obtain public key certificates from an approved service provider.

**Discussion:**

For user certificates, each organization obtains certificates from an approved, shared service provider, as required by OMB policy. For federal agencies operating a legacy public key infrastructure cross-certified with the Federal Bridge Certification Authority at medium assurance or higher, this Certification Authority will suffice.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.6](#lab-26--certificates-and-multifactor-authentication-pki-administrators-revocation-and-trust-anchors).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

**CCI-001159**: Issue public key certificates under an organization-defined certificate policy or obtain public key certificates from an approved service provider.

- NIST SP 800-53 :: SC-17
- NIST SP 800-53A :: SC-17.1
- NIST SP 800-53 Revision 4 :: SC-17
- NIST SP 800-53 Revision 5 :: SC-17 a

### FMG-ND-000020 — SRG-APP-000026-NDM-000208

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000026-NDM-000208 |
| Rule ID | SV-FMG-APP-000026-NDM-000208r1 |
| STIG ID | FMG-ND-000020 |
| SRG ID | SRG-APP-000026-NDM-000208 |
| Severity | CAT II |
| Legacy IDs | SV-202013, V-202013 |
| Classification | Unclassified |

**Rule Title:** Audit the creation of accounts.

**Discussion:**

Upon gaining access to a network device, an attacker will often first attempt to create a persistent method of reestablishing access. One way to accomplish this is to create a new account. Notification of account creation helps to mitigate this risk. Auditing account creation provides the necessary reconciliation that account management procedures are being followed. Without this audit trail, personnel without the proper authorization may gain access to critical network nodes.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-000018**: Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FMG-ND-000030 — SRG-APP-000027-NDM-000209

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000027-NDM-000209 |
| Rule ID | SV-FMG-APP-000027-NDM-000209r1 |
| STIG ID | FMG-ND-000030 |
| SRG ID | SRG-APP-000027-NDM-000209 |
| Severity | CAT II |
| Legacy IDs | SV-202014, V-202014 |
| Classification | Unclassified |

**Rule Title:** Audit the modification of accounts.

**Discussion:**

Since the accounts in the network device are privileged or system-level accounts, account management is vital to the security of the network device. Account management by a designated authority ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel with the appropriate and necessary privileges. Auditing account modification along with an automatic notification to appropriate individuals will provide the necessary reconciliation that account management procedures are being followed. If modifications to management accounts are not audited, reconciliation of account management procedures cannot be tracked.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-001403**: Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FMG-ND-000040 — SRG-APP-000028-NDM-000210

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000028-NDM-000210 |
| Rule ID | SV-FMG-APP-000028-NDM-000210r1 |
| STIG ID | FMG-ND-000040 |
| SRG ID | SRG-APP-000028-NDM-000210 |
| Severity | CAT II |
| Legacy IDs | SV-202015, V-202015 |
| Classification | Unclassified |

**Rule Title:** Audit the disabling of accounts.

**Discussion:**

Account management, as a whole, ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel. Auditing account disabling actions will support account management procedures. When device management accounts are disabled, user or service accessibility may be affected. Auditing also ensures authorized active accounts remain enabled and available for use when required.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-001404**: Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FMG-ND-000050 — SRG-APP-000029-NDM-000211

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000029-NDM-000211 |
| Rule ID | SV-FMG-APP-000029-NDM-000211r1 |
| STIG ID | FMG-ND-000050 |
| SRG ID | SRG-APP-000029-NDM-000211 |
| Severity | CAT II |
| Legacy IDs | SV-202016, V-202016 |
| Classification | Unclassified |

**Rule Title:** Audit the removal of accounts.

**Discussion:**

Account management, as a whole, ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel. Auditing account removal actions will support account management procedures. When device management accounts are terminated, user or service accessibility may be affected. Auditing also ensures authorized active accounts remain enabled and available for use when required.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-001405**: Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FMG-ND-000600 — SRG-APP-000495-NDM-000318

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000495-NDM-000318 |
| Rule ID | SV-FMG-APP-000495-NDM-000318r1 |
| STIG ID | FMG-ND-000600 |
| SRG ID | SRG-APP-000495-NDM-000318 |
| Severity | CAT II |
| Legacy IDs | SV-202121, V-202121 |
| Classification | Unclassified |

**Rule Title:** Audit attempts to modify administrator privileges.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FMG-ND-000120 — SRG-APP-000091-NDM-000223

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000091-NDM-000223 |
| Rule ID | SV-FMG-APP-000091-NDM-000223r1 |
| STIG ID | FMG-ND-000120 |
| SRG ID | SRG-APP-000091-NDM-000223 |
| Severity | CAT II |
| Legacy IDs | SV-202028, V-202028 |
| Classification | Unclassified |

**Rule Title:** Audit successful and unsuccessful attempts to access privileges.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the information system (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FMG-ND-000610 — SRG-APP-000503-NDM-000320

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000503-NDM-000320 |
| Rule ID | SV-FMG-APP-000503-NDM-000320r1 |
| STIG ID | FMG-ND-000610 |
| SRG ID | SRG-APP-000503-NDM-000320 |
| Severity | CAT II |
| Legacy IDs | SV-202123, V-202123 |
| Classification | Unclassified |

**Rule Title:** Audit successful and unsuccessful logon attempts.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FMG-ND-000630 — SRG-APP-000505-NDM-000322

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000505-NDM-000322 |
| Rule ID | SV-FMG-APP-000505-NDM-000322r1 |
| STIG ID | FMG-ND-000630 |
| SRG ID | SRG-APP-000505-NDM-000322 |
| Severity | CAT II |
| Legacy IDs | SV-202125, V-202125 |
| Classification | Unclassified |

**Rule Title:** Record the start and end time of each administrator session.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FMG-ND-000130 — SRG-APP-000092-NDM-000224

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000092-NDM-000224 |
| Rule ID | SV-FMG-APP-000092-NDM-000224r1 |
| STIG ID | FMG-ND-000130 |
| SRG ID | SRG-APP-000092-NDM-000224 |
| Severity | CAT II |
| Legacy IDs | SV-202029, V-202029 |
| Classification | Unclassified |

**Rule Title:** Start session auditing at startup.

**Discussion:**

If auditing is enabled late in the startup process, the actions of some start-up processes may not be audited. Some audit systems also maintain state information only available if auditing is enabled before a given process is created.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.7](#lab-27--audit-events-accounts-logons-and-privileges).

**CCIs:**

**CCI-001464**: Initiates session audits automatically at system start-up.

- NIST SP 800-53 :: AU-14 (1)
- NIST SP 800-53A :: AU-14 (1).1
- NIST SP 800-53 Revision 4 :: AU-14 (1)
- NIST SP 800-53 Revision 5 :: AU-14 (1)

### FMG-ND-000140 — SRG-APP-000095-NDM-000225

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000095-NDM-000225 |
| Rule ID | SV-FMG-APP-000095-NDM-000225r1 |
| STIG ID | FMG-ND-000140 |
| SRG ID | SRG-APP-000095-NDM-000225 |
| Severity | CAT II |
| Legacy IDs | SV-202030, V-202030 |
| Classification | Unclassified |

**Rule Title:** Records show what type of event occurred.

**Discussion:**

It is essential for security personnel to know what is being done, what was attempted, where it was done, when it was done, and by whom it was done in order to compile an accurate risk assessment. Associating event types with detected events in the application and audit logs provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured network device. Without this capability, it would be difficult to establish, correlate, and investigate the events leading up to an outage or attack.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-000130**: Ensure that audit records contain information that establishes what type of event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 a

### FMG-ND-000150 — SRG-APP-000096-NDM-000226

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000096-NDM-000226 |
| Rule ID | SV-FMG-APP-000096-NDM-000226r1 |
| STIG ID | FMG-ND-000150 |
| SRG ID | SRG-APP-000096-NDM-000226 |
| Severity | CAT II |
| Legacy IDs | SV-202031, V-202031 |
| Classification | Unclassified |

**Rule Title:** Records show when the event occurred.

**Discussion:**

It is essential for security personnel to know what is being done, what was attempted, where it was done, when it was done, and by whom it was done in order to compile an accurate risk assessment. Logging the date and time of each detected event provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured network device. In order to establish and correlate the series of events leading up to an outage or attack, it is imperative the date and time are recorded in all log records.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-000131**: Ensure that audit records containing information that establishes when the event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 b

### FMG-ND-000160 — SRG-APP-000097-NDM-000227

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000097-NDM-000227 |
| Rule ID | SV-FMG-APP-000097-NDM-000227r1 |
| STIG ID | FMG-ND-000160 |
| SRG ID | SRG-APP-000097-NDM-000227 |
| Severity | CAT II |
| Legacy IDs | SV-202032, V-202032 |
| Classification | Unclassified |

**Rule Title:** Records show where the event occurred.

**Discussion:**

In order to compile an accurate risk assessment and provide forensic analysis, it is essential for security personnel to know where events occurred, such as device hardware components, device software modules, session identifiers, filenames, host names, and functionality.

Associating information about where the event occurred within the network device provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-000132**: Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 c

### FMG-ND-000170 — SRG-APP-000098-NDM-000228

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000098-NDM-000228 |
| Rule ID | SV-FMG-APP-000098-NDM-000228r1 |
| STIG ID | FMG-ND-000170 |
| SRG ID | SRG-APP-000098-NDM-000228 |
| Severity | CAT II |
| Legacy IDs | SV-202033, V-202033 |
| Classification | Unclassified |

**Rule Title:** Records show the source of the event.

**Discussion:**

In order to compile an accurate risk assessment and provide forensic analysis, it is essential for security personnel to know the source of the event.  The source may be a component, module, or process within the device or an external session, administrator, or device.

Associating information about where the source of the event occurred provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-000133**: Ensure that audit records containing information that establishes the source of the event.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 d

### FMG-ND-000180 — SRG-APP-000099-NDM-000229

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000099-NDM-000229 |
| Rule ID | SV-FMG-APP-000099-NDM-000229r1 |
| STIG ID | FMG-ND-000180 |
| SRG ID | SRG-APP-000099-NDM-000229 |
| Severity | CAT II |
| Legacy IDs | SV-202034, V-202034 |
| Classification | Unclassified |

**Rule Title:** Records show the outcome of the event.

**Discussion:**

Without information about the outcome of events, security personnel cannot make an accurate assessment as to whether an attack was successful or if changes were made to the security state of the system.

Event outcomes can include indicators of event success or failure and event-specific results (e.g., the security state of the device after the event occurred). As such, they also provide a means to measure the impact of an event and help authorized personnel to determine the appropriate response.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-000134**: Ensure that audit records containing information that establishes the outcome of the event.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 e

### FMG-ND-000190 — SRG-APP-000100-NDM-000230

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000100-NDM-000230 |
| Rule ID | SV-FMG-APP-000100-NDM-000230r1 |
| STIG ID | FMG-ND-000190 |
| SRG ID | SRG-APP-000100-NDM-000230 |
| Severity | CAT II |
| Legacy IDs | SV-202035, V-202035 |
| Classification | Unclassified |

**Rule Title:** Records identify the person or process behind the event.

**Discussion:**

Without information that establishes the identity of the subjects (i.e., administrators or processes acting on behalf of administrators) associated with the events, security personnel cannot determine responsibility for the potentially harmful event.

Event identifiers (if authenticated or otherwise known) include, but are not limited to, user database tables, primary key values, user names, or process identifiers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.8](#lab-28--audit-record-content-what-when-where-source-outcome-and-who).

**CCIs:**

**CCI-001487**: Ensure that audit records containing information that establishes the identity of any individuals, subjects, or objects/entities associated with the event.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 f

### FMG-ND-000110 — SRG-APP-000080-NDM-000220

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000080-NDM-000220 |
| Rule ID | SV-FMG-APP-000080-NDM-000220r1 |
| STIG ID | FMG-ND-000110 |
| SRG ID | SRG-APP-000080-NDM-000220 |
| Severity | CAT II |
| Legacy IDs | SV-202025, V-202025 |
| Classification | Unclassified |

**Rule Title:** Protect against an administrator falsely denying an action.

**Discussion:**

This requirement supports non-repudiation of actions taken by an administrator and is required in order to maintain the integrity of the configuration management process. All configuration changes to the network device are logged, and administrators authenticate with two-factor authentication before gaining administrative access. Together, these processes will ensure the administrators can be held accountable for the configuration changes they implement.

To meet this requirement, the network device must log administrator access and activity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting).

**CCIs:**

**CCI-000166**: Provide irrefutable evidence that an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by non-repudiation.

- NIST SP 800-53 :: AU-10
- NIST SP 800-53A :: AU-10.1
- NIST SP 800-53 Revision 4 :: AU-10
- NIST SP 800-53 Revision 5 :: AU-10

### FMG-ND-000460 — SRG-APP-000343-NDM-000289

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000343-NDM-000289 |
| Rule ID | SV-FMG-APP-000343-NDM-000289r1 |
| STIG ID | FMG-ND-000460 |
| SRG ID | SRG-APP-000343-NDM-000289 |
| Severity | CAT II |
| Legacy IDs | SV-202094, V-202094 |
| Classification | Unclassified |

**Rule Title:** Audit the execution of privileged functions.

**Discussion:**

Misuse of privileged functions, either intentionally or unintentionally by authorized users, or by unauthorized external entities that have compromised information system accounts, is a serious and ongoing concern and can have significant adverse impacts on organizations. Auditing the use of privileged functions is one way to detect such misuse and identify the risk from insider threats and the advanced persistent threat.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting).

**CCIs:**

**CCI-002234**: Log the execution of privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (9)
- NIST SP 800-53 Revision 5 :: AC-6 (9)

### FMG-ND-000620 — SRG-APP-000504-NDM-000321

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000504-NDM-000321 |
| Rule ID | SV-FMG-APP-000504-NDM-000321r1 |
| STIG ID | FMG-ND-000620 |
| SRG ID | SRG-APP-000504-NDM-000321 |
| Severity | CAT II |
| Legacy IDs | SV-202124, V-202124 |
| Classification | Unclassified |

**Rule Title:** Audit privileged activities and other system-level access.

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FMG-ND-000520 — SRG-APP-000381-NDM-000305

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000381-NDM-000305 |
| Rule ID | SV-FMG-APP-000381-NDM-000305r1 |
| STIG ID | FMG-ND-000520 |
| SRG ID | SRG-APP-000381-NDM-000305 |
| Severity | CAT II |
| Legacy IDs | SV-202107, V-202107 |
| Classification | Unclassified |

**Rule Title:** Audit the enforcement of access restrictions on changes.

**Discussion:**

Without auditing the enforcement of access restrictions against changes to the device configuration, it will be difficult to identify attempted attacks, and an audit trail will not be available for forensic investigation for after-the-fact actions.

Enforcement actions are the methods or mechanisms used to prevent unauthorized changes to configuration settings. Enforcement action methods may be as simple as denying access to a file based on the application of file permissions (access restriction). Audit items may consist of lists of actions blocked by access restrictions or changes identified after the fact.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting).

**CCIs:**

**CCI-003938**: Automatically generate audit records of the enforcement actions.

- NIST SP 800-53 Revision 5 :: CM-5 (1) (b)

### FMG-ND-000200 — SRG-APP-000101-NDM-000231

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000101-NDM-000231 |
| Rule ID | SV-FMG-APP-000101-NDM-000231r1 |
| STIG ID | FMG-ND-000200 |
| SRG ID | SRG-APP-000101-NDM-000231 |
| Severity | CAT II |
| Legacy IDs | SV-202036, V-202036 |
| Classification | Unclassified |

**Rule Title:** Record the full text of privileged commands.

**Discussion:**

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

Organizations consider limiting the additional audit information to only that information explicitly needed for specific audit requirements. The additional information required is dependent on the type of information (i.e., sensitivity of the data and the environment within which it resides). At a minimum, the organization must audit full-text recording of privileged commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.9](#lab-29--audit-of-changes-and-privileged-commands-event-log-filters-revisions-and-tacacs-accounting).

**CCIs:**

**CCI-000135**: Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)
- NIST SP 800-53A :: AU-3 (1).1 (ii)
- NIST SP 800-53 Revision 4 :: AU-3 (1)
- NIST SP 800-53 Revision 5 :: AU-3 (1)

### FMG-ND-000220 — SRG-APP-000119-NDM-000236

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000119-NDM-000236 |
| Rule ID | SV-FMG-APP-000119-NDM-000236r1 |
| STIG ID | FMG-ND-000220 |
| SRG ID | SRG-APP-000119-NDM-000236 |
| Severity | CAT II |
| Legacy IDs | SV-202040, V-202040 |
| Classification | Unclassified |

**Rule Title:** Protect audit information from unauthorized modification.

**Discussion:**

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit network device activity.

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the network device must protect audit information from unauthorized modification.

This requirement can be achieved through multiple methods, which will depend upon system architecture and design. Some commonly employed methods include ensuring log files receive the proper file system permissions and limiting log data locations.

Network devices providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights that the user enjoys in order to make access decisions regarding the modification of audit data.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-000163**: Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FMG-ND-000230 — SRG-APP-000120-NDM-000237

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000120-NDM-000237 |
| Rule ID | SV-FMG-APP-000120-NDM-000237r1 |
| STIG ID | FMG-ND-000230 |
| SRG ID | SRG-APP-000120-NDM-000237 |
| Severity | CAT II |
| Legacy IDs | SV-202041, V-202041 |
| Classification | Unclassified |

**Rule Title:** Protect audit information from unauthorized deletion.

**Discussion:**

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the network device must protect audit information from unauthorized deletion. This requirement can be achieved through multiple methods, which will depend upon system architecture and design. Some commonly employed methods include: ensuring log files receive the proper file system permissions utilizing file system protections, restricting access, and backing up log data to ensure log data is retained.

Network devices providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights the user enjoys in order to make access decisions regarding the deletion of audit data.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-000164**: Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FMG-ND-000240 — SRG-APP-000121-NDM-000238

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000121-NDM-000238 |
| Rule ID | SV-FMG-APP-000121-NDM-000238r1 |
| STIG ID | FMG-ND-000240 |
| SRG ID | SRG-APP-000121-NDM-000238 |
| Severity | CAT II |
| Legacy IDs | SV-202042, V-202042 |
| Classification | Unclassified |

**Rule Title:** Protect audit tools from unauthorized access.

**Discussion:**

Protecting audit data also includes identifying and protecting the tools used to view and manipulate log data. Therefore, protecting audit tools is necessary to prevent unauthorized operation on audit data.

Network devices providing tools to interface with audit data will leverage user permissions and roles identifying the user accessing the tools and the corresponding rights the user enjoys in order to make access decisions regarding the access to audit tools.

Audit tools include, but are not limited to, vendor-provided and open source audit tools needed to successfully view and manipulate audit information system activity and records. Audit tools include custom queries and report generators.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-001493**: Protect audit tools from unauthorized access.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FMG-ND-000470 — SRG-APP-000357-NDM-000293

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000357-NDM-000293 |
| Rule ID | SV-FMG-APP-000357-NDM-000293r1 |
| STIG ID | FMG-ND-000470 |
| SRG ID | SRG-APP-000357-NDM-000293 |
| Severity | CAT II |
| Legacy IDs | SV-202098, V-202098 |
| Classification | Unclassified |

**Rule Title:** Allocate audit record storage to meet the organization's requirements.

**Discussion:**

In order to ensure network devices have a sufficient storage capacity in which to write the audit logs, they need to be able to allocate audit record storage capacity.  The task of allocating audit record storage capacity is usually performed during initial device setup if it is modifiable.

The value for the organization-defined audit record storage requirement will depend on the amount of storage available on the network device, the anticipated volume of logs, the frequency of transfer from the network device to centralized log servers, and other factors.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-001849**: Allocate audit log storage capacity to accommodate organization-defined audit log retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4
- NIST SP 800-53 Revision 5 :: AU-4

### FMG-ND-000480 — SRG-APP-000360-NDM-000295

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000360-NDM-000295 |
| Rule ID | SV-FMG-APP-000360-NDM-000295r1 |
| STIG ID | FMG-ND-000480 |
| SRG ID | SRG-APP-000360-NDM-000295 |
| Severity | CAT II |
| Legacy IDs | SV-202100, V-202100 |
| Classification | Unclassified |

**Rule Title:** Alert in real time on audit failure events.

**Discussion:**

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without a real-time alert, security personnel may be unaware of an impending failure of the audit capability and system operation may be adversely affected.

Alerts provide organizations with urgent messages. Real-time alerts provide these messages immediately (i.e., the time from event detection to alert occurs in seconds or less).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-001858**: Provide an alert in an organization-defined real-time-period to organization-defined personnel, roles, and/or locations when organization-defined audit failure events requiring real-time alerts occur.

- NIST SP 800-53 Revision 4 :: AU-5 (2)
- NIST SP 800-53 Revision 5 :: AU-5 (2)

### FMG-ND-000710 — SRG-APP-000795-NDM-000130

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000795-NDM-000130 |
| Rule ID | SV-FMG-APP-000795-NDM-000130r1 |
| STIG ID | FMG-ND-000710 |
| SRG ID | SRG-APP-000795-NDM-000130 |
| Severity | CAT II |
| Legacy IDs | SV-264293, V-264293 |
| Classification | Unclassified |

**Rule Title:** Alert the defined roles when audit information is accessed, modified, or deleted without authorization.

**Discussion:**

Audit information includes all information needed to successfully audit system activity, such as audit records, audit log settings, audit reports, and personally identifiable information. Audit logging tools are those programs and devices used to conduct system audit and logging activities. Protection of audit information focuses on technical protection and limits the ability to access and execute audit logging tools to authorized individuals. Physical protection of audit information is addressed by both media protection controls and physical and environmental protection controls.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.10](#lab-210--protecting-and-storing-audit-records-access-capacity-and-alerts).

**CCIs:**

**CCI-003831**: Alert organization-defined personnel or roles upon detection of unauthorized access, modification, or deletion of audit information.

- NIST SP 800-53 Revision 5 :: AU-9 b

### FMG-ND-000640 — SRG-APP-000515-NDM-000325

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000515-NDM-000325 |
| Rule ID | SV-FMG-APP-000515-NDM-000325r1 |
| STIG ID | FMG-ND-000640 |
| SRG ID | SRG-APP-000515-NDM-000325 |
| Severity | CAT II |
| Legacy IDs | SV-202127, V-202127 |
| Classification | Unclassified |

**Rule Title:** Off-load audit records to a different system or media.

**Discussion:**

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.11](#lab-211--off-loading-the-event-log-syslog-and-fortianalyzer). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.11](#lab-211--off-loading-the-event-log-syslog-and-fortianalyzer).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FMG-ND-000700 — SRG-APP-000516-NDM-000350

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000350 |
| Rule ID | SV-FMG-APP-000516-NDM-000350r1 |
| STIG ID | FMG-ND-000700 |
| SRG ID | SRG-APP-000516-NDM-000350 |
| Severity | CAT I |
| Legacy IDs | SV-213467, V-213467 |
| Classification | Unclassified |

**Rule Title:** Send log data to at least one central log server (two for boundary devices).

**Discussion:**

The aggregation of log data kept on a syslog server can be used to detect attacks and trigger an alert to the appropriate security personnel. The stored log data can be used to detect weaknesses in security that enable the network IA team to find and address these weaknesses before breaches can occur. Reviewing these logs, whether before or after a security breach, are important in showing whether someone is an internal employee or an outside threat.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second central log server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.11](#lab-211--off-loading-the-event-log-syslog-and-fortianalyzer). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.11](#lab-211--off-loading-the-event-log-syslog-and-fortianalyzer).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FMG-ND-000770 — SRG-APP-000920-NDM-000320

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000920-NDM-000320 |
| Rule ID | SV-FMG-APP-000920-NDM-000320r1 |
| STIG ID | FMG-ND-000770 |
| SRG ID | SRG-APP-000920-NDM-000320 |
| Severity | CAT II |
| Legacy IDs | SV-264307, V-264307 |
| Classification | Unclassified |

**Rule Title:** Synchronize system clocks within and between systems.

**Discussion:**

Time synchronization of system clocks is essential for the correct execution of many system services, including identification and authentication processes that involve certificates and time-of-day restrictions as part of access control. Denial of service or failure to deny expired credentials may result without properly synchronized clocks within and between systems and system components. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC. The granularity of time measurements refers to the degree of synchronization between system clocks and reference clocks, such as clocks synchronizing within hundreds of milliseconds or tens of milliseconds. Organizations may define different time granularities for system components. Time service can be critical to other security capabilities such as access control and identification and authentication depending on the nature of the mechanisms used to support the capabilities.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps).

**CCIs:**

**CCI-004922**: Synchronize system clocks within and between systems or system components.

- NIST SP 800-53 Revision 5 :: SC-45

### FMG-ND-000780 — SRG-APP-000925-NDM-000330

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000925-NDM-000330 |
| Rule ID | SV-FMG-APP-000925-NDM-000330r1 |
| STIG ID | FMG-ND-000780 |
| SRG ID | SRG-APP-000925-NDM-000330 |
| Severity | CAT II |
| Legacy IDs | SV-264308, V-264308 |
| Classification | Unclassified |

**Rule Title:** Compare the internal clock with an authoritative time source at a defined frequency.

**Discussion:**

Synchronization of internal system clocks with an authoritative source provides uniformity of time stamps for systems with multiple system clocks and systems connected over a network.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps).

**CCIs:**

**CCI-004923**: Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

### FMG-ND-000540 — SRG-APP-000395-NDM-000347

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000395-NDM-000347 |
| Rule ID | SV-FMG-APP-000395-NDM-000347r1 |
| STIG ID | FMG-ND-000540 |
| SRG ID | SRG-APP-000395-NDM-000347 |
| Severity | CAT II |
| Legacy IDs | SV-202112, V-202112 |
| Classification | Unclassified |

**Rule Title:** Authenticate NTP sources cryptographically.

**Discussion:**

If Network Time Protocol is not authenticated, an attacker can introduce a rogue NTP server. This rogue server can then be used to send incorrect time information to network devices, which will make log timestamps inaccurate and affect scheduled actions. NTP authentication is used to prevent this tampering by authenticating the time source.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FMG-ND-000210 — SRG-APP-000116-NDM-000234

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000116-NDM-000234 |
| Rule ID | SV-FMG-APP-000116-NDM-000234r1 |
| STIG ID | FMG-ND-000210 |
| SRG ID | SRG-APP-000116-NDM-000234 |
| Severity | CAT II |
| Legacy IDs | SV-202039, V-202039 |
| Classification | Unclassified |

**Rule Title:** Use the internal system clock for the time stamps of audit records.

**Discussion:**

In order to determine what is happening within the network infrastructure or to resolve and trace an attack, the network device must support the organization's capability to correlate the audit log data from multiple network devices to acquire a clear understanding of events. In order to correlate auditable events, time stamps are needed on all of the log records.

If the internal clock is not used, the system may not be able to provide time stamps for log messages. Additionally, externally generated time stamps may not be accurate. Applications can use the capability of an operating system or purpose-built module for this purpose.  (Note that the internal clock is required to be synchronized with authoritative time sources by other requirements.)

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps).

**CCIs:**

**CCI-000159**: Use internal system clocks to generate time stamps for audit records.

- NIST SP 800-53 :: AU-8
- NIST SP 800-53A :: AU-8.1
- NIST SP 800-53 Revision 4 :: AU-8 a
- NIST SP 800-53 Revision 5 :: AU-8 a

### FMG-ND-000490 — SRG-APP-000374-NDM-000299

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000374-NDM-000299 |
| Rule ID | SV-FMG-APP-000374-NDM-000299r1 |
| STIG ID | FMG-ND-000490 |
| SRG ID | SRG-APP-000374-NDM-000299 |
| Severity | CAT II |
| Legacy IDs | SV-202102, V-202102 |
| Classification | Unclassified |

**Rule Title:** Record time stamps that map to UTC.

**Discussion:**

If time stamps are not consistently applied and there is no common time reference, it is difficult to perform forensic analysis.

Time stamps generated by the application include date and time. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.12](#lab-212--time-authenticated-ntp-and-time-stamps).

**CCIs:**

**CCI-001890**: Record time stamps for audit records that use Coordinated Universal Time, have a fixed local time offset from Coordinated Universal Time, or that include the local time offset as part of the time stamp.

- NIST SP 800-53 Revision 4 :: AU-8 b
- NIST SP 800-53 Revision 5 :: AU-8 b

### FMG-ND-000380 — SRG-APP-000172-NDM-000259

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000172-NDM-000259 |
| Rule ID | SV-FMG-APP-000172-NDM-000259r1 |
| STIG ID | FMG-ND-000380 |
| SRG ID | SRG-APP-000172-NDM-000259 |
| Severity | CAT I |
| Legacy IDs | SV-202065, V-202065 |
| Classification | Unclassified |

**Rule Title:** Transmit only encrypted representations of passwords.

**Discussion:**

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

Network devices can accomplish this by making direct function calls to encryption modules or by leveraging operating system encryption capabilities.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode).

**CCIs:**

**CCI-000197**: For password-based authentication, transmit passwords only over cryptographically-protected channels.

- NIST SP 800-53 :: IA-5 (1) (c)
- NIST SP 800-53A :: IA-5 (1).1 (v)
- NIST SP 800-53 Revision 4 :: IA-5 (1) (c)
- NIST SP 800-53 Revision 5 :: IA-5 (1) (c)

### FMG-ND-000560 — SRG-APP-000411-NDM-000330

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000411-NDM-000330 |
| Rule ID | SV-FMG-APP-000411-NDM-000330r1 |
| STIG ID | FMG-ND-000560 |
| SRG ID | SRG-APP-000411-NDM-000330 |
| Severity | CAT I |
| Legacy IDs | SV-202117, V-202117 |
| Classification | Unclassified |

**Rule Title:** Protect the integrity of nonlocal maintenance sessions with a FIPS-validated HMAC.

**Discussion:**

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the Internet) or an internal network.

Currently, HMAC is the only FIPS-approved algorithm for generating and verifying message/data authentication codes in accordance with FIPS 198-1. Products that are FIPS 140-2 validated will have an HMAC that meets specification; however, the option must be configured for use as the only message authentication code used for authentication to cryptographic modules.

Separate requirements for configuring applications and protocols used by each application (e.g., SNMPv3, SSHv2, NTP, HTTPS, and other protocols and applications that require server/client authentication) are required to implement this requirement. Where SSH is used, the SSHv2 protocol suite is required because it includes Layer 7 protocols such as SCP and SFTP, which can be used for secure file transfers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode).

**CCIs:**

**CCI-002890**: Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)
- NIST SP 800-53 Revision 5 :: MA-4 (6)

### FMG-ND-000570 — SRG-APP-000412-NDM-000331

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000412-NDM-000331 |
| Rule ID | SV-FMG-APP-000412-NDM-000331r1 |
| STIG ID | FMG-ND-000570 |
| SRG ID | SRG-APP-000412-NDM-000331 |
| Severity | CAT I |
| Legacy IDs | SV-202118, V-202118 |
| Classification | Unclassified |

**Rule Title:** Protect the confidentiality of remote maintenance sessions with FIPS-approved algorithms.

**Discussion:**

This requires the use of secure protocols instead of their unsecured counterparts, such as SSH instead of telnet, SCP instead of FTP, and HTTPS instead of HTTP. If unsecured protocols (lacking cryptographic mechanisms) are used for sessions, the contents of those sessions will be susceptible to eavesdropping, potentially putting sensitive data (including administrator passwords) at risk of compromise and potentially allowing hijacking of maintenance sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode).

**CCIs:**

**CCI-003123**: Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)
- NIST SP 800-53 Revision 5 :: MA-4 (6)

### FMG-ND-000410 — SRG-APP-000179-NDM-000265

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000179-NDM-000265 |
| Rule ID | SV-FMG-APP-000179-NDM-000265r1 |
| STIG ID | FMG-ND-000410 |
| SRG ID | SRG-APP-000179-NDM-000265 |
| Severity | CAT I |
| Legacy IDs | SV-202072, V-202072 |
| Classification | Unclassified |

**Rule Title:** Use FIPS 140-2 approved algorithms for authentication to a cryptographic module.

**Discussion:**

Unapproved mechanisms that are used for authentication to the cryptographic module are not validated and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Network devices utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. However, authentication algorithms must configure security processes to use only FIPS-approved and NIST-recommended authentication algorithms.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

### FMG-ND-000530 — SRG-APP-000395-NDM-000310

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000395-NDM-000310 |
| Rule ID | SV-FMG-APP-000395-NDM-000310r1 |
| STIG ID | FMG-ND-000530 |
| SRG ID | SRG-APP-000395-NDM-000310 |
| Severity | CAT II |
| Legacy IDs | SV-202111, V-202111 |
| Classification | Unclassified |

**Rule Title:** Authenticate SNMP messages with a FIPS-validated HMAC.

**Discussion:**

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity. Bidirectional authentication provides stronger safeguards to validate the identity of other devices for connections that are of greater risk.

A local connection is any connection with a device communicating without the use of a network. A network connection is any connection with a device that communicates through a network (e.g., local area or wide area network, Internet). A remote connection is any connection with a device communicating through an external network (e.g., the Internet).

Because of the challenges of applying this requirement on a large scale, organizations are encouraged to only apply the requirement to those limited number (and type) of devices that truly need to support this capability.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.13](#lab-213--cryptography-strong-ciphers-snmpv3-and-fips-cc-mode).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FMG-ND-000510 — SRG-APP-000380-NDM-000304

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000380-NDM-000304 |
| Rule ID | SV-FMG-APP-000380-NDM-000304r1 |
| STIG ID | FMG-ND-000510 |
| SRG ID | SRG-APP-000380-NDM-000304 |
| Severity | CAT II |
| Legacy IDs | SV-202106, V-202106 |
| Classification | Unclassified |

**Rule Title:** Enforce access restrictions on changes to the device configuration.

**Discussion:**

Failure to provide logical access restrictions associated with changes to device configuration may have significant effects on the overall security of the system.

When dealing with access restrictions pertaining to change control, it should be noted that any changes to the hardware, software, and/or firmware components of the device can potentially have significant effects on the overall security of the device.

Accordingly, only qualified and authorized individuals should be allowed to obtain access to device components for the purposes of initiating changes, including upgrades and modifications.

Logical access restrictions include, for example, controls that restrict access to workflow automation, media libraries, abstract layers (e.g., changes implemented into third-party interfaces rather than directly into information systems), and change windows (e.g., changes occur only during specified times, making unauthorized changes easy to discover).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.14](#lab-214--change-control-for-managed-devices-device-authorization-the-fgfm-tunnel-workspace-and-workflow). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.14](#lab-214--change-control-for-managed-devices-device-authorization-the-fgfm-tunnel-workspace-and-workflow).

**CCIs:**

**CCI-001813**: Enforce access restrictions using organization-defined mechanisms.

- NIST SP 800-53 Revision 4 :: CM-5 (1)
- NIST SP 800-53 Revision 5 :: CM-5 (1) (a)

### FMG-ND-000650 — SRG-APP-000516-NDM-000335

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000335 |
| Rule ID | SV-FMG-APP-000516-NDM-000335r1 |
| STIG ID | FMG-ND-000650 |
| SRG ID | SRG-APP-000516-NDM-000335 |
| Severity | CAT II |
| Legacy IDs | SV-202131, V-202131 |
| Classification | Unclassified |

**Rule Title:** Enforce access restrictions on changes to the system components.

**Discussion:**

Changes to the hardware or software components of the network device can have significant effects on the overall security of the network. Therefore, only qualified and authorized individuals should be allowed administrative access to the network device for implementing any changes or upgrades. This requirement applies to updates of the application files, configuration, ACLs, and policy filters.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.14](#lab-214--change-control-for-managed-devices-device-authorization-the-fgfm-tunnel-workspace-and-workflow). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.14](#lab-214--change-control-for-managed-devices-device-authorization-the-fgfm-tunnel-workspace-and-workflow).

**CCIs:**

**CCI-000345**: Enforce logical access restrictions associated with changes to the system.

- NIST SP 800-53 :: CM-5
- NIST SP 800-53A :: CM-5.1
- NIST SP 800-53 Revision 4 :: CM-5
- NIST SP 800-53 Revision 5 :: CM-5

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FMG-ND-000670 — SRG-APP-000516-NDM-000340

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000340 |
| Rule ID | SV-FMG-APP-000516-NDM-000340r1 |
| STIG ID | FMG-ND-000670 |
| SRG ID | SRG-APP-000516-NDM-000340 |
| Severity | CAT II |
| Legacy IDs | SV-202136, V-202136 |
| Classification | Unclassified |

**Rule Title:** Back up system-level information when changes occur.

**Discussion:**

System-level information includes default and customized settings and security attributes, including ACLs that relate to the network device configuration, as well as software required for the execution and operation of the device. Information system backup is a critical step in ensuring system integrity and availability. If the system fails and there is no backup of the system-level information, a denial of service condition is possible for all who utilize this critical network component.

This control requires the network device to support the organizational central backup process for system-level information associated with the network device. This function may be provided by the network device itself; however, the preferred best practice is a centralized backup rather than each network device performing discrete backups.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.15](#lab-215--configuration-backup-scheduled-on-demand-and-encrypted). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.15](#lab-215--configuration-backup-scheduled-on-demand-and-encrypted).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

**CCI-000537**: Conduct backups of system-level information contained in the system per organization-defined frequency that is consistent with recovery time and recovery point objectives.

- NIST SP 800-53 :: CP-9 (b)
- NIST SP 800-53A :: CP-9.1 (v)
- NIST SP 800-53 Revision 4 :: CP-9 (b)
- NIST SP 800-53 Revision 5 :: CP-9 (b)

### FMG-ND-000680 — SRG-APP-000516-NDM-000341

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000516-NDM-000341 |
| Rule ID | SV-FMG-APP-000516-NDM-000341r1 |
| STIG ID | FMG-ND-000680 |
| SRG ID | SRG-APP-000516-NDM-000341 |
| Severity | CAT II |
| Legacy IDs | SV-202137, V-202137 |
| Classification | Unclassified |

**Rule Title:** Back up the system documentation when changes occur.

**Discussion:**

Information system backup is a critical step in maintaining data assurance and availability. Information system and security-related documentation contains information pertaining to system configuration and security settings. If this information were not backed up, and a system failure were to occur, the security settings would be difficult to reconfigure quickly and accurately. Maintaining a backup of information system and security-related documentation provides for a quicker recovery time when system outages occur.

This control requires the network device to support the organizational central backup process for user account information associated with the network device. This function may be provided by the network device itself; however, the preferred best practice is a centralized backup rather than each network device performing discrete backups.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.15](#lab-215--configuration-backup-scheduled-on-demand-and-encrypted). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.15](#lab-215--configuration-backup-scheduled-on-demand-and-encrypted).

**CCIs:**

**CCI-000539**: Conduct backups of system documentation, including security-related documentation, per an organization-defined frequency that is consistent with recovery time and recovery point objectives.

- NIST SP 800-53 :: CP-9 (c)
- NIST SP 800-53A :: CP-9.1 (vi)
- NIST SP 800-53 Revision 4 :: CP-9 (c)
- NIST SP 800-53 Revision 5 :: CP-9 (c)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FMG-ND-000790 — SRG-APP-001035-NDM-000340

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-001035-NDM-000340 |
| Rule ID | SV-FMG-APP-001035-NDM-000340r1 |
| STIG ID | FMG-ND-000790 |
| SRG ID | SRG-APP-001035-NDM-000340 |
| Severity | CAT I |
| Legacy IDs | SV-278996, V-278996 |
| Classification | Unclassified |

**Rule Title:** Run hardware and software that the vendor supports.

**Discussion:**

Unsupported software and systems must not be used because fixes to newly identified bugs will not be implemented by the vendor. The lack of support can result in potential vulnerabilities.

Software and systems at unsupported servicing levels or releases will not receive security updates for new vulnerabilities, which leaves them subject to exploitation.

When maintenance updates and patches are no longer available, software is no longer considered supported and must be upgraded or decommissioned.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-003376**: Replace system components when support for the components is no longer available from the developer, vendor, or manufacturer.

- NIST SP 800-53 Revision 4 :: SA-22 a
- NIST SP 800-53 Revision 5 :: SA-22 a

### FMG-ND-000590 — SRG-APP-000457-NDM-000352

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000457-NDM-000352 |
| Rule ID | SV-FMG-APP-000457-NDM-000352r1 |
| STIG ID | FMG-ND-000590 |
| SRG ID | SRG-APP-000457-NDM-000352 |
| Severity | CAT II |
| Legacy IDs | SV-256777, V-256777 |
| Classification | Unclassified |

**Rule Title:** Install security-relevant firmware updates within 30 days.

**Discussion:**

Security flaws with firmware are discovered daily. Vendors are constantly updating and patching their products to address newly discovered security vulnerabilities. Organizations (including any contractor to the organization) are required to promptly install security-relevant firmware updates. Flaws discovered during security assessments, continuous monitoring, incident response activities, or information system error handling must also be addressed expeditiously.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-002607**: Install security-relevant firmware updates within an organization-defined time period of the release of the updates.

- NIST SP 800-53 Revision 4 :: SI-2 c
- NIST SP 800-53 Revision 5 :: SI-2 c

### FMG-ND-000250 — SRG-APP-000131-NDM-000243

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000131-NDM-000243 |
| Rule ID | SV-FMG-APP-000131-NDM-000243r1 |
| STIG ID | FMG-ND-000250 |
| SRG ID | SRG-APP-000131-NDM-000243 |
| Severity | CAT II |
| Legacy IDs | SV-202047, V-202047 |
| Classification | Unclassified |

**Rule Title:** Install only patches and components with a verified digital signature.

**Discussion:**

Changes to any software components can have significant effects on the overall security of the network device. Verifying software components have been digitally signed using a certificate that is recognized and approved by the organization ensures the software has not been tampered with and has been provided by a trusted vendor.

Accordingly, patches, service packs, or application components must be signed with a certificate recognized and approved by the organization.

Verifying the authenticity of the software prior to installation validates the integrity of the patch or upgrade received from a vendor. This ensures the software has not been tampered with and has been provided by a trusted vendor. Self-signed certificates are disallowed by this requirement. The device should not have to verify the software again. This requirement does not mandate DOD certificates for this purpose; however, the certificate used to verify the software must be from an approved CA.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-003992**: Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

### FMG-ND-000260 — SRG-APP-000133-NDM-000244

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000133-NDM-000244 |
| Rule ID | SV-FMG-APP-000133-NDM-000244r1 |
| STIG ID | FMG-ND-000260 |
| SRG ID | SRG-APP-000133-NDM-000244 |
| Severity | CAT II |
| Legacy IDs | SV-202048, V-202048 |
| Classification | Unclassified |

**Rule Title:** Limit the privilege to change the software on the unit.

**Discussion:**

Changes to any software components of the network device can have significant effects on the overall security of the network. Therefore, only qualified and authorized individuals should be allowed administrative access to the network device for implementing any changes or upgrades. If the network device were to enable non-authorized users to make changes to software libraries, those changes could be implemented without undergoing testing, validation, and approval.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-001499**: Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)
- NIST SP 800-53A :: CM-5 (6).1
- NIST SP 800-53 Revision 4 :: CM-5 (6)
- NIST SP 800-53 Revision 5 :: CM-5 (6)

### FMG-ND-000500 — SRG-APP-000378-NDM-000302

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000378-NDM-000302 |
| Rule ID | SV-FMG-APP-000378-NDM-000302r1 |
| STIG ID | FMG-ND-000500 |
| SRG ID | SRG-APP-000378-NDM-000302 |
| Severity | CAT II |
| Legacy IDs | SV-202105, V-202105 |
| Classification | Unclassified |

**Rule Title:** Prohibit software installation without explicit privileged status.

**Discussion:**

Allowing anyone to install software, without explicit privileges, creates the risk that untested or potentially malicious software will be installed on the system. This requirement applies to code changes and upgrades for all network devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.16](#lab-216--software-supported-release-security-updates-and-signed-firmware).

**CCIs:**

**CCI-003980**: Allow user installation of software only with explicit privileged status.

- NIST SP 800-53 Revision 5 :: CM-11 (2)

### FMG-ND-000730 — SRG-APP-000845-NDM-000220

| Field | Value |
| --- | --- |
| Group ID | V-FMG-APP-000845-NDM-000220 |
| Rule ID | SV-FMG-APP-000845-NDM-000220r1 |
| STIG ID | FMG-ND-000730 |
| SRG ID | SRG-APP-000845-NDM-000220 |
| Severity | CAT II |
| Legacy IDs | SV-264299, V-264299 |
| Classification | Unclassified |

**Rule Title:** Check new passwords against a list of commonly used, expected, or compromised passwords.

**Discussion:**

Password-based authentication applies to passwords regardless of whether they are used in single-factor or multifactor authentication. Long passwords or passphrases are preferable over shorter passwords. Enforced composition rules provide marginal security benefits while decreasing usability. However, organizations may choose to establish certain rules for password generation (e.g., minimum character length for long passwords) under certain circumstances and can enforce this requirement in IA-5(1)(h). Account recovery can occur, for example, in situations when a password is forgotten. Cryptographically protected passwords include salted one-way cryptographic hashes of passwords. The list of commonly used, compromised, or expected passwords includes passwords obtained from previous breach corpuses, dictionary words, repetitive or sequential characters, and default manufacturer passwords. The list includes context-specific words, such as the name of the service, username, and derivatives thereof.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 2.17](#lab-217--gaps-passwords-checked-against-a-list-of-compromised-passwords). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 2.17](#lab-217--gaps-passwords-checked-against-a-list-of-compromised-passwords).

**CCIs:**

**CCI-004061**: For password-based authentication, verify when users create or update passwords, that the passwords are not found on the list of commonly-used, expected, or compromised passwords in IA-5 (1) (a).

- NIST SP 800-53 Revision 5 :: IA-5 (1) (b)

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the 79 Network Device Management SRG requirements of FortiManager in seventeen labs, on a FortiManager-VM that runs release 7.6.8 or a later 7.6 patch. Sixteen labs configure a setting and test it both ways. Lab 2.17 documents the one requirement the unit cannot meet: it has no check of new passwords against a list of compromised passwords. The labs also record the requirements that the unit meets only in part or by procedure: a password change of four characters, a revocation list that is imported by hand, the full text of commands only through TACACS+ accounting, one local account kept by review, and a warning for a full log disk that the CLI Reference documents as a trap and a logged event, with no documented setting that sends an email. One setting needs release 8.0: the age limit of the event log. NTP authentication with SHA-256 (from 7.6.7) is set on the lab unit, and TLS for TACACS+ (from 7.6.8) where `tacacs-201` takes it; otherwise Lab 2.5 records the limit.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

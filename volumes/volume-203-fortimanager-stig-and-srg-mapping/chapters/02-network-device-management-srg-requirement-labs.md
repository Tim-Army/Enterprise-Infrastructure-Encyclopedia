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

4. Limit the concurrent sessions, for the unit and for one account. `<NUMBER>` is the limit of your organization for the unit, from 1 to 256. Keep it above the number of sessions that you hold open yourself. The test account gets a limit of two.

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

2. Show the DoD Notice and Consent Banner before logon, and again after logon until the administrator accepts it. Use the approved text from your authorizing official.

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

## Summary and Completion Checklist

This chapter proves the 79 Network Device Management SRG requirements of FortiManager in seventeen labs, on a FortiManager-VM that runs release 7.6.8 or a later 7.6 patch. Sixteen labs configure a setting and test it both ways. Lab 2.17 documents the one requirement the unit cannot meet: it has no check of new passwords against a list of compromised passwords. The labs also record the requirements that the unit meets only in part or by procedure: a password change of four characters, a revocation list that is imported by hand, the full text of commands only through TACACS+ accounting, one local account kept by review, and a warning for a full log disk that the CLI Reference documents as a trap and a logged event, with no documented setting that sends an email. One setting needs release 8.0: the age limit of the event log. NTP authentication with SHA-256 (from 7.6.7) is set on the lab unit, and TLS for TACACS+ (from 7.6.8) where `tacacs-201` takes it; otherwise Lab 2.5 records the limit.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

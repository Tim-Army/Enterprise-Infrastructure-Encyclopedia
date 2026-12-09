# Chapter 04: Network Device Management SRG Requirement Labs

## Learning Objectives

- Prove each Network Device Management SRG requirement that this volume's tables cite on the Chapter 999 lab, with a positive and a negative test.
- Query the unit with SNMPv3 that uses SHA-2 authentication and AES privacy.
- Authenticate the NTP sources, and authenticate administrators through more than one authentication server.
- Back up the configuration to another system, and send the unit's own event log to a central log server.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Network Device Management SRG covers how an administrator reaches, authenticates to, and is held accountable on a network device. FortiAnalyzer is assessed against the Central Log Server SRG, which states most of those management requirements in its own words, so Chapter 01 maps only five NDM requirements: the ones the Central Log Server SRG does not cover. They are about the services a managed device depends on: SNMP, time, authentication servers, backup, and sending its own logs away.

Lab 4.1 covers the three services that answer or authenticate. Lab 4.2 covers the two that copy data off the unit.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

Chapter 01 lists 5 distinct Network Device Management SRG requirements for FortiAnalyzer. Each one has a lab in this chapter, so none is left without a test. The crosswalk in Chapter 02 also cites 21 NDM IDs that belong to Cisco rules. They are not requirements of FortiAnalyzer, and they have no lab.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 4.1 | 3 | Requirement lab: Management services: SNMPv3, authenticated NTP sources, and authentication servers |
| 4.2 | 2 | Requirement lab: Configuration backup and the unit's own logs to a central log server |

Every requirement here has a FortiAnalyzer setting behind it, so this chapter has requirement labs only. Each lab configures the setting, proves it with a positive test, and proves the control with a negative test.

## Design Considerations

- **These labs build on Chapter 03.** NTP authentication is configured in Lab 3.7 and RADIUS in Lab 3.1. The labs here prove the NDM wording of the requirement: every source authenticated, and more than one server.
- **Two servers where the SRG says two.** The SRG asks for at least one authentication server and one central log server, and for two of each on a boundary device. The lab configures two, so that the failure of one can be tested.
- **The lab unit runs FortiAnalyzer 7.6.8 or a later 7.6 patch.** NTP authentication with SHA-256 arrives in 7.6.7, as Lab 3.7 records, and TACACS+ over TLS in 7.6.8. If the release rejects any other option, type `set ?` in that context, use what the release offers, and record the difference as a finding.
- **Prove the copy, not only the setting.** The evidence for a backup is the file on `files-201`, and for logging it is the record on `syslog-201a`.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-fortianalyzer-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted, and, where a lab says so, from the CLI Reference.

The placeholders are:

- `<SNMP_USER>` for the SNMPv3 user.
- `<LAB_ADMIN>`, `<LAB_ADMIN_B>`, and `<LAB_ADMIN_T>` for the test administrators of `radius-201a`, `radius-201b`, and `tacacs-201` (Lab 999.1, steps 2 and 3).
- `<SECRET>` for the RADIUS secrets of Lab 999.1, step 2, `<KEY>` for the TACACS+ key of Lab 999.1, step 3, and `<PASSWORD>` for a password you generate for the run, and, in the `sftp` backup commands, the password of the account `<USER>` on `files-201` (Lab 999.1, step 7).
- `<USER>` for the account on `files-201` that takes the backups (Lab 999.1, step 7), and `<FILE>` for the name of the backup file.
- `<ENCRYPTION_PASSWORD>` for the password that encrypts the backup.
- `<SYSLOG_CN>` and `<SYSLOG_CN_B>` for the common names in the certificates of `syslog-201a` and `syslog-201b` (Lab 999.1, step 5).

Addresses are those of Chapter 999.

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes. The **Evidence** lines take the settings from `show`. From the root prompt it lists the whole configuration, and inside a `config` shell it lists that shell, in both cases only what differs from the default (CLI Reference, `show`). So `show` leaves out a value that equals the default, also one that a lab sets. Where such a value is evidence, the **Evidence** line names `get`: in an edit shell, or with a path such as `get system global`, it lists every variable with its value.

## Validation and Troubleshooting

Before each lab, confirm the baseline: `get system status` on `faz-202` shows the release, and `faz-202` answers a ping from `admin-201`. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| `nms-201` gets no SNMP answer | The user, the authentication key, or the privacy key differs between `nms-201` and `faz-202` | Compare both ends, and check `config system snmp user` |
| The backup does not arrive | The SFTP account or the directory on `files-201` is wrong | Log on to `files-201` with the same account by hand |
| No record arrives on `syslog-201a` | The server does not take TLS on TCP port 6514, the entry on `faz-202` names another port, `faz-202` does not hold the CA certificate of `ca-201`, `set peer-cert-cn` does not give the name in the certificate of the server, or the record is below the level of `set severity` | Check the listener on `syslog-201a`, the CA certificate under `config system certificate ca`, the port and the name under `config system syslog`, and the level under `config system locallog syslogd setting` |
| An administrator of a RADIUS server cannot log on | `faz-202` is not a client of that server, the secret differs, the server does not take RADIUS over TLS on TCP port 2083, the entry on `faz-202` names another port or no CA certificate, the server asks for a client certificate that the unit does not have, or no account on `faz-202` names the server | Check the client entry, the secret, and the listener on `radius-201a` and `radius-201b`, the protocol, the port, and the certificates under `config system admin radius`, and the account under `config system admin user` |
| `<LAB_ADMIN>` cannot log on while `radius-201a` is stopped | `radius-201b` does not hold that administrator, the password differs between the two servers, or the entry `radius-201a` on `faz-202` has no `set secondary-server` or a wrong `set secondary-secret` | Add the administrator to `radius-201b` with the same password (Lab 999.1, step 2), and check the entry under `config system admin radius` |
| A logon still works with the first server stopped, and you expected a failure | The second server answered | That is the wanted result; read in the log of `radius-201b` that it took the request |
| The administrator of `tacacs-201` cannot log on | `faz-202` is not a client of `tacacs-201`, the key differs, the server does not hold the administrator, the server gives no authorization, which `set authorization enable` asks for, or no account on `faz-202` names the server. With TLS: the server takes no TLS, the entry names another port than the TLS listener, or the server asks for a client certificate that the entry does not give | Check the client entry, the key, and the administrator on `tacacs-201`, the entry under `config system admin tacacs` (with TLS also `set protocol`, `set port`, `set ca-cert`, and `set client-cert`), and the account under `config system admin user`. If the logon works with `set authorization disable`, record that |

## Security and Best Practices

- Use an SNMP user, keys, and a backup password that exist only for the run, write them as `<SECRET>` in the evidence, and delete them in the cleanup.
- Encrypt the configuration backup, because it holds every secret of the unit.
- Do not send the unit's own log in clear text to test a failure. Break the certificate instead.
- Record the release and the build of `faz-202` with every result.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortianalyzer-feature-version-and-srg-map.md) and [Chapter 02](02-fortianalyzer-and-cisco-stig-crosswalk.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Network Device Management SRG V5R5, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiAnalyzer 8.0.0 CLI Reference*, which Chapter 01 used, and the *FortiAnalyzer 7.6.9 CLI Reference*, whose What's New pages give the 7.6 patch of the NTP key type and of TACACS+ over TLS.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Why does Chapter 01 map only five NDM requirements to FortiAnalyzer?
2. Which three values must match on `nms-201` and `faz-202` for an SNMPv3 query to be answered?
3. Why does the lab configure two authentication servers?
4. Why is the configuration backup encrypted?
5. What is the evidence that the unit's own log left the unit?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. The `baseline-202` snapshot of `faz-202`. An SNMPv3 client on `nms-201`, and an SSH client and a browser on `admin-201`. **Cost:** none beyond the Chapter 999 lab.

### Lab 4.1 — Management services: SNMPv3, authenticated NTP sources, and authentication servers

**Goal.** Show that SNMP, NTP, and administrator logons each authenticate against the lab's servers, and that a second authentication server takes over when the first fails.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000395-NDM-000310` | II | Authenticate SNMP messages with a FIPS-validated HMAC. | Same requirement | SNMPv3 |
| `SRG-APP-000395-NDM-000347` | II | Authenticate NTP sources cryptographically. | Same requirement | NTP server; FortiAnalyzer supports NTPv4 with SHA-256 encryption |
| `SRG-APP-000516-NDM-000336` | I | Authenticate administrators through at least one authentication server (two for boundary devices). | Same requirement | RADIUS administrator authentication; TACACS+ administrator authentication; LDAP administrator authentication |

**Uses.** `faz-202`, `nms-201`, `ntp-201a`, `ntp-201b`, `radius-201a`, `radius-201b`, `tacacs-201`, `ca-201` for the third step, and `admin-201`.

**Configure.**

1. Create an SNMPv3 user with SHA-2 authentication and AES privacy, for queries and notifications from `nms-201`.

   ```text
   config system snmp user
       edit <SNMP_USER>
           set security-level auth-priv
           set auth-proto sha256
           set priv-proto aes256
           set notify-hosts 10.200.0.49
           set queries enable
   end
   ```

2. Authenticate both NTP sources, `ntp-201a` and `ntp-201b`, as in Lab 3.7, with the key type `sha256`.
3. Use more than one authentication server: the two RADIUS servers and the TACACS+ server. `set protocol tls` needs RADIUS over TLS on the RADIUS servers (Lab 999.1, step 2). First install the CA certificate of `ca-201` with the commands of Lab 3.4, step 1 (Chapter 03): `ca-201` issued the certificates of both servers, and the baseline holds no CA certificate of `ca-201`. The servers take RADIUS over TLS on TCP port 2083, and the default of `set port` is 1812, so set the port, and name the CA certificate with `set ca-cert`. If a listener asks the client for a certificate, give the unit one as Lab 3.1, step 2 (Chapter 03) says. The entry `radius-201a` also names `radius-201b` as its secondary server, with `set secondary-server` and `set secondary-secret` (CLI Reference, `admin radius`). `set secondary-secret` takes the secret that `radius-201b` shares with the unit. The positive test stops the first server, to show that a logon through this entry then reaches the second. The reference does not say when the unit asks the secondary server, nor whether the port, the protocol, and the CA certificate of the entry hold for it too. Both servers of the lab take RADIUS over TLS on TCP port 2083 with a certificate from `ca-201`, so the same values fit both. From 7.6.8 the TACACS+ entry takes `set protocol tls`, `set ca-cert`, and `set client-cert` (7.6.9 CLI Reference, What's New for 7.6.8). If `tacacs-201` takes TACACS+ over TLS with a certificate from `ca-201` (Lab 999.1, step 3), keep the last two lines of the entry below, add `set client-cert` with a local certificate of the unit from `ca-201`, made by the steps that Lab 3.1, step 2 (Chapter 03) names (CLI Reference, `certificate local`), if the server asks the client for a certificate, and set the port if its TLS listener does not use 49, the default of `set port`. If it does not, leave the two lines out: the TACACS+ traffic then goes over TCP with the protection of the protocol only. Keep it on the Lab-Services segment, and record the limit.

   ```text
   config system admin radius
       edit radius-201a
           set server 10.200.0.42
           set secret <SECRET>
           set secondary-server 10.200.0.43
           set secondary-secret <SECRET>
           set protocol tls
           set port 2083
           set ca-cert lab-ca-201
           set message-authenticator require
   end
   config system admin radius
       edit radius-201b
           set server 10.200.0.43
           set secret <SECRET>
           set protocol tls
           set port 2083
           set ca-cert lab-ca-201
           set message-authenticator require
   end
   config system admin tacacs
       edit tacacs-201
           set server 10.200.0.44
           set key <KEY>
           set authorization enable
           set protocol tls
           set ca-cert lab-ca-201
   end
   ```

4. Make an administrator account on the unit for each server. An administrator who logs on through RADIUS or TACACS+ is an account under `config system admin user` that names its server (CLI Reference, `admin user`), and the baseline holds none. The names are those of the test administrators of Lab 999.1, steps 2 and 3. `<LAB_ADMIN>` logs on through the entry `radius-201a`, which has `radius-201b` as its secondary server, so both servers hold that administrator (Lab 999.1, step 2). `Restricted_User` is a predefined access profile, so the baseline holds it.

   ```text
   config system admin user
       edit <LAB_ADMIN>
           set user_type radius
           set radius_server radius-201a
           set profileid Restricted_User
           set adom lab-202
       next
       edit <LAB_ADMIN_B>
           set user_type radius
           set radius_server radius-201b
           set profileid Restricted_User
           set adom lab-202
       next
       edit <LAB_ADMIN_T>
           set user_type tacacs-plus
           set tacacs-plus-server tacacs-201
           set profileid Restricted_User
           set adom lab-202
   end
   ```

**Positive test.** From `nms-201`, an SNMPv3 query with the user, SHA-256 authentication, and AES-256 privacy is answered. `<LAB_ADMIN>` logs on to the GUI, and the log of `radius-201a` shows the request. `<LAB_ADMIN_B>` and `<LAB_ADMIN_T>` log on to the GUI through `radius-201b` and `tacacs-201`. If `tacacs-201` takes TLS, the log of its TLS listener shows the logon of `<LAB_ADMIN_T>`. Stop `radius-201a`: `<LAB_ADMIN>` still logs on, and the log of `radius-201b` shows the request, so the second server took over. If the event log of the unit names the server of a logon, keep those lines too.

**Negative test.** From `nms-201`, a query with an SNMPv2c community, and then an SNMPv3 query with a wrong authentication key, get no answer. Start `radius-201a` again, and confirm that `<LAB_ADMIN>` logs on through it. A logon of `<LAB_ADMIN>` with a wrong password is refused. Then change `set secret` and `set secondary-secret` of the entry `radius-201a` on `faz-202` to wrong values: a unit that uses the secrets refuses the logon of `<LAB_ADMIN>`. The CLI Reference does not say whether the unit uses them when the protocol is `tls`, so record what your release does. An NTP source with a wrong key is not accepted (Lab 3.7).

**Evidence.** The `snmp`, `ntp`, `radius`, and `tacacs` settings, the three administrator accounts, and the CA certificate from `show`, and from `get` a value that equals the default, the answered and the unanswered SNMP queries, the lines of the logs of `radius-201a`, `radius-201b`, and `tacacs-201` that show the request of each logon, the event log lines of the unit for the allowed and the refused logons, whether the TACACS+ logon went over TLS (the log of the TLS listener of `tacacs-201`) or the recorded limit if `tacacs-201` takes no TLS, and what the unit did with the wrong secrets.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4), and confirm that `radius-201a` runs.

### Lab 4.2 — Configuration backup and the unit's own logs to a central log server

**Goal.** Show that the configuration is backed up to another system, and that the unit's own event log reaches a central log server over TLS.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 | Features in Chapter 01 |
| --- | --- | --- | --- | --- |
| `SRG-APP-000516-NDM-000340` | II | Back up system-level information when changes occur. | Same requirement | Configuration backup; Suggest backup before upgrade; Backup strategy and configuration setup added to the FortiAnalyzer setup wizard; and 1 more |
| `SRG-APP-000516-NDM-000350` | I | Send the device's own logs to at least one central log server (two for boundary devices). | Same requirement | Sending FortiAnalyzer event logs to a syslog server; FortiAnalyzer supports IPv6 address type for syslog server configuration |

**Uses.** `faz-202`, `files-201`, `syslog-201a`, `syslog-201b`, `ca-201` for the second step, and `admin-201`.

**Configure.**

1. Schedule an encrypted backup of the configuration to `files-201`. The SRG asks for a backup when changes occur. Chapter 01 gives the scheduled backup, so after a change also run the backup at once with the second command. Its last argument is the password that protects the content of the file (`<crptpasswd>` in the CLI Reference, `backup`). The example of the reference leaves it out, and the content is then not protected.

   ```text
   config system backup all-settings
       set status enable
       set protocol sftp
       set server 10.200.0.51
       set user <USER>
       set passwd <PASSWORD>
       set crptpasswd <ENCRYPTION_PASSWORD>
   end
   execute backup all-settings sftp 10.200.0.51 <FILE> <USER> <PASSWORD> <ENCRYPTION_PASSWORD>
   ```

2. Send the unit's own event log to `syslog-201a` over TCP with TLS. First install the CA certificate of `ca-201` with the commands of Lab 3.4, step 1 (Chapter 03): `ca-201` issued the certificate of `syslog-201a` (Lab 999.1, step 5), and the baseline holds no CA certificate of `ca-201`. The server takes TLS on TCP port 6514 (Volume CCI, Lab 999.2), and the default of `set port` is 514, so set the port. `set peer-cert-cn` gives the common name of the certificate of the syslog server. The CLI Reference has both under `syslog`. `<SYSLOG_CN>` is that name in the certificate of `syslog-201a`. The unit sends its own messages at the level of `set severity` and above, and the default is `notification` (CLI Reference, `locallog syslogd setting`). The reference does not give the level of the logon and logoff records, so set `information`, as the example of the reference does.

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

3. Add `syslog-201b` (`10.200.0.46`) in the same way, with port 6514 and with the common name of its own certificate, `<SYSLOG_CN_B>`, for `set peer-cert-cn`, and send the unit's own log to it with a second setting at the same level. Chapter 01 gives one `syslogd` setting. The CLI Reference has three: `syslogd`, `syslogd2`, and `syslogd3`. That reference is for 8.0.0, so type `config system locallog ?` to see whether release 7.6 has the second one. If it has not, record that the unit sends its own log to one server.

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

**Positive test.** Change a setting, for example add a test account, and run the backup: a dated, encrypted file appears on `files-201`. Log on and log off: the records appear on `syslog-201a`, and on `syslog-201b` if the release has the second setting, received over TLS on TCP, with `faz-202` as their source.

**Negative test.** Run the backup with a wrong password for the account on `files-201`: it fails, and the unit reports the failure. Give `syslog-201a` a certificate of another CA: a unit that checks the certificate of the server sends nothing, and a capture on `syslog-201a` shows no record from `faz-202` in clear text. The CLI Reference does not say how the unit checks that certificate, so record what your release does.

**Evidence.** The `backup`, `syslog`, and `locallog` settings and the CA certificate from `show`, the list of backup files on `files-201` with their dates, one record on `syslog-201a` with its time, and one on `syslog-201b` if the unit sends to it, the failed backup, and what the unit and the capture showed while `syslog-201a` had the certificate of another CA.

**Return to baseline.** Restore the `baseline-202` snapshot of `faz-202` (Lab 999.4), delete the test backup files from `files-201`, and give `syslog-201a` its own certificate back.

## Lab Verification

Complete this sign-off once Labs 4.1 to 4.2 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and, where a lab says so, from the CLI Reference, and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *FortiAnalyzer Network Device Management SRG Lab Benchmark (not a DISA STIG)* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FAZ-ND-000010 — SRG-APP-000395-NDM-000310

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000395-NDM-000310 |
| Rule ID | SV-FAZ-APP-000395-NDM-000310r1 |
| STIG ID | FAZ-ND-000010 |
| SRG ID | SRG-APP-000395-NDM-000310 |
| Severity | CAT II |
| Legacy IDs | SV-202111, V-202111 |
| Classification | Unclassified |

**Rule Title:** Authenticate SNMP messages with a FIPS-validated HMAC.

**Discussion:**

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity. Bidirectional authentication provides stronger safeguards to validate the identity of other devices for connections that are of greater risk.

A local connection is any connection with a device communicating without the use of a network. A network connection is any connection with a device that communicates through a network (e.g., local area or wide area network, Internet). A remote connection is any connection with a device communicating through an external network (e.g., the Internet).

Because of the challenges of applying this requirement on a large scale, organizations are encouraged to only apply the requirement to those limited number (and type) of devices that truly need to support this capability.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FAZ-ND-000020 — SRG-APP-000395-NDM-000347

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000395-NDM-000347 |
| Rule ID | SV-FAZ-APP-000395-NDM-000347r1 |
| STIG ID | FAZ-ND-000020 |
| SRG ID | SRG-APP-000395-NDM-000347 |
| Severity | CAT II |
| Legacy IDs | SV-202112, V-202112 |
| Classification | Unclassified |

**Rule Title:** Authenticate NTP sources cryptographically.

**Discussion:**

If Network Time Protocol is not authenticated, an attacker can introduce a rogue NTP server. This rogue server can then be used to send incorrect time information to network devices, which will make log timestamps inaccurate and affect scheduled actions. NTP authentication is used to prevent this tampering by authenticating the time source.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FAZ-ND-000030 — SRG-APP-000516-NDM-000336

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-NDM-000336 |
| Rule ID | SV-FAZ-APP-000516-NDM-000336r1 |
| STIG ID | FAZ-ND-000030 |
| SRG ID | SRG-APP-000516-NDM-000336 |
| Severity | CAT I |
| Legacy IDs | SV-202132, V-202132 |
| Classification | Unclassified |

**Rule Title:** Authenticate administrators through at least one authentication server (two for boundary devices).

**Discussion:**

Centralized management of authentication settings increases the security of remote and nonlocal access methods. This control is particularly important protection against the insider threat. With robust centralized management, audit records for administrator account access to the organization's network devices can be more readily analyzed for trends and anomalies. The alternative method of defining administrator accounts on each device exposes the device configuration to remote access authentication attacks and system administrators with multiple authenticators for each network device.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second authentication server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.1](#lab-41--management-services-snmpv3-authenticated-ntp-sources-and-authentication-servers).

**CCIs:**

**CCI-000370**: Manage configuration settings for organization-defined system components using organization-defined automated mechanisms.

- NIST SP 800-53 :: CM-6 (1)
- NIST SP 800-53A :: CM-6 (1).1
- NIST SP 800-53 Revision 4 :: CM-6 (1)
- NIST SP 800-53 Revision 5 :: CM-6 (1)

### FAZ-ND-000040 — SRG-APP-000516-NDM-000340

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-NDM-000340 |
| Rule ID | SV-FAZ-APP-000516-NDM-000340r1 |
| STIG ID | FAZ-ND-000040 |
| SRG ID | SRG-APP-000516-NDM-000340 |
| Severity | CAT II |
| Legacy IDs | SV-202136, V-202136 |
| Classification | Unclassified |

**Rule Title:** Back up system-level information when changes occur.

**Discussion:**

System-level information includes default and customized settings and security attributes, including ACLs that relate to the network device configuration, as well as software required for the execution and operation of the device. Information system backup is a critical step in ensuring system integrity and availability. If the system fails and there is no backup of the system-level information, a denial of service condition is possible for all who utilize this critical network component.

This control requires the network device to support the organizational central backup process for system-level information associated with the network device. This function may be provided by the network device itself; however, the preferred best practice is a centralized backup rather than each network device performing discrete backups.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--configuration-backup-and-the-units-own-logs-to-a-central-log-server). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--configuration-backup-and-the-units-own-logs-to-a-central-log-server).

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

### FAZ-ND-000050 — SRG-APP-000516-NDM-000350

| Field | Value |
| --- | --- |
| Group ID | V-FAZ-APP-000516-NDM-000350 |
| Rule ID | SV-FAZ-APP-000516-NDM-000350r1 |
| STIG ID | FAZ-ND-000050 |
| SRG ID | SRG-APP-000516-NDM-000350 |
| Severity | CAT I |
| Legacy IDs | SV-213467, V-213467 |
| Classification | Unclassified |

**Rule Title:** Send the device's own logs to at least one central log server (two for boundary devices).

**Discussion:**

The aggregation of log data kept on a syslog server can be used to detect attacks and trigger an alert to the appropriate security personnel. The stored log data can be used to detect weaknesses in security that enable the network IA team to find and address these weaknesses before breaches can occur. Reviewing these logs, whether before or after a security breach, are important in showing whether someone is an internal employee or an outside threat.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second central log server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--configuration-backup-and-the-units-own-logs-to-a-central-log-server). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--configuration-backup-and-the-units-own-logs-to-a-central-log-server).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the five Network Device Management SRG requirements that Chapter 01 maps to FortiAnalyzer, in two labs: SNMPv3, authenticated time, and authentication servers in Lab 4.1, and the configuration backup and the unit's own logs in Lab 4.2. FortiAnalyzer has a setting for each of the five, so the chapter has no gap lab.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has shown that a second authentication server answers when the first is stopped.
- [ ] Has stored the evidence for each lab.

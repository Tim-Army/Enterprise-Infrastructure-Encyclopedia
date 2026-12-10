# Chapter 05: Network Device Management SRG Requirement Labs

## Learning Objectives

- Prove each Network Device Management (NDM) SRG requirement in the crosswalk on the Chapter 999 lab, with a positive and a negative test.
- Configure administrator roles, trusted hosts, lockout, banner, session timeout, and password policy on FortiSwitchOS.
- Produce and forward the audit records the SRG lists, with accurate time and two central log servers.
- Apply FIPS-CC mode, strong ciphers, and SNMPv3 with SHA-2 and AES.
- Use two authentication servers, enroll a certificate, back up the configuration automatically, and check firmware integrity.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Network Device Management SRG covers how an administrator reaches, authenticates to, and is held accountable on a network device: access control, logon behavior, passwords, audit records, time, cryptography, and software integrity. It applies to any network device, whatever its forwarding role, so it is one of the largest SRG families in the crosswalk: 53 requirements. Chapters 01 and 02 map each one to a FortiSwitch setting. This chapter proves them.

The labs follow the lifecycle of an administrator session. Lab 5.1 decides who may connect and with what privilege. Lab 5.2 limits what a connection can do before and after logon. Lab 5.3 sets the password rules. Labs 5.4 to 5.6 produce, time-stamp, store, and off-load the audit records. Lab 5.7 secures the channel. Lab 5.8 moves authentication and certificates to central services. Lab 5.9 keeps the configuration backed up and the software supportable. Labs 5.10 to 5.12 cover requirements that the Cisco rules cite: the audit of privileged functions and session times, replay-resistant access, and denial-of-service safeguards.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md): the management SVI on segment 4, the admin host on segment 3, and the services on segment 2.

### Requirements and labs

The crosswalk lists 53 distinct Network Device Management SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 5.1 | 8 | Requirement lab: Administrator access control: roles, trusted hosts, services, and the local account |
| 5.2 | 3 | Requirement lab: Logon protections: lockout, banner, and session timeout |
| 5.3 | 7 | Requirement lab: Password policy: length, character classes, change distance, and hashing |
| 5.4 | 10 | Requirement lab: Audit events: accounts, privileged commands, and logons |
| 5.5 | 6 | Requirement lab: Audit record content and time: time stamps, source, and clock |
| 5.6 | 4 | Requirement lab: Audit storage, failure alerts, and off-load to two log servers |
| 5.7 | 4 | Requirement lab: Cryptography and remote maintenance: FIPS mode, strong ciphers, and SNMPv3 |
| 5.8 | 2 | Requirement lab: Authentication servers and public key certificates |
| 5.9 | 4 | Requirement lab: Configuration backup, supported releases, and firmware integrity |
| 5.10 | 3 | Requirement lab: Audit of privileged functions, privilege changes, and session start and end |
| 5.11 | 1 | Requirement lab: Replay-resistant management access |
| 5.12 | 1 | Requirement lab: Denial-of-service safeguards for the switch |

Every requirement here has a FortiSwitch setting or a procedure behind it, so this chapter has requirement labs only. Each lab configures the setting, proves it with a positive test, and proves the control with a negative test.

## Design Considerations

- **Use a throwaway account for lockout and password tests.** A lockout test can lock out the account you are logged in with, so run it against a local test account and keep the RADIUS administrator and a console session available.
- **Prove the record, not only the setting.** For the audit requirements the evidence is a log line with the user, action, and time, read on the switch and on the log server.
- **Both log servers matter.** The requirement is for two central servers, so each logging lab checks that records reach both, and that one failing does not stop the other.
- **FIPS-CC mode changes the unit.** It restricts algorithms and can reset the configuration, so take a backup first and run that lab last.
- **Say what a lab CA cannot prove.** The lab certificate authority proves enrollment mechanics but not DoD trust, so the DoD certificate requirement keeps a procedural check.
- **Some requirements are procedures.** Running a supported release, and applying security updates within the time the SRG sets, are shown by a record of dates, not a setting.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from the crosswalk workbook (FortiSwitchOS 7.6.7 syntax) with the lab's values substituted: server addresses from Chapter 999, VLAN 4 for management, and `<LAB_ADMIN>` for a RADIUS-authenticated administrator. Where the workbook's command differs from the lab's setup (for example UDP syslog in the workbook against TLS in the lab), the lab says which to use.

Save evidence in `evidence/<lab>/<date>/` on `admin-201`, as Chapter 999 describes. For every audit lab, copy the log line from both the switch and a log server.

## Validation and Troubleshooting

Before each lab, confirm the baseline: login through RADIUS, `get system ntp`, and a test log line on both log servers. After each lab, restore the baseline.

| Symptom | Cause | Fix |
| --- | --- | --- |
| A lockout test locks the only administrator | The test used a production account | Use a local test account; clear the lock from the console |
| No log lines for an action | The event category is not enabled, or the log server is unreachable | Check `config log eventfilter` and the syslog path |
| NTP shows the server but never synchronizes | The key ID or key differs | Match them on server and switch |
| A password change is refused unexpectedly | A policy setting applies to a different scope than you expect | Check `apply-to` in the password policy |
| A FIPS-mode switch lost its configuration | The mode change resets the unit | Restore the backup after the change |

## Security and Best Practices

- Keep the console session open while you test lockout, trusted hosts, and FIPS mode.
- Use lab-only secrets and passwords, and delete them after the run.
- Never put the real DoD notice text or real credentials in a screenshot or log you share.
- Record the model and release with every result, because FIPS-CC and logging features differ by model.
- Treat a negative test that fails to deny as a finding.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortiswitch-feature-version-and-srg-map.md) and [Chapter 02](02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network and baseline.
- Network Device Management SRG (DISA, V5R5 as compared with a third-party mirror; confirm against DISA's own file).
- FortiSwitchOS 7.6.7 CLI Reference and Administration Guide (Fortinet Document Library).
- [Volume CLXXII, Chapter 07](../../volume-172-disa-srgs-and-stigs/chapters/07-network-device-stigs-management-routing-and-filtering.md) for network device STIGs.

**Knowledge checks:**

1. Why do the audit labs read the log on the switch and on the log server?
2. What is the difference between a lockout threshold and a lockout duration?
3. Why should a lockout test not use the account you are logged in with?
4. What can a lab certificate authority prove about the DoD certificate requirement, and what can it not?
5. Which NDM requirements are shown by procedure and not by a setting?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 (Labs 999.1 to 999.6) and the `baseline-201` snapshot. A console connection to each switch. A local test account, a RADIUS administrator, and an SSH client on `admin-201`. **Cost:** none beyond the Chapter 999 lab. A firmware image is needed only for the upgrade check in Lab 5.9.

![Shared lab network from Chapter 999. Two FortiSwitches, sw-648f-1 and sw-2048f-1, are joined by routed link L5 and each has an 802.1Q trunk to a hypervisor that hosts the gateway, service hosts, certificate authority, DHCP server, administrator workstation, and two routing peers. Routed links L1 to L4 join each switch to each peer, an out-of-band management network joins the switch management ports to the gateway, and test endpoints connect directly to the switches.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-999-shared-lab-topology.svg)

### Lab 5.1 — Administrator access control: roles, trusted hosts, services, and the local account

**Goal.** Show that only authorized administrators reach management from approved networks over approved protocols, with the least privilege their role needs, and that one local account remains for emergencies.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000001-NDM-000200` | II | Limit concurrent management sessions to an organization-defined number | Partial | FortiSwitchOS 7.6.7 CLI Reference p233 |
| `SRG-APP-000033-NDM-000212` | I | The network device must be configured to assign appropriate user roles or access levels to authenticated users. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1268; FortiSwitchOS 7.6.7 CLI Reference p193 |
| `SRG-APP-000038-NDM-000213` | II | Allow management access only from authorized networks and over approved protocols | Same requirement | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p198 |
| `SRG-APP-000133-NDM-000244` | II | Limit who can change the installed software | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p196 |
| `SRG-APP-000119-NDM-000236` | II | Protect audit information from unauthorized modification | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p196 |
| `SRG-APP-000120-NDM-000237` | II | Protect audit information from unauthorized deletion | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p196 |
| `SRG-APP-000142-NDM-000245` | I | Disable unnecessary and nonsecure functions and services | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p193; FortiSwitchOS 7.6.7 CLI Reference p269 |
| `SRG-APP-000148-NDM-000346` | II | Keep only one local account, as the account of last resort | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p233 |

**Uses.** `sw-648f-1`, `admin-201` on segment 3 and a second host on segment 5, `radius-201a` (P1, P10). Workbook prerequisites: P1, P10 (P1 Reachable RADIUS or TACACS+ servers; P10 A management interface with an address: the management port or a management SVI on a dedicated VLAN).

**Configure.**

1. Restrict management to SSH and HTTPS on the management SVI, and stop nonsecure services.

   ```text
   config system interface
       edit mgmt-svi
           set allowaccess https ssh
   end
   config system global
       set admin-ssh-v1 disable
   end
   ```

2. Allow administrators in only from the admin network, and block concurrent logins from two addresses.

   ```text
   config system admin
       edit admin-lab
           set trusthost1 10.200.0.64 <MASK>
   end
   config system interface
       edit mgmt-svi
           set allowaccess https ssh
   end
   ```

3. Block two simultaneous logins of the same administrator name.

   ```text
   config system global
       set admin-concurrent enable
   end
   ```

4. Create a read-only profile for log access and a profile that cannot change software.

   ```text
   config system accprofile
       edit <PROFILE>
           set mntgrp none
           set sysgrp read
   end
   ```

5. Make the log group read-only for the audit role so it cannot change or delete logs.

   ```text
   config system accprofile
       edit <PROFILE>
           set loggrp read
   end
   ```

6. Keep only one local account for emergencies; everyone else uses RADIUS.

   ```text
   config system global
       set admin-restrict-local enable
   end
   ```

7. Assign the roles: bind `<LAB_ADMIN>` to a profile through `set accprofile`, and a second RADIUS user to the read-only profile. The roles requirement (`SRG-APP-000033-NDM-000212`) is also met through the profile assignments; in managed mode the FortiGate's administrator profiles apply the same way.

**Positive test.** Log in over SSH from `admin-201` as `<LAB_ADMIN>`: the session opens. The read-only user can run `get` and `show` but a `config` change is refused. A second login with the same name from another address is refused.

**Negative test.** From the segment 5 host, try SSH, HTTPS, and Telnet to `10.200.0.91`: all are refused. Log in as the read-only user and try to delete a log or install an image: the switch denies it. Try to log in as `admin` from a host not on the trusted list.

**Evidence.** The `config system admin`, `accprofile`, and interface `allowaccess` output, the refused-login lines in the syslog, and the denied commands.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.2 — Logon protections: lockout, banner, and session timeout

**Goal.** Show that repeated failures lock an account, the DoD notice is shown before logon, and idle sessions end.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000065-NDM-000214` | II | Lock an account for 15 minutes after three failed logons | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p233 |
| `SRG-APP-000068-NDM-000215` | II | Show the DoD Notice and Consent Banner before logon | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p232-233 |
| `SRG-APP-000190-NDM-000267` | I | End management sessions after five minutes of inactivity | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p234 |

**Uses.** `sw-648f-1`, `admin-201`. Use a local test account so a lockout does not block the RADIUS administrator.

**Configure.**

1. Lock an account for 15 minutes after three failed logons.

   ```text
   config system global
       set admin-lockout-threshold 3
       set admin-lockout-duration 900
   end
   ```

2. Set the DoD Notice and Consent Banner shown before logon.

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
       set pre-login-banner "<DOD_NOTICE_AND_CONSENT_BANNER_TEXT>"
   end
   ```

3. End idle management sessions after five minutes.

   ```text
   config system global
       set admintimeout 5
   end
   ```

**Positive test.** Open an SSH session: the banner appears before the password prompt. Leave a session idle for five minutes: the switch ends it.

**Negative test.** Fail three logons for the test account: the fourth attempt, even with the right password, is refused for 15 minutes. Check the lockout in the log. Wait out the timer, or clear it from the console, and confirm the account works again.

**Evidence.** The banner in the SSH client transcript, the lockout log lines with times, and the idle-timeout disconnect.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.3 — Password policy: length, character classes, change distance, and hashing

**Goal.** Show that the switch rejects weak administrator passwords and stores only hashed ones.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000164-NDM-000252` | II | Require passwords of at least 15 characters | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000166-NDM-000254` | II | Require at least one uppercase character in passwords | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000167-NDM-000255` | II | Require at least one lowercase character in passwords | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000168-NDM-000256` | II | Require at least one numeric character in passwords | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000169-NDM-000257` | II | Require at least one special character in passwords | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000170-NDM-000329` | II | Change at least eight character positions when a password changes | Partial | FortiSwitchOS 7.6.7 CLI Reference p262 |
| `SRG-APP-000171-NDM-000258` | I | Store only cryptographic representations (hashes) of passwords | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p233 |

**Uses.** `sw-648f-1` with a local test account.

**Configure.**

1. Require at least 15 characters.

   ```text
   config system password-policy
       set status enable
       set apply-to admin-password
       set minimum-length 15
   end
   ```

2. Require upper case, lower case, a number, and a special character.

   ```text
   config system password-policy
       set status enable
       set min-upper-case-letter 1
   end
   ```

3. Require that a password change alters several characters.

   ```text
   config system password-policy
       set status enable
       set change-4-characters enable
   end
   ```

4. Store passwords as strong hashes.

   ```text
   config system global
       set admin-password-hash pbkdf2-high
   end
   ```

5. Add the remaining character-class settings from the same `config system password-policy` block: `set min-lower-case-letter 1`, `set min-number 1`, `set min-non-alphanumeric 1`.

**FIPS-CC:** `set password` asks for the value again. Type the line and its confirmation by hand; a pasted block makes the next line the confirmation, and it fails with `Entries don't match`. The confirmation prints the value in the terminal, so use a throwaway password for these tests.

**Positive test.** Set a 15-character password with all four classes: it is accepted. Change it to a password that differs by at least eight characters: accepted. `show full-configuration system admin` shows a hash, not the clear password.

**Negative test.** Try to set a short password, one with no upper-case letter, one with no digit, and one with no special character: each is refused with a message naming the rule. Try a change that alters only one character: refused.

**Evidence.** The password-policy configuration, each refusal message, and the stored hash form in the configuration.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.4 — Audit events: accounts, privileged commands, and logons

**Goal.** Show that the switch records account creation, modification, disabling, enabling, and removal, privileged commands, administrator activity, privilege removal, and successful and failed logons.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000026-NDM-000208` | II | Audit the creation of accounts | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000027-NDM-000209` | II | Audit the modification of accounts | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000028-NDM-000210` | II | Audit the disabling of accounts | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000029-NDM-000211` | II | Audit the removal of accounts | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000319-NDM-000283` | II | Audit the enabling of accounts | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000080-NDM-000220` | II | Audit all administrator activity | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000101-NDM-000231` | II | Log the full text of privileged commands | Partial | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000499-NDM-000319` | II | Log the deletion of administrator privileges | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000503-NDM-000320` | II | Log successful and unsuccessful logons | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000504-NDM-000321` | II | Log privileged activities | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |

**Uses.** `sw-648f-1`, `syslog-201a`, `admin-201`.

**Configure.**

1. Turn on system and user event logging.

   ```text
   config log eventfilter
       set event enable
       set system enable
       set user enable
   end
   ```

2. Forward the events to `syslog-201a` (Lab 999.4).

**Positive test.** Create an account, change its profile, disable it, enable it, and delete it. Run a privileged `config` command. Log in successfully and unsuccessfully. Each action produces a log line with the user name, the action, and the time, both in `execute log display` and in `/var/log/lab201/sw-648f-1.log`.

**Negative test.** Turn event logging off for the system category and repeat one action: no log line is written, which proves the setting is what produces the record. Turn it back on. Note that the command text of a privileged command may not be logged in full; record that result for `SRG-APP-000101-NDM-000231`.

**Evidence.** One log line for each of the ten actions, with the timestamp and user, copied from both the switch and the log server.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.5 — Audit record content and time: time stamps, source, and clock

**Goal.** Show that audit records carry an accurate time and the device name, and that the clock follows two authenticated sources.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000096-NDM-000226` | II | Record the date and time of each audited event | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p234, 261 |
| `SRG-APP-000097-NDM-000227` | II | Record where each audited event occurred | Partial | FortiSwitchOS 7.6.7 CLI Reference p104 |
| `SRG-APP-000374-NDM-000299` | II | The network device must record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC) or Greenwich Mean Time (GMT). | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p261 |
| `SRG-APP-000925-NDM-000330` | II | Synchronize the clock with two redundant authoritative time sources | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p261 |
| `SRG-APP-000395-NDM-000347` | II | Authenticate NTP sources cryptographically | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p261 |
| `SRG-APP-000920-NDM-000320` | II | The network device must be configured to synchronize system clocks within and between systems or system components. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p164; FortiSwitchOS 7.6.7 CLI Reference p261 |

**Uses.** `sw-648f-1`, `ntp-201a`, `ntp-201b` (P5), `syslog-201a`. Workbook prerequisites: P5 (P5 Authoritative NTP servers and their authentication keys).

**Configure.**

1. Set the time zone and enable NTP.

   ```text
   config system global
       set timezone <TIMEZONE_NUMBER>
   end
   config system ntp
       set ntpsync enable
   end
   ```

2. Use two NTP servers with authentication.

   ```text
   config system ntp
       set ntpsync enable
       set authentication enable
       config ntpserver
           edit 1
               set server <NTP_IP>
               set authentication enable
               set key-id <ID>
               set key <KEY>
       end
   end
   ```

3. Set the device name so records identify where the event happened.

   ```text
   config system global
       set hostname <HOSTNAME>
   end
   config switch acl ingress
       edit <ID>
           config action
               set count enable
           end
   end
   ```

4. Optionally enable the precision time protocol, if the model supports it.

   ```text
   config switch ptp settings
       set status enable
   end
   ```

**Positive test.** `get system ntp` shows both servers synchronized. A log line carries the host name `sw-648f-1` and a time within a second of `admin-201`.

**Negative test.** Stop `ntp-201a`: the switch falls back to `ntp-201b`. Change the key on the server: the switch reports the authentication failure and stops trusting that server. Set the switch clock wrong by hand and show NTP correcting it.

**Evidence.** `get system ntp` before and after each change and a log line showing the host name and time.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.6 — Audit storage, failure alerts, and off-load to two log servers

**Goal.** Show that local storage is sized, a full or failing log raises an alert, and records go to two central servers.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000357-NDM-000293` | II | Allocate local audit record storage as the organization requires | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p23 |
| `SRG-APP-000360-NDM-000295` | II | Alert on audit failures | Partial | FortiSwitchOS 7.6.7 CLI Reference p23 |
| `SRG-APP-000515-NDM-000325` | II | The network device must off-load audit records onto a different system or media than the system being audited. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1337; FortiSwitchOS 7.6.7 CLI Reference p29 |
| `SRG-APP-000516-NDM-000350` | I | Send logs to at least two central log servers | Same requirement | FortiOS 7.6.7 CLI Reference p1337; FortiSwitchOS 7.6.7 CLI Reference p115 |

**Uses.** `sw-648f-1`, `syslog-201a`, `syslog-201b` (P4), a model with a log disk (check the Model Support sheet). Workbook prerequisites: P4, P9 (P4 Central syslog servers that accept reliable; P9 A switch model series that supports the feature).

**Configure.**

1. Set the local log storage and its warning thresholds.

   ```text
   config log disk setting
       set status enable
       set diskfull overwrite
       set full-first-warning-threshold 75
   end
   ```

2. Set the warning percentages for audit failure.

   ```text
   config log disk setting
       set full-first-warning-threshold <PERCENT>
       set full-second-warning-threshold <PERCENT>
       set full-final-warning-threshold <PERCENT>
   end
   ```

3. Send logs to both servers over TLS. The workbook command uses UDP; use reliable mode with encryption as in Lab 999.4 step 2. The switch needs a certificate of its own for the TLS session and the lab CA to check the server. Import the CA first (Lab 999.4, `config system certificate ca`), and check that the VLAN interfaces of `gw-201` have MTU 1496 (the build scripts set it; see the MTU row in the Chapter 999 troubleshooting table): in Lab 202, logs arrived only after both:

   ```text
   config log syslogd setting
       set status enable
       set server 10.200.0.45
       set mode reliable
       set port 6514
       set enc-algorithm high
       set certificate Fortinet_Factory
       set source-ip 10.200.0.91
   end
   config log syslogd2 setting
       set status enable
       set server 10.200.0.46
       set mode reliable
       set port 6514
       set enc-algorithm high
       set certificate Fortinet_Factory
       set source-ip 10.200.0.91
   end
   diagnose log test
   ```

   On the 7.6.0 interim FIPS-CC build, the switch did not open TCP 6514 until `set certificate` was there. That build has three log server slots (`syslogd` to `syslogd3`), so on a shared switch use the free ones.

4. In managed mode, configure the FortiGate to collect the switch logs.

   ```text
   FortiGate: config switch-controller remote-log
   edit <NAME>
       set status enable
       set server <SYSLOG_IP>
   end
   ```

**Positive test.** A configuration change appears on both log servers within seconds. `get log disk setting` shows the thresholds; `get` lists settings at their default value, which `show` may leave out.

**Negative test.** Stop `rsyslog` on `syslog-201a`: the switch still delivers to `syslog-201b` and logs the failed connection. Fill the local log to the warning level: an alert line is written.

**Evidence.** Log lines on both servers, the disk settings, and the alert line.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.7 — Cryptography and remote maintenance: FIPS mode, strong ciphers, and SNMPv3

**Goal.** Show that management sessions use encrypted, integrity-protected channels and approved algorithms, and that SNMP uses SHA-2 and AES.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000411-NDM-000330` | I | Protect remote maintenance sessions with a FIPS-validated HMAC | Same requirement | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p269 |
| `SRG-APP-000412-NDM-000331` | I | Encrypt remote maintenance sessions | Same requirement | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p145 |
| `SRG-APP-000179-NDM-000265` | I | The network device must use FIPS 140-2 approved algorithms for authentication to a cryptographic module. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p269 |
| `SRG-APP-000395-NDM-000310` | II | Authenticate SNMP messages with a FIPS-validated HMAC | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p126; FortiSwitchOS 7.6.7 CLI Reference p277 |

**Uses.** `sw-2048f-1` (FIPS-CC support depends on the model and image; check the Model Support sheet), `nms-201` (P6), `admin-201`. Workbook prerequisites: P6, P9 (P6 SNMPv3 manager configured with the same user; P9 A switch model series that supports the feature).

Enabling FIPS-CC mode resets the unit and restricts it to approved algorithms. Take a backup first, expect the configuration to be wiped on some releases, and run this lab last.

**Configure.**

1. Enable the FIPS-CC (or the lower-restriction) mode and strong cryptography.

   ```text
   config system security
       set mode fips-cc
   end
   config system global
       set strong-crypto enable
   end
   ```

2. Create an SNMPv3 user with SHA-2 and AES. SNMP answers only once `config system snmp sysinfo` has `set status enable` (Lab 999.4 step 4):

   ```text
   config system snmp sysinfo
       set status enable
   end
   config system snmp user
       edit lab-snmp
           set security-level auth-priv
           set auth-proto sha256
           set auth-pwd <SECRET>
           set priv-proto aes256
           set priv-pwd <SECRET>
           set queries enable
           set notify-hosts 10.200.0.49
       next
   end
   get system snmp sysinfo
   ```

   **FIPS-CC:** type the `set auth-pwd` and `set priv-pwd` lines and their confirmations by hand, as in Lab 999.4. The SNMP user has no setting that limits which hosts may query it (the build offers `queries`, `query-port`, `notify-hosts`, and `events`, and no query-host list), so limit SNMP with `allowaccess` on the management SVI and the gateway policy. `get system snmp sysinfo` shows the `engine-id` once SNMP is enabled; the trap receiver needs it in its `createUser -e` line, or it drops the traps without a log line.

3. Use the approved mode for cryptographic authentication.

   ```text
   config system security
       set mode lince
   end
   ```

**Positive test.** `ssh -vv` from `admin-201` shows an approved cipher and MAC. DISA's examples name the MAC `hmac-sha2-256` (CISC-ND-001200) and the ciphers `aes256-ctr`, `aes192-ctr`, and `aes128-ctr` (CISC-ND-001210). The `kex:` lines of the output show the cipher and MAC that were agreed; with an AES-GCM cipher the MAC shows as `<implicit>`, because GCM carries its own integrity check, and that also passes. `snmpwalk -v3 -l authPriv -u lab-snmp -a SHA-256 -A <SECRET> -x AES-256 -X <SECRET> 10.200.0.92 1.3.6.1.2.1.1` returns the system group. The `snmpwalk` line holds both SNMP secrets, so they show in the terminal and the shell history; treat them as seen and replace them before the baseline is taken again (Lab 999.6 step 1).

**Negative test.** Connect with an old cipher (`ssh -c 3des-cbc`) or MAC (`-m hmac-md5`): the switch refuses. Query with SNMPv2c or with MD5 authentication: the switch refuses.

**Evidence.** The SSH negotiation output, the refused connections, and the SNMP query results.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.8 — Authentication servers and public key certificates

**Goal.** Show that administrators authenticate to two servers with failover, and that the switch enrolls a certificate from a certificate authority.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000516-NDM-000336` | I | Use at least two authentication servers for administrator logons | Same requirement | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p289 |
| `SRG-APP-000516-NDM-000344` | II | Obtain public key certificates from an approved (DoD) certificate authority | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p215 |

**Uses.** `sw-648f-1`, `radius-201a`, `radius-201b` (P1, P2), `ca-201` (P3) as a stand-in for the DoD CA. Workbook prerequisites: P1, P2, P3 (P1 Reachable RADIUS or TACACS+ servers; P2 User group that lists the authentication servers; P3 PKI: the DoD CA certificate on the switch).

**Configure.**

1. Define the two RADIUS servers and the group. As in Lab 999.4 step 1, one entry holds both servers, `radius-201a` as the primary and `radius-201b` as the secondary, and each needs its own secret line; without `secondary-secret` the switch cannot reach the second server:

   ```text
   config user radius
       edit radius-201
           set server 10.200.0.42
           set secret <SECRET>
           set secondary-server 10.200.0.43
           set secondary-secret <SECRET>
       next
   end
   config user group
       edit <ADMIN_GROUP>
           set member radius-201
   end
   config system admin
       edit admin-lab
           set remote-auth enable
           set remote-group <ADMIN_GROUP>
           set wildcard enable
   end
   ```

2. Enroll a local certificate from the CA's SCEP service.

   ```text
   config system certificate local
       edit <CERT_NAME>
           set scep-url <DOD_CA_SCEP_URL>
   end
   ```

   **FIPS-CC:** type the `set secret` and `set secondary-secret` lines and their confirmations by hand. The build also refuses an administrator without a local password even with `remote-auth enable` (`password must be set`), so type `set password <PASSWORD>` and its confirmation in `admin-lab` before `next`.

**Positive test.** Log in as a RADIUS administrator. `get system certificate local` lists the enrolled certificate issued by `ca-201`.

**Negative test.** Stop FreeRADIUS on `svc-201a`: the login still works through `radius-201b`. Stop both: only the local emergency account works. Point the enrollment at a URL with no CA: it fails and no certificate is installed. Note that `ca-201` cannot prove DoD trust; the DoD CA requirement stays a procedural check.

**Evidence.** Both servers' log lines, the failover test, and the certificate details.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.9 — Configuration backup, supported releases, and firmware integrity

**Goal.** Show that a configuration change triggers an off-box backup, that the running release is still supported by the vendor, and that firmware is checked before and after an upgrade.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000516-NDM-000340` | II | Back up the configuration whenever it changes | Same requirement | FortiOS 7.6.7 CLI Reference p1268; FortiSwitchOS 7.6.7 CLI Reference p210 |
| `SRG-APP-001035-NDM-000340` | I | Run a software release the vendor still supports | By procedure | FortiSwitch 7.6.7 Feature Matrix p1; FortiSwitchOS 7.6.7 CLI Reference p535 |
| `SRG-APP-000457-NDM-000352` | II | The network device must install security-relevant firmware updates within 30 days unless the time period is directed by an authoritative source (e.g., IAVM, CTOs, DTMs, STIGs). | feature row (no Cisco rule) | FortiSwitch 7.6.7 Feature Matrix p1; FortiSwitchOS-7.6.7-Administration_Guide—Standalone_Mode.pdf p60 |
| `SRG-APP-000131-NDM-000243` | II | The network device must prevent the installation of patches, service packs, or application components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p233; FortiSwitchOS 7.6.7 CLI Reference p389 |

**Uses.** `sw-648f-1`, `files-201` (P15, P16), the Fortinet support site, and a firmware image for an upgrade test. Workbook prerequisites: P15 (P15 An SFTP server and account for configuration backups).

**Configure.**

1. Create a stitch that backs up the configuration on every change.

   ```text
   config system automation-trigger
       edit <TRIGGER>
           set trigger-type event-based
           set event-type config-change
   end
   config system automation-action
       edit <ACTION>
           set action-type cli-script
           set script "execute backup config sftp <FILE> <SFTP_SERVER> <USER> <PASSWORD>"
   end
   config system automation-stitch
       edit <STITCH>
           set trigger <TRIGGER>
           set action <ACTION>
   end
   config system global
       set revision-backup-on-logout enable
   end
   ```

2. Record the release and compare it with the vendor's support dates (by procedure).

   ```text
   get system status
   ```

3. Check the firmware information before and after an upgrade.

   ```text
   diagnose sys firmware info
   ```

4. Plan security updates: read the release notes and record the date you applied each security-relevant release. In managed mode the FortiGate performs the upgrade (`SRG-APP-000457-NDM-000352`); in standalone mode use `execute restore image` from `files-201`.

**Positive test.** Change any setting: within a minute a new configuration file appears on `files-201`. `get system status` shows the release, and the support-dates check shows it is current.

**Negative test.** Try to load a corrupted or unsigned image from `files-201`: the switch refuses it and `diagnose sys firmware info` still shows the old release. Stop the SFTP service: the stitch logs a failed backup.

**Evidence.** The backup file listing, `get system status`, the support-date record, and the refused-image output.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.10 — Audit of privileged functions, privilege changes, and session start and end

**Goal.** Show that the switch records each use of a privileged function, each change to an administrator's privileges, and the start and end time of each administrator session.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000343-NDM-000289` | II | Audit the execution of privileged functions | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000495-NDM-000318` | II | Log the modification of administrator privileges | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |
| `SRG-APP-000505-NDM-000322` | II | Record the start and end time of each administrator session | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p24 |

**Uses.** `sw-648f-1`, `syslog-201a` (P4), `admin-201`.

These three requirements come from Cisco rules (`CISC-ND-000940`, `CISC-ND-001240`, `CISC-ND-001280`) whose SRG IDs are not among the current NDM requirements in Chapter 01. FortiSwitchOS meets them with its event logs; the lab proves each record exists and carries a user name and a time.

**Configure.**

1. Turn on system and user event logging so configuration changes, account changes, and logons and logouts are recorded.

   ```text
   config log eventfilter
       set event enable
       set system enable
       set user enable
   end
   ```

2. Forward the events to `syslog-201a` over the P4 path from Lab 999.4, so a record survives a change to the switch.

**Positive test.** Log in as `admin-lab`, run a privileged `config` command, log out, and log in again. The log shows the logon, the command's configuration change with the user name, and the logout, each with a time stamp. Change the access profile of a test account from read-only to read-write: the log shows who changed it and the account affected. Subtract the logon time from the logout time to get the session length.

**Negative test.** Turn off `set system enable` and repeat the privilege change: no record is written, which shows the setting is what produces the evidence. Turn it back on. Close the SSH client without a clean logout and confirm that the session still ends in the log when the idle timeout expires.

**Evidence.** The three log lines (privileged change, privilege modification, session start and end) from the switch and from `syslog-201a`, and the setting before and after.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.11 — Replay-resistant management access

**Goal.** Show that privileged management sessions use only protocols whose per-session keys and message authentication resist replay, and that a captured session cannot be played back.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000156-NDM-000250` | II | Use replay-resistant authentication for privileged network access | Equivalent setting | FortiSwitchOS 7.6.7 Administration Guide (Standalone Mode) p17 |

**Uses.** `sw-648f-1`, `admin-201`, `attacker-201` on the management path. Workbook prerequisites: P10 (P10 A management interface with an address: the management port or a management SVI on a dedicated VLAN).

**Configure.**

1. Allow only HTTPS and SSH on the management interface and turn on strong cryptography.

   ```text
   config system interface
       edit mgmt-svi
           set allowaccess https ssh
   end
   ```

2. Enforce strong cryptography globally.

   ```text
   config system global
       set strong-crypto enable
   end
   ```

**Positive test.** `ssh admin-lab@10.200.0.91` and `https://10.200.0.91` both work. `nmap -p 22,23,80,443 10.200.0.91` from `admin-201` shows only 22 and 443 open.

**Negative test.** Capture an SSH login with `tcpdump -w replay.pcap` on `attacker-201`, then replay the file with `tcpreplay -i <NIC_ATK> replay.pcap`. The switch does not log anyone in, because each session has its own key and sequence numbers. Try `telnet 10.200.0.91` and `curl http://10.200.0.91`: both are refused.

**Evidence.** The `nmap` result, the capture and the failed replay, and the refused Telnet and HTTP attempts.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 5.12 — Denial-of-service safeguards for the switch

**Goal.** Show that the switch drops known denial-of-service packet patterns in hardware and limits broadcast storms, and record that FortiSwitchOS has no configurable control-plane policing.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-APP-000435-NDM-000315` | II | Protect against known denial-of-service attacks with organization-defined safeguards | Partial | FortiSwitchOS 7.6.7 CLI Reference p173 |

**Uses.** `sw-648f-1`, `attacker-201` with `hping3` and `scapy`, and `flow-201` (P17) to watch the rates.

This requirement is *Partial*: the hardware checks and storm control are real, but the switch has no equivalent of a configurable control-plane policy. The lab records both facts. Which `security-feature` checks exist depends on the model, so run `config switch security-feature` and `set ?` first and record the list.

**Configure.**

1. Turn on the hardware DoS checks and storm control on the host port.

   ```text
   config switch security-feature
       set sip-eq-dip enable
       set ip-pod enable
       set icmp-frag enable
   end
   ```

2. Limit broadcast traffic on the host port.

   ```text
   config switch physical-port
       edit <PORT_EP1>
           set storm-control-mode override
           config storm-control
               set broadcast enable
               set rate 1000
           end
   end
   ```

**Positive test.** Send normal traffic from the endpoint. It passes, and the management session stays responsive.

**Negative test.** From `attacker-201`, send a packet whose source and destination address are the same (`hping3 --spoof 10.200.0.91 -a 10.200.0.91 10.200.0.91 -c 100`) and fragmented ICMP (`hping3 --icmp -f 10.200.0.91 -c 100`): the switch drops them and the counters rise. Send a broadcast flood above the rate: the port stops passing the excess. Record that no setting limits packets sent to the switch's own CPU, and note the compensating control (an upstream filter).

**Evidence.** The `config switch security-feature` output with the model's list of checks, the packet captures before and after, and the counters.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

## Lab Verification

Complete this sign-off once Labs 5.1 to 5.12 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from the workbook's CLI-checked syntax and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiSwitch NDM Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FSW-ND-000010 — SRG-APP-000001-NDM-000200

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000001-NDM-000200 |
| Rule ID | SV-FSW-APP-000001-NDM-000200r1 |
| STIG ID | FSW-ND-000010 |
| SRG ID | SRG-APP-000001-NDM-000200 |
| Severity | CAT II |
| Legacy IDs | SV-202140, V-202140 |
| Classification | Unclassified |

**Rule Title:** Limit concurrent management sessions to an organization-defined number

**Discussion:**

Device management includes the ability to control the number of administrators and management sessions that manage a device. Limiting the number of allowed administrators and sessions per administrator based on account type, role, or access type is helpful in limiting risks related to DoS attacks.

This requirement addresses concurrent sessions for administrative accounts and does not address concurrent sessions by a single administrator via multiple administrative accounts. The maximum number of concurrent sessions should be defined based upon mission needs and the operational environment for each system. At a minimum, limits must be set for SSH, HTTPS, account of last resort, and root account sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-000054**: Limit the number of concurrent sessions for each organization-defined account and/or account type to an organization-defined number.

- NIST SP 800-53 :: AC-10
- NIST SP 800-53A :: AC-10.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-10
- NIST SP 800-53 Revision 5 :: AC-10

### FSW-ND-000060 — SRG-APP-000033-NDM-000212

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000033-NDM-000212 |
| Rule ID | SV-FSW-APP-000033-NDM-000212r1 |
| STIG ID | FSW-ND-000060 |
| SRG ID | SRG-APP-000033-NDM-000212 |
| Severity | CAT I |
| Legacy IDs | SV-202017, V-202017 |
| Classification | Unclassified |

**Rule Title:** The network device must be configured to assign appropriate user roles or access levels to authenticated users.

**Discussion:**

Successful identification and authentication must not automatically give an entity full access to a network device or security domain. The lack of authorization-based access control could result in the immediate compromise and unauthorized access to sensitive information. All DOD systems must be properly configured to incorporate access control methods that do not rely solely on authentication for authorized access.

Authorization is the process of determining whether an entity, once authenticated, is permitted to access a specific asset or set of resources. Information systems use access control policies and enforcement mechanisms to implement this requirement. Authorization procedures and controls must be implemented to ensure each authenticated entity also has a validated and current authorization.

Some network devices are pre-configured with security groups. Other network devices enable operators to create custom security groups with custom permissions. For example, an ISSM may require read-only access to audit the network device. Operators may create an audit security group, define permissions and access levels for members of the group, and then assign the ISSM’s user persona to the audit security group. This is still considered privileged access, but the ISSM’s security group is more restrictive than the network administrator’s security group.

Network devices that rely on AAA brokers for authentication and authorization services may need to identify the available security groups or access levels available on the network devices and convey that information to the AAA operator. Once the AAA broker identifies the user persona on the centralized directory service, the user’s security group memberships can be retrieved. The AAA operator may need to create a mapping that links target security groups from the directory service to the appropriate security groups or access levels on the network device. Once these mappings are configured, authorizations can happen dynamically, based on each user’s directory service group membership.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-000213**: Enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies.

- NIST SP 800-53 :: AC-3
- NIST SP 800-53A :: AC-3.1
- NIST SP 800-53 Revision 4 :: AC-3
- NIST SP 800-53 Revision 5 :: AC-3

### FSW-ND-000070 — SRG-APP-000038-NDM-000213

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000038-NDM-000213 |
| Rule ID | SV-FSW-APP-000038-NDM-000213r1 |
| STIG ID | FSW-ND-000070 |
| SRG ID | SRG-APP-000038-NDM-000213 |
| Severity | CAT II |
| Legacy IDs | SV-202018, V-202018 |
| Classification | Unclassified |

**Rule Title:** Allow management access only from authorized networks and over approved protocols

**Discussion:**

A mechanism to detect and prevent unauthorized communication flow must be configured or provided as part of the system design. If management information flow is not enforced based on approved authorizations, the network device may become compromised. Information flow control regulates where management information is allowed to travel within a network device. The flow of all management information must be monitored and controlled so it does not introduce any unacceptable risk to the network device or data.

Application-specific examples of enforcement occur in systems that employ rule sets or establish configuration settings that restrict information system services or message-filtering capability based on message content (e.g., implementing key word searches or using document characteristics).

Applications providing information flow control must be able to enforce approved authorizations for controlling the flow of management information within the system in accordance with applicable policy.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-001368**: Enforce approved authorizations for controlling the flow of information within the system based on organization-defined information flow control policies.

- NIST SP 800-53 :: AC-4
- NIST SP 800-53A :: AC-4.1 (iii)
- NIST SP 800-53 Revision 4 :: AC-4
- NIST SP 800-53 Revision 5 :: AC-4

### FSW-ND-000170 — SRG-APP-000133-NDM-000244

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000133-NDM-000244 |
| Rule ID | SV-FSW-APP-000133-NDM-000244r1 |
| STIG ID | FSW-ND-000170 |
| SRG ID | SRG-APP-000133-NDM-000244 |
| Severity | CAT II |
| Legacy IDs | SV-202048, V-202048 |
| Classification | Unclassified |

**Rule Title:** Limit who can change the installed software

**Discussion:**

Changes to any software components of the network device can have significant effects on the overall security of the network. Therefore, only qualified and authorized individuals should be allowed administrative access to the network device for implementing any changes or upgrades. If the network device were to enable non-authorized users to make changes to software libraries, those changes could be implemented without undergoing testing, validation, and approval.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-001499**: Limit privileges to change software resident within software libraries.

- NIST SP 800-53 :: CM-5 (6)
- NIST SP 800-53A :: CM-5 (6).1
- NIST SP 800-53 Revision 4 :: CM-5 (6)
- NIST SP 800-53 Revision 5 :: CM-5 (6)

### FSW-ND-000140 — SRG-APP-000119-NDM-000236

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000119-NDM-000236 |
| Rule ID | SV-FSW-APP-000119-NDM-000236r1 |
| STIG ID | FSW-ND-000140 |
| SRG ID | SRG-APP-000119-NDM-000236 |
| Severity | CAT II |
| Legacy IDs | SV-202040, V-202040 |
| Classification | Unclassified |

**Rule Title:** Protect audit information from unauthorized modification

**Discussion:**

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit network device activity.

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the network device must protect audit information from unauthorized modification.

This requirement can be achieved through multiple methods, which will depend upon system architecture and design. Some commonly employed methods include ensuring log files receive the proper file system permissions and limiting log data locations.

Network devices providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights that the user enjoys in order to make access decisions regarding the modification of audit data.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-000163**: Protect audit information from unauthorized modification.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FSW-ND-000150 — SRG-APP-000120-NDM-000237

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000120-NDM-000237 |
| Rule ID | SV-FSW-APP-000120-NDM-000237r1 |
| STIG ID | FSW-ND-000150 |
| SRG ID | SRG-APP-000120-NDM-000237 |
| Severity | CAT II |
| Legacy IDs | SV-202041, V-202041 |
| Classification | Unclassified |

**Rule Title:** Protect audit information from unauthorized deletion

**Discussion:**

Audit information includes all information (e.g., audit records, audit settings, and audit reports) needed to successfully audit information system activity.

If audit data were to become compromised, then forensic analysis and discovery of the true source of potentially malicious system activity is impossible to achieve.

To ensure the veracity of audit data, the network device must protect audit information from unauthorized deletion. This requirement can be achieved through multiple methods, which will depend upon system architecture and design. Some commonly employed methods include: ensuring log files receive the proper file system permissions utilizing file system protections, restricting access, and backing up log data to ensure log data is retained.

Network devices providing a user interface to audit data will leverage user permissions and roles identifying the user accessing the data and the corresponding rights the user enjoys in order to make access decisions regarding the deletion of audit data.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-000164**: Protect audit information from unauthorized deletion.

- NIST SP 800-53 :: AU-9
- NIST SP 800-53A :: AU-9.1
- NIST SP 800-53 Revision 4 :: AU-9
- NIST SP 800-53 Revision 5 :: AU-9 a

### FSW-ND-000180 — SRG-APP-000142-NDM-000245

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000142-NDM-000245 |
| Rule ID | SV-FSW-APP-000142-NDM-000245r1 |
| STIG ID | FSW-ND-000180 |
| SRG ID | SRG-APP-000142-NDM-000245 |
| Severity | CAT I |
| Legacy IDs | SV-202049, V-202049 |
| Classification | Unclassified |

**Rule Title:** Disable unnecessary and nonsecure functions and services

**Discussion:**

In order to prevent unauthorized connection of devices, unauthorized transfer of information, or unauthorized tunneling (i.e., embedding of data types within data types), organizations must disable unused or unnecessary physical and logical ports/protocols on information systems.

Network devices are capable of providing a wide variety of functions and services. Some of the functions and services provided by default may not be necessary to support essential organizational operations. Additionally, it is sometimes convenient to provide multiple services from a single component (e.g., email and web services); however, doing so increases risk over limiting the services provided by any one component.

To support the requirements and principles of least functionality, the network device must support the organizational requirements providing only essential capabilities and limiting the use of ports, protocols, and/or services to only those required, authorized, and approved. Some network devices have capabilities enabled by default; if these capabilities are not necessary, they must be disabled. If a particular capability is used, then it must be documented and approved.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-000382**: Configure the system to prohibit or restrict the use of organization-defined prohibited or restricted functions, system ports, protocols, software, and/or services.

- NIST SP 800-53 :: CM-7
- NIST SP 800-53A :: CM-7.1 (iii)
- NIST SP 800-53 Revision 4 :: CM-7 b
- NIST SP 800-53 Revision 5 :: CM-7 b

### FSW-ND-000190 — SRG-APP-000148-NDM-000346

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000148-NDM-000346 |
| Rule ID | SV-FSW-APP-000148-NDM-000346r1 |
| STIG ID | FSW-ND-000190 |
| SRG ID | SRG-APP-000148-NDM-000346 |
| Severity | CAT II |
| Legacy IDs | SV-202051, V-202051 |
| Classification | Unclassified |

**Rule Title:** Keep only one local account, as the account of last resort

**Discussion:**

Authentication for administrative (privileged level) access to the device is required at all times. An account can be created on the device's local database for use when the authentication server is down or connectivity between the device and the authentication server is not operable. This account is referred to as the account of last resort since it is intended to be used as a last resort and when immediate administrative access is absolutely necessary.

The account of last resort logon credentials must be stored in a sealed envelope and kept in a safe. The safe must be periodically audited to verify the envelope remains sealed. The signature of the auditor and the date of the audit should be added to the envelope as a record. Administrators should secure the credentials and disable the root account (if possible) when not needed for system administration functions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.1](#lab-51--administrator-access-control-roles-trusted-hosts-services-and-the-local-account).

**CCIs:**

**CCI-001358**: Establish privileged user accounts in accordance with a role-based access scheme; or an attribute-based access scheme.

- NIST SP 800-53 :: AC-2 (7) (a)
- NIST SP 800-53A :: AC-2 (7).1 (i)
- NIST SP 800-53 Revision 4 :: AC-2 (7) (a)
- NIST SP 800-53 Revision 5 :: AC-2 (7) (a)

**CCI-002111**: The organization identifies and selects the organization-defined information system account types of information system accounts which support organizational missions/business functions.

- NIST SP 800-53 Revision 4 :: AC-2 a

### FSW-ND-000080 — SRG-APP-000065-NDM-000214

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000065-NDM-000214 |
| Rule ID | SV-FSW-APP-000065-NDM-000214r1 |
| STIG ID | FSW-ND-000080 |
| SRG ID | SRG-APP-000065-NDM-000214 |
| Severity | CAT II |
| Legacy IDs | SV-202019, V-202019 |
| Classification | Unclassified |

**Rule Title:** Lock an account for 15 minutes after three failed logons

**Discussion:**

By limiting the number of failed login attempts, the risk of unauthorized system access via user password guessing, otherwise known as brute-forcing, is reduced.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-000044**: Enforce the organization-defined limit of consecutive invalid logon attempts by a user during the organization-defined time period.

- NIST SP 800-53 :: AC-7 a
- NIST SP 800-53A :: AC-7.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-7 a
- NIST SP 800-53 Revision 5 :: AC-7 a

### FSW-ND-000090 — SRG-APP-000068-NDM-000215

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000068-NDM-000215 |
| Rule ID | SV-FSW-APP-000068-NDM-000215r1 |
| STIG ID | FSW-ND-000090 |
| SRG ID | SRG-APP-000068-NDM-000215 |
| Severity | CAT II |
| Legacy IDs | SV-202020, V-202020 |
| Classification | Unclassified |

**Rule Title:** Show the DoD Notice and Consent Banner before logon

**Discussion:**

Display of the DoD-approved use notification before granting access to the network device ensures privacy and security notification verbiage used is consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidance.

System use notifications are required only for access via logon interfaces with human users.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-000048**: Display an organization-defined system use notification message or banner to users before granting access to the system that provides privacy and security notices consistent with applicable federal laws, Executive Orders, directives, policies, regulations, standards, and guidelines.

- NIST SP 800-53 :: AC-8 a
- NIST SP 800-53A :: AC-8.1 (ii)
- NIST SP 800-53 Revision 4 :: AC-8 a
- NIST SP 800-53 Revision 5 :: AC-8 a

### FSW-ND-000290 — SRG-APP-000190-NDM-000267

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000190-NDM-000267 |
| Rule ID | SV-FSW-APP-000190-NDM-000267r1 |
| STIG ID | FSW-ND-000290 |
| SRG ID | SRG-APP-000190-NDM-000267 |
| Severity | CAT I |
| Legacy IDs | SV-202074, V-202074 |
| Classification | Unclassified |

**Rule Title:** End management sessions after five minutes of inactivity

**Discussion:**

Terminating an idle session within a short time period reduces the window of opportunity for unauthorized personnel to take control of a management session enabled on the console or console port that has been left unattended. In addition, quickly terminating an idle session will also free up resources committed by the managed network element.

Terminating network connections associated with communications sessions includes, for example, de-allocating associated TCP/IP address/port pairs at the operating system level, or de-allocating networking assignments at the application level if multiple application sessions are using a single, operating system-level network connection. This does not mean that the device terminates all sessions or network access; it only ends the inactive session and releases the resources associated with that session.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.2](#lab-52--logon-protections-lockout-banner-and-session-timeout).

**CCIs:**

**CCI-001133**: Terminate the network connection associated with a communications session at the end of the session or after an organization-defined time period of inactivity.

- NIST SP 800-53 :: SC-10
- NIST SP 800-53A :: SC-10.1 (ii)
- NIST SP 800-53 Revision 4 :: SC-10
- NIST SP 800-53 Revision 5 :: SC-10

### FSW-ND-000210 — SRG-APP-000164-NDM-000252

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000164-NDM-000252 |
| Rule ID | SV-FSW-APP-000164-NDM-000252r1 |
| STIG ID | FSW-ND-000210 |
| SRG ID | SRG-APP-000164-NDM-000252 |
| Severity | CAT II |
| Legacy IDs | SV-202057, V-202057 |
| Classification | Unclassified |

**Rule Title:** Require passwords of at least 15 characters

**Discussion:**

Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks. Password length is one factor of several that helps to determine strength and how long it takes to crack a password.

The shorter the password, the lower the number of possible combinations that must be tested before the password is compromised. Use of more characters in a password helps to increase exponentially the time and/or resources required to compromise the password.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000220 — SRG-APP-000166-NDM-000254

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000166-NDM-000254 |
| Rule ID | SV-FSW-APP-000166-NDM-000254r1 |
| STIG ID | FSW-ND-000220 |
| SRG ID | SRG-APP-000166-NDM-000254 |
| Severity | CAT II |
| Legacy IDs | SV-202059, V-202059 |
| Classification | Unclassified |

**Rule Title:** Require at least one uppercase character in passwords

**Discussion:**

Use of a complex passwords helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password is, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000230 — SRG-APP-000167-NDM-000255

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000167-NDM-000255 |
| Rule ID | SV-FSW-APP-000167-NDM-000255r1 |
| STIG ID | FSW-ND-000230 |
| SRG ID | SRG-APP-000167-NDM-000255 |
| Severity | CAT II |
| Legacy IDs | SV-202060, V-202060 |
| Classification | Unclassified |

**Rule Title:** Require at least one lowercase character in passwords

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000240 — SRG-APP-000168-NDM-000256

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000168-NDM-000256 |
| Rule ID | SV-FSW-APP-000168-NDM-000256r1 |
| STIG ID | FSW-ND-000240 |
| SRG ID | SRG-APP-000168-NDM-000256 |
| Severity | CAT II |
| Legacy IDs | SV-202061, V-202061 |
| Classification | Unclassified |

**Rule Title:** Require at least one numeric character in passwords

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000250 — SRG-APP-000169-NDM-000257

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000169-NDM-000257 |
| Rule ID | SV-FSW-APP-000169-NDM-000257r1 |
| STIG ID | FSW-ND-000250 |
| SRG ID | SRG-APP-000169-NDM-000257 |
| Severity | CAT II |
| Legacy IDs | SV-202062, V-202062 |
| Classification | Unclassified |

**Rule Title:** Require at least one special character in passwords

**Discussion:**

Use of a complex password helps to increase the time and resources required to compromise the password. Password complexity, or strength, is a measure of the effectiveness of a password in resisting attempts at guessing and brute-force attacks.

Password complexity is one factor of several that determine how long it takes to crack a password. The more complex the password, the greater the number of possible combinations that need to be tested before the password is compromised.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000260 — SRG-APP-000170-NDM-000329

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000170-NDM-000329 |
| Rule ID | SV-FSW-APP-000170-NDM-000329r1 |
| STIG ID | FSW-ND-000260 |
| SRG ID | SRG-APP-000170-NDM-000329 |
| Severity | CAT II |
| Legacy IDs | SV-202063, V-202063 |
| Classification | Unclassified |

**Rule Title:** Change at least eight character positions when a password changes

**Discussion:**

If the application allows the user to consecutively reuse extensive portions of passwords, this increases the chances of password compromise by increasing the window of opportunity for attempts at guessing and brute-force attacks.

The number of changed characters refers to the number of changes required with respect to the total number of positions in the current password. In other words, characters may be the same within the two passwords; however, the positions of the like characters must be different.

Multifactor authentication (MFA) is required for all administrative and user accounts on network devices, except for an account of last resort and (where applicable) a root account. Passwords should only be used when MFA using PKI is not available, and for the account of last resort and root account.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004066**: For password-based authentication, enforce organization-defined composition and complexity rules.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (h)

### FSW-ND-000270 — SRG-APP-000171-NDM-000258

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000171-NDM-000258 |
| Rule ID | SV-FSW-APP-000171-NDM-000258r1 |
| STIG ID | FSW-ND-000270 |
| SRG ID | SRG-APP-000171-NDM-000258 |
| Severity | CAT I |
| Legacy IDs | SV-202064, V-202064 |
| Classification | Unclassified |

**Rule Title:** Store only cryptographic representations (hashes) of passwords

**Discussion:**

Passwords need to be protected at all times, and encryption is the standard method for protecting passwords. If passwords are not encrypted, they can be plainly read (i.e., clear text) and easily compromised.

Network devices must enforce cryptographic representations of passwords when storing passwords in databases, configuration files, and log files. Passwords must be protected at all times; using a strong one-way hashing encryption algorithm with a salt is the standard method for providing a means to validate a password without having to store the actual password.

Performance and time required to access are factors that must be considered, and the one way hash is the most feasible means of securing the password and providing an acceptable measure of password security. If passwords are stored in clear text, they can be plainly read and easily compromised.

In many instances, verifying the user knows a password is performed using a password verifier. In its simplest form, a password verifier is a computational function that is capable of creating a hash of a password and determining if the value provided by the user matches the stored hash.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.3](#lab-53--password-policy-length-character-classes-change-distance-and-hashing).

**CCIs:**

**CCI-004062**: For password-based authentication, store passwords using an approved salted key derivation function, preferably using a keyed hash.

- NIST SP 800-53 Revision 5 :: IA-5 (1) (d)

### FSW-ND-000020 — SRG-APP-000026-NDM-000208

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000026-NDM-000208 |
| Rule ID | SV-FSW-APP-000026-NDM-000208r1 |
| STIG ID | FSW-ND-000020 |
| SRG ID | SRG-APP-000026-NDM-000208 |
| Severity | CAT II |
| Legacy IDs | SV-202013, V-202013 |
| Classification | Unclassified |

**Rule Title:** Audit the creation of accounts

**Discussion:**

Upon gaining access to a network device, an attacker will often first attempt to create a persistent method of reestablishing access. One way to accomplish this is to create a new account. Notification of account creation helps to mitigate this risk. Auditing account creation provides the necessary reconciliation that account management procedures are being followed. Without this audit trail, personnel without the proper authorization may gain access to critical network nodes.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000018**: Automatically audit account creation actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FSW-ND-000030 — SRG-APP-000027-NDM-000209

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000027-NDM-000209 |
| Rule ID | SV-FSW-APP-000027-NDM-000209r1 |
| STIG ID | FSW-ND-000030 |
| SRG ID | SRG-APP-000027-NDM-000209 |
| Severity | CAT II |
| Legacy IDs | SV-202014, V-202014 |
| Classification | Unclassified |

**Rule Title:** Audit the modification of accounts

**Discussion:**

Since the accounts in the network device are privileged or system-level accounts, account management is vital to the security of the network device. Account management by a designated authority ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel with the appropriate and necessary privileges. Auditing account modification along with an automatic notification to appropriate individuals will provide the necessary reconciliation that account management procedures are being followed. If modifications to management accounts are not audited, reconciliation of account management procedures cannot be tracked.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-001403**: Automatically audit account modification actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FSW-ND-000040 — SRG-APP-000028-NDM-000210

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000028-NDM-000210 |
| Rule ID | SV-FSW-APP-000028-NDM-000210r1 |
| STIG ID | FSW-ND-000040 |
| SRG ID | SRG-APP-000028-NDM-000210 |
| Severity | CAT II |
| Legacy IDs | SV-202015, V-202015 |
| Classification | Unclassified |

**Rule Title:** Audit the disabling of accounts

**Discussion:**

Account management, as a whole, ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel. Auditing account disabling actions will support account management procedures. When device management accounts are disabled, user or service accessibility may be affected. Auditing also ensures authorized active accounts remain enabled and available for use when required.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-001404**: Automatically audit account disabling actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FSW-ND-000050 — SRG-APP-000029-NDM-000211

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000029-NDM-000211 |
| Rule ID | SV-FSW-APP-000029-NDM-000211r1 |
| STIG ID | FSW-ND-000050 |
| SRG ID | SRG-APP-000029-NDM-000211 |
| Severity | CAT II |
| Legacy IDs | SV-202016, V-202016 |
| Classification | Unclassified |

**Rule Title:** Audit the removal of accounts

**Discussion:**

Account management, as a whole, ensures access to the network device is being controlled in a secure manner by granting access to only authorized personnel. Auditing account removal actions will support account management procedures. When device management accounts are terminated, user or service accessibility may be affected. Auditing also ensures authorized active accounts remain enabled and available for use when required.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-001405**: Automatically audit account removal actions.

- NIST SP 800-53 :: AC-2 (4)
- NIST SP 800-53A :: AC-2 (4).1 (i and ii)
- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FSW-ND-000300 — SRG-APP-000319-NDM-000283

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000319-NDM-000283 |
| Rule ID | SV-FSW-APP-000319-NDM-000283r1 |
| STIG ID | FSW-ND-000300 |
| SRG ID | SRG-APP-000319-NDM-000283 |
| Severity | CAT II |
| Legacy IDs | SV-202088, V-202088 |
| Classification | Unclassified |

**Rule Title:** Audit the enabling of accounts

**Discussion:**

Once an attacker establishes initial access to a system, the attacker often attempts to create a persistent method of reestablishing access. One way to accomplish this is for the attacker to simply enable a new or disabled account. Notification of account enabling is one method for mitigating this risk. A comprehensive account management process will ensure an audit trail which documents the creation of application user accounts and notifies administrators and Information Assurance Officers (IAO). Such a process greatly reduces the risk that accounts will be surreptitiously created and provides logging that can be used for forensic purposes.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-002130**: Automatically audit account enabling actions.

- NIST SP 800-53 Revision 4 :: AC-2 (4)
- NIST SP 800-53 Revision 5 :: AC-2 (4)

### FSW-ND-000100 — SRG-APP-000080-NDM-000220

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000080-NDM-000220 |
| Rule ID | SV-FSW-APP-000080-NDM-000220r1 |
| STIG ID | FSW-ND-000100 |
| SRG ID | SRG-APP-000080-NDM-000220 |
| Severity | CAT II |
| Legacy IDs | SV-202025, V-202025 |
| Classification | Unclassified |

**Rule Title:** Audit all administrator activity

**Discussion:**

This requirement supports non-repudiation of actions taken by an administrator and is required in order to maintain the integrity of the configuration management process. All configuration changes to the network device are logged, and administrators authenticate with two-factor authentication before gaining administrative access. Together, these processes will ensure the administrators can be held accountable for the configuration changes they implement.

To meet this requirement, the network device must log administrator access and activity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000166**: Provide irrefutable evidence that an individual (or process acting on behalf of an individual) falsely denying having performed organization-defined actions to be covered by non-repudiation.

- NIST SP 800-53 :: AU-10
- NIST SP 800-53A :: AU-10.1
- NIST SP 800-53 Revision 4 :: AU-10
- NIST SP 800-53 Revision 5 :: AU-10

### FSW-ND-000130 — SRG-APP-000101-NDM-000231

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000101-NDM-000231 |
| Rule ID | SV-FSW-APP-000101-NDM-000231r1 |
| STIG ID | FSW-ND-000130 |
| SRG ID | SRG-APP-000101-NDM-000231 |
| Severity | CAT II |
| Legacy IDs | SV-202036, V-202036 |
| Classification | Unclassified |

**Rule Title:** Log the full text of privileged commands

**Discussion:**

Reconstruction of harmful events or forensic analysis is not possible if audit records do not contain enough information.

Organizations consider limiting the additional audit information to only that information explicitly needed for specific audit requirements. The additional information required is dependent on the type of information (i.e., sensitivity of the data and the environment within which it resides). At a minimum, the organization must audit full-text recording of privileged commands. The organization must maintain audit trails in sufficient detail to reconstruct events to determine the cause and impact of compromise.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000135**: Generate audit records containing the organization-defined additional information that is to be included in the audit records.

- NIST SP 800-53 :: AU-3 (1)
- NIST SP 800-53A :: AU-3 (1).1 (ii)
- NIST SP 800-53 Revision 4 :: AU-3 (1)
- NIST SP 800-53 Revision 5 :: AU-3 (1)

### FSW-ND-000420 — SRG-APP-000499-NDM-000319

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000499-NDM-000319 |
| Rule ID | SV-FSW-APP-000499-NDM-000319r1 |
| STIG ID | FSW-ND-000420 |
| SRG ID | SRG-APP-000499-NDM-000319 |
| Severity | CAT II |
| Legacy IDs | SV-202122, V-202122 |
| Classification | Unclassified |

**Rule Title:** Log the deletion of administrator privileges

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FSW-ND-000430 — SRG-APP-000503-NDM-000320

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000503-NDM-000320 |
| Rule ID | SV-FSW-APP-000503-NDM-000320r1 |
| STIG ID | FSW-ND-000430 |
| SRG ID | SRG-APP-000503-NDM-000320 |
| Severity | CAT II |
| Legacy IDs | SV-202123, V-202123 |
| Classification | Unclassified |

**Rule Title:** Log successful and unsuccessful logons

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FSW-ND-000440 — SRG-APP-000504-NDM-000321

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000504-NDM-000321 |
| Rule ID | SV-FSW-APP-000504-NDM-000321r1 |
| STIG ID | FSW-ND-000440 |
| SRG ID | SRG-APP-000504-NDM-000321 |
| Severity | CAT II |
| Legacy IDs | SV-202124, V-202124 |
| Classification | Unclassified |

**Rule Title:** Log privileged activities

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.4](#lab-54--audit-events-accounts-privileged-commands-and-logons).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FSW-ND-000110 — SRG-APP-000096-NDM-000226

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000096-NDM-000226 |
| Rule ID | SV-FSW-APP-000096-NDM-000226r1 |
| STIG ID | FSW-ND-000110 |
| SRG ID | SRG-APP-000096-NDM-000226 |
| Severity | CAT II |
| Legacy IDs | SV-202031, V-202031 |
| Classification | Unclassified |

**Rule Title:** Record the date and time of each audited event

**Discussion:**

It is essential for security personnel to know what is being done, what was attempted, where it was done, when it was done, and by whom it was done in order to compile an accurate risk assessment. Logging the date and time of each detected event provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured network device. In order to establish and correlate the series of events leading up to an outage or attack, it is imperative the date and time are recorded in all log records.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-000131**: Ensure that audit records containing information that establishes when the event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 b

### FSW-ND-000120 — SRG-APP-000097-NDM-000227

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000097-NDM-000227 |
| Rule ID | SV-FSW-APP-000097-NDM-000227r1 |
| STIG ID | FSW-ND-000120 |
| SRG ID | SRG-APP-000097-NDM-000227 |
| Severity | CAT II |
| Legacy IDs | SV-202032, V-202032 |
| Classification | Unclassified |

**Rule Title:** Record where each audited event occurred

**Discussion:**

In order to compile an accurate risk assessment and provide forensic analysis, it is essential for security personnel to know where events occurred, such as device hardware components, device software modules, session identifiers, filenames, host names, and functionality.

Associating information about where the event occurred within the network device provides a means of investigating an attack; recognizing resource utilization or capacity thresholds; or identifying an improperly configured device.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-000132**: Ensure that audit records containing information that establishes where the event occurred.

- NIST SP 800-53 :: AU-3
- NIST SP 800-53A :: AU-3.1
- NIST SP 800-53 Revision 4 :: AU-3
- NIST SP 800-53 Revision 5 :: AU-3 c

### FSW-ND-000340 — SRG-APP-000374-NDM-000299

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000374-NDM-000299 |
| Rule ID | SV-FSW-APP-000374-NDM-000299r1 |
| STIG ID | FSW-ND-000340 |
| SRG ID | SRG-APP-000374-NDM-000299 |
| Severity | CAT II |
| Legacy IDs | SV-202102, V-202102 |
| Classification | Unclassified |

**Rule Title:** The network device must record time stamps for audit records that can be mapped to Coordinated Universal Time (UTC) or Greenwich Mean Time (GMT).

**Discussion:**

If time stamps are not consistently applied and there is no common time reference, it is difficult to perform forensic analysis.

Time stamps generated by the application include date and time. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-001890**: Record time stamps for audit records that use Coordinated Universal Time, have a fixed local time offset from Coordinated Universal Time, or that include the local time offset as part of the time stamp.

- NIST SP 800-53 Revision 4 :: AU-8 b
- NIST SP 800-53 Revision 5 :: AU-8 b

### FSW-ND-000520 — SRG-APP-000925-NDM-000330

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000925-NDM-000330 |
| Rule ID | SV-FSW-APP-000925-NDM-000330r1 |
| STIG ID | FSW-ND-000520 |
| SRG ID | SRG-APP-000925-NDM-000330 |
| Severity | CAT II |
| Legacy IDs | SV-264308, V-264308 |
| Classification | Unclassified |

**Rule Title:** Synchronize the clock with two redundant authoritative time sources

**Discussion:**

Synchronization of internal system clocks with an authoritative source provides uniformity of time stamps for systems with multiple system clocks and systems connected over a network.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-004923**: Compare the internal system clocks on an organization-defined frequency with organization-defined authoritative time source.

- NIST SP 800-53 Revision 5 :: SC-45 (1) (a)

### FSW-ND-000360 — SRG-APP-000395-NDM-000347

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000395-NDM-000347 |
| Rule ID | SV-FSW-APP-000395-NDM-000347r1 |
| STIG ID | FSW-ND-000360 |
| SRG ID | SRG-APP-000395-NDM-000347 |
| Severity | CAT II |
| Legacy IDs | SV-202112, V-202112 |
| Classification | Unclassified |

**Rule Title:** Authenticate NTP sources cryptographically

**Discussion:**

If Network Time Protocol is not authenticated, an attacker can introduce a rogue NTP server. This rogue server can then be used to send incorrect time information to network devices, which will make log timestamps inaccurate and affect scheduled actions. NTP authentication is used to prevent this tampering by authenticating the time source.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FSW-ND-000510 — SRG-APP-000920-NDM-000320

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000920-NDM-000320 |
| Rule ID | SV-FSW-APP-000920-NDM-000320r1 |
| STIG ID | FSW-ND-000510 |
| SRG ID | SRG-APP-000920-NDM-000320 |
| Severity | CAT II |
| Legacy IDs | SV-264307, V-264307 |
| Classification | Unclassified |

**Rule Title:** The network device must be configured to synchronize system clocks within and between systems or system components.

**Discussion:**

Time synchronization of system clocks is essential for the correct execution of many system services, including identification and authentication processes that involve certificates and time-of-day restrictions as part of access control. Denial of service or failure to deny expired credentials may result without properly synchronized clocks within and between systems and system components. Time is commonly expressed in Coordinated Universal Time (UTC), a modern continuation of Greenwich Mean Time (GMT), or local time with an offset from UTC. The granularity of time measurements refers to the degree of synchronization between system clocks and reference clocks, such as clocks synchronizing within hundreds of milliseconds or tens of milliseconds. Organizations may define different time granularities for system components. Time service can be critical to other security capabilities such as access control and identification and authentication depending on the nature of the mechanisms used to support the capabilities.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.5](#lab-55--audit-record-content-and-time-time-stamps-source-and-clock).

**CCIs:**

**CCI-004922**: Synchronize system clocks within and between systems or system components.

- NIST SP 800-53 Revision 5 :: SC-45

### FSW-ND-000320 — SRG-APP-000357-NDM-000293

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000357-NDM-000293 |
| Rule ID | SV-FSW-APP-000357-NDM-000293r1 |
| STIG ID | FSW-ND-000320 |
| SRG ID | SRG-APP-000357-NDM-000293 |
| Severity | CAT II |
| Legacy IDs | SV-202098, V-202098 |
| Classification | Unclassified |

**Rule Title:** Allocate local audit record storage as the organization requires

**Discussion:**

In order to ensure network devices have a sufficient storage capacity in which to write the audit logs, they need to be able to allocate audit record storage capacity.  The task of allocating audit record storage capacity is usually performed during initial device setup if it is modifiable.

The value for the organization-defined audit record storage requirement will depend on the amount of storage available on the network device, the anticipated volume of logs, the frequency of transfer from the network device to centralized log servers, and other factors.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers).

**CCIs:**

**CCI-001849**: Allocate audit log storage capacity to accommodate organization-defined audit log retention requirements.

- NIST SP 800-53 Revision 4 :: AU-4
- NIST SP 800-53 Revision 5 :: AU-4

### FSW-ND-000330 — SRG-APP-000360-NDM-000295

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000360-NDM-000295 |
| Rule ID | SV-FSW-APP-000360-NDM-000295r1 |
| STIG ID | FSW-ND-000330 |
| SRG ID | SRG-APP-000360-NDM-000295 |
| Severity | CAT II |
| Legacy IDs | SV-202100, V-202100 |
| Classification | Unclassified |

**Rule Title:** Alert on audit failures

**Discussion:**

It is critical for the appropriate personnel to be aware if a system is at risk of failing to process audit logs as required. Without a real-time alert, security personnel may be unaware of an impending failure of the audit capability and system operation may be adversely affected.

Alerts provide organizations with urgent messages. Real-time alerts provide these messages immediately (i.e., the time from event detection to alert occurs in seconds or less).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers).

**CCIs:**

**CCI-001858**: Provide an alert in an organization-defined real-time-period to organization-defined personnel, roles, and/or locations when organization-defined audit failure events requiring real-time alerts occur.

- NIST SP 800-53 Revision 4 :: AU-5 (2)
- NIST SP 800-53 Revision 5 :: AU-5 (2)

### FSW-ND-000460 — SRG-APP-000515-NDM-000325

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000515-NDM-000325 |
| Rule ID | SV-FSW-APP-000515-NDM-000325r1 |
| STIG ID | FSW-ND-000460 |
| SRG ID | SRG-APP-000515-NDM-000325 |
| Severity | CAT II |
| Legacy IDs | SV-202127, V-202127 |
| Classification | Unclassified |

**Rule Title:** The network device must off-load audit records onto a different system or media than the system being audited.

**Discussion:**

Information stored in one location is vulnerable to accidental or incidental deletion or alteration.

Off-loading is a common process in information systems with limited audit storage capacity.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FSW-ND-000500 — SRG-APP-000516-NDM-000350

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-NDM-000350 |
| Rule ID | SV-FSW-APP-000516-NDM-000350r1 |
| STIG ID | FSW-ND-000500 |
| SRG ID | SRG-APP-000516-NDM-000350 |
| Severity | CAT I |
| Legacy IDs | SV-213467, V-213467 |
| Classification | Unclassified |

**Rule Title:** Send logs to at least two central log servers

**Discussion:**

The aggregation of log data kept on a syslog server can be used to detect attacks and trigger an alert to the appropriate security personnel. The stored log data can be used to detect weaknesses in security that enable the network IA team to find and address these weaknesses before breaches can occur. Reviewing these logs, whether before or after a security breach, are important in showing whether someone is an internal employee or an outside threat.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second central log server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.6](#lab-56--audit-storage-failure-alerts-and-off-load-to-two-log-servers).

**CCIs:**

**CCI-001851**: Transfer audit logs per organization-defined frequency to a different system, system component, or media than the system or system component conducting the logging.

- NIST SP 800-53 Revision 4 :: AU-4 (1)
- NIST SP 800-53 Revision 5 :: AU-4 (1)

### FSW-ND-000370 — SRG-APP-000411-NDM-000330

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000411-NDM-000330 |
| Rule ID | SV-FSW-APP-000411-NDM-000330r1 |
| STIG ID | FSW-ND-000370 |
| SRG ID | SRG-APP-000411-NDM-000330 |
| Severity | CAT I |
| Legacy IDs | SV-202117, V-202117 |
| Classification | Unclassified |

**Rule Title:** Protect remote maintenance sessions with a FIPS-validated HMAC

**Discussion:**

Unapproved mechanisms that are used for authentication to the cryptographic module are not verified and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Nonlocal maintenance and diagnostic activities are those activities conducted by individuals communicating through a network, either an external network (e.g., the Internet) or an internal network.

Currently, HMAC is the only FIPS-approved algorithm for generating and verifying message/data authentication codes in accordance with FIPS 198-1. Products that are FIPS 140-2 validated will have an HMAC that meets specification; however, the option must be configured for use as the only message authentication code used for authentication to cryptographic modules.

Separate requirements for configuring applications and protocols used by each application (e.g., SNMPv3, SSHv2, NTP, HTTPS, and other protocols and applications that require server/client authentication) are required to implement this requirement. Where SSH is used, the SSHv2 protocol suite is required because it includes Layer 7 protocols such as SCP and SFTP, which can be used for secure file transfers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3).

**CCIs:**

**CCI-002890**: Implement organization-defined cryptographic mechanisms to protect the integrity of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)
- NIST SP 800-53 Revision 5 :: MA-4 (6)

### FSW-ND-000380 — SRG-APP-000412-NDM-000331

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000412-NDM-000331 |
| Rule ID | SV-FSW-APP-000412-NDM-000331r1 |
| STIG ID | FSW-ND-000380 |
| SRG ID | SRG-APP-000412-NDM-000331 |
| Severity | CAT I |
| Legacy IDs | SV-202118, V-202118 |
| Classification | Unclassified |

**Rule Title:** Encrypt remote maintenance sessions

**Discussion:**

This requires the use of secure protocols instead of their unsecured counterparts, such as SSH instead of telnet, SCP instead of FTP, and HTTPS instead of HTTP. If unsecured protocols (lacking cryptographic mechanisms) are used for sessions, the contents of those sessions will be susceptible to eavesdropping, potentially putting sensitive data (including administrator passwords) at risk of compromise and potentially allowing hijacking of maintenance sessions.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3).

**CCIs:**

**CCI-003123**: Implement organization-defined cryptographic mechanisms to protect the confidentiality of nonlocal maintenance and diagnostic communications.

- NIST SP 800-53 Revision 4 :: MA-4 (6)
- NIST SP 800-53 Revision 5 :: MA-4 (6)

### FSW-ND-000280 — SRG-APP-000179-NDM-000265

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000179-NDM-000265 |
| Rule ID | SV-FSW-APP-000179-NDM-000265r1 |
| STIG ID | FSW-ND-000280 |
| SRG ID | SRG-APP-000179-NDM-000265 |
| Severity | CAT I |
| Legacy IDs | SV-202072, V-202072 |
| Classification | Unclassified |

**Rule Title:** The network device must use FIPS 140-2 approved algorithms for authentication to a cryptographic module.

**Discussion:**

Unapproved mechanisms that are used for authentication to the cryptographic module are not validated and therefore cannot be relied upon to provide confidentiality or integrity, and DoD data may be compromised.

Network devices utilizing encryption are required to use FIPS-compliant mechanisms for authenticating to cryptographic modules.

FIPS 140-2 is the current standard for validating that mechanisms used to access cryptographic modules utilize authentication that meets DoD requirements. However, authentication algorithms must configure security processes to use only FIPS-approved and NIST-recommended authentication algorithms.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

### FSW-ND-000350 — SRG-APP-000395-NDM-000310

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000395-NDM-000310 |
| Rule ID | SV-FSW-APP-000395-NDM-000310r1 |
| STIG ID | FSW-ND-000350 |
| SRG ID | SRG-APP-000395-NDM-000310 |
| Severity | CAT II |
| Legacy IDs | SV-202111, V-202111 |
| Classification | Unclassified |

**Rule Title:** Authenticate SNMP messages with a FIPS-validated HMAC

**Discussion:**

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity. Bidirectional authentication provides stronger safeguards to validate the identity of other devices for connections that are of greater risk.

A local connection is any connection with a device communicating without the use of a network. A network connection is any connection with a device that communicates through a network (e.g., local area or wide area network, Internet). A remote connection is any connection with a device communicating through an external network (e.g., the Internet).

Because of the challenges of applying this requirement on a large scale, organizations are encouraged to only apply the requirement to those limited number (and type) of devices that truly need to support this capability.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.7](#lab-57--cryptography-and-remote-maintenance-fips-mode-strong-ciphers-and-snmpv3).

**CCIs:**

**CCI-001967**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection using bidirectional authentication that is cryptographically based.

- NIST SP 800-53 Revision 4 :: IA-3 (1)
- NIST SP 800-53 Revision 5 :: IA-3 (1)

### FSW-ND-000470 — SRG-APP-000516-NDM-000336

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-NDM-000336 |
| Rule ID | SV-FSW-APP-000516-NDM-000336r1 |
| STIG ID | FSW-ND-000470 |
| SRG ID | SRG-APP-000516-NDM-000336 |
| Severity | CAT I |
| Legacy IDs | SV-202132, V-202132 |
| Classification | Unclassified |

**Rule Title:** Use at least two authentication servers for administrator logons

**Discussion:**

Centralized management of authentication settings increases the security of remote and nonlocal access methods. This control is particularly important protection against the insider threat. With robust centralized management, audit records for administrator account access to the organization's network devices can be more readily analyzed for trends and anomalies. The alternative method of defining administrator accounts on each device exposes the device configuration to remote access authentication attacks and system administrators with multiple authenticators for each network device.

A network boundary device is a piece of networking hardware that sits at the edge of a network, controlling the flow of data traffic between the internal network and external networks like the internet. It acts as a gatekeeper, enforcing security policies and protecting the internal network from unauthorized access and malicious attacks. Having a second authentication server delivers a defense in depth approach for critical boundary devices.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.8](#lab-58--authentication-servers-and-public-key-certificates). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.8](#lab-58--authentication-servers-and-public-key-certificates).

**CCIs:**

**CCI-000370**: Manage configuration settings for organization-defined system components using organization-defined automated mechanisms.

- NIST SP 800-53 :: CM-6 (1)
- NIST SP 800-53A :: CM-6 (1).1
- NIST SP 800-53 Revision 4 :: CM-6 (1)
- NIST SP 800-53 Revision 5 :: CM-6 (1)

### FSW-ND-000490 — SRG-APP-000516-NDM-000344

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-NDM-000344 |
| Rule ID | SV-FSW-APP-000516-NDM-000344r1 |
| STIG ID | FSW-ND-000490 |
| SRG ID | SRG-APP-000516-NDM-000344 |
| Severity | CAT II |
| Legacy IDs | SV-202139, V-202139 |
| Classification | Unclassified |

**Rule Title:** Obtain public key certificates from an approved (DoD) certificate authority

**Discussion:**

For user certificates, each organization obtains certificates from an approved, shared service provider, as required by OMB policy. For federal agencies operating a legacy public key infrastructure cross-certified with the Federal Bridge Certification Authority at medium assurance or higher, this Certification Authority will suffice.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.8](#lab-58--authentication-servers-and-public-key-certificates). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.8](#lab-58--authentication-servers-and-public-key-certificates).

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

### FSW-ND-000480 — SRG-APP-000516-NDM-000340

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000516-NDM-000340 |
| Rule ID | SV-FSW-APP-000516-NDM-000340r1 |
| STIG ID | FSW-ND-000480 |
| SRG ID | SRG-APP-000516-NDM-000340 |
| Severity | CAT II |
| Legacy IDs | SV-202136, V-202136 |
| Classification | Unclassified |

**Rule Title:** Back up the configuration whenever it changes

**Discussion:**

System-level information includes default and customized settings and security attributes, including ACLs that relate to the network device configuration, as well as software required for the execution and operation of the device. Information system backup is a critical step in ensuring system integrity and availability. If the system fails and there is no backup of the system-level information, a denial of service condition is possible for all who utilize this critical network component.

This control requires the network device to support the organizational central backup process for system-level information associated with the network device. This function may be provided by the network device itself; however, the preferred best practice is a centralized backup rather than each network device performing discrete backups.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity).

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

### FSW-ND-000530 — SRG-APP-001035-NDM-000340

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-001035-NDM-000340 |
| Rule ID | SV-FSW-APP-001035-NDM-000340r1 |
| STIG ID | FSW-ND-000530 |
| SRG ID | SRG-APP-001035-NDM-000340 |
| Severity | CAT I |
| Legacy IDs | SV-278996, V-278996 |
| Classification | Unclassified |

**Rule Title:** Run a software release the vendor still supports

**Discussion:**

Unsupported software and systems must not be used because fixes to newly identified bugs will not be implemented by the vendor. The lack of support can result in potential vulnerabilities.

Software and systems at unsupported servicing levels or releases will not receive security updates for new vulnerabilities, which leaves them subject to exploitation.

When maintenance updates and patches are no longer available, software is no longer considered supported and must be upgraded or decommissioned.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity).

**CCIs:**

**CCI-003376**: Replace system components when support for the components is no longer available from the developer, vendor, or manufacturer.

- NIST SP 800-53 Revision 4 :: SA-22 a
- NIST SP 800-53 Revision 5 :: SA-22 a

### FSW-ND-000400 — SRG-APP-000457-NDM-000352

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000457-NDM-000352 |
| Rule ID | SV-FSW-APP-000457-NDM-000352r1 |
| STIG ID | FSW-ND-000400 |
| SRG ID | SRG-APP-000457-NDM-000352 |
| Severity | CAT II |
| Legacy IDs | SV-256777, V-256777 |
| Classification | Unclassified |

**Rule Title:** The network device must install security-relevant firmware updates within 30 days unless the time period is directed by an authoritative source (e.g., IAVM, CTOs, DTMs, STIGs).

**Discussion:**

Security flaws with firmware are discovered daily. Vendors are constantly updating and patching their products to address newly discovered security vulnerabilities. Organizations (including any contractor to the organization) are required to promptly install security-relevant firmware updates. Flaws discovered during security assessments, continuous monitoring, incident response activities, or information system error handling must also be addressed expeditiously.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity).

**CCIs:**

**CCI-002607**: Install security-relevant firmware updates within an organization-defined time period of the release of the updates.

- NIST SP 800-53 Revision 4 :: SI-2 c
- NIST SP 800-53 Revision 5 :: SI-2 c

### FSW-ND-000160 — SRG-APP-000131-NDM-000243

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000131-NDM-000243 |
| Rule ID | SV-FSW-APP-000131-NDM-000243r1 |
| STIG ID | FSW-ND-000160 |
| SRG ID | SRG-APP-000131-NDM-000243 |
| Severity | CAT II |
| Legacy IDs | SV-202047, V-202047 |
| Classification | Unclassified |

**Rule Title:** The network device must prevent the installation of patches, service packs, or application components without verification the software component has been digitally signed using a certificate that is recognized and approved by the organization.

**Discussion:**

Changes to any software components can have significant effects on the overall security of the network device. Verifying software components have been digitally signed using a certificate that is recognized and approved by the organization ensures the software has not been tampered with and has been provided by a trusted vendor.

Accordingly, patches, service packs, or application components must be signed with a certificate recognized and approved by the organization.

Verifying the authenticity of the software prior to installation validates the integrity of the patch or upgrade received from a vendor. This ensures the software has not been tampered with and has been provided by a trusted vendor. Self-signed certificates are disallowed by this requirement. The device should not have to verify the software again. This requirement does not mandate DOD certificates for this purpose; however, the certificate used to verify the software must be from an approved CA.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.9](#lab-59--configuration-backup-supported-releases-and-firmware-integrity).

**CCIs:**

**CCI-003992**: Prevent the installation of organization-defined software and firmware components without verification that the component has been digitally signed using a certificate that is recognized and approved by the organization.

- NIST SP 800-53 Revision 5 :: CM-14

### FSW-ND-000310 — SRG-APP-000343-NDM-000289

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000343-NDM-000289 |
| Rule ID | SV-FSW-APP-000343-NDM-000289r1 |
| STIG ID | FSW-ND-000310 |
| SRG ID | SRG-APP-000343-NDM-000289 |
| Severity | CAT II |
| Legacy IDs | SV-202094, V-202094 |
| Classification | Unclassified |

**Rule Title:** Audit the execution of privileged functions

**Discussion:**

Misuse of privileged functions, either intentionally or unintentionally by authorized users, or by unauthorized external entities that have compromised information system accounts, is a serious and ongoing concern and can have significant adverse impacts on organizations. Auditing the use of privileged functions is one way to detect such misuse and identify the risk from insider threats and the advanced persistent threat.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end).

**CCIs:**

**CCI-002234**: Log the execution of privileged functions.

- NIST SP 800-53 Revision 4 :: AC-6 (9)
- NIST SP 800-53 Revision 5 :: AC-6 (9)

### FSW-ND-000410 — SRG-APP-000495-NDM-000318

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000495-NDM-000318 |
| Rule ID | SV-FSW-APP-000495-NDM-000318r1 |
| STIG ID | FSW-ND-000410 |
| SRG ID | SRG-APP-000495-NDM-000318 |
| Severity | CAT II |
| Legacy IDs | SV-202121, V-202121 |
| Classification | Unclassified |

**Rule Title:** Log the modification of administrator privileges

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FSW-ND-000450 — SRG-APP-000505-NDM-000322

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000505-NDM-000322 |
| Rule ID | SV-FSW-APP-000505-NDM-000322r1 |
| STIG ID | FSW-ND-000450 |
| SRG ID | SRG-APP-000505-NDM-000322 |
| Severity | CAT II |
| Legacy IDs | SV-202125, V-202125 |
| Classification | Unclassified |

**Rule Title:** Record the start and end time of each administrator session

**Discussion:**

Without generating audit records that are specific to the security and mission needs of the organization, it would be difficult to establish, correlate, and investigate the events relating to an incident or identify those responsible for one.

Audit records can be generated from various components within the network device (e.g., module or policy filter).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.10](#lab-510--audit-of-privileged-functions-privilege-changes-and-session-start-and-end).

**CCIs:**

**CCI-000172**: Generate audit records for the event types defined in AU-2 c that include the audit record content defined in AU-3.

- NIST SP 800-53 :: AU-12 c
- NIST SP 800-53A :: AU-12.1 (iv)
- NIST SP 800-53 Revision 4 :: AU-12 c
- NIST SP 800-53 Revision 5 :: AU-12 c

### FSW-ND-000200 — SRG-APP-000156-NDM-000250

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000156-NDM-000250 |
| Rule ID | SV-FSW-APP-000156-NDM-000250r1 |
| STIG ID | FSW-ND-000200 |
| SRG ID | SRG-APP-000156-NDM-000250 |
| Severity | CAT II |
| Legacy IDs | SV-202055, V-202055 |
| Classification | Unclassified |

**Rule Title:** Use replay-resistant authentication for privileged network access

**Discussion:**

A replay attack may enable an unauthorized user to gain access to the application. Authentication sessions between the authenticator and the application validating the user credentials must not be vulnerable to a replay attack.

An authentication process resists replay attacks if it is impractical to achieve a successful authentication by recording and replaying a previous authentication message.

Techniques used to address this include protocols using nonces (e.g., numbers generated for a specific one-time use) or challenges (e.g., TLS, WS_Security). Additional techniques include time-synchronous or challenge-response one-time authenticators.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.11](#lab-511--replay-resistant-management-access). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.11](#lab-511--replay-resistant-management-access).

**CCIs:**

**CCI-001941**: Implement replay-resistant authentication mechanisms for access to privileged accounts and/or non-privileged accounts.

- NIST SP 800-53 Revision 4 :: IA-2 (8)
- NIST SP 800-53 Revision 5 :: IA-2 (8)

### FSW-ND-000390 — SRG-APP-000435-NDM-000315

| Field | Value |
| --- | --- |
| Group ID | V-FSW-APP-000435-NDM-000315 |
| Rule ID | SV-FSW-APP-000435-NDM-000315r1 |
| STIG ID | FSW-ND-000390 |
| SRG ID | SRG-APP-000435-NDM-000315 |
| Severity | CAT II |
| Legacy IDs | SV-202119, V-202119 |
| Classification | Unclassified |

**Rule Title:** Protect against known denial-of-service attacks with organization-defined safeguards

**Discussion:**

DoS is a condition when a resource is not available for legitimate users. When this occurs, the organization either cannot accomplish its mission or must operate at degraded capacity.

This requirement addresses the configuration of network devices to mitigate the impact of DoS attacks that have occurred or are ongoing on device availability. For each network device, known and potential DoS attacks must be identified and solutions for each type implemented. A variety of technologies exist to limit or, in some cases, eliminate the effects of DoS attacks (e.g., limiting processes or restricting the number of sessions the device opens at one time). Employing increased capacity and bandwidth, combined with service redundancy, may reduce the susceptibility to some DoS attacks.

The security safeguards cannot be defined at the DoD level because they vary according to the capabilities of the individual network devices and the security controls applied on the adjacent networks (for example, firewalls performing packet filtering to block DoS attacks).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 5.12](#lab-512--denial-of-service-safeguards-for-the-switch). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 5.12](#lab-512--denial-of-service-safeguards-for-the-switch).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the Network Device Management SRG requirements on FortiSwitch in twelve labs that follow an administrator session from access, through logon, passwords, audit records, time, and cryptography, to central authentication and software integrity.

- [ ] Has run each NDM lab and its negative test.
- [ ] Has confirmed audit records on the switch and both log servers.
- [ ] Has the evidence for FIPS mode, SNMPv3, and certificates.
- [ ] Knows which requirements are procedures.

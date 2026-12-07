# Chapter 03: Unified Endpoint Management Agent SRG Requirement Labs

## Learning Objectives

- Prove each Unified Endpoint Management (UEM) Agent SRG requirement of this volume on the Chapter 999 lab, with a positive and a negative test.
- Register an endpoint with a connection key, and keep the user from taking it out of management.
- Make the agent accept configuration only from an EMS whose certificate it can validate.
- Produce the agent's audit records, and send them to a log server.
- Run each lab on every endpoint operating system type it applies to.
- Record what FortiClient cannot meet, and the compensating control for it.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The UEM Agent SRG covers the agent on a managed endpoint: how it enrolls, whether its user can leave management, which server it trusts, which records it keeps, and where it sends them. FortiClient is that agent, and almost all of its settings are made in an EMS endpoint profile and reach the endpoint through an endpoint policy. So each lab configures EMS, and tests on the endpoint.

The labs follow the life of an endpoint. Lab 3.1 enrolls it and locks it to EMS. Lab 3.2 covers trust: the EMS certificate, the CA certificates the agent imports, and where its keys are stored. Lab 3.3 produces the audit records and sends them away. Lab 3.4 documents the two requirements that FortiClient cannot meet.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 14 distinct UEM-A SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 3.1 | 2 | Requirement lab: Enrollment: the connection key, the disconnect lock, and the keep-alive |
| 3.2 | 4 | Requirement lab: Trust: the EMS certificate, CA certificates, and key storage |
| 3.3 | 6 | Requirement lab: Agent audit records: local logs, log upload, and alerts |
| 3.4 | 2 | Gap lab: Gaps: signed policies and FIPS-validated cryptography on the agent |

A **requirement lab** configures the FortiClient and EMS setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiClient and EMS cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.

## Design Considerations

- **Run each lab once for each endpoint type.** The agent differs by operating system, so a result on Windows 11 says nothing about Linux. The table under *Implementation and Automation* names the endpoints of each lab.
- **Three endpoints at a time.** The trial license of `ems-204` covers three endpoints. Deregister one before you register the next (Chapter 999).
- **Use a test profile and a test policy.** Create the profile `lab-system` and the policy `lab-204`, and assign the policy to a group that holds only the endpoints of the run.
- **A trust test can cut every endpoint off.** With the invalid certificate action set to deny, a wrong EMS certificate blocks every endpoint. Run Lab 3.2 last on a flavor, and have the snapshot ready.
- **Prove the record, not only the setting.** For the audit requirements the evidence is a record: the line in the FortiClient log, and the same record on `faz-202` or `syslog-201a`.
- **Say what the lab cannot prove.** The lab has no CAC and no MDM, so the smart card step and the mobile ZTNA certificate stay untested and are recorded as such.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted.
The placeholders are `<CONNECTION_KEY>` and `<DISCONNECT_PASSWORD>` for values you generate for the run. Names and addresses are those of Chapter 999. An **XML** line gives the element path below `<forticlient_configuration>` and its value, in the notation of Chapter 01. Enter it in the XML Configuration view of the profile. A step that names a GUI pane has no command in Chapter 01.

### Operating systems for each lab

Run each lab on the flavor of `ems-204` you assess, and on these endpoints. The limits come from Chapter 01.

| Lab | Endpoints | What differs |
| --- | --- | --- |
| 3.1 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r`, `fct-204i`, `fct-204a` | Record which of the three lock settings each operating system offers |
| 3.2 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | The smart card step does not apply to Linux, which has no smart card support |
| 3.3 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | *Send OS Events* sends Windows host events |
| 3.4 | Each endpoint of the run | None |

`fct-204c`, the Chromebook, is not used: the Chromebook rows of Chapter 01 cover only Chromebook management and the Web Filter extension.

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes.

## Validation and Troubleshooting

Before each lab, confirm the baseline: the console of `ems-204` opens from `admin-201`, *Dashboard > Status* shows an active license, and *Endpoints > All Endpoints* shows the endpoints of the run as connected. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| An endpoint does not register | The connection key differs, port 8013 is closed, or the license has no free seat | Check the key, the rule on `gw-201`, and the License Information widget |
| A profile change does not reach the endpoint | The policy is not assigned to the endpoint's group, or the endpoint is off-fabric and the policy has another off-fabric profile | Check the policy under *Endpoint Policy & Components > Manage Policies* |
| An XML setting is refused | The element is not in the XML Reference of the release, or sits under the wrong parent | Compare with the FortiClient XML Reference of the release, and record the difference |
| Every endpoint drops after Lab 3.2 | The endpoint control certificate was changed while the invalid certificate action is deny | Restore the baseline, which puts the certificate of `ca-201` back |
| No logs reach the log server | The endpoint cannot reach it, or the server does not accept the endpoint | Check the rule on `gw-201` for the Users-MAB segment, and the authorization on `faz-202` |

## Security and Best Practices

- Run every test inside the lab network, and never register a production endpoint with `ems-204`.
- Generate a fresh connection key and disconnect password for each run, write them as `<SECRET>` in the evidence, and delete them in the cleanup.
- Keep the snapshot of `ems-204` ready while you test the invalid certificate action.
- Remove user names and host names of real people from the exported logs before you store them.
- Treat a negative test that fails to refuse as a finding, not as a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Unified Endpoint Management Agent SRG V2R2, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiClient 8.0.0 EMS Administration Guide* and *FortiClient 8.0.0 XML Reference*, which Chapter 01 used, and the FortiClient release notes of each operating system.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Which three settings together keep a user from taking an endpoint out of management?
2. What does the invalid certificate action decide, and why can it cut every endpoint off?
3. Which records must the FortiClient log hold, and where do they go?
4. Why is the smart card step of Lab 3.2 not proven in this lab?
5. Which two requirements can FortiClient not meet, and what is the compensating control for each?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. `ems-204` at its `baseline-204` snapshot, with the endpoints of the run registered. A super administrator on `ems-204`, a test user on each endpoint, and a local administrator on each endpoint for the uninstall test. `faz-202` or `syslog-201a` for Lab 3.3. **Cost:** none beyond the Chapter 999 lab.

### Lab 3.1 — Enrollment: the connection key, the disconnect lock, and the keep-alive

**Goal.** Show that an endpoint enrolls only with the connection key, reports to EMS at a set interval, and cannot be taken out of management by its user.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000516-UEM-100010` | II | The UEM Agent must perform the following functions: -enroll in management -configure whether users can unenroll from management -configure periodicity of reachability events. | FortiClient Telemetry: endpoint control connection to EMS over TLS (port 8013) with a connection key; Disconnect lock: Require Password to Disconnect from EMS (with silent registration and disable unregister); Individual onboarding, authentication server configuration for onboarding, and group assignment by invitation code |
| `SRG-APP-000516-UEM-100011` | II | The UEM Agent must be configured to perform one of the following actions upon an attempt to unenroll the mobile device from management: -prevent the unenrollment from occurring -wipe the device to factory default settings -wipe the work profile with all associated applications and data. | Disconnect lock: Require Password to Disconnect from EMS (with silent registration and disable unregister); FortiClient license and EMS communication enhancements: prohibit users from shutting down FortiClient, locally stored license expiration; Administrator can uninstall FortiClient without the disconnect password |

**Uses.** `ems-204`, `admin-201`, and two endpoints of the run, for example `fct-204w` and `fct-204u`.

**Configure.**

1. Set the connection key under *System Settings > EMS Settings* (FortiClient Telemetry Connection Key) to `<CONNECTION_KEY>`. Endpoints register with the FQDN `ems-204.lab204.example`.
2. On the same pane, set the *Keep Alive Interval*. Record the value, which is 60 seconds by default.
3. Create the profile `lab-system` under *Endpoint Profiles > System Settings*, and turn *Require Password to Disconnect from EMS* on, with `<DISCONNECT_PASSWORD>`. In the XML Configuration view, disable the unregister option.

   ```text
   endpoint_control/disable_unregister=1
   ```

4. In the same profile, turn *Allow User to Shutdown When Registered to EMS* off.

   ```text
   system/ui/allow_shutdown_when_registered=0
   ```

5. Turn *Allow endpoint admin to disconnect without a password* off.
6. Add the profile to the policy `lab-204` under *Endpoint Policy & Components > Manage Policies*, and assign the policy to the group of the lab's endpoints.

**Positive test.** Register the first endpoint with `ems-204.lab204.example` and the connection key. It shows as connected under *Endpoints > All Endpoints*, receives the policy `lab-204`, and its last-seen time advances at the keep-alive interval.

**Negative test.** Register the second endpoint with a wrong connection key: EMS refuses it. On the first endpoint, try to disconnect from EMS without the password, try to shut FortiClient down, and try to uninstall it as a local administrator: each is refused or not offered. Record any of the three that an operating system allows as a finding for that operating system.

**Evidence.** The EMS Settings pane with the key hidden, the exported profile `lab-system` with its XML, the endpoint list with both results, and a screenshot of each refusal on the endpoint, for each operating system.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

### Lab 3.2 — Trust: the EMS certificate, CA certificates, and key storage

**Goal.** Show that the agent accepts configuration only from an EMS whose certificate it can validate, imports the CA certificates that EMS distributes, and keeps its private keys in the key storage of the device.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000175-UEM-100008` | II | The UEM Agent must not install policies if the policy-signing certificate is deemed invalid. | Action on an invalid EMS certificate (allow, warn, or deny) |
| `SRG-APP-000516-UEM-100006` | II | The UEM Agent must record the reference identifier of the UEM Server during the enrollment process. | Action on an invalid EMS certificate (allow, warn, or deny) |
| `SRG-APP-000427-UEM-100009` | II | The UEM Agent must perform the following functions: Import the certificates to be used for authentication of UEM Agent communications. | CA certificates installed on endpoints; EMS distributes FortiGate SSL deep inspection CA certificates |
| `SRG-APP-000176-UEM-100001` | II | The UEM Agent must use managed endpoint device key storage for all persistent secret and private keys. | Certificate and smart card (CAC) authentication for VPN |

**Uses.** `ems-204`, `ca-201`, `admin-201`, and one desktop endpoint of the run.

**Configure.**

1. In the profile `lab-system`, set the action on an invalid EMS certificate in the XML Configuration view.

   ```text
   endpoint_control/invalid_cert_action=deny
   ```

2. Upload the CA certificate of `ca-201` under *Endpoint Policy & Components > CA Certificates*, and turn *Install CA Certificate on Client* on in *Endpoint Profiles > System Settings*.
3. In a Remote Access profile, turn *Use Smart Card Certificates* on, so that the VPN certificate and its key come from a smart card.

   ```text
   vpn/ipsecvpn/options/usesmcardcert=1
   ```

   The lab has no CAC. Use the test user certificate of `ca-201` in the certificate store of the operating system instead, and record that the smart card itself is not tested. Skip this step on Linux.
4. Wait for the endpoint to receive the policy.

**Positive test.** The endpoint stays connected, because the endpoint control certificate of `ems-204` chains to `ca-201`. FortiClient names the EMS it is registered to, which is the reference identifier of the server: record it. The CA certificate of `ca-201` is in the certificate store of the endpoint, put there by EMS. The private key of the user certificate is in the certificate store of the operating system, not in a file of FortiClient.

**Negative test.** Take the snapshot first. Change the *Endpoint Control Certificate* under *System Settings > EMS Settings* to a certificate that does not chain to `ca-201`. The endpoint refuses the connection, and a profile change made after that does not reach it. If the endpoint still takes the change, record a finding.

**Evidence.** The exported profile XML, the CA certificate list, the certificate store of the endpoint, the EMS name that FortiClient shows, the FortiClient log lines of the refused connection, and the note on the smart card step.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18). The restore puts the endpoint control certificate of `ca-201` back, which the endpoints need to reconnect.

### Lab 3.3 — Agent audit records: local logs, log upload, and alerts

**Goal.** Show that the agent writes an audit record with the required content for its own events, reads the events of the endpoint, sends both to a log server over TLS, and reports to EMS.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000089-UEM-100002` | II | The UEM Agent must provide an alert via the trusted channel to the UEM Server in the event of any of the following audit events: -successful application of policies to a mobile device -receiving or generating periodic reachability events -change in enrollment state -failure to install an application from the UEM Server -failure to update an application from the UEM Server. | Endpoint alerts (malware, vulnerabilities, out-of-date signatures and software, Telemetry disconnected by the user) |
| `SRG-APP-000089-UEM-100004` | II | The UEM Agent must generate a UEM Agent audit record of the following auditable events:-startup and shutdown of the UEM Agent-UEM policy updated-any modification commanded by the UEM Server. | Endpoint policies and profiles assigned to endpoint groups; FortiClient local logs: level and logged features |
| `SRG-APP-000097-UEM-100005` | II | The UEM Agent must record within each UEM Agent audit record the following information: -date and time of the event -type of event -subject identity -(if relevant) the outcome (success or failure) of the event. | FortiClient local logs: level and logged features |
| `SRG-APP-000089-UEM-100012` | II | The UEM Agent must be configured to enable the following function: read audit logs of the managed endpoint device. | FortiClient local logs: level and logged features |
| `SRG-APP-000358-UEM-100013` | II | The UEM Agent must be configured to enable the following function: transfer managed endpoint device audit logs read by the UEM Agent to an UEM server or third-party audit management server. | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory; Logging to FortiAnalyzer Cloud, its configuration improvements, and the FortiAnalyzer Cloud entitlement for FortiClient Cloud; Consolidated endpoint events, with EMS installed with a separate time series Elasticsearch database |
| `SRG-APP-000358-UEM-100003` | II | The UEM Agent must queue alerts if the trusted channel is not available. | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory |

**Uses.** `ems-204`, `admin-201`, one desktop endpoint of the run, and `faz-202` or `syslog-201a`.

**Configure.**

1. In the profile `lab-system` under *Endpoint Profiles > System Settings*, set the log *Level* to Info and select every entry under *Features*.

   ```text
   system/log_settings/level=6
   ```

2. Turn *Upload Logs to FortiAnalyzer/FortiManager* on with the address of `faz-202`, or choose syslog with `syslog-201a`, and turn *SSL Enabled* and *Send OS Events* on.

   ```text
   system/log_settings/remote_logging/log_upload_ssl_enabled=1
   ```

3. On `ems-204`, enable the endpoint alerts under *System Settings > Endpoint Alerts*.
4. Wait for the endpoint to receive the policy.

**Positive test.** Restart FortiClient on the endpoint, then change a setting of the profile in EMS. The FortiClient log holds a record of the shutdown, the startup, and the policy update, each with the date and time, the type of event, the subject, and the outcome. The same records, and the operating system events, arrive at the log server. EMS shows the policy as applied and the endpoint as connected.

**Negative test.** Block the endpoint's path to the log server on `gw-201`, cause three events, and open the path again. The records of the three events must arrive afterward, which shows that the agent queued them. If they never arrive, record a finding. Then disconnect the endpoint from the network: EMS shows it offline after the offline timeout, and raises the endpoint alert you enabled.

**Evidence.** The exported profile XML, the FortiClient log with the three records, the matching records on the log server with their arrival times, and the endpoint alert in EMS.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18). Remove the block on `gw-201`.

### Lab 3.4 — Gaps: signed policies and FIPS-validated cryptography on the agent

**Goal.** Confirm that FortiClient has no check of a policy signature and no documented FIPS mode, apply the compensating controls that Chapter 01 names, and record the dispositions.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-APP-000427-UEM-100007` | II | The UEM Agent must only accept policies and policy updates that are digitally signed by a certificate that has been authorized for policy updates by the UEM Server. | Endpoint policies and profiles assigned to endpoint groups |
| `SRG-APP-000555-UEM-100014` | I | All UEM Agent cryptography supporting DoW functionality must be FIPS 140-3 validated. | — |

**Uses.** `ems-204`, `ca-201`, `admin-201`, and one endpoint of the run.

**Configure.**

1. Confirm that policies are not signed. Export the profile `lab-system` under *Endpoint Profiles > Manage Profiles*, and search the XML for a signature. Search the *Endpoint Profiles* and *Endpoint Policy & Components* panes for a signing setting. Keep the result.
2. Apply the compensating control for signed policies, which is the configuration of Labs 3.1 and 3.2: the endpoint control certificate from `ca-201`, the invalid certificate action set to deny, and the connection key.

   ```text
   endpoint_control/invalid_cert_action=deny
   ```

3. Confirm that FortiClient has no FIPS mode. Search *Endpoint Profiles > System Settings* and the FortiClient XML Reference of the release for a FIPS setting, and read the known issues of the EMS release notes for the FIPS feature among the installer features. Keep the result.
4. Apply the compensating control for FIPS: ask Fortinet for the validation status of the release, rely on the validated modules of the operating system where they apply, and record the finding.

**Positive test.** The exported profile holds no signature, and no pane offers one. With the compensating control, the endpoint takes a profile change only over the TLS connection to the EMS whose certificate it validated in Lab 3.2. No FIPS setting exists for FortiClient.

**Negative test.** There is no signature to forge, so the negative test of the compensating control is the one of Lab 3.2: an EMS certificate that does not chain to `ca-201` is refused. For FIPS there is nothing to refuse. That is the gap.

**Evidence.** The exported profile XML and the search results, the release notes passage, the answer from Fortinet if you have one, and the two dispositions: open findings with the compensating controls.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204` and of the endpoints (Lab 999.18).

## Lab Verification

Complete this sign-off once Labs 3.1 to 3.4 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter proves the 14 UEM Agent SRG requirements of FortiClient in four labs, on each endpoint operating system type. Three labs configure a setting in EMS and test it on the endpoint both ways. Lab 3.4 documents the two requirements the agent cannot meet: EMS does not sign its policies, so the agent has no signature to check, and the guides document no FIPS mode for FortiClient. The labs also record what this lab cannot prove: smart card key storage, which needs a CAC.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

# Chapter 04: Virtual Private Network SRG Requirement Labs

## Learning Objectives

- Prove each Virtual Private Network (VPN) SRG requirement of this volume on the Chapter 999 lab, with a positive and a negative test.
- Provision an IKEv2 IPsec tunnel from EMS, with the proposals, groups, and key lifetimes the SRG requires.
- Make the client validate the gateway certificate, show the notice, and authenticate the user and the device.
- Keep traffic in the tunnel: no personal VPN, no split tunnel, always on, and a lockdown when the tunnel is down.
- End a session at logoff, and cut an endpoint off from EMS.
- Test the gateway requirements on `fgt-202`: its log records, sessions, cryptography, certificates, and policies.
- Run each lab on every endpoint operating system type it applies to, and record what the client cannot meet.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The VPN SRG is written mostly for the gateway, and the gateway of this lab, `fgt-202`, is assessed on the FortiGate (Volume CLXXII Chapter 10). These labs prove the client side: the settings that a FortiClient Remote Access profile implements or must match. The tunnel settings are made in EMS under *Endpoint Profiles > Remote Access* and reach the endpoint through an endpoint policy. Chapter 01 records that FortiClient 8.0.0 supports only IKEv2 for IPsec VPN, and that EMS hides the SSL VPN option by default from 7.4.6, so the labs use IPsec.

The labs follow a session. Lab 4.1 provisions the tunnel. Labs 4.2 and 4.3 set IKE phase 1 and IPsec phase 2. Lab 4.4 validates the gateway certificate, Lab 4.5 shows the notice, and Lab 4.6 authenticates the user. Lab 4.7 keeps traffic in the tunnel, Lab 4.8 ends the session, Lab 4.9 authenticates the device, and Lab 4.10 sends the client's logs away. Lab 4.11 documents the three requirements that the client cannot meet.

Labs 4.12 to 4.22 cover the 53 requirements that no FortiClient setting touches. They are duties of the gateway, so these labs configure and test `fgt-202`, with a FortiClient endpoint as the remote user. They do not replace the assessment of the FortiGate against its own STIG. Labs 4.12 and 4.13 cover the log of the gateway. Lab 4.14 covers its sessions, Labs 4.15 and 4.16 its TLS services and its FIPS cryptography, and Lab 4.17 the revocation of certificates. Lab 4.18 covers prohibited protocols, Lab 4.19 the policies for traffic from the tunnel, Lab 4.20 stored keys and SNMP, and Lab 4.21 failure and denial of service. Lab 4.22 records the three requirements for classified traffic, which do not apply to an unclassified lab.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 92 distinct VPN SRG requirements, which are all rules of the SRG. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 4.1 | 3 | Requirement lab: The provisioned IPsec tunnel |
| 4.2 | 6 | Requirement lab: IKE phase 1: IKEv2, Diffie-Hellman group, proposal, and key life |
| 4.3 | 5 | Requirement lab: IPsec phase 2: proposal, PFS, replay detection, and key life |
| 4.4 | 3 | Requirement lab: Validation of the gateway certificate |
| 4.5 | 2 | Requirement lab: The notice and consent banner before the tunnel |
| 4.6 | 6 | Requirement lab: User authentication: certificates, SAML, and a separate authentication server |
| 4.7 | 5 | Requirement lab: Traffic flow: personal VPNs, split tunnel, always on, and network lockdown |
| 4.8 | 3 | Requirement lab: Ending a session: logoff, and disconnecting an endpoint from EMS |
| 4.9 | 2 | Requirement lab: Device authentication: ZTNA certificates, the EMS serial number, and posture tags |
| 4.10 | 1 | Requirement lab: Off-loading the VPN client's logs |
| 4.11 | 3 | Gap lab: Gaps: the TLS version of SSL VPN, and the logout message |
| 4.12 | 7 | Requirement lab: Gateway log records: what a VPN record holds |
| 4.13 | 5 | Requirement lab: Gateway log protection, the log failure alert, and the action on unauthorized activity |
| 4.14 | 5 | Requirement lab: Gateway sessions: one session for each user, a time limit, and session identifiers |
| 4.15 | 4 | Requirement lab: TLS on the gateway: signatures, replay resistance, and old protocol versions |
| 4.16 | 7 | Requirement lab: FIPS-validated cryptography of the gateway |
| 4.17 | 4 | Requirement lab: Certificates on the gateway: revocation of user and machine certificates, the local cache, and the private key |
| 4.18 | 3 | Requirement lab: Prohibited tunnel protocols: PPTP, L2F, and L2TP |
| 4.19 | 10 | Requirement lab: Authorization and flow control for traffic from the tunnel |
| 4.20 | 2 | Requirement lab: Stored pre-shared keys, and SNMPv3 with AES for the management system |
| 4.21 | 3 | Requirement lab: Secure failure, denial of service, and an alternate path |
| 4.22 | 3 | Gap lab: Gaps: classified traffic, the CSfC program, and NSA-approved algorithms |

A **requirement lab** configures the FortiClient and EMS setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiClient and EMS cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.

## Design Considerations

- **Both ends must match.** A proposal, a Diffie-Hellman group, or a key lifetime that the Remote Access profile sets must be accepted by `fgt-202`, or the tunnel fails. Change one side at a time, and use the mismatch as the negative test.
- **The gateway needs a full license.** An evaluation FortiGate-VM does not offer AES-256 and SHA-384. Without a licensed `fgt-202`, read the labs and record them as not run.
- **Read the XML that the GUI wrote.** Chapter 01 gives some XML values as placeholders, such as `<DH_GROUPS>` and `<PROPOSAL>`. Set the value in the GUI field that Chapter 01 names, export the profile, and keep the XML with the value the release wrote.
- **A tunnel inside the lab proves the settings, not the path.** The endpoint and the gateway are one hop apart. The labs do not prove remote access over the internet.
- **Labs 4.12 to 4.22 change the gateway.** They configure `fgt-202`, which the FortiAnalyzer labs of Volume CCII also use. Take its `baseline-204` snapshot first, and restore it after each lab. Lab 4.16 needs a copy of the gateway, because FIPS-CC mode resets the configuration.
- **Say what the lab cannot prove.** The lab has no CAC and no FortiToken, so multifactor authentication with a separate device is not proven here. Lab 4.6 records that.
- **Run each lab once for each endpoint type.** The table under *Implementation and Automation* names the endpoints of each lab.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted.
The placeholders are `<DOD_NOTICE>` for the approved notice text, `<DH_GROUPS>`, `<PROPOSAL>`, and `<PPK_MODE>` for values that Chapter 01 leaves open and that you read from the exported profile, and `<VPN_USER>` for a test user. The Remote Access profile is `lab-ipsec`, its tunnel is `lab-204`, and the gateway is `vpn-204.lab204.example`, the name of `fgt-202` in the DNS of `dc-204`. An **XML** line gives the element path below `<forticlient_configuration>` and its value, in the notation of Chapter 01. A path to a `connection` element applies to the tunnel `lab-204`. In Labs 4.1 to 4.11, a step on `fgt-202` has no command in this volume: the FortiOS commands are in the FortiOS documentation. In Labs 4.12 to 4.22, the commands of a step on `fgt-202` are FortiOS commands from [Volume CLXXII, Chapter 30](../../volume-172-disa-srgs-and-stigs/chapters/30-fortigate-feature-version-and-stig-map.md), with the lab's values, and a step for which that chapter has no command stays in words. Their placeholders are the ones of that chapter, such as `<GROUP>`, `<POLICY_ID>`, `<SENSOR>`, `<CERT>`, `<PEER_USER>`, `<CRL_URL>`, and `<OCSP_SERVER>`, and the phase 1 interface of the gateway is written `lab-204`.

### Operating systems for each lab

Run each lab on the flavor of `ems-204` you assess, and on these endpoints. The limits come from Chapter 01.

| Lab | Endpoints | What differs |
| --- | --- | --- |
| 4.1 to 4.5 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | Record any field that an operating system does not offer |
| 4.6 | `fct-204w`, `fct-204s`, `fct-204m` for the certificate step, and every desktop endpoint for the rest | FortiClient (Linux) has no smart card support |
| 4.7 and 4.8 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | *Show VPN before Logon* is a Windows logon feature: record what the others offer |
| 4.9 | The desktop endpoints | iOS and Android support only the ZTNA HTTPS proxy, with a certificate pushed through an MDM, which this lab does not build |
| 4.10 and 4.11 | Each desktop endpoint of the run | None |
| 4.12 to 4.22 | One desktop endpoint as the remote user. The settings are on `fgt-202` | Nothing on the endpoint. Record the FortiOS release and the license of `fgt-202` |

The mobile endpoints `fct-204i` and `fct-204a` take the tunnel of Lab 4.1 if their app offers IKEv2. Record what the app offers, and do not count a mobile result for a desktop row.

Save the evidence for each lab in `evidence/<lab>/<date>/`, as Chapter 999 describes.

## Validation and Troubleshooting

Before each lab, confirm the baseline: the endpoint is connected to `ems-204`, `fgt-202` is authorized under *Fabric & Connectors > Fabric Devices*, and `vpn-204.lab204.example` resolves on the endpoint. After each lab, restore the baseline and repeat the checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| The tunnel does not come up after a change | Phase 1 or phase 2 no longer matches `fgt-202` | Compare the proposals, groups, and key lifetimes on both sides |
| The tunnel fails with every proposal of the labs | `fgt-202` runs an evaluation license | Use a licensed FortiGate-VM |
| The client warns about the gateway certificate | The endpoint does not trust `ca-201`, or the certificate does not hold the gateway name | Install the CA certificate (Lab 3.2), and check the name in the certificate |
| The profile shows no SSL VPN option | EMS hides it by default from 7.4.6 | That is the expected state. Lab 4.11 uses it |
| ZTNA access is refused for a registered endpoint | `fgt-202` has not received the endpoint's certificate or tags from EMS | Check the Fabric connector, and the tags under *Security Posture Tags > Tag Monitor* |

## Security and Best Practices

- Run every test inside the lab network, and never point a profile of this lab at a production gateway.
- Use test users and a test certificate from `ca-201`. Do not use a real CAC or a real user's certificate.
- Write passwords and preshared values as `<SECRET>` in the evidence, and delete them in the cleanup.
- Keep the console of `fgt-202` open while you change its proposals, so that a mismatch does not lock you out of the gateway.
- Treat a negative test that fails to refuse as a finding, not as a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md) for the rows these labs prove.
- [Volume CLXXII, Chapter 30](../../volume-172-disa-srgs-and-stigs/chapters/30-fortigate-feature-version-and-stig-map.md) for the FortiOS commands of Labs 4.12 to 4.22, and for the STIG that the gateway itself is assessed against.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- DISA Virtual Private Network SRG V3R5, from the October 2026 STIG Library Compilation. Confirm the current release on the DoD Cyber Exchange.
- Fortinet, *FortiClient 8.0.0 EMS Administration Guide*, *FortiClient 8.0.0 XML Reference*, and *FortiClient EMS 8.0.0 CLI Reference*, which Chapter 01 used, and the FortiOS Administration Guide of the release on `fgt-202` for the gateway side.
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Which VPN requirements does the client implement, and which are assessed on the FortiGate?
2. Which Remote Access profile settings must match the phase 1 and phase 2 configuration of the gateway?
3. Which settings together keep all traffic of a remote endpoint in the tunnel?
4. How does the gateway know that an endpoint is managed by this EMS?
5. Which three requirements can the client not meet, and what is the compensating control for each?
6. Why do Labs 4.12 to 4.22 run on `fgt-202`, and what do they not replace?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 and its baseline. `ems-204` and `fgt-202` at their `baseline-204` snapshots, with the VPN gateway, the ZTNA proxy, and the directory servers of Lab 999.9. One desktop endpoint of the run, registered and with the CA certificate of `ca-201` (Lab 3.2). A test user in `dc-204` and one in `ds-204`, and a test user certificate from `ca-201`. **Cost:** a licensed FortiGate-VM for `fgt-202`.

### Lab 4.1 — The provisioned IPsec tunnel

**Goal.** Show that EMS provisions the IPsec tunnel and the ZTNA destination, that each user connects with an account of their own, and that the tunnel protects the traffic.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000371-VPN-001650` | I | The VPN Gateway and Client must be configured to protect the confidentiality and integrity of transmitted information. | Provisioned SSL VPN and IPsec VPN tunnels (Remote Access profile); Block IPv6 traffic outside the IPsec VPN interface; ZTNA connection rules and ZTNA destinations (TCP forwarding through the FortiGate ZTNA access proxy); and 2 more |
| `SRG-NET-000510-VPN-002170` | II | The VPN Gateway must use a FIPS-validated cryptographic module to implement encryption services for unclassified information requiring confidentiality. | Provisioned SSL VPN and IPsec VPN tunnels (Remote Access profile); Encryption recommended by the NCSC: AES-GCM and PRF algorithms for IPsec VPN proposals |
| `SRG-NET-000138-VPN-000490` | II | The VPN Gateway must uniquely identify and authenticate organizational users (or processes acting on behalf of organizational users). | Provisioned SSL VPN and IPsec VPN tunnels (Remote Access profile) |

**Uses.** `ems-204`, `fgt-202`, `dc-204`, `admin-201`, and one desktop endpoint.

**Configure.**

1. Create the profile `lab-ipsec` under *Endpoint Profiles > Remote Access*, with one IPsec VPN tunnel named `lab-204` to the gateway `vpn-204.lab204.example`.
2. Under *Encryption* and *Authentication* of the tunnel, choose the algorithms that `fgt-202` accepts (Lab 999.9).
3. In the XML Configuration view, block IPv6 traffic outside the tunnel.

   ```text
   vpn/ipsecvpn/options/block_ipv6=1
   ```

4. Leave the post-quantum preshared key unset unless `fgt-202` is configured for one. Its setting is `vpn/ipsecvpn/connections/connection/ike_settings/ppk_mode=<PPK_MODE>`.
5. Under *Endpoint Profiles > ZTNA Destinations*, add the test destination of Lab 999.9.
6. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The tunnel `lab-204` appears in FortiClient without any entry by the user. `<VPN_USER>` connects with their own account, `fgt-202` shows the tunnel with that user name, a host of the Lab-Services segment answers through the tunnel, and an IPv6 destination outside the tunnel does not answer.

**Negative test.** Connect with a wrong password: the gateway refuses, and no tunnel comes up. Connect with an account that is not in the VPN group: refused. Then record the open point of `SRG-NET-000510-VPN-002170`: Chapter 01 found no FIPS mode for FortiClient in the guides, so the validation of the client's module is a finding, as in Lab 3.4.

**Evidence.** The exported profile `lab-ipsec` with its XML, the tunnel list of `fgt-202` with the user name, the two refusals in the FortiClient log and the FortiGate log, and the FIPS note.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.2 — IKE phase 1: IKEv2, Diffie-Hellman group, proposal, and key life

**Goal.** Show that the tunnel uses IKEv2 with AES-256, SHA-384, and a Diffie-Hellman group of 16 or higher, and renegotiates the IKE security association within eight hours.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000512-VPN-002220` | I | The IPsec VPN Gateway must use Internet Key Exchange (IKE) for IPsec VPN Security Associations (SAs). | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life |
| `SRG-NET-000132-VPN-000460` | II | The IPsec VPN Gateway must use IKEv2 for IPsec VPN security associations. | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life; IKEv2 for FortiClient (macOS), IKEv2 on multiple protocols, and LDAP for IPsec IKEv2 VPN |
| `SRG-NET-000074-VPN-000250` | I | The IPSec VPN must be configured to use a Diffie-Hellman (DH) Group of 16 or greater for Internet Key Exchange (IKE) Phase 1. | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life |
| `SRG-NET-000317-VPN-001090` | I | The IPsec VPN Gateway must use AES encryption for the Internet Key Exchange (IKE) proposal to protect confidentiality of remote access sessions. | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life |
| `SRG-NET-000230-VPN-000780` | I | The IPSec VPN must be configured to use FIPS-validated SHA-2 at 384 bits or higher for Internet Key Exchange (IKE). | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life; Encryption recommended by the NCSC: AES-GCM and PRF algorithms for IPsec VPN proposals |
| `SRG-NET-000337-VPN-001300` | II | The VPN Gateway must renegotiate the IKE security association (SA) after eight hours or less. | IPsec VPN phase 1: IKE version, DH groups, proposals, and key life |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and one desktop endpoint.

**Configure.**

1. In the tunnel `lab-204` of the profile `lab-ipsec`, set the IKE version to 2.

   ```text
   vpn/ipsecvpn/connections/connection/ike_settings/version=2
   ```

2. Under *DH Groups*, select group 16 or higher only, and set the phase 1 *Key Life* to 28800 seconds or less.

   ```text
   vpn/ipsecvpn/connections/connection/ike_settings/dhgroup=<DH_GROUPS>
   ```

3. Set the phase 1 proposal to AES256 with SHA384 only.

   ```text
   vpn/ipsecvpn/connections/connection/ike_settings/proposals/proposal=<PROPOSAL>
   ```

4. Export the profile, and record the values that the release wrote in place of `<DH_GROUPS>` and `<PROPOSAL>`.
5. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The tunnel comes up. The IKE security association on `fgt-202` shows version 2, AES-256, SHA-384, and the group you selected, with a lifetime of 28800 seconds or less. Leave the tunnel up past a shortened key life, for example 600 seconds on both sides, and see the association renegotiate.

**Negative test.** On `fgt-202`, accept only group 16 and higher, then change the profile to a lower group: the negotiation fails, and the FortiClient log names the phase 1 failure. Do the same with an AES-128 proposal. Then put a tunnel that the gateway offers only with IKEv1 in front of the client: FortiClient 8.0 does not connect.

**Evidence.** The exported profile XML with the values, the IKE security association output of `fgt-202`, the renegotiation in its log, and the failed negotiations in both logs.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.3 — IPsec phase 2: proposal, PFS, replay detection, and key life

**Goal.** Show that the IPsec security associations use AES-256 and SHA-384 with perfect forward secrecy and replay detection, and are renegotiated within eight hours.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000525-VPN-002330` | I | The IPsec VPN must use AES256 or greater encryption for the IPsec proposal to protect the confidentiality of remote access sessions. | IPsec VPN phase 2: proposals, PFS, replay detection, and key life; Encryption recommended by the NCSC: AES-GCM and PRF algorithms for IPsec VPN proposals |
| `SRG-NET-000063-VPN-000220` | II | The VPN Gateway must be configured to use IPsec with SHA-2 at 384 bits or greater for hashing to protect the integrity of remote access sessions. | IPsec VPN phase 2: proposals, PFS, replay detection, and key life |
| `SRG-NET-000371-VPN-001640` | I | The IPsec VPN Gateway must specify Perfect Forward Secrecy (PFS) during Internet Key Exchange (IKE) negotiation. | IPsec VPN phase 2: proposals, PFS, replay detection, and key life |
| `SRG-NET-000147-VPN-000530` | II | The IPsec VPN Gateway must use anti-replay mechanisms for security associations. | IPsec VPN phase 2: proposals, PFS, replay detection, and key life |
| `SRG-NET-000337-VPN-001290` | II | The VPN Gateway must renegotiate the IPsec security association (SA) after eight hours or less. | IPsec VPN phase 2: proposals, PFS, replay detection, and key life |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and one desktop endpoint.

**Configure.**

1. In the tunnel `lab-204`, set the phase 2 proposal to AES256 with SHA384 under *Encryption* and *Authentication*.
2. Turn *Enable Replay Detection* and *Enable Perfect Forward Secrecy (PFS)* on.

   ```text
   vpn/ipsecvpn/connections/connection/ipsec_settings/pfs=1
   vpn/ipsecvpn/connections/connection/ipsec_settings/replay_detection=1
   ```

3. Set the phase 2 key life to eight hours or less.

   ```text
   vpn/ipsecvpn/connections/connection/ipsec_settings/key_life_seconds=28800
   ```

4. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The tunnel comes up. The IPsec security association on `fgt-202` shows AES-256, SHA-384, a PFS group, replay detection, and a lifetime of 28800 seconds or less. With a shortened key life on both sides, the association is renegotiated while traffic keeps flowing.

**Negative test.** On `fgt-202`, require PFS, then set `pfs=0` in the profile: phase 2 fails. Offer only AES-128 from the client: refused. Each failure shows in the FortiClient log and in the FortiGate log.

**Evidence.** The exported profile XML, the IPsec security association output of `fgt-202`, the renegotiation in its log, and the two failed negotiations.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.4 — Validation of the gateway certificate

**Goal.** Show that the client connects only to a gateway whose certificate chains to the lab CA, and does not let the user accept an invalid one.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000580-VPN-002410` | II | The VPN Gateway must validate certificates used for Transport Layer Security (TLS) functions by performing RFC 5280-compliant certification path validation. | VPN gateway certificate validation; SSL VPN security improvements: the Do Not Warn Invalid Server Certificate option removed and off by default |
| `SRG-NET-000164-VPN-000560` | II | The VPN Gateway, when utilizing PKI-based authentication, must validate certificates by constructing a certification path (which includes status information) to an accepted trust anchor. | VPN gateway certificate validation; SSL VPN security improvements: the Do Not Warn Invalid Server Certificate option removed and off by default |
| `SRG-NET-000355-VPN-002433` | II | The VPN Gateway providing authentication intermediary services must only accept end entity certificates (user or machine) issued by DOD PKI or DOD-approved PKI Certification Authorities (CAs) for the establishment of VPN sessions. | VPN gateway certificate validation |

**Uses.** `ems-204`, `fgt-202`, `ca-201`, `admin-201`, and one desktop endpoint.

**Configure.**

1. Confirm that the endpoint holds the CA certificate of `ca-201`, which EMS installed in Lab 3.2.
2. In the profile `lab-ipsec`, turn *Do Not Accept Invalid Server Certificate* on.

   ```text
   vpn/ipsecvpn/options/disallow_invalid_server_certificate=1
   ```

3. If you enable SSL VPN for Lab 4.11, set the same for it: `vpn/sslvpn/options/disallow_invalid_server_certificate=1`.
4. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The tunnel comes up to `vpn-204.lab204.example`, whose certificate chains to `ca-201`. The FortiClient log shows no certificate warning.

**Negative test.** Take the snapshot of `fgt-202` first. Give the gateway a self-signed certificate: the client refuses and offers no way to continue. Put the `ca-201` certificate back and connect to the gateway by its address, which the certificate does not hold: refused. Then revoke the gateway certificate on `ca-201` and connect again. Chapter 01 does not say whether the client checks revocation status, so record what happens, and record a finding if the tunnel comes up.

**Evidence.** The exported profile XML, the certificate chain of the gateway, the FortiClient log of each refusal, and the result of the revocation test.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.5 — The notice and consent banner before the tunnel

**Goal.** Show that the user sees the Standard Mandatory DoD Notice and Consent Banner before the tunnel, and gets no tunnel without accepting it.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000041-VPN-000110` | II | The Remote Access VPN Gateway and/or client must display the Standard Mandatory DOD Notice and Consent Banner before granting remote access to the network. | VPN disclaimer message the user must accept |
| `SRG-NET-000042-VPN-000120` | II | The Remote Access VPN Gateway and/or client must enforce a policy to retain the Standard Mandatory DOD Notice and Consent Banner on the screen until users acknowledge the usage conditions and take explicit actions to log on for further access. | VPN disclaimer message the user must accept |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and one desktop endpoint.

**Configure.**

1. In the tunnel `lab-204` of the profile `lab-ipsec`, enter the notice text under *Disclaimer Message*.

   ```text
   vpn/ipsecvpn/connections/connection/disclaimer_msg=<DOD_NOTICE>
   ```

2. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** When the user connects, FortiClient shows the full text of the notice and waits. After the user accepts it, the tunnel comes up.

**Negative test.** Decline the notice: no tunnel comes up, and `fgt-202` shows no session. Leave the notice unanswered for several minutes: it stays on the screen, and no tunnel comes up. If the text is cut off or the tunnel comes up without the acceptance, record a finding.

**Evidence.** The exported profile XML, a screenshot of the notice with its full text, the FortiClient log of the declined attempt, and the session list of `fgt-202`.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.6 — User authentication: certificates, SAML, and a separate authentication server

**Goal.** Show that a VPN user authenticates with a certificate that the gateway maps to an account, or against a separate authentication server, and record what the lab cannot prove about a CAC and a second factor.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000341-VPN-001350` | II | The VPN Gateway must accept the Common Access Card (CAC) credential. | Certificate and smart card (CAC) authentication for VPN |
| `SRG-NET-000342-VPN-001360` | II | The VPN Gateway must electronically verify the Common Access Card (CAC) credential. | Certificate and smart card (CAC) authentication for VPN |
| `SRG-NET-000140-VPN-000500` | I | The VPN Gateway must use multifactor authentication (e.g., DoD PKI) for network access to non-privileged accounts. | Certificate and smart card (CAC) authentication for VPN; SAML authentication for SSL VPN (browser as external user agent) and IPsec VPN; IPsec VPN with FortiToken Mobile push MFA; and 2 more |
| `SRG-NET-000145-VPN-000510` | II | The VPN Client must implement multifactor authentication for network access to nonprivileged accounts such that one of the factors is provided by a device separate from the system gaining access. | Certificate and smart card (CAC) authentication for VPN; SAML authentication for SSL VPN (browser as external user agent) and IPsec VPN; IPsec VPN with FortiToken Mobile push MFA; and 1 more |
| `SRG-NET-000166-VPN-000590` | II | The VPN Gateway must map the authenticated identity to the user account for PKI-based authentication. | Certificate and smart card (CAC) authentication for VPN; Certificate path configuration for automated certificate selection |
| `SRG-NET-000166-VPN-000580` | II | The Remote Access VPN Gateway must use a separate authentication server (e.g., LDAP, RADIUS, TACACS+) to perform user authentication. | SAML authentication for SSL VPN (browser as external user agent) and IPsec VPN; EAP-TTLS for IPsec VPN (LDAP user authentication over a TLS tunnel) |

**Uses.** `ems-204`, `fgt-202`, `dc-204`, `ds-204`, `ca-201`, `admin-201`, and `fct-204w`.

**Configure.**

1. In the profile `lab-ipsec`, turn *Use Smart Card Certificates* on, and set the authentication method of the tunnel `lab-204`.

   ```text
   vpn/ipsecvpn/options/usesmcardcert=1
   vpn/ipsecvpn/connections/connection/ike_settings/authentication_method=Smartcard X509 Certificate
   ```

   The lab has no CAC. Put the test user certificate of `ca-201` in the certificate store of the endpoint, and record that the card and its reader are not tested.
2. On `fgt-202`, map the subject of the certificate to the account of `<VPN_USER>` in `dc-204`.
3. For the second run, set *EAP Authentication Method* to EAP-TTLS in the tunnel, and make `fgt-202` authenticate the user against `ds-204` over LDAPS.
4. For the third run, if you use SAML, choose it in *Endpoint Profiles > Remote Access* with `fgt-202` as the identity provider. Chapter 01 says to use an identity provider that enforces CAC, which this lab does not have.
5. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** With the certificate, the tunnel comes up without a password, and the log of `fgt-202` names the mapped account of `dc-204`. With EAP-TTLS, a user of `ds-204` connects, and the access log of `ds-204` shows the bind, so the authentication happened on a separate server.

**Negative test.** Remove the certificate from the store: the user is refused. Use a certificate from another CA: refused. Stop the directory service on `ds-204` and connect with EAP-TTLS: refused, which shows that no local account stands in. Then record the open point of `SRG-NET-000140-VPN-000500` and `SRG-NET-000145-VPN-000510`: a certificate in the store of the endpoint is one factor on the same device. A CAC, or FortiToken Mobile on a phone, is needed to prove the second factor on a separate device, and this lab builds neither.

**Evidence.** The exported profile XML, the FortiGate log with the mapped user, the access log of `ds-204`, each refusal, and the note on the CAC and the second factor.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18). Start the directory service on `ds-204` again.

### Lab 4.7 — Traffic flow: personal VPNs, split tunnel, always on, and network lockdown

**Goal.** Show that a remote endpoint sends its traffic only through the provisioned tunnel: no personal VPN, no SSL VPN, no split tunnel, a tunnel that connects by itself, and no network access while it is down.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000132-VPN-000450` | II | The VPN Gateway must be configured to prohibit the use of all unnecessary and/or nonsecure functions, ports, protocols, and/or services, as defined in the PPSM CAL and vulnerability assessments. | Personal VPN connections created by the user; IPsec VPN and ZTNA prioritized over SSL VPN; SSL VPN option hidden in EMS by default |
| `SRG-NET-000019-VPN-000040` | II | The VPN Gateway must ensure inbound and outbound traffic is configured with a security policy in compliance with information flow control policies. | Personal VPN connections created by the user; Network lockdown for off-fabric endpoints (SSL VPN, then IPsec VPN with hotel mode) |
| `SRG-NET-000369-VPN-001620` | II | The VPN Gateway must disable split-tunneling for remote clients VPNs. | Split tunnel and negative split tunnel (network exclusion, application based); Excluding ZTNA application traffic from the IKEv2 VPN tunnel |
| `SRG-NET-000230-VPN-002436` | II | The VPN Gateway must use Always On VPN connections for remote computing. | VPN autoconnect, always up, and VPN before logon; Autoconnect with Microsoft Entra ID (Azure AD) logon: SSL VPN, IPsec VPN, and ZTNA automatic login; VPN autoconnect and always up logic improvement; and 2 more |
| `SRG-NET-000019-VPN-002435` | II | The TLS VPN must be configured to limit authenticated client sessions to initial session source IP. | Source IP address anchoring for IPsec VPN (public IP in on-fabric detection rules) |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and `fct-204w`.

**Configure.**

1. In the profile `lab-ipsec`, turn *Allow Personal VPN* off.

   ```text
   vpn/options/allow_personal_vpns=0
   ```

2. On `ems-204`, confirm that the SSL VPN feature is disabled, which is the default from 7.4.6.

   ```text
   sudo emscli feature get --name sslvpn
   ```

3. Leave *Split Tunnel* unset in the profile, and confirm that `fgt-202` offers no split tunnel (Lab 999.9). Keep ZTNA application traffic in the tunnel.

   ```text
   vpn/options/exclude_ztna_apps=0
   ```

4. Make the tunnel connect by itself, and turn *Show VPN before Logon* on.

   ```text
   vpn/options/autoconnect_tunnel=lab-204
   ```

5. Turn *Network Lockdown* on.
6. For `SRG-NET-000019-VPN-002435`, add a rule under *Endpoint Policy & Components > On-fabric Detection Rules* with the public IP address that Chapter 01 names for source IP address anchoring. The lab has no public address, so use the address of `gw-201` that `fgt-202` sees, and record that as a stand-in.
7. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** After the user logs on, the tunnel `lab-204` connects without any action, and the Windows logon screen offers the VPN. The route table of the endpoint sends all traffic through the tunnel. FortiClient offers no way to add a VPN connection.

**Negative test.** Try to add a personal VPN connection in FortiClient: not offered. With the tunnel up, reach a host that is not behind `fgt-202`: the traffic goes through the tunnel or fails, and never leaves by the local network. Disconnect the tunnel: with the lockdown, the endpoint reaches only what it needs to connect again. Record a finding for any traffic that leaves outside the tunnel.

**Evidence.** The exported profile XML, the output of `emscli feature get`, the route table of the endpoint with the tunnel up, a packet capture on `gw-201` that shows only tunnel traffic from the endpoint, and the lockdown test.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.8 — Ending a session: logoff, and disconnecting an endpoint from EMS

**Goal.** Show that the tunnel ends when the user logs off, and that an administrator can cut an endpoint off at once.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000314-VPN-001060` | II | The VPN Gateway administrator accounts or security policy must be configured to allow the system administrator to immediately disconnect or disable remote access to devices and/or users when needed. | Endpoint list, status, and actions (quarantine, block, deregister, scan, upload logs) |
| `SRG-NET-000518-VPN-002280` | II | The VPN Client logout function must be configured to terminate the session on/with the VPN Gateway. | Disconnect IPsec VPN when the user logs off |
| `SRG-NET-000213-VPN-000720` | III | The VPN Gateway must terminate all network connections associated with a communications session at the end of the session. | Disconnect IPsec VPN when the user logs off |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and `fct-204w`.

**Configure.**

1. In the profile `lab-ipsec`, disconnect the tunnel at logoff.

   ```text
   vpn/ipsecvpn/options/disconnect_on_log_off=1
   ```

2. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.
3. On `ems-204`, open *Endpoints > All Endpoints* and find the actions for the endpoint: quarantine, block, and deregister.

**Positive test.** Connect the tunnel and log the user off the operating system. `fgt-202` shows the tunnel as down at once, and its session list holds no session of that user. Connect again, then quarantine the endpoint in *Endpoints > All Endpoints*: its access ends.

**Negative test.** While the endpoint is quarantined, try to reach a host behind `fgt-202`: refused. Deregister the endpoint and try to connect the tunnel: with the EMS serial number check of Lab 4.9 on the gateway, the tunnel is refused. Without that check the tunnel still comes up, which is why Lab 4.9 belongs to this requirement too.

**Evidence.** The exported profile XML, the FortiGate log with the logoff time and the tunnel-down time, the endpoint's entry in EMS with the quarantine, and each refusal.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.9 — Device authentication: ZTNA certificates, the EMS serial number, and posture tags

**Goal.** Show that the gateway identifies and authenticates the endpoint, not only the user: by its ZTNA certificate, by the EMS it is connected to, and by its security posture tags.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000343-VPN-001370` | II | The VPN Gateway must authenticate all network-connected endpoint devices before establishing a connection. | ZTNA connection rules and ZTNA destinations (TCP forwarding through the FortiGate ZTNA access proxy); ZTNA TCP forwarding rules provisioned by EMS, and FQDN-based forwarding services; ZTNA certificate serial number mismatch handling; and 2 more |
| `SRG-NET-000148-VPN-000540` | II | The VPN Gateway must uniquely identify all network-connected endpoint devices before establishing a connection. | IPsec VPN connection only when FortiClient is connected to EMS, with the EMS serial number in FortiOS logs |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and two desktop endpoints.

**Configure.**

1. Confirm the ZTNA destination of Lab 4.1 under *Endpoint Profiles > ZTNA Destinations*.
2. On `fgt-202`, enable `vpn-ems-sn-check`, so that an IPsec tunnel is accepted only from a FortiClient that is connected to this EMS. Chapter 01 names the setting and gives no command for it.
3. Under *Security Posture Tags > Security Posture Tagging Rules*, create a rule that tags an endpoint as compliant, for example by its operating system release, and one that tags it as not compliant.
4. In the profile `lab-ipsec`, allow the VPN only for a compliant endpoint.

   ```text
   vpn/options/secure_remote_access=1
   ```

5. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The registered, compliant endpoint reaches the ZTNA destination through the access proxy of `fgt-202` with the certificate it received from EMS, and its IPsec tunnel comes up. The FortiOS log names the EMS serial number, and *Security Posture Tags > Tag Monitor* shows the endpoint under the compliant tag.

**Negative test.** Use a second endpoint with FortiClient that is not registered with `ems-204`: the gateway refuses its tunnel, and the access proxy refuses its ZTNA connection. Change the tagging rule so that the first endpoint is no longer compliant: its next tunnel attempt is denied.

**Evidence.** The tagging rules, the Tag Monitor, the exported profile XML, the FortiOS log lines with the EMS serial number, and each refusal.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.10 — Off-loading the VPN client's logs

**Goal.** Show that the records of the VPN client leave the endpoint for a log server.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000334-VPN-001260` | II | The VPN Gateway must off-load audit records onto a different system or media than the system being audited. | FortiClient log upload to FortiAnalyzer or syslog, with OS events and software inventory |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, one desktop endpoint, and `faz-202` or `syslog-201a`.

**Configure.**

1. In the profile `lab-system` under *Endpoint Profiles > System Settings*, turn *Upload Logs to FortiAnalyzer/FortiManager* on with the address of `faz-202`, or choose syslog with `syslog-201a`, and turn *SSL Enabled* and *Send OS Events* on, as in Lab 3.3.

   ```text
   system/log_settings/remote_logging/log_upload_ssl_enabled=1
   ```

2. Confirm that the VPN feature is selected under *Features* of the log settings.
3. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** Connect and disconnect the tunnel `lab-204`. The log server holds a record of each event with the time, the user, and the gateway, and the records arrived over TLS.

**Negative test.** Block the endpoint's path to the log server on `gw-201`, connect and disconnect the tunnel, and open the path again: the two records arrive afterward. If they do not, record a finding. A capture on `gw-201` shows no log record in clear text.

**Evidence.** The exported profile XML, the VPN records on the log server with their arrival times, and the capture.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18). Remove the block on `gw-201`.

### Lab 4.11 — Gaps: the TLS version of SSL VPN, and the logout message

**Goal.** Confirm that the Remote Access profile has no minimum TLS version for SSL VPN and that the client shows no explicit logout message, apply the compensating controls that Chapter 01 names, and record the dispositions.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000062-VPN-000200` | I | The TLS VPN Gateway must use TLS 1.2, at a minimum, to protect the confidentiality of sensitive data during transmission for remote access connections. | — |
| `SRG-NET-000519-VPN-002290` | II | The VPN Client must display an explicit logout message to users indicating the reliable termination of authenticated communications sessions. | — |
| `SRG-NET-000530-VPN-002340` | II | The TLS VPN Gateway that supports Government-only services must prohibit client negotiation to TLS 1.1, TLS 1.0, SSL 2.0, or SSL 3.0. | — |

**Uses.** `ems-204`, `fgt-202`, `admin-201`, and one desktop endpoint.

**Configure.**

1. Confirm that the profile has no TLS version setting. Export the profile `lab-ipsec`, search its XML and the *Endpoint Profiles > Remote Access* pane for a minimum TLS version, and keep the result. Chapter 01 records that the SSL VPN TLS version is negotiated with the FortiGate.
2. Apply the compensating control: keep SSL VPN out of use. Confirm that the feature is disabled on `ems-204`, and enforce TLS 1.2 or later on `fgt-202` for any SSL VPN it still offers.

   ```text
   sudo emscli feature get --name sslvpn
   ```

3. Confirm that there is no logout message. Connect the tunnel `lab-204`, disconnect it, and record what FortiClient shows.
4. Record the logout message as a finding, as Chapter 01 says, and train users to check the tunnel state that FortiClient shows.

**Positive test.** The exported profile holds no TLS version setting, the SSL VPN feature is disabled, and the profile offers only the IPsec tunnel. After a disconnect, FortiClient shows the tunnel as disconnected and shows no message that says the session has ended.

**Negative test.** Try to add an SSL VPN tunnel to the profile `lab-ipsec`: the option is not shown while the feature is disabled. That is the compensating control at work. For the logout message there is nothing to refuse. That is the gap.

**Evidence.** The exported profile XML and the search result, the output of `emscli feature get`, a screenshot of FortiClient after the disconnect, and the dispositions: open findings with the compensating controls.

**Return to baseline.** Restore the `baseline-204` snapshots of `ems-204`, `fgt-202`, and the endpoint (Lab 999.18).

### Lab 4.12 — Gateway log records: what a VPN record holds

**Goal.** Show that `fgt-202` writes a record for each VPN connection attempt, successful or not, and that a record names the type of event, the date and time, the user, where it occurred, the source, and the outcome.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000077-VPN-000280` | III | The VPN Gateway must generate log records containing information to establish what type of events occurred. | — |
| `SRG-NET-000078-VPN-000290` | III | The VPN Gateway must generate log records containing information to establish when (date and time) the events occurred. | — |
| `SRG-NET-000079-VPN-000300` | II | The VPN Gateway must generate log records containing information that establishes the identity of any individual or process associated with the event. | — |
| `SRG-NET-000088-VPN-000310` | II | The VPN Gateway must generate log records containing information to establish where the events occurred. | — |
| `SRG-NET-000089-VPN-000330` | III | The VPN Gateway must generate log records containing information to establish the source of the events. | — |
| `SRG-NET-000091-VPN-000350` | II | The VPN Gateway must produce log records containing information to establish the outcome of the events. | — |
| `SRG-NET-000492-VPN-001980` | II | The VPN Gateway must generate log records when successful and/or unsuccessful VPN connection attempts occur. | — |

**Uses.** `fgt-202`, `faz-202`, `dc-204`, `admin-201`, and one desktop endpoint with the tunnel of Lab 4.1.

**Configure.**

1. On `fgt-202`, turn on the events of the audit list. The command is from Volume CLXXII Chapter 30.

   ```text
   config log eventfilter
       set event enable
       set system enable
       set endpoint enable
       set user enable
   end
   ```

2. Keep the user name in the records. The command is from Volume CLXXII Chapter 30.

   ```text
   config log setting
       set user-anonymize disable
   end
   ```

3. Send the records to `faz-202`. The command is from Volume CLXXII Chapter 30.

   ```text
   config log fortianalyzer setting
       set status enable
       set server 10.200.0.54
       set upload-option realtime
   end
   ```

4. From the endpoint, connect the tunnel `lab-204` as `<VPN_USER>`, disconnect it, and then try to connect once with a wrong password. Note the three times.

**Positive test.** The VPN event log of `fgt-202` has a record for the connection, for the disconnection, and for the failed attempt. Each record holds the kind of event, the date and time, the user name, the gateway and the tunnel where it occurred, the address of the endpoint, and the result. The same records are on `faz-202`.

**Negative test.** The failed attempt has a record that names the user and the failure: a gateway that logs only successful connections fails `SRG-NET-000492-VPN-001980`. Each field that a record lacks is a finding for the requirement of that field.

**Evidence.** The three records from `fgt-202` and from `faz-202`, with a table of the fields found, and the log configuration of `fgt-202`.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.13 — Gateway log protection, the log failure alert, and the action on unauthorized activity

**Goal.** Show that only authorized administrators of `fgt-202` can read, change, or delete its local log, that a log failure produces an alert, and that the gateway acts when the log shows unauthorized activity.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000098-VPN-000370` | III | The VPN Gateway must protect log information from unauthorized read access if all or some of this data is stored locally. | — |
| `SRG-NET-000099-VPN-000380` | II | The VPN Gateway log must protect audit information from unauthorized modification when stored locally. | — |
| `SRG-NET-000100-VPN-000390` | II | The VPN Gateway must protect audit information from unauthorized deletion when stored locally. | — |
| `SRG-NET-000335-VPN-001270` | II | The VPN Gateway must generate a log record or an SNMP trap that can be forwarded as an alert to, at a minimum, the SCA and ISSO, of all log failure events where the detection and/or prevention function is unable to write events to either local storage or the centralized server. | — |
| `SRG-NET-000313-VPN-001050` | II | The VPN Gateway must be configured to perform an organization-defined action if the audit reveals unauthorized activity. | — |

**Uses.** `fgt-202`, `faz-202`, `mail-202`, `admin-201`, one desktop endpoint, and a test administrator of `fgt-202` with a read-only profile.

**Configure.**

1. On `fgt-202`, keep a local log. The command is from Volume CLXXII Chapter 30. The discussion of the three protection rows limits them to the log of the VPN function, and leaves out the log of device management: use the VPN records of Lab 4.12 in the tests.

   ```text
   config log disk setting
       set status enable
       set max-log-file-size <MB>
       set diskfull overwrite
   end
   ```

2. Give the test administrator a profile that may not change the system. The profile also has no access to the logs. Both commands are from Volume CLXXII Chapter 30.

   ```text
   config system accprofile
       edit lab-readonly
           set sysgrp read
           set loggrp none
       next
   end
   config system admin
       edit <ADMIN>
           set accprofile lab-readonly
       next
   end
   ```

3. Add an automation stitch that sends an email through `mail-202` on a log failure event. The command is from Volume CLXXII Chapter 30.

   ```text
   config system automation-trigger
       edit lab-log-failure
           set event-type event-log
           set logid <LOG_ID>
       next
   end
   config system automation-action
       edit lab-mail-isso
           set action-type email
           set email-to <ADDRESS>
           set email-subject <SUBJECT>
       next
   end
   ```

4. Add a second stitch on the log ID of a failed VPN logon, with the same action. The SRG leaves the action to the organization, and the discussion of `SRG-NET-000313-VPN-001050` asks for an enforcement action, so the email alone may not be enough. For the SSL VPN portal, where the gateway offers one, block a source after three failed logons. The command is from Volume CLXXII Chapter 30. Blocking the source address of an IPsec user is an action of FortiOS that this volume has no command for.

   ```text
   config vpn ssl settings
       set login-attempt-limit 3
       set login-block-time 900
   end
   ```

**Positive test.** An authorized administrator reads the local log. Stopping the log target, for example by disconnecting `faz-202`, produces the log failure event, and the email reaches the ISSO and the SCA mailbox on `mail-202`. Three failed VPN logons produce the second email. At the portal, a fourth logon within the block time is refused, also with the right password. The discussion of `SRG-NET-000335-VPN-001270` also asks for a message on the administrator console, and counts a full log store as a log failure: record what the console and the GUI of `fgt-202` show during the failure, and whether a log disk that is nearly full produces the event. Volume CLXXII Chapter 30 has no command for either.

**Negative test.** The test administrator cannot open the log, and cannot delete or clear it: each attempt is refused and leaves a record. No administrator can edit a single record. If the read-only administrator can clear the log, `SRG-NET-000100-VPN-000390` fails. The discussion counts the log settings as audit information: the test administrator cannot change the settings of step 1 either.

**Evidence.** The profile and stitch configuration, the refused attempts of the test administrator, the two emails with their headers, and the log failure event. The fix text of `SRG-NET-000099-VPN-000380` and `SRG-NET-000100-VPN-000390` gives file system permissions and a limit on the places that hold log data as examples, and says that the method depends on the design of the system. FortiOS gives an administrator no access to the log files, so the administrator profile is the permission: record that, and list the places that hold the log, which are the local disk of `fgt-202` and `faz-202`.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.14 — Gateway sessions: one session for each user, a time limit, and session identifiers

**Goal.** Show that `fgt-202` limits a user to one remote access session, or to the number in the system security plan (SSP), ends a session after the time the SSP defines, and accepts only session identifiers it issued, none of them after a logoff.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000053-VPN-000170` | II | The VPN Gateway must limit the number of concurrent sessions for user accounts to 1 or to an organization-defined number. | — |
| `SRG-NET-000213-VPN-000721` | II | The Remote Access VPN Gateway must terminate remote access network connections after an organization-defined time period. | — |
| `SRG-NET-000231-VPN-000790` | II | The VPN Gateway must invalidate session identifiers upon user logoff or other session termination. | — |
| `SRG-NET-000233-VPN-000800` | II | The VPN Gateway must recognize only system-generated session identifiers. | — |
| `SRG-NET-000234-VPN-000810` | II | The VPN Gateway must generate unique session identifiers using FIPS-validated Random Number Generator (RNG) based on the Deterministic Random Bit Generators (DRBG) algorithm. | — |

**Uses.** `fgt-202` in FIPS-CC mode where the license allows it, `dc-204`, `admin-201` with a browser and an HTTP test tool, and two desktop endpoints with the tunnel of Lab 4.1 and the ZTNA destination of Lab 4.9.

**Configure.**

1. The dial-up tunnel of Lab 999.9 authenticates the users of one group. The command is from Volume CLXXII Chapter 30. FortiOS has no command in that chapter that limits an IPsec user to one tunnel: record how the release on `fgt-202` does it, or that it does not.

   ```text
   config vpn ipsec phase1-interface
       edit lab-204
           set type dynamic
           set mode-cfg enable
           set authusrgrp <GROUP>
       next
   end
   ```

2. For the SSL VPN portal, where the gateway offers one, limit each user to one logon and set the idle timeout. The command is from Volume CLXXII Chapter 30. FortiOS 7.6.3 and later replace SSL VPN tunnel mode by IPsec, so record whether the portal exists.

   ```text
   config vpn ssl web portal
       edit <PORTAL>
           set limit-user-logins enable
       next
   end
   config vpn ssl settings
       set idle-timeout <SECONDS>
   end
   ```

3. Read the session termination period and the number of sessions for each user in the SSP. The check text of `SRG-NET-000213-VPN-000721` makes a missing period a finding by itself: the period has to come from a risk assessment and be written in the SSP. For the lab, write down the values you test with. Then set the time after which the gateway ends a remote access session. Volume CLXXII Chapter 30 gives the key life of phase 1, which forces a new authentication when the client holds no saved password (Lab 4.2). The fix text says to end all remote access connections after the period, so a portal of step 2 needs the period too. The idle timeout there ends only a session without traffic, and Volume CLXXII Chapter 30 has no command for a fixed session time of the portal: set it in words, and record it.

   ```text
   config vpn ipsec phase1-interface
       edit lab-204
           set keylife 28800
       next
   end
   ```

4. Connect as `<VPN_USER>` from the first endpoint, and record the IKE security association and its identifiers (the SPIs) on `fgt-202`.
5. The discussion of `SRG-NET-000231-VPN-000790` and `SRG-NET-000233-VPN-000800` says that the two rows are about the application session and not the network packet, and that they apply to a gateway that is an intermediary of individual sessions, such as a proxy or an SSL VPN. Where `fgt-202` offers the SSL VPN portal or the ZTNA access proxy (Lab 4.9), log on there, and record the session cookie.

**Positive test.** The first endpoint connects. The security association shows identifiers that `fgt-202` and the client generated for this session, and a new connection gets new ones. The session ends at the defined time, and the user has to authenticate again.

**Negative test.** Connect as the same user from the second endpoint: `fgt-202` refuses the second session or ends the first. If both stay up, `SRG-NET-000053-VPN-000170` fails. Disconnect, and send a packet with the old identifiers: the gateway drops it and logs an unknown SPI. Log off at the portal or the access proxy of step 5, and send a request with the recorded cookie, and then one with an invented cookie: both are refused. A gateway with no portal and no access proxy is not such an intermediary. Record the SPI test as the nearest observation then, and ask the assessor whether the two rows apply. The lab does not prove that the random number generator is FIPS-validated: record the FIPS-CC state of `fgt-202` and the module certificate of its release.

**Evidence.** The values of the SSP or the lab values that stand for them, the tunnel and portal configuration, the security associations of the first and the second connection, the refused or ended session, the forced re-authentication, the dropped packet in the log, and the two refused cookies of step 5.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.15 — TLS on the gateway: signatures, replay resistance, and old protocol versions

**Goal.** Show that the TLS services of `fgt-202` that remote users reach (the SSL VPN portal where it exists, the ZTNA access proxy, and the SAML logon page) use TLS 1.2 or higher with a certificate signed with SHA-256 or higher, refuse SSL 2.0 and SSL 3.0, and cannot be replayed.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000063-VPN-000210` | II | The remote access VPN Gateway must use a digital signature generated using FIPS-validated algorithms and an approved hash function to protect the integrity of TLS remote access sessions. | — |
| `SRG-NET-000147-VPN-000520` | II | The TLS VPN must be configured to use replay-resistant authentication mechanisms for network access to nonprivileged accounts. | — |
| `SRG-NET-000540-VPN-002350` | II | The TLS VPN Gateway that supports citizen- or business-facing network devices must prohibit client negotiation to SSL 2.0 or SSL 3.0. | — |
| `SRG-NET-000372-VPN-001660` | II | The VPN Gateway must implement cryptographic mechanisms to prevent unauthorized disclosure of information and/or detect changes to information during transmission. | — |

**Uses.** `fgt-202`, `ca-201`, `admin-201` with a TLS test tool and a packet capture, and one desktop endpoint with the ZTNA destination of Lab 4.9.

**Configure.**

1. Set the minimum TLS version of SSL VPN on `fgt-202`. The command is from Volume CLXXII Chapter 30. That chapter has no command for the minimum version of the ZTNA access proxy: set it in words, and record it.

   ```text
   config vpn ssl settings
       set ssl-min-proto-ver tls1-2
   end
   ```

2. Confirm that the server certificate of these services is the one from `ca-201` (Lab 999.9), and read its signature algorithm.
3. From `admin-201`, list the versions and cipher suites that each TLS port of `fgt-202` accepts.
4. Capture one logon of the endpoint to the ZTNA destination.

**Positive test.** Each port accepts TLS 1.2 or higher only, with suites that encrypt and authenticate the records. The certificate is signed with SHA-256 or higher. The endpoint reaches the ZTNA destination, and the capture shows only TLS records.

**Negative test.** Offer SSL 2.0, SSL 3.0, TLS 1.0, and TLS 1.1 to each port: refused. Replay the captured records from another host: no session results, because the handshake values differ for each session. Offer a suite without encryption: refused.

**Evidence.** The TLS setting, the certificate, the accepted versions and suites for each port, the refused handshakes, and the capture. `SRG-NET-000540-VPN-002350` applies to a gateway that serves citizen-facing or business-facing devices. Record whether the gateway of the organization does, and keep the result either way. The discussion says that the minimum of the DoD is TLS 1.2, that only such a gateway may accept TLS 1.1 and TLS 1.0 for citizens and businesses, and that none may accept SSL 3.0 or earlier. The lab refuses all four.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.16 — FIPS-validated cryptography of the gateway

**Goal.** Show that `fgt-202` runs its cryptographic module in FIPS-CC mode, and that IKE, the hashes, the signatures, and the encryption of the tunnel use only approved algorithms of SHA-2 strength.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000168-VPN-000600` | II | The VPN Gateway must use FIPS-validated SHA-2 or higher hash function to protect the integrity of hash message authentication code (HMAC), Key Derivation Functions (KDFs), Random Bit Generation, hash-only applications, and digital signature verification. | — |
| `SRG-NET-000230-VPN-000770` | II | The VPN Gateway must use FIPS 140-2 compliant mechanisms for authentication to a cryptographic module. | — |
| `SRG-NET-000510-VPN-002160` | II | The VPN Gateway must use a FIPS-validated cryptographic module to generate cryptographic hashes. | — |
| `SRG-NET-000510-VPN-002180` | II | The IPsec VPN Gateway IKE must use NIST FIPS-validated cryptography to implement encryption services for unclassified VPN traffic. | — |
| `SRG-NET-000570-VPN-002400` | II | The VPN Gateway must use a FIPS-validated cryptographic module to provision digital signatures. | — |
| `SRG-NET-000575-VPN-002405` | II | The VPN Gateway must use a FIPS-validated cryptographic module to implement encryption services for unclassified information requiring confidentiality. | — |
| `SRG-NET-000400-VPN-001940` | I | For accounts using password authentication, the site-to-site VPN Gateway must use SHA-2 or later protocol to protect the integrity of the password authentication process. | — |

**Uses.** `fgt-202` with a license and an image that allow FIPS-CC mode, `ca-201`, `admin-201`, and one desktop endpoint.

**Configure.**

1. Enable FIPS-CC mode on `fgt-202`. The command is from Volume CLXXII Chapter 30. The mode resets the configuration, so do it on a copy of the gateway, and build the tunnel of Lab 999.9 again on it.

   ```text
   config system fips-cc
       set status enable
   end
   ```

2. Set phase 1 to IKEv2 with AES-256, SHA-384, group 20, and certificates. The command is from Volume CLXXII Chapter 30.

   ```text
   config vpn ipsec phase1-interface
       edit lab-204
           set ike-version 2
           set proposal aes256-sha384
           set dhgrp 20
           set keylife 28800
           set authmethod signature
           set certificate <CERT>
           set peer <PEER_USER>
       next
   end
   ```

3. Set phase 2 to match. The command is from Volume CLXXII Chapter 30.

   ```text
   config vpn ipsec phase2-interface
       edit lab-204-p2
           set phase1name lab-204
           set proposal aes256-sha384
           set pfs enable
           set dhgrp 20
           set replay enable
           set keylifeseconds 28800
       next
   end
   ```

4. Match the Remote Access profile of the endpoint (Labs 4.2 and 4.3), and connect.

**Positive test.** `fgt-202` reports FIPS-CC mode. The tunnel comes up, and the security associations show AES-256 and SHA-384 for IKE and for IPsec, with certificate signatures that use SHA-256 or higher. The administrator of `fgt-202` authenticates to the module with a password that the mode accepts, over an encrypted session.

**Negative test.** In FIPS-CC mode, try to set a proposal with MD5 or SHA-1, or group 2: `fgt-202` refuses the value. A client that offers only SHA-1 does not connect. For `SRG-NET-000400-VPN-001940`, connect with a user who authenticates with a password (Lab 4.12): the exchange runs inside the IKEv2 association, which SHA-384 protects, and the capture shows no password and no weaker hash. The title of that rule names a site-to-site gateway, and its check text names any account that uses a password. The lab has one gateway, so a tunnel between two gateways is recorded from the configuration only.

**Evidence.** The FIPS-CC status, the phase 1 and phase 2 configuration, the security associations, the refused values, and the FIPS 140 certificate number that Fortinet names for the release. An evaluation FortiGate-VM cannot run this lab: record it as not run. The lab does not prove the validation itself. The discussion of `SRG-NET-000168-VPN-000600` and `SRG-NET-000400-VPN-001940` has a sentence that says DoD systems should not use SHA-2 for the integrity of remote access sessions. The sentence before it is about SHA-1, and the title, the check text, and the fix text ask for SHA-2 or higher, so the lab reads it as SHA-1.

**Return to baseline.** Discard the copy of `fgt-202`, and restore the `baseline-204` snapshot of the endpoint (Lab 999.18).

### Lab 4.17 — Certificates on the gateway: revocation of user and machine certificates, the local cache, and the private key

**Goal.** Show that `fgt-202` refuses a revoked user certificate and a revoked machine certificate, keeps a local copy of the revocation data for the time the responder is unreachable, and lets no one read the private key of its own certificate.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000580-VPN-002431` | II | The VPN Gateway must configure OCSP to ensure revoked user certificates are prohibited from establishing an allowed session. | — |
| `SRG-NET-000580-VPN-002432` | II | The VPN Gateway must configure OCSP to ensure revoked machine certificates are prohibited from establishing an allowed session. | — |
| `SRG-NET-000345-VPN-002430` | II | The VPN Gateway must implement a local cache of revocation data to support path discovery and validation in case of the inability to access revocation information via the network. | — |
| `SRG-NET-000165-VPN-000570` | II | The site-to-site VPN, when using PKI-based authentication for devices, must enforce authorized access to the corresponding private key. | — |

**Uses.** `fgt-202`, `ca-201` with its CRL distribution point and an OCSP responder, if it runs one, `admin-201`, one desktop endpoint, and two user and two machine test certificates from `ca-201`.

**Configure.**

1. On `fgt-202`, check certificates with OCSP. The command is from Volume CLXXII Chapter 30. The check text of the two revocation rows accepts OCSP or a CRL, so without an OCSP responder on `ca-201` the CRL of step 2 serves both rows. Their titles name OCSP: record which of the two the gateway used.

   ```text
   config vpn certificate setting
       set ocsp-status enable
       set ocsp-default-server <OCSP_SERVER>
   end
   ```

2. Fetch the CRL of `ca-201` on a schedule, as the local cache. The command is from Volume CLXXII Chapter 30.

   ```text
   config vpn certificate crl
       edit ca-201-crl
           set http-url <CRL_URL>
           set update-interval <SECONDS>
       next
   end
   ```

3. Name the trusted CA and the subject that a user certificate must have. The command is from Volume CLXXII Chapter 30.

   ```text
   config user peer
       edit lab-vpn-user
           set ca <CA_CERT>
           set subject <SUBJECT>
       next
   end
   ```

4. Make the tunnel authenticate with certificates (Lab 4.6 for the client side), connect once with a user certificate and once with a machine certificate, and then revoke the second certificate of each kind on `ca-201`.
5. Try to export the private key of the server certificate of `fgt-202`, in the GUI and in a backup of the configuration. Record how the key was made: generated on the gateway with a certificate signing request, or imported from a file. The check text of `SRG-NET-000165-VPN-000570` asks for a FIPS-compliant key management process for a site-to-site VPN that authenticates devices with certificates, so also record the FIPS-CC state of the gateway (Lab 4.16).

**Positive test.** The tunnel comes up with the valid user certificate and with the valid machine certificate. With `ca-201` unreachable and a CRL copy that is still valid, both still connect.

**Negative test.** The revoked user certificate and the revoked machine certificate are refused, and the log of `fgt-202` names the revocation: IKE fails, and `fgt-202` shows no IPsec security association for the endpoint, which is the result that the discussion describes. With `ca-201` unreachable and no valid copy, a connection is refused. The private key cannot be shown, and the backup holds it only in encrypted form: a key in clear text fails `SRG-NET-000165-VPN-000570`.

**Evidence.** The certificate settings, the accepted and refused connections with their log records, the state of the CRL copy, and the result of the export attempt. The lab has no CAC, so the user certificates are files. The check text and the fix text of the two revocation rows name certificates of the DoD PKI: `ca-201` stands for it here, so the result shows the mechanism and not the DoD revocation sources. Two rows have a condition in their check text. `SRG-NET-000345-VPN-002430` is not applicable when the gateway does not act as an intermediary for certificate logon of users. `SRG-NET-000165-VPN-000570` is not applicable when devices do not authenticate with certificates, and it is written for a site-to-site VPN, which this lab does not have: record it from the key management of the one gateway.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.18 — Prohibited tunnel protocols: PPTP, L2F, and L2TP

**Goal.** Show that `fgt-202` offers no PPTP and no L2F service, lets no unencrypted L2TP into the lab network, and has no L2TPv3 session that carries traffic without authentication.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000132-VPN-000470` | II | The Remote Access VPN Gateway must be configured to prohibit Point-to-Point Tunneling Protocol (PPTP) and L2F. | — |
| `SRG-NET-000132-VPN-000480` | II | For site-to-site VPN implementations, the L2TP protocol must be blocked or denied at the security boundary with the private network so unencrypted L2TP packets cannot traverse into the private network of the enclave. | — |
| `SRG-NET-000075-VPN-000260` | II | If the site-to-site VPN implementation uses L2TP, L2TPv3 sessions must be authenticated prior to transporting traffic. | — |

**Uses.** `fgt-202`, `admin-201` with a port scanner and a packet generator, and one desktop endpoint.

**Configure.**

1. Read the configuration of `fgt-202` for PPTP and L2TP settings. Volume CLXXII Chapter 30 has no command for them, so this step is in words: show the full configuration, and search it for `pptp` and `l2tp`.
2. Confirm that the policy from the outside interface to the lab network denies what it does not allow, and logs it. The command is from Volume CLXXII Chapter 30.

   ```text
   config log setting
       set fwpolicy-implicit-log enable
       set fwpolicy6-implicit-log enable
   end
   ```

3. From `admin-201` on the outside of `fgt-202`, scan TCP port 1723 (PPTP) and UDP port 1701 (L2TP and L2F), and send L2TP packets toward a host of the lab network.

**Positive test.** The configuration has no enabled PPTP or L2TP server. The only tunnel that `fgt-202` offers to remote users is the IKEv2 tunnel of Lab 4.1.

**Negative test.** Port 1723 and port 1701 do not answer, and the L2TP packets toward the lab network are dropped, with a record of the implicit deny. A site-to-site tunnel with L2TPv3 does not exist in this lab: record `SRG-NET-000075-VPN-000260` as not applicable if the organization uses none, and as not run otherwise.

**Evidence.** The configuration search, the scan results, the deny records, and the disposition of the L2TPv3 row. The check text makes `SRG-NET-000132-VPN-000480` and `SRG-NET-000075-VPN-000260` not applicable when the organization does not use L2TP. The test of the blocked packets is kept either way, because it shows that none crosses the boundary.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.19 — Authorization and flow control for traffic from the tunnel

**Goal.** Show that `fgt-202` lets a remote user reach only what a policy allows for that user and that endpoint, identifies the source and the destination of each flow, uses the security posture tags of EMS as attributes, sends the traffic through an IPS sensor, and keeps the remote users in a subnetwork of their own.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000015-VPN-000010` | II | The VPN Gateway must enforce approved authorizations for logical access to information and system resources in accordance with applicable access control policies. | — |
| `SRG-NET-000018-VPN-000015` | II | The VPN Gateway must enforce approved authorizations for controlling the flow of information within the network based on organization-defined information flow control policies. | — |
| `SRG-NET-000323-VPN-001123` | II | The VPN Gateway must use organization-defined security attributes associated with organization-defined information, source, and destination objects to enforce organization-defined information flow control policies as a basis for flow control decisions. | — |
| `SRG-NET-000325-VPN-001125` | II | The VPN Gateway must uniquely identify and authenticate source by organization, system, application, and/or individual for information transfer. | — |
| `SRG-NET-000326-VPN-001126` | II | The VPN Gateway must uniquely identify and authenticate destination by organization, system, application, and/or individual for information transfer. | — |
| `SRG-NET-000328-VPN-001128` | II | The VPN Gateway, when transferring information between different security domains, must apply the same security policy filtering to metadata as it applies to data payloads. | — |
| `SRG-NET-000520-VPN-002295` | II | The VPN Gateway must dynamically associate security attributes with organization-defined objects in accordance with organization-defined security policies as information is created and combined. | — |
| `SRG-NET-000169-VPN-000610` | II | The VPN Gateway must uniquely identify and authenticate non-organizational users (or processes acting on behalf of non-organizational users). | — |
| `SRG-NET-000205-VPN-000710` | II | The VPN Gateway must be configured to route sessions to an IDPS for inspection. | — |
| `SRG-NET-000715-VPN-000120` | II | The VPN Gateway must implement physically or logically separate subnetworks to isolate organization-defined critical system components and functions. | — |

**Uses.** `fgt-202`, `ems-204`, `dc-204` with two test users in two groups and a third test user who stands for a non-organizational user, such as a contractor of another organization, in a group of its own, `files-201` and one other server of the lab, `admin-201`, and one desktop endpoint.

**Configure.**

1. Put the remote users into user groups by their directory group. The command is from Volume CLXXII Chapter 30.

   ```text
   config user group
       edit lab-vpn-staff
           set member <LDAP_SERVER>
       next
   end
   ```

2. Give the remote users an address range of their own in the mode configuration of the tunnel, apart from the lab segments. Volume CLXXII Chapter 30 has the mode configuration of the dial-up tunnel and no command for the range: set it in words.

   ```text
   config vpn ipsec phase1-interface
       edit lab-204
           set type dynamic
           set mode-cfg enable
           set authusrgrp <GROUP>
       next
   end
   ```

3. Write one policy from the tunnel to `files-201` for the group `lab-vpn-staff`, and none for the other group and the other server. Apply an IPS sensor to the policy. The command is from Volume CLXXII Chapter 30.

   ```text
   config firewall policy
       edit <POLICY_ID>
           set utm-status enable
           set ips-sensor <SENSOR>
       next
   end
   ```

4. Add the security posture tag of Lab 2.14 to the policy as a condition, so that only an endpoint that EMS tags as compliant matches (Lab 4.9). This step has no command in this volume.
5. Connect as the first user, as the second user, and as the non-organizational user, and try both servers each time.

**Positive test.** The first user reaches `files-201`. The traffic log of `fgt-202` names the user, the group, the endpoint, the source address from the remote range, the destination, the policy, and the tag, so source and destination are identified for each flow. The non-organizational user authenticates with an account of their own, and the log names that account and its group, so the user is identified as an individual and not as a shared guest. The IPS sensor inspects the flow: a test signature from the endpoint is detected. The policy and the sensor match on the headers of a session (addresses, ports, the user, and the tag) as well as on its content, which is the filtering of metadata that `SRG-NET-000328-VPN-001128` asks for when traffic crosses from the remote range into the lab segments.

**Negative test.** The second user is refused at `files-201`, and the first user is refused at the other server: both leave deny records. Remove the tag from the endpoint in EMS, for example by failing its tagging rule: the first user loses access within the time the tag takes to reach `fgt-202`. The non-organizational user reaches nothing that no policy allows for its group. A user who has no account does not authenticate, and a shared account for several outside users fails `SRG-NET-000169-VPN-000610`. The lab has one security domain, so it does not show a transfer between two domains: record `SRG-NET-000328-VPN-001128` for the remote range and the lab segments only. The discussion gives the same scope, a gateway that transfers information between security domains such as a cross-domain solution, to `SRG-NET-000325-VPN-001125` and `SRG-NET-000326-VPN-001126`: record the same limit for them. A flow that passes without a matching policy fails the rows on authorization.

**Evidence.** The groups, the policy, the remote range, the allowed and denied flows with their log records, the IPS detection, and the loss of access after the tag changed.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202`, `ems-204`, and the endpoint (Lab 999.18).

### Lab 4.20 — Stored pre-shared keys, and SNMPv3 with AES for the management system

**Goal.** Show that `fgt-202` stores a pre-shared key only in encrypted form, and that it answers a network management system only over SNMPv3 with AES.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000522-VPN-002320` | II | For site-to-site, VPN Gateway must be configured to store only cryptographic representations of pre-shared Keys (PSKs). | — |
| `SRG-NET-000550-VPN-002360` | II | The VPN Gateway that provides a Simple Network Management Protocol (SNMP) Network Management System (NMS) must configure SNMPv3 to use FIPS-validated AES cipher block algorithm. | — |

**Uses.** `fgt-202`, `admin-201` with an SNMP client, and a test tunnel with a pre-shared key.

**Configure.**

1. Add a test tunnel that authenticates with a pre-shared key, then show its configuration and take a backup. The value is `<SECRET>` in the evidence.
2. Add an SNMPv3 user with SHA-256 authentication and AES-256 privacy. The command is from Volume CLXXII Chapter 30.

   ```text
   config system snmp user
       edit lab-nms
           set status enable
           set security-level auth-priv
           set auth-proto sha256
           set auth-pwd <PASSWORD>
           set priv-proto aes256
           set priv-pwd <PASSWORD>
       next
   end
   ```

3. Query `fgt-202` from `admin-201` with that user, and capture the exchange.

**Positive test.** The configuration and the backup show the pre-shared key as an `ENC` value, not as the text that was typed. The SNMPv3 query is answered, and the capture shows encrypted data.

**Negative test.** No command of `fgt-202` shows the key in clear text. A query with SNMPv1 or SNMPv2c gets no answer, and so does an SNMPv3 query without privacy or with DES. An answer to any of them fails `SRG-NET-000550-VPN-002360`. The discussion of that rule adds three points: SNMP makes no configuration change, SNMPv3 is on only where it is used, and no default community string exists. Send a set request with the SNMPv3 user: refused. Confirm that the baseline of `fgt-202` has SNMP off and no community.

**Evidence.** The tunnel configuration and the backup lines with the `ENC` value replaced by `<SECRET>`, the SNMP user, the answered and the unanswered queries, and the capture. The fix text of `SRG-NET-000550-VPN-002360` asks for a FIPS-validated AES. The lab does not prove the validation: record the FIPS-CC state of `fgt-202` and the module certificate of its release (Lab 4.16).

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.21 — Secure failure, denial of service, and an alternate path

**Goal.** Show that `fgt-202` passes no traffic when its start or its inspection fails, limits a flood against the VPN service, and that the organization has a second path for command and control when the gateway is down.

| SRG ID | CAT | Requirement | Features in Chapter 01 |
| --- | --- | --- | --- |
| `SRG-NET-000235-VPN-000820` | II | The VPN Gateway must fail to a secure state if system initialization fails, shutdown fails, or aborts fail. | — |
| `SRG-NET-000705-VPN-000110` | II | The VPN Gateway must employ organization-defined controls by type of denial of service (DoS) to achieve the DoS objective. | — |
| `SRG-NET-000760-VPN-000160` | II | The VPN Gateway must establish organization-defined alternate communications paths for system operations organizational command and control. | — |

**Uses.** `fgt-202`, `admin-201` with a packet generator, one desktop endpoint, and `ems-204`.

**Configure.**

1. Make inspection fail closed. The command is from Volume CLXXII Chapter 30.

   ```text
   config ips global
       set fail-open disable
   end
   config system global
       set av-failopen off
       set av-failopen-session disable
   end
   ```

2. Add a DoS policy on the outside interface for the VPN service, with thresholds the organization defines. The command is from Volume CLXXII Chapter 30.

   ```text
   config firewall DoS-policy
       edit <ID>
           set interface <INTERFACE>
           set srcaddr <SRC_ADDRESS>
           set dstaddr <DST_ADDRESS>
           set service <SERVICE>
           config anomaly
               edit <ANOMALY>
                   set status enable
                   set log enable
                   set action block
                   set threshold <THRESHOLD>
               next
           end
       next
   end
   ```

3. Name the alternate path. The lab has one gateway: record what the organization uses, such as a second gateway in the Remote Access profile (the backup VPN connection of Chapter 01) or an out-of-band console. An HA cluster of two FortiGates is in Volume CLXXII Chapter 30, and this lab does not build it. The discussion of `SRG-NET-000760-VPN-000160` also asks who decides when the usual decision makers cannot be reached, and what they may do: record that from the plan of the organization.

**Positive test.** A flood of IKE packets from `admin-201` above the threshold is blocked and logged, and the endpoint still connects during the flood. With a second gateway in the profile, the endpoint connects to it when the first does not answer.

**Negative test.** Stop `fgt-202` during an open tunnel, and start it again: until the tunnel is up again, no packet of the endpoint reaches the lab network in clear text, and the network lockdown of Lab 4.7 holds on the endpoint. Interrupt the start of a copy of `fgt-202`: its interfaces forward nothing. Traffic that passes in either state fails `SRG-NET-000235-VPN-000820`. Without a second path, record `SRG-NET-000760-VPN-000160` as open.

**Evidence.** The fail-open and DoS configuration, the anomaly records, the capture during the restart, and the description of the alternate path.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

### Lab 4.22 — Gaps: classified traffic, the CSfC program, and NSA-approved algorithms

**Goal.** Record that this lab carries no classified traffic, that it cannot show an approved Commercial Solutions for Classified (CSfC) solution, and which algorithms the tunnel would need for a National Security System.

| SRG ID | CAT | Requirement | Alignment |
| --- | --- | --- | --- |
| `SRG-NET-000352-VPN-001460` | II | The VPN Gateway must use an approved Commercial Solution for Classified (CSfC) when transporting classified traffic across an unclassified network. | Not applicable (unclassified network) |
| `SRG-NET-000565-VPN-002390` | I | The VPN remote access server must be configured use cryptographic algorithms approved by NSA to protect NSS for remote access to a classified network. | Not applicable (unclassified network) |
| `SRG-NET-000565-VPN-002400` | I | The VPN gateway must use cryptographic algorithms approved by NSA to protect NSS when transporting classified traffic across an unclassified network. | Not applicable (unclassified network) |

**Uses.** `fgt-202`, `ems-204`, `admin-201`, and one desktop endpoint.

**Configure.**

1. Record the classification of the networks that the gateway joins. In this lab both are unclassified test networks.
2. Read the CSfC components list of the NSA for the model and release of the gateway and of the client. The lab cannot decide this, and a FortiGate-VM and FortiClient on test hardware are not an approved solution by being in a list: the solution has to be registered.
3. Set the strongest proposals that Chapter 01 and Volume CLXXII Chapter 30 give: AES-256 and SHA-384 with group 20 on the gateway (Lab 4.16), and the matching Remote Access profile (Labs 4.2 and 4.3). The discussion says that the Commercial National Security Algorithm (CNSA) Suite of CNSSP-15 replaced Suite B: compare the proposals with the current CNSA list, which this volume does not hold.

**Positive test.** The tunnel runs with AES-256, SHA-384, and group 20, which the security associations of `fgt-202` show. For an unclassified network, the three rows do not apply, and the evidence says why.

**Negative test.** The lab has no registered CSfC solution and no approval of the NSA for its algorithms. For a network that carries classified traffic, the three rows are open until the organization shows both, and no setting of FortiClient, EMS, or FortiOS closes them.

**Evidence.** The statement of classification, the list entry or its absence with the date it was read, the security associations, and the disposition: not applicable for an unclassified network, open otherwise.

**Return to baseline.** Restore the `baseline-204` snapshots of `fgt-202` and the endpoint (Lab 999.18).

## Lab Verification

Complete this sign-off once Labs 4.1 to 4.22 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and from Volume CLXXII Chapter 30 and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter tests the 92 requirements of the VPN SRG in 22 labs. Labs 4.1 to 4.11 prove the 39 requirements that FortiClient touches, on each desktop endpoint operating system type. Labs 4.12 to 4.22 test the other 53 on the gateway `fgt-202`: ten labs configure the FortiGate and test it both ways with a FortiClient endpoint as the remote user, and Lab 4.22 records the three requirements for classified traffic. Ten labs configure a Remote Access setting in EMS and test it on the endpoint both ways. Lab 4.11 documents the three requirements the client cannot meet: the Remote Access profile has no minimum TLS version for SSL VPN, which covers two requirements, and the client shows no explicit logout message. The labs also record what this lab cannot prove: a CAC and multifactor authentication with a separate device, and FIPS-validated cryptography in the client.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

# Chapter 04: Virtual Private Network SRG Requirement Labs

## Learning Objectives

- Prove each Virtual Private Network (VPN) SRG requirement of this volume on the Chapter 999 lab, with a positive and a negative test.
- Provision an IKEv2 IPsec tunnel from EMS, with the proposals, groups, and key lifetimes the SRG requires.
- Make the client validate the gateway certificate, show the notice, and authenticate the user and the device.
- Keep traffic in the tunnel: no personal VPN, no split tunnel, always on, and a lockdown when the tunnel is down.
- End a session at logoff, and cut an endpoint off from EMS.
- Run each lab on every endpoint operating system type it applies to, and record what the client cannot meet.
- Store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The VPN SRG is written mostly for the gateway, and the gateway of this lab, `fgt-202`, is assessed on the FortiGate (Volume CLXXII Chapter 10). These labs prove the client side: the settings that a FortiClient Remote Access profile implements or must match. The tunnel settings are made in EMS under *Endpoint Profiles > Remote Access* and reach the endpoint through an endpoint policy. Chapter 01 records that FortiClient 8.0.0 supports only IKEv2 for IPsec VPN, and that EMS hides the SSL VPN option by default from 7.4.6, so the labs use IPsec.

The labs follow a session. Lab 4.1 provisions the tunnel. Labs 4.2 and 4.3 set IKE phase 1 and IPsec phase 2. Lab 4.4 validates the gateway certificate, Lab 4.5 shows the notice, and Lab 4.6 authenticates the user. Lab 4.7 keeps traffic in the tunnel, Lab 4.8 ends the session, Lab 4.9 authenticates the device, and Lab 4.10 sends the client's logs away. Lab 4.11 documents the three requirements that the client cannot meet.

All labs run on the network from [Chapter 999](999-shared-lab-infrastructure.md).

### Requirements and labs

This volume's tables cite 39 distinct VPN SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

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

A **requirement lab** configures the FortiClient and EMS setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiClient and EMS cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.

## Design Considerations

- **Both ends must match.** A proposal, a Diffie-Hellman group, or a key lifetime that the Remote Access profile sets must be accepted by `fgt-202`, or the tunnel fails. Change one side at a time, and use the mismatch as the negative test.
- **The gateway needs a full license.** An evaluation FortiGate-VM does not offer AES-256 and SHA-384. Without a licensed `fgt-202`, read the labs and record them as not run.
- **Read the XML that the GUI wrote.** Chapter 01 gives some XML values as placeholders, such as `<DH_GROUPS>` and `<PROPOSAL>`. Set the value in the GUI field that Chapter 01 names, export the profile, and keep the XML with the value the release wrote.
- **A tunnel inside the lab proves the settings, not the path.** The endpoint and the gateway are one hop apart. The labs do not prove remote access over the internet.
- **Say what the lab cannot prove.** The lab has no CAC and no FortiToken, so multifactor authentication with a separate device is not proven here. Lab 4.6 records that.
- **Run each lab once for each endpoint type.** The table under *Implementation and Automation* names the endpoints of each lab.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from [Chapter 01](01-forticlient-and-ems-feature-version-and-srg-map.md), with the lab's values from Chapter 999 substituted.
The placeholders are `<DOD_NOTICE>` for the approved notice text, `<DH_GROUPS>`, `<PROPOSAL>`, and `<PPK_MODE>` for values that Chapter 01 leaves open and that you read from the exported profile, and `<VPN_USER>` for a test user. The Remote Access profile is `lab-ipsec`, its tunnel is `lab-204`, and the gateway is `vpn-204.lab204.example`, the name of `fgt-202` in the DNS of `dc-204`. An **XML** line gives the element path below `<forticlient_configuration>` and its value, in the notation of Chapter 01. A path to a `connection` element applies to the tunnel `lab-204`. A step on `fgt-202` has no command in this volume: the FortiOS commands are in the FortiOS documentation.

### Operating systems for each lab

Run each lab on the flavor of `ems-204` you assess, and on these endpoints. The limits come from Chapter 01.

| Lab | Endpoints | What differs |
| --- | --- | --- |
| 4.1 to 4.5 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | Record any field that an operating system does not offer |
| 4.6 | `fct-204w`, `fct-204s`, `fct-204m` for the certificate step, and every desktop endpoint for the rest | FortiClient (Linux) has no smart card support |
| 4.7 and 4.8 | `fct-204w`, `fct-204s`, `fct-204m`, `fct-204u`, `fct-204r` | *Show VPN before Logon* is a Windows logon feature: record what the others offer |
| 4.9 | The desktop endpoints | iOS and Android support only the ZTNA HTTPS proxy, with a certificate pushed through an MDM, which this lab does not build |
| 4.10 and 4.11 | Each desktop endpoint of the run | None |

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

2. Under *DH Groups*, tick group 16 or higher only, and set the phase 1 *Key Life* to 28800 seconds or less.

   ```text
   vpn/ipsecvpn/connections/connection/ike_settings/dhgroup=<DH_GROUPS>
   ```

3. Set the phase 1 proposal to AES256 with SHA384 only.

   ```text
   vpn/ipsecvpn/connections/connection/ike_settings/proposals/proposal=<PROPOSAL>
   ```

4. Export the profile, and record the values that the release wrote in place of `<DH_GROUPS>` and `<PROPOSAL>`.
5. Add the profile to the policy `lab-204`, and wait for the endpoint to receive it.

**Positive test.** The tunnel comes up. The IKE security association on `fgt-202` shows version 2, AES-256, SHA-384, and the group you ticked, with a lifetime of 28800 seconds or less. Leave the tunnel up past a shortened key life, for example 600 seconds on both sides, and see the association renegotiate.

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

2. Confirm that the VPN feature is ticked under *Features* of the log settings.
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

## Lab Verification

Complete this sign-off once Labs 4.1 to 4.11 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from Chapter 01 and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter proves the 39 VPN SRG requirements that FortiClient touches in eleven labs, on each desktop endpoint operating system type. Ten labs configure a Remote Access setting in EMS and test it on the endpoint both ways. Lab 4.11 documents the three requirements the client cannot meet: the Remote Access profile has no minimum TLS version for SSL VPN, which covers two requirements, and the client shows no explicit logout message. The labs also record what this lab cannot prove: a CAC and multifactor authentication with a separate device, and FIPS-validated cryptography in the client.

- [ ] Has run each requirement lab and its negative test.
- [ ] Has recorded the gap evidence and the compensating control for each gap lab.
- [ ] Has stored the evidence for each lab.

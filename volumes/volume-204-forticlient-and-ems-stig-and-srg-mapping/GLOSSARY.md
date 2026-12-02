# Volume CCIV Glossary

Definitions for terms used in **Volume CCIV — FortiClient and EMS STIG and SRG Mapping**.
See the [master glossary](../../GLOSSARY.md) for cross-volume terms and the
[Volume CLXXII glossary](../volume-172-disa-srgs-and-stigs/GLOSSARY.md) for
the SRG and STIG terms this volume builds on.

- **389 Directory Server** — the open source LDAP server on `ds-204`, the Linux directory of the lab; it stands behind the FortiGate and the RADIUS server as their user store.
- **Baseline** — the saved state every lab starts from and returns to: the `baseline-204` snapshots of the EMS server, the directory servers, the FortiGate, and the endpoints, and a backup of the EMS database.
- **Connection key** — an optional key that a FortiClient must present to register with EMS, so that only endpoints deployed by the organization can join it.
- **Core platform feature** — a FortiClient or EMS capability that existed in the 7.0.0 release and is described in the EMS 7.0.0 Administration Guide or the FortiClient 7.0.0 XML Reference rather than in a New Features Guide; the map lists 63 of them.
- **Disconnect lock** — the EMS setting that stops users from disconnecting FortiClient from EMS; it is how FortiClient meets the UEM Agent requirement to prevent unenrollment.
- **emscli** — the command line of the Linux-based EMS (7.4 and later), run with `sudo` on the EMS host or in the EMS VM console, documented in the EMS CLI Reference from 7.4.4.
- **Endpoint control certificate** — the certificate that EMS presents on the endpoint control connection; FortiClient checks it, and the invalid certificate action decides what happens when the check fails.
- **Endpoint policy** — an EMS object that combines endpoint profiles and assigns them to endpoint groups, directory groups, or users, with separate on-fabric and off-fabric profiles if needed.
- **Endpoint profile** — the EMS settings of one area of FortiClient, such as Remote Access, ZTNA Destinations, Web Filter, or System Settings; every profile is a FortiClient XML document.
- **Feature Select** — the EMS page that removes unused features from the console and from FortiClient installers.
- **Flavor (of the EMS host)** — one of the four host operating systems that EMS 8.0 installs on; `ems-204` is built once on each, and one runs at a time.
- **FortiClient & FortiClient EMS New Features Guide** — Fortinet's per-release-train document listing the features added to both products, release by release; it is the version source of the map, because Fortinet publishes no feature matrix for either product.
- **FortiClient EMS (Endpoint Management Server)** — the server that deploys, configures, and monitors FortiClient agents and shares their security posture tags with FortiGate.
- **FortiClient Telemetry** — the TLS connection (port 8013 by default) over which an agent registers with EMS, sends a keepalive and its status, and receives its configuration.
- **FortiClient XML Reference** — Fortinet's reference of the XML settings of FortiClient; the XML entries of the map give a path below `<forticlient_configuration>` and its value.
- **Gap lab** — a lab for a requirement the product cannot meet: it proves that the setting is absent, applies the nearest compensating control, and records the disposition.
- **Invalid certificate action** — the FortiClient setting (`endpoint_control/invalid_cert_action`) that allows, warns about, or denies a connection to an EMS whose certificate does not validate.
- **Lab column** — the last column of each SRG table in Chapter 01, which links an SRG ID to the lab that proves it.
- **No direct requirement** — the label for a feature that implements no UEM or VPN requirement of its own; if it is not needed, it falls under the UEM Server requirement to disable non-essential capabilities.
- **Observation lab** — a requirement lab for a requirement that no feature of Chapter 01 cites: it has little or nothing to configure, and it passes when the product shows or records what the requirement asks for (Labs 2.22 to 2.28).
- **Prerequisite** — anything that must exist or be configured before a row's pane, XML setting, or command can meet its requirement, such as a license, a certificate, an external server, or a FortiGate; each has an ID (P1 to P25).
- **Requirement lab** — a lab that configures the setting behind a group of SRG requirements, proves it with a positive test, and proves the control with a negative test.
- **Security posture tag** — a tag that an EMS tagging rule gives an endpoint from its operating system, software, vulnerabilities, and certificates (called a Zero Trust tag before 7.4); FortiGate uses the tags in firewall and ZTNA policies.
- **Trial license** — the free EMS license for three endpoints, activated through FortiCloud; it sets how many endpoints of the lab register at a time.
- **UEM Agent SRG** — the DISA SRG for the agent of a Unified Endpoint Management system; FortiClient as a managed agent is assessed against it (V2R2).
- **UEM Server SRG** — the DISA SRG for the server of a Unified Endpoint Management system; EMS is assessed against it (V2R6).
- **VPN SRG** — the DISA Virtual Private Network SRG; the map cites the requirements that a FortiClient remote access setting implements or must match, and leaves the gateway requirements to the FortiGate (V3R5).
- **ZTNA (zero trust network access)** — access to an application through a FortiGate access proxy, granted by the user's identity and the endpoint's security posture tags.

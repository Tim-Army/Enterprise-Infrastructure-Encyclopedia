# Chapter 04: Layer 2 Switch SRG Requirement Labs

## Learning Objectives

- Prove each Layer 2 Switch SRG requirement in the crosswalk on the lab from Chapter 999, with a positive and a negative test.
- Configure 802.1X and MAC authentication bypass, spanning tree guards, storm control, DHCP snooping, dynamic ARP inspection, and IP source guard on FortiSwitchOS.
- Apply VLAN hygiene: access ports, a dedicated native VLAN, pruned trunks, parked unused ports, and a management VLAN.
- Run the managed-mode network access control requirements from a FortiGate.
- Show, for requirements FortiSwitch cannot meet, that the setting is absent, and apply and record a compensating control.
- Collect and store the evidence for each lab so it can support an assessment.

## Theory and Architecture

The Layer 2 Switch SRG sets requirements for switches that forward frames inside a network: how endpoints are identified, how spanning tree and VLANs are protected, and how floods and spoofed traffic are contained. DISA publishes no FortiSwitch STIG, so a FortiSwitch is assessed against this SRG directly. Chapters 01 and 02 map each Layer 2 Switch requirement to a FortiSwitch feature and a command. This chapter turns those mappings into labs.

Every lab runs on the lab network that [Chapter 999](999-shared-lab-infrastructure.md) defines: segments 5, 6, 7, and 8 for endpoints, segment 2 for the services, segment 4 for management, and the two switches `sw-648f-1` and `sw-2048f-1`. A lab names the hosts it uses, starts from the `baseline-201` snapshot, and returns to it.

The requirements fall into five groups. *Identification and access control* decides which endpoint may connect. *Spanning tree* keeps one device from taking over the Layer 2 topology. *Flood and spoof control* limits broadcast storms and forged DHCP, ARP, and IP traffic. *VLAN hygiene* keeps the default VLAN, untagged traffic, and trunks tidy. *Resilience and baseline* covers failing safely and running only what is needed.

### Requirements and labs

The crosswalk lists 33 distinct Layer 2 Switch SRG requirements. Each one has a lab or a gap lab in this chapter, so none is left without a test.

| Lab | Requirements | Kind |
| --- | --- | --- |
| 4.1 | 1 | Requirement lab: Authenticate every endpoint (802.1X and MAC authentication bypass) |
| 4.2 | 4 | Requirement lab: Managed-mode network access control, quarantine, and security attributes |
| 4.3 | 4 | Requirement lab: Spanning tree protections: root guard, BPDU guard, loop guard, and rapid convergence |
| 4.4 | 4 | Requirement lab: Flood control: storm control, unknown unicast, multicast snooping, and QoS |
| 4.5 | 3 | Requirement lab: DHCP snooping, dynamic ARP inspection, and IP source guard |
| 4.6 | 8 | Requirement lab: VLAN hygiene: access ports, native VLANs, trunk pruning, unused ports, and management VLAN |
| 4.7 | 5 | Requirement lab: Fail secure, alternate paths, non-essential capabilities, and secure settings |
| 4.8 | 2 | Requirement lab: Session capture and real-time viewing with port mirroring (SPAN) |
| 4.9 | 2 | Gap lab: Gaps: VTP and UDLD |

A **requirement lab** configures the FortiSwitch setting, proves it with a positive test, and proves the control with a negative test. A **gap lab** covers requirements that FortiSwitch cannot meet (alignment *Not supported* or *Not applicable* in the crosswalk): it proves the setting is absent, applies the nearest compensating control, and records the disposition and residual risk.

## Design Considerations

- **One group of requirements per lab.** Requirements that share a setting or a test (for example the three spanning tree guards) share a lab, so the lab shows how the controls interact.
- **Test the control, not only the setting.** A passing `show` command proves a setting exists. The negative test proves it blocks what it should, which is what an assessor needs.
- **Pick the right switch.** Some features are not supported on the FS-648F-FPOE (for example dynamic ARP inspection); each lab says which switch to use, and the workbook's Model Support sheet is the reference.
- **Managed mode is a separate lab.** The FortiLink requirements need a FortiGate and change the switch's management mode, so they run in one lab and the switch returns to standalone afterward.
- **Rates are packets per second.** FortiSwitchOS storm control uses packet rates, not Cisco percentages, so thresholds in the labs are chosen from the lab traffic generator.
- **Gaps are labs too.** A requirement the switch cannot meet is documented with the evidence that the setting is absent, the compensating control, and the residual risk.

## Implementation and Automation

Each lab lists its commands in the order to enter them. Commands come from the crosswalk workbook (Chapter 01's FortiSwitchOS 7.6.7 syntax) with the lab's values substituted: `<PORT_EP1>`, `<PORT_EP2>`, `<PORT_TRUNK>`, and `<PORT_UNUSED>` are the port names you wrote in your lab notes in Chapter 999, VLAN 5 is the user VLAN, VLAN 99 the native VLAN, VLAN 60 the unused VLAN, and VLAN 4 the management VLAN. Commands that begin with `FortiGate:` in the workbook are entered on `fgt-201`.

Save the evidence for each lab in `evidence/<lab>/<date>/` on `admin-201`, as Chapter 999 describes.

## Validation and Troubleshooting

Before each lab, confirm the baseline: `execute ping 10.200.0.42` from the switch, `get system status`, and `get system ntp`. After each lab, restore the baseline and re-run the first two checks.

| Symptom | Cause | Fix |
| --- | --- | --- |
| An 802.1X port never authorizes | The switch's source address is not a RADIUS client, or the secret differs | Check `clients.conf` on `radius-201a` and `radius-201b`, and `secret` and `secondary-secret` in the `radius-201` entry of `config user radius`; test with `diagnose test authserver radius radius-201 pap labtest <PASSWORD>` |
| A port shows `Port State: unauthorized` with a session at `state=AUTHENTICATING` and `eap_cnt=0` | The endpoint sends no EAP: its supplicant is off | On Windows, start the Wired AutoConfig service (`dot3svc`) and turn on 802.1X on the adapter |
| A guard setting appears to do nothing | The attack frame never reaches the port, or spanning tree is disabled | Confirm `get switch stp instance` and capture on the port |
| Storm control does not drop traffic | The generator rate is below the threshold, or the mode is not overridden on the port | Raise the generator rate and check `storm-control-mode override` |
| A feature command is rejected | The feature is not supported on that switch | Check the Model Support sheet and use the other switch |
| DHCP snooping blocks the real server | The server's port is not trusted | Set the server's port to trusted |
| After one failed 802.1X attempt, the Windows endpoint sends no EAP for many minutes | Windows blocks automatic authentication after a failure, 20 minutes by default | Reset the adapter, or shorten the block period (below) |
| **Save credentials** is grayed out, Windows sends no user name, and `netsh lan set eapuserdata` reports that the network connection profile is corrupted | The adapter's 802.1X profile is damaged | Replace the profile with the script below |

### The Windows block period after a failed authentication

After an explicit EAP failure, such as a wrong identity, an untrusted server certificate,
or a method mismatch, the Wired AutoConfig service (`dot3svc`) blocks automatic
authentication on the adapter for 20 minutes by default. When the authenticator does not
answer at all, the block is 1 minute, and some timeouts during an exchange cause no block.
Check the switch too: its own quiet period after a failure can look like a Windows block.

**Retry at once.** Disable and enable the adapter, or restart the service, from an
administrator prompt. Either can go in a script for quick test loops:

```text
netsh interface set interface "Ethernet" disable
netsh interface set interface "Ethernet" enable
net stop dot3svc && net start dot3svc
```

**Shorten the block.** The value is in minutes, from 1 to 60, with 20 as the default.
Either command below sets it to 1 minute; then restart `dot3svc`:

```text
netsh lan set blockperiod value=1
netsh lan show settings
reg add HKLM\SOFTWARE\Microsoft\dot3svc /v BlockTime /t REG_DWORD /d 1 /f
```

For Wi-Fi, the same `BlockTime` value goes under `HKLM\SOFTWARE\Microsoft\wlansvc`, and
the service is `wlansvc`. When the endpoint gets its 802.1X settings from Group Policy or
Intune, set **Enable block period (minutes)** in the wired profile there, because a pushed
profile overrides a local change. Microsoft documents no value below 1; what Windows does
with 0 is not known. To see the block that Windows used, look for event 15506 in the
Wired-AutoConfig log: it reports the length of the block timer in seconds.

The `netsh lan set blockperiod` command and event 15506 were not checked against current
Microsoft documentation, and none of this was tested in a lab here. If the `netsh` command
fails, use the registry value. Fixing the cause of the EAP failure (certificate trust,
identity, method) helps more than a shorter timer.

### A corrupted Windows 802.1X profile

In a Windows 11 test on 2026-12-09 (Home edition, build 26300, a VMware Workstation virtual
machine authenticating to FreeRADIUS through `hostapd`), the wired 802.1X profile of the
adapter broke after a few failed sign-ins and changes of the saved credentials. Three signs
showed it:

- On **Authentication → Additional Settings**, **Save credentials** stayed grayed out, even
  with **User authentication** chosen and the windows closed and opened again.
- The authenticator started EAP again and again, and Windows answered with no user name.
  Restarting `dot3svc` did not help.
- `netsh lan set eapuserdata` failed with "The network connection profile is corrupted."

Deleting the profile and adding a clean one with `netsh lan` fixed it, and
`netsh lan set eapuserdata` then loaded the credentials. The script below does both and
resets the adapter. It stops when a `netsh` step fails, and it deletes the two XML files it
writes, because the credentials file holds the password in clear text. The new profile
turns off the server certificate check, as the lab does; in production, set the trusted CA
and server names in the profile instead.

```powershell
# Set-8021xUser.ps1: replace the wired 802.1X profile of an adapter with a clean
# PEAP-MSCHAPv2 profile (user authentication, no server certificate check) and load
# the user's credentials. Lab use only. Run in an administrator PowerShell.
param(
  [Parameter(Mandatory)] [string]$User,
  [Parameter(Mandatory)] [string]$Password,
  [string]$Interface = "Ethernet0"
)
$esc = { param($s) [System.Security.SecurityElement]::Escape($s) }
$u = & $esc $User; $p = & $esc $Password
$xml = @"
<?xml version="1.0"?>
<EapHostUserCredentials xmlns="http://www.microsoft.com/provisioning/EapHostUserCredentials" xmlns:eapCommon="http://www.microsoft.com/provisioning/EapCommon" xmlns:baseEap="http://www.microsoft.com/provisioning/BaseEapMethodUserCredentials">
  <EapMethod>
    <eapCommon:Type>25</eapCommon:Type>
    <eapCommon:AuthorId>0</eapCommon:AuthorId>
  </EapMethod>
  <Credentials xmlns:eapUser="http://www.microsoft.com/provisioning/EapUserPropertiesV1" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" xmlns:baseEap="http://www.microsoft.com/provisioning/BaseEapUserPropertiesV1" xmlns:MsPeap="http://www.microsoft.com/provisioning/MsPeapUserPropertiesV1" xmlns:MsChapV2="http://www.microsoft.com/provisioning/MsChapV2UserPropertiesV1">
    <baseEap:Eap>
      <baseEap:Type>25</baseEap:Type>
      <MsPeap:EapType>
        <MsPeap:RoutingIdentity>$u</MsPeap:RoutingIdentity>
        <baseEap:Eap>
          <baseEap:Type>26</baseEap:Type>
          <MsChapV2:EapType>
            <MsChapV2:Username>$u</MsChapV2:Username>
            <MsChapV2:Password>$p</MsChapV2:Password>
            <MsChapV2:LogonDomain></MsChapV2:LogonDomain>
          </MsChapV2:EapType>
        </baseEap:Eap>
      </MsPeap:EapType>
    </baseEap:Eap>
  </Credentials>
</EapHostUserCredentials>
"@
$profileXml = @"
<?xml version="1.0"?>
<LANProfile xmlns="http://www.microsoft.com/networking/LAN/profile/v1">
  <MSM>
    <security>
      <OneXEnforced>false</OneXEnforced>
      <OneXEnabled>true</OneXEnabled>
      <OneX xmlns="http://www.microsoft.com/networking/OneX/v1">
        <cacheUserData>true</cacheUserData>
        <authMode>user</authMode>
        <EAPConfig>
          <EapHostConfig xmlns="http://www.microsoft.com/provisioning/EapHostConfig">
            <EapMethod>
              <Type xmlns="http://www.microsoft.com/provisioning/EapCommon">25</Type>
              <VendorId xmlns="http://www.microsoft.com/provisioning/EapCommon">0</VendorId>
              <VendorType xmlns="http://www.microsoft.com/provisioning/EapCommon">0</VendorType>
              <AuthorId xmlns="http://www.microsoft.com/provisioning/EapCommon">0</AuthorId>
            </EapMethod>
            <Config xmlns="http://www.microsoft.com/provisioning/EapHostConfig">
              <Eap xmlns="http://www.microsoft.com/provisioning/BaseEapConnectionPropertiesV1">
                <Type>25</Type>
                <EapType xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV1">
                  <ServerValidation>
                    <DisableUserPromptForServerValidation>false</DisableUserPromptForServerValidation>
                    <ServerNames></ServerNames>
                  </ServerValidation>
                  <FastReconnect>true</FastReconnect>
                  <InnerEapOptional>false</InnerEapOptional>
                  <Eap xmlns="http://www.microsoft.com/provisioning/BaseEapConnectionPropertiesV1">
                    <Type>26</Type>
                    <EapType xmlns="http://www.microsoft.com/provisioning/MsChapV2ConnectionPropertiesV1">
                      <UseWinLogonCredentials>false</UseWinLogonCredentials>
                    </EapType>
                  </Eap>
                  <EnableQuarantineChecks>false</EnableQuarantineChecks>
                  <RequireCryptoBinding>false</RequireCryptoBinding>
                  <PeapExtensions>
                    <PerformServerValidation xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV2">false</PerformServerValidation>
                    <AcceptServerName xmlns="http://www.microsoft.com/provisioning/MsPeapConnectionPropertiesV2">false</AcceptServerName>
                  </PeapExtensions>
                </EapType>
              </Eap>
            </Config>
          </EapHostConfig>
        </EAPConfig>
      </OneX>
    </security>
  </MSM>
</LANProfile>
"@
function Invoke-Netsh([string]$what) {
  $out = cmd /c "netsh $what" 2>&1
  $out | ForEach-Object { "  netsh: $_" }
  if ($LASTEXITCODE -ne 0 -or ($out -match 'Error|corrupt|fail')) { throw "netsh $($what.Split(' ')[0..2] -join ' ') failed" }
}
$pf = Join-Path $env:TEMP "lanprofile-$([guid]::NewGuid()).xml"
$f  = Join-Path $env:TEMP "eapuser-$([guid]::NewGuid()).xml"
Set-Content -Path $pf -Value $profileXml -Encoding UTF8
Set-Content -Path $f -Value $xml -Encoding UTF8
try {
  cmd /c "netsh lan delete profile interface=""$Interface""" 2>&1 | ForEach-Object { "  netsh: $_" }
  Invoke-Netsh "lan add profile filename=""$pf"" interface=""$Interface"""
  Invoke-Netsh "lan set eapuserdata filename=""$f"" allusers=yes interface=""$Interface"""
} catch { "FAILED: $_"; return } finally { Remove-Item $pf, $f -Force -ErrorAction SilentlyContinue }
Disable-NetAdapter -Name $Interface -Confirm:$false; Start-Sleep 3; Enable-NetAdapter -Name $Interface -Confirm:$false
"OK: new 802.1X profile and credentials for $User on $Interface; adapter reset."
```

Save it as `Set-8021xUser.ps1` on the endpoint, and run it from an administrator PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force
.\Set-8021xUser.ps1 -User labtest -Password '<PASSWORD>' -Interface Ethernet0
```

The last line starts with `OK:` when the profile and credentials are in place. The script
ran on the test endpoint above for one accepted and two rejected users; on that build
Windows still asked once to trust the server's certificate. The profile XML was not checked
against Microsoft documentation, and the script was not run on other Windows builds or with
a switch as the authenticator.

## Security and Best Practices

- Run the attack tests only on the lab segments, with `attacker-201`, never on a production network.
- Keep a console connection while you test port guards, because a guard can disable the port you are managing through.
- Generate fresh RADIUS secrets for each run and delete them in the cleanup step.
- Record the model and FortiSwitchOS version with every result, because behavior and support differ by model.
- Treat a negative test that fails to block as a finding, not a lab error.

## References and Knowledge Checks

**References:**

- [Chapter 01](01-fortiswitch-feature-version-and-srg-map.md) and [Chapter 02](02-fortiswitch-and-cisco-catalyst-switch-stig-crosswalk.md) for the rows these labs prove.
- [Chapter 999](999-shared-lab-infrastructure.md) for the lab network, hosts, and baseline.
- Layer 2 Switch SRG (DISA, V3R4 as compared with a third-party mirror; confirm against DISA's own file).
- FortiSwitchOS 7.6.7 CLI Reference and Administration Guide (Fortinet Document Library).
- [Volume CLXXII, Chapter 03](../../volume-172-disa-srgs-and-stigs/chapters/03-the-srg-catalog-how-stigs-are-built-and-what-to-do-without-one.md) for assessing a product that has no STIG.

**Knowledge checks:**

1. Why does an 802.1X lab need both a positive and a negative test?
2. What is the difference between root guard and BPDU guard, and which port does each belong on?
3. Why can dynamic ARP inspection be enabled only where DHCP snooping is on?
4. What does a double-tagged frame test show about a native VLAN?
5. Which Layer 2 Switch requirements can FortiSwitch not meet, and what is the compensating control for each?

## Hands-On Lab

**Shared prerequisites.** The infrastructure from Chapter 999 (Labs 999.1 to 999.6), the `baseline-201` snapshot, and a console connection to each switch. Test tools on `attacker-201`: a packet generator (`hping3` or `mausezahn`), a bridge tool that can send spanning tree BPDUs, and `tcpdump`. Port names are those you recorded in your lab notes. **Cost:** none beyond the Chapter 999 lab.

![Shared lab network from Chapter 999. Two FortiSwitches, sw-648f-1 and sw-2048f-1, are joined by routed link L5 and each has an 802.1Q trunk to a hypervisor that hosts the gateway, service hosts, certificate authority, DHCP server, administrator workstation, and two routing peers. Routed links L1 to L4 join each switch to each peer, an out-of-band management network joins the switch management ports to the gateway, and test endpoints connect directly to the switches.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-999-shared-lab-topology.svg)

### Lab 4.1 — Authenticate every endpoint (802.1X and MAC authentication bypass)

**Goal.** Show that a host port admits an endpoint only after 802.1X, or MAC authentication bypass for a device that cannot run a supplicant, succeeds against RADIUS.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000148-L2S-000015` | I | Identify and authenticate every endpoint before it connects | Same requirement | FortiOS 7.6.7 CLI Reference p1269; FortiOS 7.6.7 CLI Reference p1317 |

**Uses.** `sw-648f-1`, `radius-201a` and `radius-201b` (P1, P2), segments 5 (802.1X) and 6 (MAB), a laptop with a supplicant on `<PORT_EP1>` and a MAB device on `<PORT_EP2>`. Workbook prerequisites: P1, P2 (P1 Reachable RADIUS or TACACS+ servers; P2 User group that lists the authentication servers).

802.1X and MAB run on the switch port the endpoint is plugged into, so pick `<PORT_EP1>` and `<PORT_EP2>` to match how each endpoint connects. A laptop with a copper (RJ-45) adapter needs an RJ-45 port, as on `sw-648f-1`, or a 1000BASE-T SFP in an SFP port. The FS-2048F has no RJ-45 ports (its ports are SFP28), so a copper endpoint cannot plug into `sw-2048f-1` directly; check the data sheet before you rely on a copper SFP there. Do not pick a port that carries other traffic, such as a trunk to a hypervisor: the 802.1X setting cuts that traffic off until the return to baseline.

**Configure.**

1. Give the access switch its path to RADIUS. The switch that holds `<PORT_EP1>` sends the RADIUS requests itself, so it needs everything Lab 999.4 step 1 sets up: an address in the management VLAN that `clients.conf` accepts (Lab 999.3), a route to segment 2, the `radius-201` entry with `secret` and `secondary-secret`, and the group `lab-radius` with the member `radius-201`. Check it before you go on:

   ```text
   execute ping 10.200.0.42
   diagnose test authserver radius radius-201 pap labtest <PASSWORD>
   ```

   The test prints that `labtest` succeeded against the primary server. If it prints `failed`, the shared secret on the switch and in `clients.conf` differ: in Lab 202 it failed until they matched. It takes the password on the command line, so the value shows in the terminal; treat it as seen (Lab 999.6 step 1).

2. Put the supplicant port in the user VLAN and turn on 802.1X. `security-groups` is set on the port, after `config port-security` ends, not inside it:

   ```text
   config switch interface
       edit <PORT_EP1>
           set native-vlan 5
           set allowed-vlans 5
           set untagged-vlans 5
           config port-security
               set port-security-mode 802.1X
           end
           set security-groups lab-radius
       next
   end
   show full-configuration switch interface <PORT_EP1>
   ```

   `show full-configuration` lists `security-groups "lab-radius"` and, under `config port-security`, `port-security-mode 802.1X` with `mac-auth-bypass disable`, `guest-vlan disable`, and `auth-fail-vlan disable`, so an endpoint that does not authenticate gets nothing. `diagnose switch 802-1x status <PORT_EP1>` then shows `Mode: port-based` and `Port State: unauthorized`. Lab 202 proved the configuration and this state; it did not complete an authentication to `authorized`, so steps 3 to 5 are as designed, not yet run end to end.

3. Set up the MAB port the same way on `<PORT_EP2>`, in VLAN 6, with the MAC-based mode and MAC authentication bypass:

   ```text
   config switch interface
       edit <PORT_EP2>
           set native-vlan 6
           set allowed-vlans 6
           set untagged-vlans 6
           config port-security
               set port-security-mode 802.1X-mac-based
               set mac-auth-bypass enable
           end
           set security-groups lab-radius
       next
   end
   ```

4. In `radius-201a` and `radius-201b`, add the supplicant user and, for the MAB device, a user whose name and password are the device MAC address. The labs use `labtest` as the supplicant user. Without a VLAN attribute from RADIUS, the port keeps its native VLAN.

5. Turn on the supplicant on the laptop. On Windows, as administrator:

   ```powershell
   Set-Service dot3svc -StartupType Automatic
   Start-Service dot3svc
   ```

   Lab 202 did not record these Windows steps. The Wired AutoConfig service (`dot3svc`) has to run, or the adapter has no **Authentication** tab and sends no EAP. On that tab, turn on 802.1X with PEAP and EAP-MSCHAPv2, without the Windows sign-in credentials, and give `labtest` as the user. FreeRADIUS as installed by Lab 999.2 answers EAP with the default self-signed certificate of the Ubuntu `ssl-cert` package, so clear the option to verify the server's identity with its certificate. That is for the lab only: in production the supplicant validates a server certificate from a trusted CA ([Lab 7.2](07-aaa-services-srg-requirement-labs.md#lab-72--8021x-on-the-authentication-server-unique-identification-authentication-and-eap-type)). Disable and enable the adapter to start authentication.

   **What Windows 11 shows.** The screenshots below come from a Windows 11 virtual machine that authenticated with PEAP and EAP-MSCHAPv2 to FreeRADIUS, through `hostapd` as the wired authenticator in place of the switch, on 2026-12-09. Two settings on the **Authentication** tab matter. Under **Additional Settings**, choose **User authentication** and save the user's credentials: without them Windows sends the computer's identity (`host/<computer name>`), which RADIUS does not know. And with **Verify the server's identity** cleared, Windows still asks the user once to trust the server's certificate (**Continue connecting?**). The exchange waits until the user clicks **Connect**, and the authenticator meanwhile times out and starts again, so an unattended endpoint never finishes. In production the supplicant validates a server certificate from a trusted CA and shows no such prompt.

   ![Windows network connections window with two adapters. Ethernet0, the 802.1X adapter, shows the status Attempting to authenticate and No network access; Ethernet1 has internet access. A notification for Ethernet reads Action needed, You'll need to sign in or take other action to get full network access, with Sign in and Not now buttons.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-1-action-needed.png)

   ![Windows Settings, Network and internet, Ethernet page. The details belong to the management adapter (IPv4 address 192.168.32.127, gateway 192.168.32.2). Below them the 802.1X network shows Identifying, Connecting, action needed, with a Sign in button.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-2-identifying.png)

   ![Windows network prompt for Unidentified network, Connecting, action needed, asking Continue connecting? If you expect to find Unidentified network in this location, go ahead and connect. A Show certificate details link sits above Connect and Don't connect buttons.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-3-continue-connecting.png)

   ![Windows network prompt for Unidentified network, Connecting, action needed, with a progress bar and the text Verifying your credentials, and a Cancel button.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-4-verifying.png)

   ![The Continue connecting? prompt again, now under the status No internet, action needed, after the authenticator restarted the exchange.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-5-continue-connecting-again.png)

   ![The Verifying your credentials prompt again, under the status No internet, action needed.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-6-verifying-again.png)

   ![Windows network list entry for Unidentified network with the status No internet, signed in. The network is unidentified and has no internet because the test segment had no DHCP server or gateway; signed in means 802.1X succeeded.](../../../diagrams/volume-201-fortiswitch-stig-and-srg-mapping/chapter-04-windows-8021x-7-signed-in.png)

**Positive test.** Connect the laptop. `diagnose switch 802-1x status` lists the port as authorized, the laptop gets a DHCP address in VLAN 5, and the FreeRADIUS log shows an Access-Accept. Connect the MAB device: it is authorized on its MAC address and lands in VLAN 6.

**Negative test.** Connect a host that has no supplicant and whose MAC address is not in RADIUS. The port stays unauthorized, no DHCP address is issued, and the switch logs the failure. Repeat with a wrong password.

**Evidence.** `show full-configuration switch interface <PORT_EP1>`, the `802-1x status` output before and after, and the FreeRADIUS Access-Accept and Access-Reject lines.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.2 — Managed-mode network access control, quarantine, and security attributes

**Goal.** Show that a FortiGate managing the switch over FortiLink authenticates endpoints, attaches security attributes to them, and isolates an endpoint into a quarantine or LAN segment.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000343-L2S-000016` | II | The layer 2 switch must authenticate all network-connected endpoint devices before establishing any connection. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1269; FortiSwitch 7.6.7 Feature Matrix p1 |
| `SRG-NET-000057-L2S-000005` | II | The layer 2 switch must dynamically associate security attributes with organization-defined subjects in accordance with organization-defined security policies as information is created and combined. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1226; FortiOS 7.6.7 CLI Reference p1234 |
| `SRG-NET-000520-L2S-000105` | II | The layer 2 switch must dynamically associate security attributes with organization-defined objects in accordance with organization-defined security policies as information is created and combined. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1226; FortiOS 7.6.7 CLI Reference p2149 |
| `SRG-NET-000715-L2S-000120` | II | The layer 2 switch must implement physically or logically separate subnetworks to isolate organization-defined critical system components and functions. | feature row (no Cisco rule) | FortiOS 7.6.7 CLI Reference p1234; FortiOS 7.6.7 CLI Reference p1335 |

**Uses.** `fgt-201` (P7) on segment 15, `sw-648f-1` in FortiLink managed mode, `radius-201a`, and a test endpoint. This lab changes the switch from standalone to managed mode, so run it last and restore the standalone baseline afterward.

Managed-mode commands run on the FortiGate, not on the switch. The workbook rows for these requirements are feature rows, so the steps below apply the FortiGate objects they name. Features that need FortiClient EMS, FortiVoice, or an IoT/OT feed are tested only if you have that product; otherwise record the row as covered by procedure.

**Configure.**

1. Authorize the switch under `fgt-201` and set the port access mode for NAC.

   ```text
   FortiGate: config switch-controller managed-switch
   edit <SWITCH_SN>
       config ports
           edit <PORT_EP1>
               set access-mode nac
       end
   ```

2. Enable host quarantine.

   ```text
   FortiGate: config switch-controller quarantine
   set quarantine enable
   config targets
       edit <MAC>
   end
   ```

3. Turn on VLAN isolation inside a segment.

   ```text
   FortiGate: config system interface
   edit <VLAN_INTERFACE>
       set switch-controller-access-vlan enable
   end
   ```

4. Bind an endpoint tag or vulnerability category to a NAC policy.

   ```text
   FortiGate: config user nac-policy
   edit <POLICY>
       set category ems-tag
       set ems-tag <TAG>
   end
   ```

**Positive test.** Plug in an endpoint that matches the NAC policy. It lands in the policy's VLAN. Add its MAC address to quarantine: it moves to the quarantine VLAN and loses access to segment 2.

**Negative test.** Plug in an endpoint that matches no policy and is not authenticated. It stays in the default (no-access) state. Try to reach another host in the same isolated VLAN: the traffic is dropped.

**Evidence.** The FortiGate NAC policy, the managed-switch port settings, the quarantine list, and the endpoint's VLAN before and after.

**Return to baseline.** Release the quarantine, return the switch to standalone mode, and restore the baseline.

### Lab 4.3 — Spanning tree protections: root guard, BPDU guard, loop guard, and rapid convergence

**Goal.** Show that spanning tree cannot be taken over from an access port or an unexpected uplink, and that loops and one-way blocking ports are contained.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-L2S-000021` | III | Enable Root Guard on ports facing access switches | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p127 |
| `SRG-NET-000362-L2S-000022` | II | Enable BPDU Guard on user-facing and untrusted ports | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p127 |
| `SRG-NET-000362-L2S-000023` | II | Enable STP Loop Guard | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p126; FortiSwitchOS 7.6.7 CLI Reference p127 |
| `SRG-NET-000512-L2S-000003` | II | Run Rapid STP where VLANs span switches with redundant links | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p115; FortiSwitchOS 7.6.7 CLI Reference p126 |

**Uses.** `sw-648f-1` and `sw-2048f-1` joined by a trunk, plus `attacker-201` on `<PORT_EP1>` with a bridge tool that can send BPDUs (for example a Linux bridge with a low priority).

**Configure.**

1. Enable spanning tree and the MSTP instance so every port converges rapidly.

   ```text
   config switch stp settings
       set status enable
   end
   config switch interface
       edit <PORT_EP1>
           set stp-state enabled
           set rpvst-port enabled
   end
   ```

2. Enable root guard on the port toward an access switch.

   ```text
   config switch interface
       edit <PORT_TRUNK>
           set stp-root-guard enabled
   end
   ```

3. Enable BPDU guard on the host port.

   ```text
   config switch interface
       edit <PORT_EP1>
           set stp-bpdu-guard enabled
   end
   ```

4. Enable loop protection and loop guard on the trunk ports.

   ```text
   config switch interface
       edit <PORT_EP1>
           set stp-loop-protection enabled
           set loop-guard enabled
   end
   ```

**Positive test.** Check that `sw-2048f-1` is the root bridge (`get switch stp instance`). Pull the L5 trunk and replace it: the topology re-converges in seconds.

**Negative test.** From `attacker-201`, send a BPDU with a better bridge priority into the host port: the port is disabled by BPDU guard and a log line is written. Send the superior BPDU into the root-guard port: the port goes to the root-inconsistent state and the root does not change. Remove the BPDU guard and repeat to show the root changing.

**Evidence.** `get switch stp instance` before and after each attack, the port state, and the syslog lines for the guard events.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.4 — Flood control: storm control, unknown unicast, multicast snooping, and QoS

**Goal.** Show that broadcast, unknown unicast, and multicast floods are limited at the host port, that multicast is not flooded to every port, and that excess bandwidth cannot starve other traffic.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000512-L2S-000001` | III | Configure storm control on all host-facing ports | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p115; FortiSwitchOS 7.6.7 CLI Reference p158 |
| `SRG-NET-000362-L2S-000024` | II | Enable Unknown Unicast Flood Blocking on host ports | Partial | FortiSwitchOS 7.6.7 CLI Reference p158 |
| `SRG-NET-000512-L2S-000002` | III | Enable IGMP or MLD snooping on all VLANs | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p115; FortiSwitchOS 7.6.7 CLI Reference p185 |
| `SRG-NET-000193-L2S-000020` | II | Manage excess bandwidth to limit flooding denial-of-service attacks | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p105; FortiSwitchOS 7.6.7 CLI Reference p108 |

**Uses.** `sw-648f-1`, `attacker-201` with a traffic generator (for example `hping3` or `mausezahn`) on `<PORT_EP1>`, a receiver on `<PORT_EP2>`, and `flow-201` to read counters. Rates are in packets per second on FortiSwitchOS. Workbook prerequisites: P9, P13 (P9 A switch model series that supports the feature; P13 The user).

**Configure.**

1. Set storm control on the host port.

   ```text
   config switch physical-port
       edit <PORT_EP1>
           set storm-control-mode override
           config storm-control
               set broadcast enable
               set unknown-unicast enable
               set rate 1000
           end
   end
   ```

2. Limit unknown unicast on the host port. The setting only partly matches the Cisco unknown-unicast flood block, because it limits the rate and does not block the traffic.

   ```text
   config switch physical-port
       edit <PORT_EP1>
           set storm-control-mode override
           config storm-control
               set unknown-unicast enable
               set broadcast disable
               set unknown-multicast disable
               set rate 0
           end
   end
   ```

3. Enable IGMP and MLD snooping on the user VLAN.

   ```text
   config switch vlan
       edit <VLAN>
           set igmp-snooping enable
           set mld-snooping enable
   end
   ```

4. Apply an egress QoS policy with weighted queues on the uplink.

   ```text
   config switch qos qos-policy
       edit <POLICY>
           set schedule weighted
   end
   config switch interface
       edit <PORT_TRUNK>
           set qos-policy <POLICY>
   end
   ```

**Positive test.** Send a modest broadcast rate: it passes. Join a multicast group from `<PORT_EP2>`: `get switch igmp-snooping group` shows the group on that port only. Run bulk traffic and voice-class traffic together: the weighted queues keep the voice class moving.

**Negative test.** Send a broadcast flood well above the threshold from `attacker-201`: the receiver sees the rate capped at the configured level and the storm-control counter increases. Send unknown-unicast frames above the limit: they are dropped. Disable storm control and repeat to show the receiver overwhelmed.

**Evidence.** The storm-control configuration, the receiver's measured rate with and without the control, and the port counters.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.5 — DHCP snooping, dynamic ARP inspection, and IP source guard

**Goal.** Show that only the trusted port can serve DHCP, that forged ARP replies are dropped, and that a host cannot source traffic from an address it was not given.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000362-L2S-000025` | II | Enable DHCP snooping on all user VLANs | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p184; FortiSwitchOS 7.6.7 CLI Reference p185 |
| `SRG-NET-000362-L2S-000027` | II | Enable Dynamic ARP Inspection on all user VLANs | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p185; FortiSwitchOS 7.6.7 CLI Reference p185, 126 |
| `SRG-NET-000362-L2S-000026` | II | Enable IP Source Guard on user-facing and untrusted ports | Same requirement | FortiSwitch-7.6.0-Feature-Matrix.pdf p5; FortiSwitchOS 7.6.7 CLI Reference p115 |

**Uses.** `sw-2048f-1` for dynamic ARP inspection (the FS-648F-FPOE does not support it; check the Model Support sheet before you pick a switch for IP source guard), `dhcp-201` as the trusted server, `static-1` and `static-2` on segment 7 (P14), and `attacker-201` as a rogue DHCP server and ARP spoofer. Workbook prerequisites: P9, P12, P13, P14 (P9 A switch model series that supports the feature; P12 DHCP snooping enabled on the VLAN; P13 The user; P14 IP-to-MAC binding entries for statically addressed hosts).

**Configure.**

1. Enable DHCP snooping on the user VLAN and trust the uplink toward `dhcp-201` (P12).

   ```text
   config switch vlan
       edit <VLAN>
           set dhcp-snooping enable
   end
   config switch interface
       edit <PORT_TRUNK>
           set dhcp-snooping trusted
   end
   ```

2. Enable dynamic ARP inspection on the VLAN and trust the uplink.

   ```text
   config switch vlan
       edit <VLAN>
           set arp-inspection enable
   end
   config switch interface
       edit <PORT_TRUNK>
           set arp-inspection-trust trusted
   end
   ```

3. Enable IP source guard on the host port and add the binding for `static-1` (P14).

   ```text
   config switch interface
       edit <PORT_EP1>
           set ip-source-guard enable
   end
   ```

**Positive test.** A normal host receives a lease from `dhcp-201`, and `get switch dhcp-snooping` shows the binding. `static-1` pings `10.200.0.129` with its bound address and MAC.

**Negative test.** Start a rogue DHCP server on `attacker-201`: its offers are dropped on the untrusted port and no client receives them. Send a forged ARP reply claiming the gateway's address: the frame is dropped and a log line is written. Change `static-1`'s address to one with no binding: its traffic is dropped.

**Evidence.** The snooping binding table, the ARP-inspection and source-guard counters, and the capture on the victim host showing no forged traffic.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.6 — VLAN hygiene: access ports, native VLANs, trunk pruning, unused ports, and management VLAN

**Goal.** Show that host ports carry one untagged user VLAN, trunks are static with a dedicated native VLAN and a pruned VLAN list, unused ports are parked, and management is on its own VLAN.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000512-L2S-000011` | II | Configure user-facing and untrusted ports as access ports | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000008` | II | Keep the default VLAN off host-facing ports | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000013` | III | Assign no access ports to the native VLAN | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000012` | II | Use a native VLAN other than the default VLAN on 802.1Q trunks | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000009` | II | Prune the default VLAN from trunks that do not need it | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p115; FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000005` | II | Enable all trunk links statically | Same requirement | FortiSwitchOS 7.6.7 CLI Reference p126, 179; FortiSwitchOS 7.6.7 CLI Reference p180 |
| `SRG-NET-000512-L2S-000007` | II | Put disabled ports in an unused VLAN | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p126 |
| `SRG-NET-000512-L2S-000010` | II | Keep management traffic off the default VLAN | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p242 |

**Uses.** Both switches with the VLANs and trunk from Lab 999.3, `attacker-201` sending tagged frames, and `admin-201`. Workbook prerequisites: P10, P13 (P10 A management interface with an address: the management port or a management SVI on a dedicated VLAN; P13 The user).

**Configure.**

1. Make the host port an access port: native VLAN 5 and discard tagged frames.

   ```text
   config switch interface
       edit <PORT_EP1>
           set native-vlan 5
           set discard-mode all-tagged
   end
   ```

2. Set the trunk's native VLAN to 99 and list only the VLANs it needs, which prunes VLAN 1.

   ```text
   config switch interface
       edit <PORT_TRUNK>
           set native-vlan 99
           set allowed-vlans <VLANS>
   end
   ```

3. Make the trunk static and statically enabled.

   ```text
   config switch trunk
       edit <TRUNK>
           set mode static
   end
   ```

4. Park the unused port in VLAN 60 and shut it down.

   ```text
   config switch interface
       edit <PORT_UNUSED>
           set native-vlan 60
   end
   config switch physical-port
       edit <PORT_UNUSED>
           set status down
   end
   ```

5. Put the management SVI on VLAN 4.

   ```text
   config system interface
       edit mgmt-svi
           set vlanid 4
           set ip 10.200.0.91 <MASK>
           set allowaccess https ssh
   end
   ```

**Positive test.** `get switch interface` shows host ports untagged in VLAN 5, trunks tagged only for VLANs 2, 3, 4, 5, 6, 7, and 8 with native 99, and unused ports down in VLAN 60. `diagnose switch physical-ports summary` shows the status, native VLAN, and speed of each port, so unused ports show `down` in VLAN 60 (**FIPS-CC:** the build has no `get switch interface status`). SSH to `10.200.0.91` works from `admin-201`.

**Negative test.** From `attacker-201`, send a frame tagged with VLAN 4 into the host port: it is discarded. Send a double-tagged frame (outer 99, inner 4): it does not reach segment 4. Plug a host into an unused port: the link stays down.

**Evidence.** The port configuration, the capture on the VLAN 4 host showing no tagged-frame leak, and the unused-port status.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.7 — Fail secure, alternate paths, non-essential capabilities, and secure settings

**Goal.** Show that the switch fails to a defined state, keeps working over a surviving link, runs only the services it needs, and authenticates its neighbors where the requirement asks.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000235-L2S-000031` | II | The layer 2 switch must be configured to fail securely in the event of an operational failure. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p127; FortiSwitchOS-7.6.7-Administration_Guide—Standalone_Mode.pdf p62 |
| `SRG-NET-000760-L2S-000160` | II | The layer 2 switch must establish organization-defined alternate communications paths for system operations organizational command and control. | feature row (no Cisco rule) | FortiSwitchOS 7.6.7 CLI Reference p115; FortiSwitchOS 7.6.7 CLI Reference p123 |
| `SRG-NET-000131-L2S-000014` | II | The layer 2 switch must be configured to disable non-essential capabilities. | feature row (no Cisco rule) | FortiSwitch 7.6.7 Feature Matrix p10; FortiSwitch 7.6.7 Feature Matrix p2 |
| `SRG-NET-000512-L2S-000100` | II | The layer 2 switch must be configured in accordance with the security configuration settings based on DoD security configuration or implementation guidance, including STIGs, NSA configuration guides, CTOs, and DTMs. | feature row (no Cisco rule) | FortiSwitch 7.6.7 Feature Matrix p1; FortiSwitchOS 7.6.7 Administration Guide p53 |
| `SRG-NET-000325-L2S-000041` | II | The layer 2 switch must uniquely identify and authenticate source by organization, system, application, and/or individual for information transfer. | feature row (no Cisco rule) | FortiSwitch 7.6.7 Feature Matrix p2; FortiSwitchOS 7.6.7 CLI Reference p145 |

**Uses.** `sw-648f-1` and `sw-2048f-1` joined by two links for a link aggregation group (LAG), `radius-201a`, and a console cable. The MACsec part needs two ports that support it; check the Feature Matrix.

The row for the DoD security configuration settings (`SRG-NET-000512-L2S-000100`) is satisfied by the whole set of settings this volume proves; this lab records the configuration baseline and the checks that tie to it.

**Configure.**

1. Keep a second firmware image and fall back to a guest VLAN when RADIUS is down.

   ```text
   config system global
       set image-rotation enable
   end
   ```

2. Build a LAG between the switches with a minimum bundle size.

   ```text
   config switch trunk
       edit <TRUNK>
           set mode lacp-active
           set members <PORTS>
   end
   ```

3. Limit management services to what the lab needs and disable LLDP on ports that do not use it.

   ```text
   Disable all unused services, ports, and protocols. config system interface
   edit <MGMT, VLAN>
       set allowaccess https ssh
   end
   ```

4. Record the settings baseline: enable IP conflict detection and save `show full-configuration` as the baseline file.

   ```text
   config system global
       set detect-ip-conflict enable
   end
   ```

5. Protect the inter-switch link with MACsec using a pre-shared key, if the ports support it.

   ```text
   config switch macsec profile
       edit <PROFILE>
           set macsec-mode static-cak
           set cipher_suite GCM-AES-256
           config mka-psk
               edit <KEY>
                   set mka-cak <CAK>
                   set mka-ckn <CKN>
           end
   end
   config switch physical-port
       edit <PORT_EP1>
           set security-mode macsec
           set macsec-profile <PROFILE>
   end
   ```

**Positive test.** Pull one LAG member: traffic continues over the other and `get switch trunk` shows the member down. Stop both RADIUS servers: a new endpoint on the 802.1X port lands in the fail-open VLAN. Scan the management address from `admin-201`: only SSH answers.

**Negative test.** Pull the second LAG member so the bundle drops below the minimum: the LAG goes down instead of passing traffic on a degraded bundle. Enable a service you disabled (for example Telnet), confirm the scan shows it, then disable it again. Change the MACsec key on one end: the link does not pass traffic.

**Evidence.** `get system status` (shows both firmware images), the LAG state before and after each pull, the port-scan output, and the MACsec status.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.8 — Session capture and real-time viewing with port mirroring (SPAN)

**Goal.** Show that an authorized administrator can select one user's session, capture it, and watch it in real time from a separate monitoring component.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000331-L2S-000001` | II | Let authorized users select a user session to capture | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p148 |
| `SRG-NET-000332-L2S-000002` | II | Let authorized users view a user session in real time from a separate component | Equivalent setting | FortiSwitchOS 7.6.7 CLI Reference p148 |

**Uses.** `sw-648f-1`, `admin-201` as the capture host on `<PORT_MON>`, an endpoint on `<PORT_EP1>` that generates traffic, and `nms-201` for the real-time view.

Both requirements come from the Cisco rules `CISC-L2-000060` and `CISC-L2-000070`. Their SRG IDs are not in Layer 2 Switch SRG V3R4, so the lab proves the function the rules describe and records that mapping caveat.

**Configure.**

1. Mirror the user's port to the monitoring port. Use ingress and egress so the capture holds both directions.

   ```text
   config switch mirror
       edit mirror-201
           set mode SPAN
           set dst <PORT_MON>
           set src-ingress <PORT_EP1>
           set src-egress <PORT_EP1>
           set status active
   end
   ```

2. Limit who can change the mirror session: create an access profile with `set netgrp read-write` and `set mntgrp none` (read which group covers `config switch mirror` in the CLI Reference and record it), assign it to a `capture-admin` account, and confirm that the read-only audit account cannot edit the session.

3. On `admin-201`, start the capture: `sudo tcpdump -i <NIC_MON> -w evidence/capture.pcap`. For the real-time view, open the same interface in Wireshark on `nms-201` or stream it with `ssh admin-201 'tcpdump -U -i <NIC_MON> -w -' | wireshark -k -i -`.

**Positive test.** Ping and browse from the endpoint. `capture.pcap` holds both directions of the endpoint's traffic, and the stream on `nms-201` shows the packets while they are sent.

**Negative test.** Log in as the read-only audit account and try to create or change the mirror session: the switch refuses. Set `set status inactive` on the session and repeat the traffic: nothing reaches the monitoring port. Send traffic from a different endpoint on the same switch: it is not in the capture.

**Evidence.** The `config switch mirror` entry, the refused-change log line for the read-only account, `capture.pcap`, and a screenshot of the live view.

**Return to baseline.** Restore the `baseline-201` snapshots and configuration (Lab 999.6).

### Lab 4.9 — Gaps: VTP and UDLD

**Goal.** Confirm that FortiSwitchOS has no VTP and no UDLD, apply the nearest compensating control, and record the disposition.

| SRG ID | CAT | Requirement | Alignment in Chapter 02 or 03 | Workbook reference |
| --- | --- | --- | --- | --- |
| `SRG-NET-000168-L2S-000019` | II | Authenticate VTP messages with the strongest available hash | Not applicable | FortiSwitchOS 7.6.7 CLI Reference p115 |
| `SRG-NET-000512-L2S-000004` | II | Enable UDLD to protect against one-way links | Not supported | FortiSwitchOS 7.6.7 CLI Reference p127 |

**Uses.** `sw-648f-1` and `sw-2048f-1` on the L5 trunk.

**Configure.**

1. Confirm there is no VTP or UDLD setting. In the CLI, type `config switch global` and then `set ?`, and `config switch interface`, `edit <PORT>`, `set ?`, and search the output for `vtp` and `udld`. Compare with the 7.6.7 CLI Reference. Keep the output.

   ```text
   config switch global
       set ?
   end
   config switch interface
       edit <PORT_EP1>
           set ?
       end
   ```

   **FIPS-CC:** type each `?` by hand. The CLI answers `?` the moment it is typed, before Enter, and a pasted `?` may show no list.

2. Keep VTP frames from being flooded between ports (the only VTP-related setting).

   ```text
   config switch global
       set flood-vtp disable
   end
   ```

3. Use STP loop protection as the compensating control for a one-way link on a blocking port.

   ```text
   config switch interface
       edit <PORT_EP1>
           set stp-loop-protection enabled
   end
   ```

**Positive test.** `get switch global` shows `flood-vtp disable`. After you break one direction of a fiber link (pull one strand), STP loop protection keeps the blocking port blocking.

**Negative test.** Without loop protection, break one direction of the link and observe the port move to forwarding and a loop forming. With it enabled, the loop does not form. A UDLD frame from a Cisco device is not processed by the switch; note this as the residual gap.

**Evidence.** The CLI help output proving the settings are absent, the configuration, and the one-way-link test result.

**Return to baseline.** Restore the baseline.

## Lab Verification

Complete this sign-off once Labs 4.1 to 4.9 have been run end to end, including each negative test. Until then, the labs are unverified, and the commands in this chapter come from the workbook's CLI-checked syntax and have not been run in this lab.

- **Lab verified by:** *pending*
- **Date:** *pending*

<!-- checklist-items: written by make-stig-doc.py from the benchmark of this chapter; a new run replaces this section -->

## Checklist Items

Each requirement of this chapter as an item of the benchmark *EIE FortiSwitch L2S Lab Benchmark* (Version: 1 Release: 1 Benchmark Date: 09 Dec 2026), laid out as STIG Viewer shows a STIG. These items come from a benchmark of the Enterprise Infrastructure Encyclopedia. They are not a STIG, and DISA has not reviewed them. The check text and the fix text of an item are the parts of its lab named below; the benchmark and the files `make-stig-doc.py` writes beside it hold them in full. The CCI definitions and their NIST SP 800-53 references are those of the CCI list of DISA.

### FSW-L2-000030 — SRG-NET-000148-L2S-000015

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000148-L2S-000015 |
| Rule ID | SV-FSW-NET-000148-L2S-000015r1 |
| STIG ID | FSW-L2-000030 |
| SRG ID | SRG-NET-000148-L2S-000015 |
| Severity | CAT I |
| Legacy IDs | SV-206647, V-206647 |
| Classification | Unclassified |

**Rule Title:** Identify and authenticate every endpoint before it connects

**Discussion:**

Controlling LAN access via 802.1x authentication can assist in preventing a malicious user from connecting an unauthorized PC to a switch port to inject or receive data from the network without detection.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.1](#lab-41--authenticate-every-endpoint-8021x-and-mac-authentication-bypass). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.1](#lab-41--authenticate-every-endpoint-8021x-and-mac-authentication-bypass).

**CCIs:**

**CCI-000778**: Uniquely identify organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 :: IA-3
- NIST SP 800-53A :: IA-3.1 (ii)
- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-L2-000100 — SRG-NET-000343-L2S-000016

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000343-L2S-000016 |
| Rule ID | SV-FSW-NET-000343-L2S-000016r1 |
| STIG ID | FSW-L2-000100 |
| SRG ID | SRG-NET-000343-L2S-000016 |
| Severity | CAT II |
| Legacy IDs | SV-206653, V-206653 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must authenticate all network-connected endpoint devices before establishing any connection.

**Discussion:**

Without authenticating devices, unidentified or unknown devices may be introduced, thereby facilitating malicious activity.

For distributed architectures (e.g., service-oriented architectures), the decisions regarding the validation of authentication claims may be made by services separate from the services acting on those decisions. In such situations, it is necessary to provide authentication decisions (as opposed to the actual authenticators) to the services that need to act on those decisions.

This requirement applies to applications that connect either locally, remotely, or through a network to an endpoint device (including, but not limited to, workstations, printers, servers (outside a datacenter), VoIP Phones, and VTC CODECs). Gateways and SOA applications are examples of where this requirement would apply.

Device authentication is a solution enabling an organization to manage devices. It is an additional layer of authentication ensuring only specific pre-authorized devices can access the system.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes).

**CCIs:**

**CCI-001958**: Authenticate organization-defined devices and/or types of devices before establishing a local, remote, and/or network connection.

- NIST SP 800-53 Revision 4 :: IA-3
- NIST SP 800-53 Revision 5 :: IA-3

### FSW-L2-000010 — SRG-NET-000057-L2S-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000057-L2S-000005 |
| Rule ID | SV-FSW-NET-000057-L2S-000005r1 |
| STIG ID | FSW-L2-000010 |
| SRG ID | SRG-NET-000057-L2S-000005 |
| Severity | CAT II |
| Legacy IDs | SV-278980, V-278980 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must dynamically associate security attributes with organization-defined subjects in accordance with organization-defined security policies as information is created and combined.

**Discussion:**

If the layer 2 switch does not dynamically reconfigure the data security attributes as data is created and combined, there is the possibility that the security attributes will not correctly reflect the data with which they are associated.

Security attributes are abstractions representing the basic properties or characteristics of an entity (e.g., subjects and objects) with respect to safeguarding information. These attributes are typically associated with internal data structures (e.g., data records, buffers, files) within the application and are used to enable the implementation of access control and flow control policies, reflect special dissemination, handling or distribution instructions, or support other aspects of the information security policy. Organizations define the security attributes of their data (e.g., classified, CUI). Examples of security labels for packets include traffic flow (e.g., source, destination, and protocol combination); traffic classification based on QoS markings for preferred treatment; and VLAN identification.

When data is created and/or combined, data security attributes defined by organizational policy must be dynamically created and/or updated to reflect the potential change in data sensitivity and characteristics. Dynamic association of security attributes is appropriate whenever the security characteristics of information changes over time. Security attributes may change, for example, due to information aggregation issues (i.e., the security characteristics of individual information elements are different from the combined elements), changes in individual access authorizations (i.e., privileges), and changes in the security category of information.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes).

**CCIs:**

**CCI-001424**: Dynamically associate security attributes with organization-defined subjects in accordance with organization-defined security policies as information is created and combined.

- NIST SP 800-53 :: AC-16 (1)
- NIST SP 800-53A :: AC-16 (1).1
- NIST SP 800-53 Revision 4 :: AC-16 (1)
- NIST SP 800-53 Revision 5 :: AC-16 (1)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000310 — SRG-NET-000520-L2S-000105

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000520-L2S-000105 |
| Rule ID | SV-FSW-NET-000520-L2S-000105r1 |
| STIG ID | FSW-L2-000310 |
| SRG ID | SRG-NET-000520-L2S-000105 |
| Severity | CAT II |
| Legacy IDs | SV-278987, V-278987 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must dynamically associate security attributes with organization-defined objects in accordance with organization-defined security policies as information is created and combined.

**Discussion:**

If the layer 2 switch does not dynamically reconfigure the data security attributes as data is created and combined, there is the possibility that the security attributes will not correctly reflect the data with which they are associated.

Security attributes are abstractions representing the basic properties or characteristics of an entity (e.g., subjects and objects) with respect to safeguarding information. These attributes are typically associated with internal data structures (e.g., data records, buffers, and files) within the application and are used to enable the implementation of access control and flow control policies, reflect special dissemination, handling or distribution instructions, or support other aspects of the information security policy. Organizations define the security attributes of their data (e.g., classified and CUI). Security labels for packets may include traffic flow information (e.g., source, destination, protocol combination); traffic classification based on QoS markings for preferred treatment; and VLAN identification.

When data is created and/or combined, data security attributes defined by organizational policy must be dynamically created and/or updated to reflect the potential change in data sensitivity and characteristics. Dynamic association of security attributes is appropriate whenever the security characteristics of information changes over time. Security attributes may change due to information aggregation issues (i.e., the security characteristics of individual information elements are different from the combined elements); changes in individual access authorizations (i.e., privileges); or changes in the security category of information.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes).

**CCIs:**

**CCI-002272**: Dynamically associate security attributes with organization-defined objects in accordance with organization-defined security policies as information is created and combined.

- NIST SP 800-53 Revision 4 :: AC-16 (1)
- NIST SP 800-53 Revision 5 :: AC-16 (1)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000320 — SRG-NET-000715-L2S-000120

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000715-L2S-000120 |
| Rule ID | SV-FSW-NET-000715-L2S-000120r1 |
| STIG ID | FSW-L2-000320 |
| SRG ID | SRG-NET-000715-L2S-000120 |
| Severity | CAT II |
| Legacy IDs | SV-263667, V-263667 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must implement physically or logically separate subnetworks to isolate organization-defined critical system components and functions.

**Discussion:**

Separating critical system components and functions from other noncritical system components and functions through separate subnetworks may be necessary to reduce susceptibility to a catastrophic or debilitating breach or compromise that results in system failure. For example, physically separating the command and control function from the in-flight entertainment function through separate subnetworks in a commercial aircraft provides an increased level of assurance in the trustworthiness of critical system functions.

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.2](#lab-42--managed-mode-network-access-control-quarantine-and-security-attributes).

**CCIs:**

**CCI-004891**: Implement physically or logically separate subnetworks to isolate organization-defined critical system components and functions.

- NIST SP 800-53 Revision 5 :: SC-7 (29)

### FSW-L2-000110 — SRG-NET-000362-L2S-000021

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000021 |
| Rule ID | SV-FSW-NET-000362-L2S-000021r1 |
| STIG ID | FSW-L2-000110 |
| SRG ID | SRG-NET-000362-L2S-000021 |
| Severity | CAT III |
| Legacy IDs | SV-206654, V-206654 |
| Classification | Unclassified |

**Rule Title:** Enable Root Guard on ports facing access switches

**Discussion:**

Spanning Tree Protocol (STP) does not provide any means for the network administrator to securely enforce the topology of the switched network. Any switch can be the root bridge in a network. However, a more optimal forwarding topology places the root bridge at a specific predetermined location. With the standard STP, any bridge in the network with a lower bridge ID takes the role of the root bridge. The administrator cannot enforce the position of the root bridge but can set the root bridge priority to 0 in an effort to secure the root bridge position.

The root guard feature provides a way to enforce the root bridge placement in the network. If the bridge receives superior STP Bridge Protocol Data Units (BPDUs) on a root guard-enabled port, root guard moves this port to a root-inconsistent STP state and no traffic can be forwarded across this port while it is in this state. To enforce the position of the root bridge it is imperative that root guard is enabled on all ports where the root bridge should never appear.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000120 — SRG-NET-000362-L2S-000022

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000022 |
| Rule ID | SV-FSW-NET-000362-L2S-000022r1 |
| STIG ID | FSW-L2-000120 |
| SRG ID | SRG-NET-000362-L2S-000022 |
| Severity | CAT II |
| Legacy IDs | SV-206655, V-206655 |
| Classification | Unclassified |

**Rule Title:** Enable BPDU Guard on user-facing and untrusted ports

**Discussion:**

If a rogue switch is introduced into the topology and transmits a Bridge Protocol Data Unit (BPDU) with a lower bridge priority than the existing root bridge, it will become the new root bridge and cause a topology change, rendering the network in a suboptimal state. The STP PortFast BPDU guard enhancement allows network designers to enforce the STP domain borders and keep the active topology predictable. The devices behind the ports that have STP PortFast enabled are not able to influence the STP topology. At the reception of BPDUs, the BPDU guard operation disables the port that has PortFast configured. The BPDU guard transitions the port into errdisable state and sends a log message.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000130 — SRG-NET-000362-L2S-000023

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000023 |
| Rule ID | SV-FSW-NET-000362-L2S-000023r1 |
| STIG ID | FSW-L2-000130 |
| SRG ID | SRG-NET-000362-L2S-000023 |
| Severity | CAT II |
| Legacy IDs | SV-206656, V-206656 |
| Classification | Unclassified |

**Rule Title:** Enable STP Loop Guard

**Discussion:**

The Spanning Tree Protocol (STP) loop guard feature provides additional protection against STP loops. An STP loop is created when an STP blocking port in a redundant topology erroneously transitions to the forwarding state. In its operation, STP relies on continuous reception and transmission of BPDUs based on the port role. The designated port transmits BPDUs, and the non-designated port receives BPDUs. When one of the ports in a physically redundant topology no longer receives BPDUs, the STP conceives that the topology is loop free. Eventually, the blocking port from the alternate or backup port becomes a designated port and moves to a forwarding state. This situation creates a loop. The loop guard feature makes additional checks. If BPDUs are not received on a non-designated port and loop guard is enabled, that port is moved into the STP loop-inconsistent blocking state.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000200 — SRG-NET-000512-L2S-000003

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000003 |
| Rule ID | SV-FSW-NET-000512-L2S-000003r1 |
| STIG ID | FSW-L2-000200 |
| SRG ID | SRG-NET-000512-L2S-000003 |
| Severity | CAT II |
| Legacy IDs | SV-206663, V-206663 |
| Classification | Unclassified |

**Rule Title:** Run Rapid STP where VLANs span switches with redundant links

**Discussion:**

Spanning Tree Protocol (STP) is implemented on bridges and switches to prevent layer 2 loops when a broadcast domain spans multiple bridges and switches and when redundant links are provisioned to provide high availability in case of link failures. Convergence time can be significantly reduced using Rapid STP (802.1w) instead of STP (802.1d), resulting in improved availability. Rapid STP should be deployed by implementing either Rapid Per-VLAN-Spanning-Tree (Rapid-PVST) or Multiple Spanning-Tree Protocol (MSTP), the latter scales much better when there are many VLANs.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.3](#lab-43--spanning-tree-protections-root-guard-bpdu-guard-loop-guard-and-rapid-convergence).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000180 — SRG-NET-000512-L2S-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000001 |
| Rule ID | SV-FSW-NET-000512-L2S-000001r1 |
| STIG ID | FSW-L2-000180 |
| SRG ID | SRG-NET-000512-L2S-000001 |
| Severity | CAT III |
| Legacy IDs | SV-206661, V-206661 |
| Classification | Unclassified |

**Rule Title:** Configure storm control on all host-facing ports

**Discussion:**

A traffic storm occurs when packets flood a LAN, creating excessive traffic and degrading network performance. Traffic storm control prevents network disruption by suppressing ingress traffic when the number of packets reaches a configured threshold levels. Traffic storm control monitors ingress traffic levels on a port and drops traffic when the number of packets reaches the configured threshold level during any one-second interval.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000140 — SRG-NET-000362-L2S-000024

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000024 |
| Rule ID | SV-FSW-NET-000362-L2S-000024r1 |
| STIG ID | FSW-L2-000140 |
| SRG ID | SRG-NET-000362-L2S-000024 |
| Severity | CAT II |
| Legacy IDs | SV-206657, V-206657 |
| Classification | Unclassified |

**Rule Title:** Enable Unknown Unicast Flood Blocking on host ports

**Discussion:**

Access layer switches use the Content Addressable Memory (CAM) table to direct traffic to specific ports based on the VLAN number and the destination MAC address of the frame. When a router has an Address Resolution Protocol (ARP) entry for a destination host and forwards it to the access layer switch and there is no entry corresponding to the frame's destination MAC address in the incoming VLAN, the frame will be sent to all forwarding ports within the respective VLAN, which causes flooding. Large amounts of flooded traffic can saturate low-bandwidth links, causing network performance issues or complete connectivity outage to the connected devices. Unknown unicast flooding has been a nagging problem in networks that have asymmetric routing and default timers. To mitigate the risk of a connectivity outage, the Unknown Unicast Flood Blocking (UUFB) feature must be implemented on all access layer switches. The UUFB feature will block unknown unicast traffic flooding and only permit egress traffic with MAC addresses that are known to exit on the port.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000190 — SRG-NET-000512-L2S-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000002 |
| Rule ID | SV-FSW-NET-000512-L2S-000002r1 |
| STIG ID | FSW-L2-000190 |
| SRG ID | SRG-NET-000512-L2S-000002 |
| Severity | CAT III |
| Legacy IDs | SV-206662, V-206662 |
| Classification | Unclassified |

**Rule Title:** Enable IGMP or MLD snooping on all VLANs

**Discussion:**

IGMP and MLD snooping provides a way to constrain multicast traffic at Layer 2. By monitoring the IGMP or MLD membership reports sent by hosts within a VLAN, the snooping application can set up Layer 2 multicast forwarding tables to deliver specific multicast traffic only to interfaces connected to hosts interested in receiving the traffic, thereby significantly reducing the volume of multicast traffic that would otherwise flood the VLAN.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000050 — SRG-NET-000193-L2S-000020

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000193-L2S-000020 |
| Rule ID | SV-FSW-NET-000193-L2S-000020r1 |
| STIG ID | FSW-L2-000050 |
| SRG ID | SRG-NET-000193-L2S-000020 |
| Severity | CAT II |
| Legacy IDs | SV-206649, V-206649 |
| Classification | Unclassified |

**Rule Title:** Manage excess bandwidth to limit flooding denial-of-service attacks

**Discussion:**

Denial of service is a condition when a resource is not available for legitimate users. Packet flooding DDoS attacks are referred to as volumetric attacks and have the objective of overloading a network or circuit to deny or seriously degrade performance, which denies access to the services that normally traverse the network or circuit. Volumetric attacks have become relatively easy to launch by using readily available tools such as Low Orbit Ion Cannon or by using botnets.

Measures to mitigate the effects of a successful volumetric attack must be taken to ensure that sufficient capacity is available for mission-critical traffic. Managing capacity may include, for example, establishing selected network usage priorities or quotas and enforcing them using rate limiting, Quality of Service (QoS), or other resource reservation control methods. These measures may also mitigate the effects of sudden decreases in network capacity that are the result of accidental or intentional physical damage to telecommunications facilities (such as cable cuts or weather-related outages).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.4](#lab-44--flood-control-storm-control-unknown-unicast-multicast-snooping-and-qos).

**CCIs:**

**CCI-001095**: Manage capacity, bandwidth, or other redundancy to limit the effects of information flooding types of denial-of-service attacks.

- NIST SP 800-53 :: SC-5 (2)
- NIST SP 800-53A :: SC-5 (2).1
- NIST SP 800-53 Revision 4 :: SC-5 (2)
- NIST SP 800-53 Revision 5 :: SC-5 (2)

### FSW-L2-000150 — SRG-NET-000362-L2S-000025

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000025 |
| Rule ID | SV-FSW-NET-000362-L2S-000025r1 |
| STIG ID | FSW-L2-000150 |
| SRG ID | SRG-NET-000362-L2S-000025 |
| Severity | CAT II |
| Legacy IDs | SV-206658, V-206658 |
| Classification | Unclassified |

**Rule Title:** Enable DHCP snooping on all user VLANs

**Discussion:**

In an enterprise network, devices under administrative control are trusted sources. These devices include the switches, routers, and servers in the network. Host ports and unknown DHCP servers are considered untrusted sources. An unknown DHCP server on the network on an untrusted port is called a spurious DHCP server, any device (PC, Wireless Access Point) that is loaded with DHCP server enabled. The DHCP snooping feature determines whether traffic sources are trusted or untrusted. The potential exists for a spurious DHCP server to respond to DHCPDISCOVER messages before the real server has time to respond. DHCP snooping allows switches on the network to trust the port a DHCP server is connected to and not trust the other ports.

The DHCP snooping feature validates DHCP messages received from untrusted sources and filters out invalid messages as well as rate-limits DHCP traffic from trusted and untrusted sources. DHCP snooping feature builds and maintains a binding database, which contains information about untrusted hosts with leased IP addresses, and it utilizes the database to validate subsequent requests from untrusted hosts. Other security features, such as IP Source Guard and Dynamic Address Resolution Protocol (ARP) Inspection (DAI), also use information stored in the DHCP snooping binding database. Hence, it is imperative that the DHCP snooping feature is enabled on all VLANs.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000170 — SRG-NET-000362-L2S-000027

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000027 |
| Rule ID | SV-FSW-NET-000362-L2S-000027r1 |
| STIG ID | FSW-L2-000170 |
| SRG ID | SRG-NET-000362-L2S-000027 |
| Severity | CAT II |
| Legacy IDs | SV-206660, V-206660 |
| Classification | Unclassified |

**Rule Title:** Enable Dynamic ARP Inspection on all user VLANs

**Discussion:**

DAI intercepts Address Resolution Protocol (ARP) requests and verifies that each of these packets has a valid IP-to-MAC address binding before updating the local ARP cache and before forwarding the packet to the appropriate destination. Invalid ARP packets are dropped and logged. DAI determines the validity of an ARP packet based on valid IP-to-MAC address bindings stored in the DHCP snooping binding database. If the ARP packet is received on a trusted interface, the switch forwards the packet without any checks. On untrusted interfaces, the switch forwards the packet only if it is valid.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000160 — SRG-NET-000362-L2S-000026

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000362-L2S-000026 |
| Rule ID | SV-FSW-NET-000362-L2S-000026r1 |
| STIG ID | FSW-L2-000160 |
| SRG ID | SRG-NET-000362-L2S-000026 |
| Severity | CAT II |
| Legacy IDs | SV-206659, V-206659 |
| Classification | Unclassified |

**Rule Title:** Enable IP Source Guard on user-facing and untrusted ports

**Discussion:**

IP Source Guard provides source IP address filtering on a Layer 2 port to prevent a malicious host from impersonating a legitimate host by assuming the legitimate host's IP address. The feature uses dynamic DHCP snooping and static IP source binding to match IP addresses to hosts on untrusted Layer 2 access ports. Initially, all IP traffic on the protected port is blocked except for DHCP packets. After a client receives an IP address from the DHCP server, or after static IP source binding is configured by the administrator, all traffic with that IP source address is permitted from that client. Traffic from other hosts is denied. This filtering limits a host's ability to attack the network by claiming a neighbor host's IP address.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.5](#lab-45--dhcp-snooping-dynamic-arp-inspection-and-ip-source-guard).

**CCIs:**

**CCI-002385**: Protect against or limit the effects of organization-defined types of denial-of-service events.

- NIST SP 800-53 Revision 4 :: SC-5
- NIST SP 800-53 Revision 5 :: SC-5 a

### FSW-L2-000270 — SRG-NET-000512-L2S-000011

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000011 |
| Rule ID | SV-FSW-NET-000512-L2S-000011r1 |
| STIG ID | FSW-L2-000270 |
| SRG ID | SRG-NET-000512-L2S-000011 |
| Severity | CAT II |
| Legacy IDs | SV-206670, V-206670 |
| Classification | Unclassified |

**Rule Title:** Configure user-facing and untrusted ports as access ports

**Discussion:**

Double encapsulation can be initiated by an attacker who has access to a switch port belonging to the native VLAN of the trunk port. Knowing the victim's MAC address and with the victim attached to a different switch belonging to the same trunk group, thereby requiring the trunk link and frame tagging, the malicious user can begin the attack by sending frames with two sets of tags. The outer tag that will have the attacker's VLAN ID (probably the well-known and omnipresent default VLAN) is stripped off by the switch, and the inner tag that will have the victim's VLAN ID is used by the switch as the next hop and sent out the trunk port.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000240 — SRG-NET-000512-L2S-000008

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000008 |
| Rule ID | SV-FSW-NET-000512-L2S-000008r1 |
| STIG ID | FSW-L2-000240 |
| SRG ID | SRG-NET-000512-L2S-000008 |
| Severity | CAT II |
| Legacy IDs | SV-206667, V-206667 |
| Classification | Unclassified |

**Rule Title:** Keep the default VLAN off host-facing ports

**Discussion:**

In a VLAN-based network, switches use the default VLAN (i.e., VLAN 1) for in-band management and to communicate with other networking devices using Spanning-Tree Protocol (STP), Dynamic Trunking Protocol (DTP), VLAN Trunking Protocol (VTP), and Port Aggregation Protocol (PAgP)—all untagged traffic. As a consequence, the default VLAN may unwisely span the entire network if not appropriately pruned. If its scope is large enough, the risk of compromise can increase significantly.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000290 — SRG-NET-000512-L2S-000013

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000013 |
| Rule ID | SV-FSW-NET-000512-L2S-000013r1 |
| STIG ID | FSW-L2-000290 |
| SRG ID | SRG-NET-000512-L2S-000013 |
| Severity | CAT III |
| Legacy IDs | SV-206672, V-206672 |
| Classification | Unclassified |

**Rule Title:** Assign no access ports to the native VLAN

**Discussion:**

Double encapsulation can be initiated by an attacker who has access to a switch port belonging to the native VLAN of the trunk port. Knowing the victim’s MAC address and with the victim attached to a different switch belonging to the same trunk group, thereby requiring the trunk link and frame tagging, the malicious user can begin the attack by sending frames with two sets of tags. The outer tag that will have the attacker’s VLAN ID (probably the well-known and omnipresent default VLAN) is stripped off by the switch, and the inner tag that will have the victim’s VLAN ID is used by the switch as the next hop and sent out the trunk port.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000280 — SRG-NET-000512-L2S-000012

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000012 |
| Rule ID | SV-FSW-NET-000512-L2S-000012r1 |
| STIG ID | FSW-L2-000280 |
| SRG ID | SRG-NET-000512-L2S-000012 |
| Severity | CAT II |
| Legacy IDs | SV-206671, V-206671 |
| Classification | Unclassified |

**Rule Title:** Use a native VLAN other than the default VLAN on 802.1Q trunks

**Discussion:**

VLAN hopping can be initiated by an attacker who has access to a switch port belonging to the same VLAN as the native VLAN of the trunk link connecting to another switch that the victim is connected to. If the attacker knows the victim’s MAC address, it can forge a frame with two 802.1q tags and a layer 2 header with the destination address of the victim. Since the frame will ingress the switch from a port belonging to its native VLAN, the trunk port connecting to the victim’s switch will simply remove the outer tag because native VLAN traffic is to be untagged. The switch will forward the frame on to the trunk link unaware of the inner tag with a VLAN ID of which the victim’s  switch port is a member.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000250 — SRG-NET-000512-L2S-000009

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000009 |
| Rule ID | SV-FSW-NET-000512-L2S-000009r1 |
| STIG ID | FSW-L2-000250 |
| SRG ID | SRG-NET-000512-L2S-000009 |
| Severity | CAT II |
| Legacy IDs | SV-206668, V-206668 |
| Classification | Unclassified |

**Rule Title:** Prune the default VLAN from trunks that do not need it

**Discussion:**

The default VLAN (i.e., VLAN 1) is a special VLAN used for control plane traffic such as Spanning-Tree Protocol (STP), Dynamic Trunking Protocol (DTP), VLAN Trunking Protocol (VTP), and Port Aggregation Protocol (PAgP). VLAN 1 is enabled on all trunks and ports by default. With larger campus networks, care needs to be taken about the diameter of the STP domain for the default VLAN. Instability in one part of the network could affect the default VLAN, thereby influencing control-plane stability and therefore STP stability for all other VLANs.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000220 — SRG-NET-000512-L2S-000005

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000005 |
| Rule ID | SV-FSW-NET-000512-L2S-000005r1 |
| STIG ID | FSW-L2-000220 |
| SRG ID | SRG-NET-000512-L2S-000005 |
| Severity | CAT II |
| Legacy IDs | SV-206665, V-206665 |
| Classification | Unclassified |

**Rule Title:** Enable all trunk links statically

**Discussion:**

When trunk negotiation is enabled dynamically via features such as Dynamic Trunk Protocol (DTP) or similar, considerable time can be spent negotiating trunk settings (802.1q or ISL) when a node or interface is restored. While this negotiation is happening, traffic is dropped because the link is up from a layer 2 perspective. Packet loss can be eliminated by setting the interface statically to trunk mode, thereby avoiding dynamic trunk protocol negotiation and significantly reducing any outage when restoring a failed link or switch.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000230 — SRG-NET-000512-L2S-000007

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000007 |
| Rule ID | SV-FSW-NET-000512-L2S-000007r1 |
| STIG ID | FSW-L2-000230 |
| SRG ID | SRG-NET-000512-L2S-000007 |
| Severity | CAT II |
| Legacy IDs | SV-206666, V-206666 |
| Classification | Unclassified |

**Rule Title:** Put disabled ports in an unused VLAN

**Discussion:**

It is possible that a disabled port that is assigned to a user or management VLAN becomes enabled by accident or by an attacker and as a result gains access to that VLAN as a member.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000260 — SRG-NET-000512-L2S-000010

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000010 |
| Rule ID | SV-FSW-NET-000512-L2S-000010r1 |
| STIG ID | FSW-L2-000260 |
| SRG ID | SRG-NET-000512-L2S-000010 |
| Severity | CAT II |
| Legacy IDs | SV-206669, V-206669 |
| Classification | Unclassified |

**Rule Title:** Keep management traffic off the default VLAN

**Discussion:**

Switches use the default VLAN (i.e., VLAN 1) for in-band management and to communicate with directly connected switches using Spanning-Tree Protocol (STP), Dynamic Trunking Protocol (DTP), VLAN Trunking Protocol (VTP), and Port Aggregation Protocol (PAgP)—all untagged traffic. As a consequence, the default VLAN may unwisely span the entire network if not appropriately pruned. If its scope is large enough, the risk of compromise can increase significantly.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.6](#lab-46--vlan-hygiene-access-ports-native-vlans-trunk-pruning-unused-ports-and-management-vlan).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000060 — SRG-NET-000235-L2S-000031

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000235-L2S-000031 |
| Rule ID | SV-FSW-NET-000235-L2S-000031r1 |
| STIG ID | FSW-L2-000060 |
| SRG ID | SRG-NET-000235-L2S-000031 |
| Severity | CAT II |
| Legacy IDs | SV-206650, V-206650 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must be configured to fail securely in the event of an operational failure.

**Discussion:**

If the switch fails in an unsecure manner (open), unauthorized traffic originating externally to the enclave may enter or the device may permit unauthorized information release. Fail secure is a condition achieved by employing information system mechanisms to ensure, in the event of an operational failure of the switch, that it does not enter into an unsecure state where intended security properties no longer hold.

If the device fails, it must not fail in a manner that will allow unauthorized access. If the switch fails for any reason, it must stop forwarding traffic altogether or maintain the configured security policies. If the device stops forwarding traffic, maintaining network availability would be achieved through device redundancy.

An example is a firewall that blocks all traffic rather than allowing all traffic when a firewall component fails (e.g., fail closed and do not forward traffic). This prevents an attacker from forcing a failure of the system in order to obtain access. Abort refers to stopping a program or function before it has finished naturally. The term abort refers to both requested and unexpected terminations.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings).

**CCIs:**

**CCI-001126**: Prevent systems from entering unsecure states in the event of an operational failure of a boundary protection device.

- NIST SP 800-53 :: SC-7 (18)
- NIST SP 800-53A :: SC-7 (18)
- NIST SP 800-53 Revision 4 :: SC-7 (18)
- NIST SP 800-53 Revision 5 :: SC-7 (18)

### FSW-L2-000330 — SRG-NET-000760-L2S-000160

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000760-L2S-000160 |
| Rule ID | SV-FSW-NET-000760-L2S-000160r1 |
| STIG ID | FSW-L2-000330 |
| SRG ID | SRG-NET-000760-L2S-000160 |
| Severity | CAT II |
| Legacy IDs | SV-263668, V-263668 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must establish organization-defined alternate communications paths for system operations organizational command and control.

**Discussion:**

An incident, whether adversarial- or nonadversarial-based, can disrupt established communications paths used for system operations and organizational command and control. Alternate communications paths reduce the risk of all communications paths being affected by the same incident. To compound the problem, the inability of organizational officials to obtain timely information about disruptions or to provide timely direction to operational elements after a communications path incident, can impact the ability of the organization to respond to such incidents in a timely manner. Establishing alternate communications paths for command and control purposes, including designating alternative decision makers if primary decision makers are unavailable and establishing the extent and limitations of their actions, can greatly facilitate the organization's ability to continue to operate and take appropriate actions during an incident.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings).

**CCIs:**

**CCI-004931**: Establish organization-defined alternate communications paths for system operations organizational command and control.

- NIST SP 800-53 Revision 5 :: SC-47

### FSW-L2-000020 — SRG-NET-000131-L2S-000014

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000131-L2S-000014 |
| Rule ID | SV-FSW-NET-000131-L2S-000014r1 |
| STIG ID | FSW-L2-000020 |
| SRG ID | SRG-NET-000131-L2S-000014 |
| Severity | CAT II |
| Legacy IDs | SV-206646, V-206646 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must be configured to disable non-essential capabilities.

**Discussion:**

A compromised switch introduces risk to the entire network infrastructure as well as data resources that are accessible via the network. The perimeter defense has no oversight or control of attacks by malicious users within the network. Preventing network breaches from within is dependent on implementing a comprehensive defense-in-depth strategy, including securing each device connected to the network. This is accomplished by following and implementing all security guidance applicable for each node type. A fundamental step in securing each switch is to enable only the capabilities required for operation.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings).

**CCIs:**

**CCI-000381**: Configure the system to provide only organization-defined mission essential capabilities.

- NIST SP 800-53 :: CM-7
- NIST SP 800-53A :: CM-7.1 (ii)
- NIST SP 800-53 Revision 4 :: CM-7 a
- NIST SP 800-53 Revision 5 :: CM-7 a

### FSW-L2-000300 — SRG-NET-000512-L2S-000100

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000100 |
| Rule ID | SV-FSW-NET-000512-L2S-000100r1 |
| STIG ID | FSW-L2-000300 |
| SRG ID | SRG-NET-000512-L2S-000100 |
| Severity | CAT II |
| Legacy IDs | SV-216507, V-216507 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must be configured in accordance with the security configuration settings based on DoD security configuration or implementation guidance, including STIGs, NSA configuration guides, CTOs, and DTMs.

**Discussion:**

Configuring the network device to implement organization-wide security implementation guides and security checklists ensures compliance with federal standards and establishes a common security baseline across DoD that reflects the most restrictive security posture consistent with operational requirements.

Configuration settings are the set of parameters that can be changed that affect the security posture and/or functionality of the network device. Security-related parameters are those parameters impacting the security state of the network device, including the parameters required to satisfy other security control requirements.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000070 — SRG-NET-000325-L2S-000041

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000325-L2S-000041 |
| Rule ID | SV-FSW-NET-000325-L2S-000041r1 |
| STIG ID | FSW-L2-000070 |
| SRG ID | SRG-NET-000325-L2S-000041 |
| Severity | CAT II |
| Legacy IDs | SV-278983, V-278983 |
| Classification | Unclassified |

**Rule Title:** The layer 2 switch must uniquely identify and authenticate source by organization, system, application, and/or individual for information transfer.

**Discussion:**

Attribution is a critical component of a security concept of operations. The ability to identify source and destination points for information flowing in information systems, allows the forensic reconstruction of events when required, and encourages policy compliance by attributing policy violations to specific organizations/individuals. Successful domain authentication requires that information system labels distinguish among systems, organizations, and individuals involved in preparing, sending, receiving, or disseminating information.

This requirement applies to layer 2 switches that transfer information between different security domains (e.g., cross-domain solutions).

This requirement also applies to Zero Trust initiatives.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.7](#lab-47--fail-secure-alternate-paths-non-essential-capabilities-and-secure-settings).

**CCIs:**

**CCI-002205**: Uniquely identify and authenticate source by organization, system, application, service, and/or individual for information transfer.

- NIST SP 800-53 Revision 4 :: AC-4 (17)
- NIST SP 800-53 Revision 5 :: AC-4 (17)

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

### FSW-L2-000080 — SRG-NET-000331-L2S-000001

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000331-L2S-000001 |
| Rule ID | SV-FSW-NET-000331-L2S-000001r1 |
| STIG ID | FSW-L2-000080 |
| SRG ID | SRG-NET-000331-L2S-000001 |
| Severity | CAT II |
| Legacy IDs | SV-220677, V-220677 |
| Classification | Unclassified |

**Rule Title:** Let authorized users select a user session to capture

**Discussion:**

Without the capability to select a user session to capture/record or view/hear, investigations into suspicious or harmful events would be hampered by the volume of information captured. The volume of information captured may also adversely impact the operation for the network. Session audits may include port mirroring, tracking websites visited, and recording information and/or file transfers.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.8](#lab-48--session-capture-and-real-time-viewing-with-port-mirroring-span). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.8](#lab-48--session-capture-and-real-time-viewing-with-port-mirroring-span).

**CCIs:**

**CCI-001919**: Provide the capability for organization-defined users or roles to select a user session to record; view; hear; or log the content of a user session under organization-defined circumstances.

- NIST SP 800-53 Revision 4 :: AU-14
- NIST SP 800-53 Revision 5 :: AU-14 a

### FSW-L2-000090 — SRG-NET-000332-L2S-000002

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000332-L2S-000002 |
| Rule ID | SV-FSW-NET-000332-L2S-000002r1 |
| STIG ID | FSW-L2-000090 |
| SRG ID | SRG-NET-000332-L2S-000002 |
| Severity | CAT II |
| Legacy IDs | SV-220678, V-220678 |
| Classification | Unclassified |

**Rule Title:** Let authorized users view a user session in real time from a separate component

**Discussion:**

Without the capability to remotely view/hear all content related to a user session, investigations into suspicious user activity would be hampered. Real-time monitoring allows authorized personnel to take action before additional damage is done. The ability to observe user sessions as they are happening allows for interceding in ongoing events that after-the-fact review of captured content would not allow.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.8](#lab-48--session-capture-and-real-time-viewing-with-port-mirroring-span). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.8](#lab-48--session-capture-and-real-time-viewing-with-port-mirroring-span).

**CCIs:**

**CCI-001920**: Provide the capability for authorized users to remotely view and hear content related to an established user session in real time.

- NIST SP 800-53 Revision 4 :: AU-14 (3)
- NIST SP 800-53 Revision 5 :: AU-14 (3)

### FSW-L2-000040 — SRG-NET-000168-L2S-000019

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000168-L2S-000019 |
| Rule ID | SV-FSW-NET-000168-L2S-000019r1 |
| STIG ID | FSW-L2-000040 |
| SRG ID | SRG-NET-000168-L2S-000019 |
| Severity | CAT II |
| Legacy IDs | SV-206648, V-206648 |
| Classification | Unclassified |

**Rule Title:** Authenticate VTP messages with the strongest available hash

**Discussion:**

VTP or other similarly named vendor features, provide central management of VLAN domains, thus reducing administration in a switched network. When configuring a new VLAN on a VTP server, the VLAN is distributed through all switches in the domain. This reduces the need to configure the same VLAN everywhere. VTP pruning preserves bandwidth by preventing VLAN traffic (unknown MAC, broadcast, multicast) from being sent down trunk links when not needed; that is, there are no access switch ports in neighboring switches belonging to such VLANs. An attack can force a digest change for the VTP domain enabling a rogue device to become the VTP server, which could allow unauthorized access to previously blocked VLANs or allow the addition of unauthorized switches into the domain. Authenticating VTP messages with a cryptographic hash function can reduce the risk of the VTP domain's being compromised.

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.9](#lab-49--gaps-vtp-and-udld). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.9](#lab-49--gaps-vtp-and-udld).

**CCIs:**

**CCI-000803**: Implement mechanisms for authentication to a cryptographic module that meet the requirements of applicable laws, Executive Orders, directives, policies, regulations, standards, and guidance for such authentication.

- NIST SP 800-53 :: IA-7
- NIST SP 800-53A :: IA-7.1
- NIST SP 800-53 Revision 4 :: IA-7
- NIST SP 800-53 Revision 5 :: IA-7

### FSW-L2-000210 — SRG-NET-000512-L2S-000004

| Field | Value |
| --- | --- |
| Group ID | V-FSW-NET-000512-L2S-000004 |
| Rule ID | SV-FSW-NET-000512-L2S-000004r1 |
| STIG ID | FSW-L2-000210 |
| SRG ID | SRG-NET-000512-L2S-000004 |
| Severity | CAT II |
| Legacy IDs | SV-206664, V-206664 |
| Classification | Unclassified |

**Rule Title:** Enable UDLD to protect against one-way links

**Discussion:**

Physical misconfiguration of network ports can cause network instability for protocols such as STP.

In topologies where fiber optic interconnections are used, physical misconnections can occur that allow a link to appear to be up when there is a mismatched set of transmit/receive pairs.
Although more common in fiber connections, it can occur in misconfigured copper cables.

Features such as Unidirectional Link Detection (UDLD) are layer 2 protocols that can detect these physical misconfigurations by verifying that traffic is flowing bidirectionally between neighbors. Vendors may have different names for similar features. Ports configured with these features enabled periodically transmit packets to neighbor devices. If the packets are not echoed back within a specific time frame, the link is flagged as unidirectional and the interface is shut down.

Note: UDLD is a Cisco-proprietary protocol. However, other switch vendors, such as 3Com, Extreme, and D-Link, have similar functionality in their products, respectively: Device Link Detection Protocol (DLDP), Extreme Link Status Monitoring (ELSM), and D-Link Unidirectional Link Detection (DULD).

**Check Text:** *Uses*, *Positive test*, *Negative test*, and *Evidence* of [Lab 4.9](#lab-49--gaps-vtp-and-udld). If the positive test or the negative test does not give the result that is described, this is a finding.

**Fix Text:** *Configure* of [Lab 4.9](#lab-49--gaps-vtp-and-udld).

**CCIs:**

**CCI-000366**: Implement the security configuration settings.

- NIST SP 800-53 :: CM-6 b
- NIST SP 800-53A :: CM-6.1 (iv)
- NIST SP 800-53 Revision 4 :: CM-6 b
- NIST SP 800-53 Revision 5 :: CM-6 b

<!-- end of checklist-items -->

## Summary and Completion Checklist

This chapter proves the Layer 2 Switch SRG requirements on FortiSwitch, one lab per group of requirements, and documents the two the switch cannot meet. Each lab ends with evidence and a return to the baseline.

- [ ] Has run each requirement lab and its negative test.
- [ ] Can say which switch each feature needs.
- [ ] Has recorded the gap evidence and compensating control for VTP and UDLD.
- [ ] Has stored the evidence for each lab.

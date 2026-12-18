# Lab Selector and lab automation scripts

This folder belongs to Volume CMI (Lab Selector). It holds the Lab Selector
page, the data the page works from, and the scripts that create the virtual
machines of the shared lab. The shared lab is Chapter 999 of Volume CCI
(FortiSwitch STIG and SRG Mapping), and every lab set of the Lab Selector runs
on it. Each platform has a chapter in Volume CCI that explains it, and all of
the scripts read the same manifest. A chapter number in this file is a chapter
of Volume CCI, unless the line names another volume.

| Folder | Platform | Chapter | Run it with |
| --- | --- | --- | --- |
| `esxi/` | VMware ESXi 7, 8, and 9, standalone host | 09 | PowerShell and PowerCLI |
| `vcenter/` | VMware vCenter Server 7, 8, and 9 | 10 | PowerShell and PowerCLI |
| `workstation/` | VMware Workstation Pro for Windows | 11 | PowerShell |
| `proxmox/` | Proxmox VE 8.1 or later | 12 | Bash, as root on the node |
| `wsl/` | WSL 2 on Windows 11 (service hosts only) | 13 | PowerShell |
| `kvm/` | KVM and libvirt on Linux | 14 | Bash, as root or a libvirt user |
| `common/` | The manifest, the Linux flavor catalog, the lab catalog, the seed tool, the image resolver, and `tools/` (helpers for the service hosts: `reset-labtest.sh`, `reset-ldap-passwords.sh`, `add-snmptrap-users.sh`) | 09 | Used by all of them |
| `selector/` | The Lab Selector page | Volume CMI, Chapter 01 | A web browser |

## The Lab Selector

`selector/lab-selector.html` is a single page that runs in your browser. Until 2026-11-20 it was the Lab Builder of Volume CCI.

Start with the **Labs** card. It offers three kinds of labs: SRG labs, certification labs, and learning labs. The SRG labs have four lab sets: FortiSwitch (Volume CCI), FortiAnalyzer (Volume CCII), FortiManager (Volume CCIII), and FortiClient and EMS (Volume CCIV). The certification labs have one, Cisco CCNA (Volume III). Select the lab sets to build for. A new build has FortiSwitch. Every lab set runs on the shared lab, so the scripts build the same machines for each one, and the page names the machines that the labs you plan do not use. FortiAnalyzer, FortiManager, FortiClient and EMS, and Cisco CCNA add hosts that no script builds, such as the FortiAnalyzer-VM itself. The page lists those hosts under **Machines and sizes**, with their addresses and the walkthrough that builds each one, and the zip holds the lab chapters of every lab set you selected. `common/lab-catalog.json` lists the kinds and the lab sets, and Volume CMI, Chapter 02 says how to add one.

A link can select lab sets for you: add `?sets=fortianalyzer` to the address of the page, or several ids with commas between them, such as `?sets=fortianalyzer,fortimanager`. On a new build the page also matches the machines to the labs of those sets. The **Labs** card shows the link for the lab sets of your build. Volume CMI, Chapter 01 says what such a link does.

Then pick a platform and version, set the host and network names, rename machines, change their sizes (a size below the proposed minimum is refused unless you select Override), leave machines out, and move the lab to another address block. It then shows the manifest, the commands, and a checklist, and can download them in a zip. The zip also holds `lab-selector-choices.json`, the same file that **Save choices** makes. Use **Load choices** with it to get the same build back on the page. A choices file that the Lab Builder made loads too. Load that file and not the manifest (`lab201-vms.json`), which the page refuses. Open it from the published site so it can add the scripts to the zip. Nothing you type leaves the page, and it never asks for a license key: it writes a `licenses.example.json` template for the keys the scripts can apply (Red Hat, Ubuntu Pro, vSphere, and Proxmox), and you fill in `licenses.local.json` on your own computer.

The page keeps your choices in the browser, so a reload does not lose them. It keeps no password, because the browser store is plain text, and neither does a choices file. **Start over** clears the kept choices and goes back to the defaults.

In the lab plan of the **Labs** card you can clear the box of each lab you will not run. The page then names the machines those labs no longer use, and **Match the machines to these labs** leaves them out. The gateway, the service hosts, the certificate authority, the DHCP server, and the administrator workstation are always kept, because the shared lab of Chapter 999 needs them, and the page names them. The machines of a lab are the ones its text names, so check the list before you build.

Each network of the Segments table in Chapter 999 takes a block of its own size: a /28 unless it needs another size. Lab-Services is a /27, the two networks that the routing peers advertise are a /24 each. The out-of-band network and the shared segments have the same blocks in every build, and each other network that the build uses takes the lowest free block of its size from the first address of the supernet. A full build uses 15 of them, which fit `10.200.0.0/22`, and it is the plan that Chapter 999 prints. The table of the IP addressing section starts with the supernet and its first and last address, and then lists every network of the build in the order of their addresses, from the first subnet on. A VLAN ID is the number of its segment, so a build that starts at another address keeps its VLAN IDs. A build that leaves a network out can have another block for a network that is not in every build. The walkthroughs in the zip, `LAB-VALUES.md`, and `CHANGES.md` show the values of your build. The IP addressing section has one **Supernet** field, which holds the block, the first address, and the size of the lab. The page picks it, and an **Override** box beside it, and beside each VLAN ID, lets you set it.

Section 10 of the page holds the gateway of the lab. The list starts with what the scripts build, the Linux router `gw-201`, which is also the lab's own firewall and needs no text. Select **Uplink** to keep its adapter on the build network as the way to the external firewall. The removal of the build adapters then leaves that adapter, and `gw-201` forwards to it only the traffic of the machines with internet access. Select **No external firewall** when nothing outside the lab routes back to it, as on the NAT network of VMware Workstation: `gw-201` then translates the addresses of those machines itself (`"masquerade": true` in the `uplink` of the manifest), and the rules of section 11 are not needed. The field **DNS servers** gives those machines the DNS servers they ask once their build adapters are removed (`dns` on their adapter in the manifest). `gw-201` itself takes only answers, ping, neighbor discovery, and its DHCP answer from the uplink, so its SSH does not answer there. Pick another OS type only if a network device takes the place of `gw-201`: Cisco ASA, Cisco Nexus (NX-OS), Cisco IOS XE, Cisco IOS XR, FortiGate (FortiOS), or Juniper Junos OS. The gateway text gives the device the `.1` address of every shared segment and lets the lab segments reach each other, which is wider than the policy of Lab 999.1 that `gw-201` applies. It follows your address block, VLAN IDs, and subnets. Port names are placeholders such as `<GW_TRUNK_PORT>`. Type the two ports in the fields under the OS type, and the text, its notes, and the zip use them. An empty field keeps its placeholder. The zip holds the text as `gateway-device/lab201-gateway-asa.txt` for a Cisco ASA, with the OS type of your device in the name, and `CHECKLIST.md` in the zip has the notes of the section. With `gw-201` as the gateway, the zip has no such file. With a device as the gateway, the build leaves `gw-201` out, because the device holds its addresses.

Section 11 writes the rules for the external firewall, an additional firewall that stands outside the lab, between the lab and the internet, for the same six OS types. It is not `gw-201`. A lab machine reaches the supernet of the lab network range, the machines you select under **Internet access** also reach the internet, and everything else that comes from the lab is dropped. You can edit the text. An edited text no longer follows the page until you click **Use the page's text again**, and the page keeps it in the browser and in the choices file, so do not put a password or a key in it. The zip holds the text as it stands on the page, as `external-firewall/lab201-firewall-fortigate.txt` for a FortiGate, with the OS type of your firewall in the name, and `CHECKLIST.md` in the zip has the notes of the section. Interface names and the gateway's address are placeholders such as `<FW_LAB_INTERFACE>`. Type your values in the fields above the text, and the text, its notes, and the zip use them. An empty field keeps its placeholder, and an uplink address that you set in section 10 is the gateway's address. The lab reaches that firewall only when `gw-201` keeps its uplink (the **Uplink** box of section 10), or when a device as the gateway has one. Put the rules on the firewall after the build adapters are removed, because the machines install their packages over those adapters during the build, and the last rule drops that traffic.

The texts of sections 10 and 11 were written from the vendors' documentation and have not been run on a device, so check them against the reference for your release.

The **Diagram** tab draws the lab from your choices: the platform, the machines with their names and addresses, the machines you left out, the VLAN IDs, the subnets of the shared segments, the switch models and management addresses, the gateway with its uplink when the build keeps it, and the external firewall with the machines that have internet access and the supernet. Change a choice and the picture changes with it. The zip holds that picture as `diagrams/lab-topology.svg`, with a PNG copy where the browser can make one.

## Walk the labs with Claude

The zip that the Lab Selector makes is ready for a Claude session. Besides the
scripts and the manifest, it holds:

- `LAB-VALUES.md`: the values of your build in one place (the lab sets, the
  models, host names, and management addresses of the switches, VLAN IDs,
  subnets, machine names and addresses, the hosts that no script builds, the
  ports of a gateway device, and the values of the external firewall text).
- `walkthroughs/`: the lab chapters this build is for (the chapter of the
  shared lab and the lab chapters of the lab sets you chose), rewritten with
  those values. A chapter of another volume than Volume CCI has a prefix in
  its name, such as `faz-03-log-server-labs.md`.
- `CLAUDE.md`: instructions that tell Claude what the folder holds and how to
  walk the labs, starting with Lab 999.1.
- `START-CLAUDE.txt`: the line to start with.
- `external-firewall/`: the text of section 11, the rules for the additional
  firewall outside the lab, as it stood on the page. `CHECKLIST.md` has the
  notes for it, and `CLAUDE.md` tells Claude that it is not part of a lab.
- `gateway-device/`: the text of section 10, only when a network device is the
  gateway of the build. `CHECKLIST.md` has the notes for it too.

The walkthrough files have short names in the zip, such as
`walkthroughs/999-shared-lab.md`, so that the paths stay short on Windows.
On the Lab Selector you can pick the FortiSwitchOS release (7.6.7, 8.0.0, or 8.0.1) and your
two switch models. `LAB-VALUES.md` then lists the lab features that Fortinet's
Feature Matrix marks as not supported on those models, with the planned labs
that use each one on that switch, and `CLAUDE.md` tells Claude to record such
a step as blocked by the model. The switch of a lab comes from its **Uses**
line, and the feature from keywords in its text, so treat the list as a guide.
The data is `common/fortiswitch-features.json`. It covers model series, so
check the matrix for your exact model. The page also shows what changes for
your two models between the three releases.

The lab chapters cite the FortiSwitchOS 7.6.7 CLI Reference, so 7.6.7 is the
default. With another release, each walkthrough names that release where the
chapter expects 7.6.x, and says that the commands and page numbers still come
from the 7.6.7 reference. `CLAUDE.md` then tells Claude not to guess when a
switch refuses a command.

On the Lab Selector you can also type the switch ports you use, which replace
placeholders such as `<PORT_EP1>` in the walkthroughs, and pick the lab that
Claude starts with.

Section 7 of the Lab Selector also takes the two management addresses of each
switch: one on the out-of-band network and one in the Switch-Mgmt segment. The
walkthroughs, the picture, and `LAB-VALUES.md` then name the addresses of your
build. In a Workstation build with a lab set that runs on the switches,
`CLAUDE.md` passes the host name and the out-of-band management address of each
switch to `Get-Lab201State.ps1`, the read-only state check that Claude runs
first, as `-SwitchA` and `-SwitchB`. In a Workstation build with no lab set on
the switches, it passes `-NoSwitches`, and the state check sends nothing to a
switch. The state check looks for the machines where the build script puts
them. When you typed a folder for the machines on the page, `CLAUDE.md` passes
it as `-VmRoot`, as `RUN.txt` does for the build script. With no folder, both
scripts take the `lab201` folder inside the folder that Workstation uses for
virtual machines.

Claude logs each step in `PROGRESS.md`, as a table with the columns Lab, Step,
Result, Date, Note, and Evidence. When the tests of a lab are finished, it adds
one row for each SRG requirement of that lab to a second table (SRG ID, Lab,
Result, Date, Note, and Evidence). It saves the output that each lab's
**Evidence** line names in `evidence/<lab>/<date>/`, and is told to replace
passwords, keys, and secrets with `<SECRET>` first. Read an evidence file
before you share it, because that rule depends on Claude following it.

Click **Load progress** on the Lab Selector and pick `PROGRESS.md`. The
**Progress** tab then shows which labs passed and how far each of the 181 SRG
requirements of FortiSwitch has been tested, with those of every other lab set
in the build. A lab of another lab set has its prefix before its number in
`PROGRESS.md`, such as `faz-3.1`. A requirement takes its result from its own row,
the one with its SRG ID and its lab. A row that names no lab counts for every
lab that tests the requirement. Without a row, a requirement follows the steps
of its lab. **Download results (CSV)** saves one row for each requirement, with
the lab, the switch model, the release, the result, where the result comes
from, and the evidence. It is a file of its own, keyed by SRG ID and lab. The
page never reads or writes a worksheet.

FortiSwitch Labs 4.3 to 4.9 became Labs 4.2 to 4.8 on 2026-12-10. Keep an older
`PROGRESS.md` in the folder of its own zip, because the walkthroughs there have
the same lab numbers. The page reads a log without the line
`FortiSwitch lab numbers: as of 2026-12-10` with the old numbers and shows the
new ones. A results file has the lab numbers of the page that saved it, so run
the `make-ckl.py` of a zip with the same numbers. For a results file that the
page saved before that day, load the log in the page of today and download the
results again. The `make-ckl.py` of a new zip stops at such a file and says so.

`common/make-ckl.py` turns that file into checklists for DISA STIG Viewer. See
*Make checklists for STIG Viewer* below.

With Claude Code, extract the zip into a folder named after it, such as
`lab201-build`. **Extract All** in Windows makes that folder by itself, and the
zip has no folder of its own inside. In PowerShell, use
`Expand-Archive .\lab201-build.zip -DestinationPath .\lab201-build`. Then open
a terminal in that folder, and run:

```powershell
claude "Start the lab walkthrough."
```

Claude Code reads `CLAUDE.md` by itself. In the Claude desktop or web app, add
the folder to a project or chat and send: `Read CLAUDE.md and LAB-VALUES.md,
then start the lab walkthrough.`

Claude then takes one step at a time, waits for your output, and checks it
against the expected result. It is told not to change a switch or a machine
without your go-ahead, and never to ask for a password or a license key.

The walkthroughs are rewritten by pattern (`VLAN 5`, `set vlanid 5`,
`vlan5`, and the lab addresses). If a step and `LAB-VALUES.md` differ,
`LAB-VALUES.md` is right. The chapters in `walkthroughs/` of the lab-scripts
zip are the unchanged originals. `common/lab-catalog.json` names them.

## Before you run anything

Start with the readiness check. Every script has one, and it changes nothing.
It tests what a deploy needs and says how to fix what is missing. Give it the
same arguments as the build. The Lab Selector's Command tab and `RUN.txt` show
the whole line:

```powershell
.\Deploy-Lab201-Workstation.ps1 -Action Check -SshKeyFile ~\.ssh\id_ed25519.pub
```

```bash
./deploy-lab201-proxmox.sh --action check --ssh-key ~/.ssh/id_ed25519.pub
```

| Script | What the check tests |
| --- | --- |
| Workstation | Python and `pycdlib`, the SSH key, the Workstation tools, the manifest, memory, disk space, the networks, and, with `-LabAdapter`, whether the lab adapter can carry VLAN tags |
| ESXi | Python and `pycdlib`, the SSH key, PowerCLI, the manifest and its images, and then, after it logs in, the host version, the datastore, the uplinks, and memory |
| vCenter and VxRail | The same local tests, and then the version, the datacenter, the host or cluster, the datastore, and the uplinks or the existing switch |
| Proxmox VE | The Proxmox VE version, Python, the SSH key, the storage, the bridges, the VM IDs, memory, disk space, and the images you supply |
| KVM | libvirt, virt-install, Python, the SSH key, the bridges, memory, and disk space |
| WSL | WSL, Python, the SSH key, the manifest, and disk space |

The Proxmox VE check was run on a Proxmox VE 9.2 node. The checks of the
Workstation, ESXi, vCenter, and WSL scripts were run on one Windows computer
with Workstation Pro 26, without WSL, and without PowerCLI in PowerShell 7.
The ESXi and vCenter checks also ran under Windows PowerShell 5.1 with
PowerCLI, as far as a failed login to a host that does not exist. No check has
logged in to a real ESXi host or vCenter. The KVM check has not been run.

Then follow this list.

1. Read the chapter for your platform, and run the script with `-WhatIf` (or
   `--dry-run` for Proxmox and KVM) first. A preview downloads no image,
   applies no license key, and builds no machine. The PowerShell previews do
   write the seed files into `work\`. The Proxmox VE and VMware Workstation scripts
   have built the lab machines on real hosts (Chapter 09 says what was run).
   The ESXi, vCenter, VxRail, KVM, and WSL scripts have not been run. Treat
   all of them as a starting point to check, not a finished tool.
2. Install Python 3.8 or later. For the seed ISOs (every platform except
   Proxmox and WSL), also run `python -m pip install pycdlib`. The PowerShell
   commands of the Lab Selector pass `-PythonCommand python` by default. Clear
   the field to let the scripts look for `python3`, then the `py` launcher, then
   `python`, skipping the Microsoft Store stubs that only print "Python was not
   found". To pick the command or version yourself, pass `-PythonCommand` (for
   example `-PythonCommand 'py -3.15'`), or `--python python3.15` to the Bash
   scripts, which use `python3` by default. See *Install Python on Windows* below.
3. Pass a public key file with `-SshKeyFile` (or `--ssh-key`). When the file
   does not exist and its name ends in `.pub`, the deploy makes the folder and
   an Ed25519 key pair with `ssh-keygen`, with no passphrase unless
   `LAB201_SSH_KEY_PASSPHRASE` is set or `LAB201_PROMPT` names `key`. See
   *Make an SSH key on Windows* below to make one yourself.
4. Keep the scripts and the `common` folder together, because each script finds
   `..\common\lab201-vms.json` and `make-seed.py` relative to itself.

## After the build: wait, take the baseline, and return to it

A new machine installs its packages on its first boot, which takes a few
minutes. `Status` with `-Wait` (`--wait` in Bash) prints one line for each
machine and ends by itself when every machine has finished:

```powershell
.\Deploy-Lab201-Workstation.ps1 -Action Status -Wait
```

```bash
./deploy-lab201-proxmox.sh --action status --wait --vmid-base 20100
```

`ok` means the first boot finished, the packages of the machine are installed,
and its lab services run. `failed` names what is missing. Log in to that
machine and run `lab201-status`, then `sudo cloud-init status --long`. Leave
`-Wait` out to see the state now.

Each machine carries the small script `/usr/local/sbin/lab201-status`, which
prints that one line. How the host reads it depends on the platform:

- Proxmox VE and KVM run it through the QEMU guest agent. The Red Hat family
  images (Rocky, Alma, Fedora, and Red Hat) do not let the agent run commands,
  so those machines show `unknown`. Log in to them and run `lab201-status`.
- The VMware scripts read a value that the machine hands to the hypervisor
  every minute (`guestinfo.lab201`), so they need no login. If no machine
  reports within six minutes, the wait stops and says so.
- Machines that install from an ISO show `manual`. Look at their console.

When the wait ends, its last lines say what it could check. `Every machine has
finished its first boot` means that every machine of the manifest answered
`ok`. A machine that cannot report, that installs from an ISO, or that is
stopped or missing is counted or named in those lines as not checked. `ok` for
the other machines says nothing about that one.

A machine that restarts after its build adapter is gone adds
`cloud-init-notes=recoverable-errors` to its line, because cloud-init can no
longer find that adapter. The machine is still `ok`.

When every machine has finished, remove the build adapters, then take the
baseline snapshot that Lab 999.6 asks for:

```powershell
.\Deploy-Lab201-Workstation.ps1 -Action RemoveBuildNics
.\Deploy-Lab201-Workstation.ps1 -Action Snapshot
```

Keep that order. `Snapshot` refuses while a machine still has its build
adapter, names those machines, and takes no snapshot. A snapshot keeps the
adapters of a machine, so a later `Restore` would bring the build adapter back,
and with it the machine's path to the internet.

Each requirement lab ends with "Return to baseline". `Restore` returns every
machine to that snapshot and starts it, the gateway first. It discards what
changed on the machines since the snapshot. Reload the baseline configuration
of the switches too (Lab 999.6):

```powershell
.\Deploy-Lab201-Workstation.ps1 -Action Restore
```

In Bash the actions are `--action snapshot` and `--action restore`. Both take
`-SnapshotName` (`--snapshot-name`), which is `baseline-201` by default. The
ESXi and vCenter actions need the host arguments again, and the Proxmox ones
need `--vmid-base`. `RUN.txt` has each line. WSL has no snapshots.

On Proxmox VE, a machine is known by its VM ID and its name together. When a
VM ID holds a machine with another name, every action leaves it alone and says
so, and a deploy stops before it makes anything. The vCenter script looks for
the machines only in the lab folder.

The status, snapshot, and restore actions were run on Proxmox VE 9.2 with
twelve machines (eleven on Ubuntu 24.04 and one on Rocky Linux 10). On VMware
Workstation, ESXi, vCenter, and KVM they have not been run on a real host.
The refusal of `Snapshot` while a build adapter remains was run on Proxmox VE
with two machines, and on Workstation against stand-in `.vmx` files only.

## Check an install ISO against its checksum

The scripts check each cloud image they download against the checksum file of
its publisher. An install ISO you supply (Windows, Linux Mint, or Tiny Core)
is yours to check. Type the checksum its publisher gives on the Lab Selector
(card 8). SHA-256, SHA-512, SHA-1, and MD5 are told apart by their length.

- On Proxmox VE, the command then carries `--iso-sum FLAVOR=CHECKSUM`. The
  check and the deploy compare the file with it and stop when it differs.
- On ESXi, vCenter, and VxRail the ISO is on a datastore, where the script
  cannot read it back. The Command tab gives the line that checks your copy
  before you upload it:

```powershell
(Get-FileHash -Algorithm SHA256 'C:\iso\file.iso').Hash
```

MD5 shows a damaged download. It does not show a file that someone changed on
purpose, so prefer SHA-256 where the publisher gives it.

## Install Python on Windows

If a script says that Python was not found, install Python with `winget`.
First list the versions that `winget` offers, to see the latest one:

```powershell
winget search Python.Python
```

Install the version you want. This installs Python 3.15:

```powershell
winget install Python.Python.3.15
```

Close the PowerShell window and open a new one, so the new `python` command
is found. Then check the version and install the package that the scripts need
for the seed ISOs:

```powershell
python --version
python -m pip install pycdlib
```

If `python` still says that Python was not found, the Microsoft Store stub is
taking priority. Use the `py` launcher instead (`py -3 --version`), or pass
`-PythonCommand 'py -3.15'` to the script. The scripts were written for Python
3.8 or later and have been run on Python 3.10 and 3.15.

### If the script says the ISO needs pycdlib

The script makes the seed ISOs with the `pycdlib` Python package, and stops
when that package is missing. Install it with the same Python that the script
uses:

```powershell
python -m pip install pycdlib
```

If `python` is the Microsoft Store stub on your computer, use the launcher:

```powershell
py -3 -m pip install pycdlib
```

Then run the script again. With more than one Python installed, `pycdlib` has
to be in the one the script picks. The script tries `python3`, then `py -3`,
then `python`. To use one version for both, install the package into it and
name it with `-PythonCommand`:

```powershell
py -3.15 -m pip install pycdlib
.\Deploy-Lab201-Workstation.ps1 -SshKeyFile ~\.ssh\id_ed25519.pub -PythonCommand 'py -3.15' -WhatIf
```

## Make an SSH key on Windows

A deploy needs an SSH public key, so that you can log in to the machines it
builds. Without one, the script stops with `-SshKeyFile is required`. First
check whether you already have a key:

```powershell
Get-ChildItem ~\.ssh\*.pub
```

If that lists a file such as `id_ed25519.pub`, use it. If it prints nothing,
make a key pair:

```powershell
ssh-keygen -t ed25519
```

Press Enter at each prompt to accept the default file name. A passphrase is
optional. The command writes two files in `~\.ssh`: `id_ed25519` is the private
key, which stays on your computer, and `id_ed25519.pub` is the public key.
Pass the public key to the script by adding `-SshKeyFile` and the path to the
`.pub` file on the command that runs the script. Run it from the script's own
folder, for example `workstation`. This is the preview run:

```powershell
.\Deploy-Lab201-Workstation.ps1 -SshKeyFile ~\.ssh\id_ed25519.pub -WhatIf
```

To build the machines, run the same line without `-WhatIf`:

```powershell
.\Deploy-Lab201-Workstation.ps1 -SshKeyFile ~\.ssh\id_ed25519.pub
```

Pass `id_ed25519.pub` and not `id_ed25519`, which is the private key. Other
options, such as `-BridgeVmnet vmnet0`, go on the same line. The Lab Selector's
Command tab and `RUN.txt` in its zip give the whole command with `-SshKeyFile`
already filled in. The Bash scripts take the same file with `--ssh-key`.

If `ssh-keygen` is not recognized, the OpenSSH client is not installed. Open
PowerShell as administrator and check for it:

```powershell
Get-WindowsCapability -Online -Name OpenSSH.Client*
```

If the state is `NotPresent`, install it, then open a new PowerShell window and
run `ssh-keygen` again:

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Client~~~~0.0.1.0
```

## Log in to the machines

The admin user on every Linux machine is `labadmin`. Over SSH it accepts only
the key you passed with `-SshKeyFile` (or `--ssh-key`). Log in from the
computer that holds the private key:

```powershell
ssh labadmin@<address>
```

`<address>` is the machine's address on the build network. On VMware
Workstation, the script lists every machine with its build state and the line
that logs in to it. A new machine needs a few minutes to install its guest
tools before its address shows:

```powershell
.\Deploy-Lab201-Workstation.ps1 -Action Status
```

`sudo` asks for no password on the standard flavors.

To sign in at the machine's console window, give `labadmin` a console
password before you run the deploy. Put it in `LAB201_CONSOLE_PASSWORD`:

```powershell
$env:LAB201_CONSOLE_PASSWORD = '<LAB_ONLY_PASSWORD>'
```

In Bash, use `export LAB201_CONSOLE_PASSWORD='<LAB_ONLY_PASSWORD>'`. The
password works at the console and for `sudo`. SSH still takes only the key,
because password login over SSH stays off. The Lab Selector proposes a console
password and puts this line in the commands. That default is published with
the page, so change it for anything but a closed lab. Without a console
password `labadmin` cannot log in at the machine console at all, and
`make-seed.py` prints a warning. The seed
file holds the password as plain text, so use a lab-only value. This was
tested on one Ubuntu 24.04 machine on Proxmox VE.

To allow password login over SSH as well, use a password hash instead. Make
the hash with `openssl passwd -6`, which prompts for the password, and put it
in `LAB201_ADMIN_PASSWORD_HASH`. When the hash is set, the console password is
not used:

```powershell
$env:LAB201_ADMIN_PASSWORD_HASH = '<CRYPT_HASH>'
```

In Bash, use `export LAB201_ADMIN_PASSWORD_HASH='<CRYPT_HASH>'`. The password
then works at the console and over SSH. Machines that are already built keep
their setup, so this applies to machines you build afterward. The hardened
(STIG) flavors always need a password, because their `sudo` asks for it. Give
them the password itself in `LAB201_ADMIN_PASSWORD`, as the commands of the Lab
Selector do, and `make-seed.py` makes the SHA-512 crypt hash, or set the hash
as above.

To have the build ask for a password instead of reading it from a variable,
name it in `LAB201_PROMPT`: `console`, `windows`, `hardened`, or `key` (the
passphrase of a key that the build makes), separated by commas.
`make-seed.py` asks with hidden input when it writes the seeds, and a preview
asks for nothing:

```powershell
$env:LAB201_PROMPT = 'console,key'
```

## VMware Workstation: see the machines in the library

The Workstation script builds and starts the machines with `vmrun`, which does
not add them to the Workstation library. They run, but the Library pane stays
empty. To list them:

1. In Workstation, right-click **My Computer** in the Library.
2. Choose **Scan for Virtual Machines**.
3. Pick the machines folder. The script prints it as `Machines folder`. By
   default it is `lab201` inside Workstation's folder for virtual machines.
4. Finish the scan. The lab machines then appear in the Library.

The script can also open each machine in Workstation after the build, which
lists it in the Library. Add `-AddToLibrary` to the deploy command, or select
the box in the Lab Selector. This option has not been tested yet, so use the
scan if a machine is missing.

When a machine starts, Workstation may warn that the value `preset` for
`powerType.powerOff` is not valid and that it uses `soft` instead. The setting
comes from the imported cloud image, and the warning is harmless. The script
now removes those settings from each machine it builds.

## If PowerShell blocks a script

Windows blocks downloaded PowerShell scripts by default. PowerShell then says
that running scripts is disabled on this system, or that the file is not
digitally signed. Use one of the two commands below. Both apply to one
PowerShell process only, so nothing changes for the rest of the computer.

To run one script past the execution policy without changing any setting:

```powershell
pwsh -ExecutionPolicy Bypass -File C:\Users\admin\Downloads\lab201-build\vcenter\Deploy-Lab201-Vcenter.ps1 -SshKeyFile C:\Users\admin\.ssh\id_ed25519.pub -WhatIf
```

The path is the one of the zip extracted into the Downloads folder of the user
`admin`, so the line works from any folder. Put your own user name in place of
`admin`: the Lab Selector does it when you type the name in **Windows user
name** in section 3. The paths are written out because a pasted `~` is not
expanded by Command Prompt, by Windows PowerShell 5.1 in the path that `-File`
takes, or by a script that gets it as a parameter. Typed in PowerShell and
completed with Tab, `~` is expanded before the command runs. Use the script for
your platform, and add its other parameters after it. A table parameter such as `-FlavorImages @{ ... }` cannot be
passed this way, so use the next command for those.

To allow scripts for the rest of the current window instead, and then run the
scripts as the chapters show:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass -Force
```

The setting ends when you close the window. Neither command works if Group
Policy sets the execution policy. In that case, ask your administrator.

`Bypass` also skips the "downloaded from the internet" prompt. Under a policy
such as `RemoteSigned`, unblock the downloaded scripts instead. Run this from
a platform folder such as `esxi`:

```powershell
Get-ChildItem -Path .. -Recurse -Filter *.ps1 | Unblock-File
```

## Make checklists for STIG Viewer

`common/make-ckl.py` writes one checklist (`.cklb`) for each device under test, in the format of DISA STIG Viewer 3, named `<device>_EIE_<Product>_Y<yy>M<mm>.cklb`. It follows DISA's Cisco IOS XE Switch package, whose NDM, L2S, and RTR STIGs a reviewer holds in one checklist: each SRG (each benchmark) that a lab tests on the device is a STIG of its own in the checklist, with every rule of that SRG, its check text, and its fix text. A requirement that two SRGs share is a rule of each. `--per-srg` writes one checklist for each device and SRG instead, as the script did before 2026-12-09. The script takes three things:

- **The results file.** On the Lab Selector, click **Download results (CSV)**. Without a loaded `PROGRESS.md`, every requirement is *not tested* and every rule of the checklists is Not Reviewed.
- **The benchmark files of DISA.** Get the SRG zips, or the whole SRG and STIG library, from the DoD Cyber Exchange. The script reads the zips as they are and downloads nothing. The labs use five SRGs: Layer 2 Switch, Network Device Management, Router, AAA Services, and Central Log Server. The AAA Services SRG applies to the AAA server, not to a FortiSwitch, so its benchmark is archived: it is in neither the FortiSwitch package nor its checklist, and `--include-archived` adds it back.
- **The lab chapters.** They are in `walkthroughs/` beside `common/`, and `common/lab-catalog.json` names them. The script reads from them which lab is a gap lab and how the crosswalk aligns a requirement.

```text
python common/make-ckl.py --results lab201-results.csv --disa <folder with the zips of DISA> --lab-values LAB-VALUES.md --out checklists
```

`--lab-values` takes the `LAB-VALUES.md` of the Lab Selector zip. It gives the checklists the host names of the two switches and the addresses of the other hosts. `--asset "Access switch=sw-648f-1,10.200.0.11"` sets the host name and the address of one device. The checklists are marked UNCLASSIFIED unless `--marking` gives another marking, such as `--marking CUI`, or `--marking ""` for none. `--format ckl` writes `.ckl` files, the XML format of STIG Viewer 2, and `--format both` writes both kinds. `--package-date 2026-12` sets the date tag of the names. The script prints each checklist with a count of its statuses, and it writes the same list to `checklists-summary.txt`.

A lab result becomes a status in this way:

| Result of the lab | What the lab chapters say | Status |
| --- | --- | --- |
| pass | The product meets the requirement | Not a Finding |
| pass | The product meets part of it (alignment *Partial*) | Open |
| pass | Gap lab: the product cannot meet it | Open |
| pass | Gap lab, alignment *Not applicable* | Not Applicable |
| fail | Anything | Open |
| blocked, skipped, or not tested | Anything | Not Reviewed |

A gap lab passes when it shows that the setting is absent and that the compensating control works. So its pass is a finding for the requirement. The finding details of a rule name the lab, the date, the device, the evidence, and the reason for the status. The comments name the lab that tests the rule. A rule that no lab tests on the device stays Not Reviewed.

Read this before you use a checklist:

- **One file, several STIGs.** STIG Viewer 3 shows each SRG of a `.cklb` as a STIG of its own, and a `.ckl` holds one `<iSTIG>` for each. No such file had been opened in STIG Viewer 2 or 3 when this was written.

- **A status is a proposal.** It says what the lab showed on the lab device on the day of the test, and the labs return the device to its baseline afterward. Read the finding details and the lab before you sign a checklist.
- **Two requirements have no rule.** `SRG-NET-000331-L2S-000001` and `SRG-NET-000332-L2S-000002` come from the Cisco NX-OS STIG and are no rules of the Layer 2 Switch SRG, so no checklist has them. The script names every such requirement.
- **DISA publishes no schema for `.cklb`.** The script follows a file that STIG Viewer 3 saved: the same keys in the same order, and the same values in the fields of a rule. It checks each `.ckl` file against the checklist schema 2.5 of STIG Viewer 2. No checklist had been opened in STIG Viewer when this was written, so open one before you rely on them.
- **The zip of the Lab Selector does not hold this script.** It is in the published folder and in the zip of the scripts, with the catalog and the lab chapters that it needs.

## Make benchmarks for the lab products

DISA publishes no STIG for FortiSwitch, FortiAnalyzer, FortiManager, or FortiClient and EMS. So a checklist from an SRG shows the general check text and fix text of the SRG. `common/make-xccdf.py` writes a benchmark (an XCCDF file) for each lab chapter that has requirement rows, ten in all. A rule of such a benchmark is one requirement, with the steps of its lab in place of the general texts. The benchmarks of a product make one package, as DISA packages the STIGs of a Cisco switch:

- `EIE_<Product>_Y<yy>M<mm>_STIG/` and a zip of the same name: one benchmark for each SRG tag (`EIE_FortiSwitch_NDM_V1R1_Manual-xccdf.xml`, with `L2S`, `RTR`, `CLS`, and the others), each with its own identifier, version, and release, titled like *EIE FortiSwitch NDM Lab Benchmark*, an `_Overview.md` that says how to load the package, and a `_Revision_History.md`. The date tag comes from the benchmark date, or from `--package-date`.
- `EIE_<Product>_archive/`: the benchmarks of archived chapters, such as `EIE_FortiSwitch_AAA_V1R1_Manual-xccdf.xml`, with a `README.md` that says why. `make-ckl.py` and `make-stig-doc.py` leave them out unless `--include-archived` is given.

The published `checklists/` folder of Volumes CCI, CCII, and CCIII holds the package, its zip, the archive of Volume CCI, and the `.cklb` and `.ckl` of each device.

```text
python common/make-xccdf.py --disa <folder with the zips of DISA> <a STIG zip such as U_Cisco_NX-OS_Switch_Y26M07_STIG.zip> --out benchmarks
python common/make-ckl.py --results lab201-results.csv --disa benchmarks --lab-values LAB-VALUES.md --out checklists
```

The first command writes the benchmarks. The second one writes checklists from them, because `--disa` names their folder in place of the folder of DISA; it reads the packages in it and, with `--include-archived`, the archive folders. A rule takes these things from its lab:

| Part of the rule | Where it comes from |
| --- | --- |
| Group title | The SRG ID of the row, as in a STIG of DISA |
| STIG ID | The product, the SRG, and a number by tens in the order of the SRG IDs, as DISA numbers them: `FSW-L2-000010`, `FSW-ND-000010`, `FSW-RT-000010`, `FSW-AA-000010` |
| Vuln ID and Rule ID | The product and the SRG ID (`V-FSW-NET-000362-L2S-000025`). DISA issues the numeric IDs, so a lab benchmark does not take one |
| Title | The *Requirement* cell of the row |
| Severity | The *CAT* cell of the row |
| Discussion | The goal of the lab and the alignment in the crosswalk |
| Check text | *Uses*, *Positive test*, *Negative test*, and *Evidence* of the lab, and what a pass means |
| Fix text | *Configure* of the lab |
| CCI numbers | The SRG rule of DISA, when `--disa` is given. A requirement that no SRG given still holds takes them from a STIG of DISA given with `--disa` that does |
| Legacy IDs | The Rule ID and Vuln ID of that rule of DISA, without the revision (`SV-206647`, `V-206647`), so a checklist item leads back to it |

`--disa` is optional. Without it the rules have no CCI numbers and no discussion from the SRG. `--release` and `--date` set the release number and the benchmark date. With `--walkthroughs`, the script reads the chapter copies of a Lab Selector zip, so the texts hold the addresses of that build.

Read this before you use a benchmark:

- **It is not a STIG.** These benchmarks are the work of this encyclopedia, and DISA has not reviewed them. The title and the description of each one say so. Do not present one as guidance of DISA.
- **A rule holds the whole lab.** A lab tests several requirements, so the rules of one lab share their check text and their fix text.
- **The identifiers are not DISA's.** A group is named `V-`, a product code, and the SRG ID, such as `V-FSW-NET-000148-L2S-000015`. No Vuln ID of DISA has that form.
- **Not opened in STIG Viewer.** Each file is valid against the XCCDF 1.1.4 schema and has the layout of a benchmark of DISA, and the stylesheet that DISA ships with a STIG renders every rule of it. No benchmark had been opened in STIG Viewer when this was written.
- **`make-xccdf.py` needs `make-ckl.py` beside it.** It uses its readers for the lab chapters and for the files of DISA.

### Read the benchmarks as STIG checklist items

`common/make-stig-doc.py` lays out every rule of a benchmark as STIG Viewer shows an item of a STIG: Group ID, Rule ID, STIG ID, SRG ID, Severity, Legacy IDs, Classification, Rule Title, Discussion, Check Text, Fix Text, and each CCI with its definition and the NIST SP 800-53 controls it maps to. It writes a Markdown file and an HTML file beside each benchmark.

```text
python common/make-stig-doc.py --benchmarks benchmarks --cci U_CCI_List.zip
python common/make-stig-doc.py --benchmarks benchmarks --cci U_CCI_List.zip --only FortiSwitch --chapters <the volumes folder of the repository>
```

A benchmark holds the CCI numbers but not their definitions, and STIG Viewer reads those from the CCI list of DISA. So does this script: download `U_CCI_List.zip` from the DoD Cyber Exchange and name it with `--cci`. Without it an item shows its CCI numbers only. A checklist (.ckl or .cklb) has no field for a CCI definition either; STIG Viewer shows it from its own copy of the list.

With `--chapters`, the script also writes a *Checklist Items* section into each lab chapter, after *Lab Verification*. There an item gives its fields, the discussion of DISA, and its CCIs, and links to its lab for the check text and the fix text. A new run replaces the section, so run `make-xccdf.py` first. The archived benchmarks are left out, so a chapter whose benchmark is archived keeps the section it has; add `--include-archived` to write it again.

## What is in `common/`

- `lab201-vms.json` lists the thirteen machines, their sizes, networks, and IPv4
  addresses. The IPv6 addresses are derived from the IPv4 addresses.
- `flavors.json` lists the Linux flavors (Ubuntu, Debian, Rocky, Alma, Fedora, Red Hat, and the hardened Ubuntu and Red Hat), their package names, and which machine types each can run. Windows 11, Windows Server, Linux Mint, and Tiny Core install from an ISO you supply, and are available on Proxmox VE, ESXi, vCenter, and VxRail. A flavor can set a minimum size (`min`). A disk cannot be smaller than its cloud image, so Rocky Linux, AlmaLinux, and Red Hat set a 10 GB disk and Fedora sets 5 GB, and the Lab Selector raises a smaller machine to that size. The scripts never shrink a disk: when a manifest asks for less than the image holds, the machine keeps the size of the image.
- `resolve-image.py` finds, downloads, and checks the cloud image for a flavor.
- `make-seed.py` writes the cloud-init files (and, with `--iso`, a seed ISO) for
  each machine, or with `--wsl` the provisioning script for a WSL host.
- `make-ckl.py` writes checklists for DISA STIG Viewer from the results file of
  the Lab Selector and the benchmark files of DISA. `lab-catalog.json` names the
  lab chapters that it reads.
- `make-xccdf.py` writes benchmarks (XCCDF files) for the lab products from the
  lab chapters. They are not STIGs.
- `make-stig-doc.py` lays out the rules of those benchmarks as STIG checklist
  items, with the CCI definitions of DISA, in Markdown and HTML files and in the
  lab chapters.

The published copy of this folder also has `diagrams/lab-topology.svg` and `lab-topology.png`, the Chapter 999 network diagram. The site build adds them, so they are not in the repository copy of this folder. The zip that the Lab Selector makes holds a picture of your own build in their place, which the page draws.

Check the downloaded files against `SHA256SUMS` in this folder.

## What these scripts do not do

They create the machines. They do not configure the switches, the services
(RADIUS, syslog, NTP, and the rest), or the routing peers' protocols. Those are
Chapter 999 and the requirement labs in Chapters 04 to 07. They also do not
create the console server or the physical test endpoints.

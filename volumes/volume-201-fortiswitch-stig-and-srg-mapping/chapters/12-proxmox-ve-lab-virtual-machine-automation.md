# Chapter 12: Automating the Lab Virtual Machines on Proxmox VE

## Learning Objectives

- Create the Linux bridges the lab needs on a Proxmox VE node, including two VLAN-aware trunk bridges, and say why the two trunk NICs must not share one host bridge.
- Run `deploy-lab201-proxmox.sh` to download the cloud image, render the seeds, create the thirteen machines with `qm`, and start them.
- Explain how the cloud-init snippets (`--cicustom`) carry the lab's addresses, and check them with `qm cloudinit dump`.
- Remove the build NICs, take the `baseline-201` snapshots, and delete the lab.
- Name what is the same and what is different from the VMware chapters.

## Theory and Architecture

### What is the same and what is different

The thirteen machines, their sizes, addresses, and cloud-init content are the same as in [Chapter 09](09-esxi-7-8-and-9-lab-virtual-machine-automation.md), and the script reads the same manifest and uses the same seed tool. Proxmox VE differs in how it does the work.

| Item | VMware chapters | Proxmox VE |
| --- | --- | --- |
| Tool | PowerCLI on a workstation | `qm` and `pvesm` on the node, as `root` |
| Networks | Virtual switches the script creates | Linux bridges that **you** create beforehand |
| VLAN tags | Port groups (Chapter 09, 10) or the guest (Chapter 11) | The bridge adds them: `tag=<VLAN>` on a VLAN-aware bridge |
| Cloud-init | A seed ISO on a CD drive | Proxmox's own cloud-init drive, with the seed files as **snippets** |
| Guest tools | `open-vm-tools` | `qemu-guest-agent` |
| Disk import | OVA import | The qcow2 cloud image, imported with `import-from` |

### Bridges

Proxmox puts VMs on Linux bridges defined in `/etc/network/interfaces`. The script does not change the host network, because a wrong change there cuts you off from the node. It checks that the bridges exist and that the two trunk bridges are VLAN-aware, then uses them. Create five bridges:

| Bridge | Default name | Ports | VLAN-aware | Purpose |
| --- | --- | --- | --- | --- |
| Trunk T1 | `vmbr2` | The NIC that cables to `sw-648f-1` | Yes | VLAN-tagged lab machines and `gw-201`'s first trunk |
| Trunk T2 | `vmbr3` | The NIC that cables to `sw-2048f-1` | Yes | `gw-201`'s second trunk and the T2 links of the peers |
| Out-of-band | `vmbr1` | The NIC that cables to the switch management ports | No | Segment 0 |
| WAN (build) | `vmbr0` | Your existing uplink | As is | The build adapters and the gateway's uplink |
| Segment 12 | `vmbr4` | None | No | Internal link between `rtr-peer-1` and `mcast-src-201` |

An example for the two trunk bridges and the internal bridge, in `/etc/network/interfaces` (replace the NIC names):

```text
auto vmbr2
iface vmbr2 inet manual
    bridge-ports enp3s0
    bridge-stp off
    bridge-fd 0
    bridge-vlan-aware yes
    bridge-vids 2-4094

auto vmbr3
iface vmbr3 inet manual
    bridge-ports enp4s0
    bridge-stp off
    bridge-fd 0
    bridge-vlan-aware yes
    bridge-vids 2-4094

auto vmbr4
iface vmbr4 inet manual
    bridge-ports none
    bridge-stp off
    bridge-fd 0
```

Apply it with `ifreload -a`, from the node's console or a session that does not use those NICs.

**Do not put both trunk NICs in one host bridge.** `gw-201` already bridges T1 and T2 inside the guest (as in Chapter 09), so a host bridge that also joins them is a Layer 2 loop.

### Cloud-init on Proxmox

The script creates a cloud-init drive (`--ide2 <storage>:cloudinit`) for each machine and points Proxmox at three snippet files with `--cicustom`: `user=`, `network=`, and `meta=`. The files come from `make-seed.py` (`--guest-agent qemu --tagging hypervisor`) and are copied to the node's snippets directory, as `lab201-<machine>-user.yml` and so on. A custom `user=` snippet **replaces** the user configuration Proxmox would generate from its own settings, so set nothing in the Cloud-Init tab of the web interface for these machines. Proxmox can show what a machine will receive:

```bash
qm cloudinit dump 20102 user
qm cloudinit dump 20102 network
```

The snippets directory belongs to a storage with the **Snippets** content type. The default `local` storage has the directory (`/var/lib/vz/snippets`), but the content type may be off. Turn it on under Datacenter, Storage, `local`, Content.

### Machine numbers

Machines get IDs from `--vmid-base` plus their position in the manifest, so with the default 20100 `gw-201` is 20101, `svc-201a` is 20102, and `attacker-201` is 20112. Pick a base whose range is free.

### Versions

The script uses `qm set ... --scsi0 <storage>:0,import-from=<image>`, which imports a disk image in one step. It was written for Proxmox VE 8.1 and later, which includes the 9.x releases. On an older node, the two-step `qm importdisk` and `qm set` form is needed instead. Check `pveversion` first.

## Design Considerations

- **Bridges are a prerequisite.** Creating them is a host network change, so it stays a manual step, with the example above.
- **Trunk VLAN lists.** `gw-201`'s two trunk NICs use `trunks=2-4094` on the VLAN-aware bridges, so all VLANs pass. VLAN 1 is not trunked. If your switch uses VLAN 1 anywhere, change the script.
- **VLAN-tagged machines.** Other machines get `tag=<VLAN>` on `vmbr2` or `vmbr3`, so they see untagged frames, as with VST on ESXi.
- **Firewall.** The script sets `firewall=0` on every NIC. The Proxmox firewall's MAC and IP filters would block the gateway's bridging. Use the lab's own `nftables` on `gw-201` for filtering.
- **CPU type.** The machines use `x86-64-v2-AES`, which Ubuntu 24.04 needs or better, and which lets them move between nodes of different generations. Use `host` for speed if you do not migrate.
- **Storage.** `--storage` receives the disks and the cloud-init drives. `local-lvm` is typical. Use a directory or ZFS storage if you prefer.
- **Images and flavors.** Each machine can use its own Linux flavor. `resolve-image.py` finds the newest published image for each flavor in use, downloads it, and checks it against the publisher's checksum, removing the file on a mismatch. Proxmox VE imports qcow2 images directly, so every published flavor works here without conversion.
- **Idempotence.** A machine whose ID exists is skipped. A rerun after a failure carries on.
- **A machine is its ID and its name.** The script finds a machine by its VM ID (`--vmid-base` plus its place in the manifest) and checks that the machine with that ID has the manifest's name. When the ID holds a machine with another name, a deploy stops before it makes anything, and `status`, `remove-build-nics`, `snapshot`, `restore`, and `remove` leave that machine alone and say so. Without the check, `remove` would destroy whatever machine had the ID.

## Implementation and Automation

### What the script does, in order

1. Checks that it runs where `qm`, `pvesm`, `python3`, and `curl` exist.
2. Checks that each bridge exists and that the two trunk bridges are VLAN-aware.
3. Finds the snippets directory with `pvesm path`, and stops if the storage has no snippets content type.
4. Downloads and checks the image.
5. Renders the seeds into `--workdir`.
6. For each machine: copies the three snippets, runs `qm create` with the CPU, memory, and one `--netN` for each manifest adapter (`virtio=<MAC>,bridge=<bridge>,tag=<VLAN>`, or `trunks=` for a trunk), imports the disk, resizes it, adds the cloud-init drive, sets the boot order, and sets `--cicustom`.
7. Starts `gw-201` first, then the rest.

### Options

| Option | Meaning |
| --- | --- |
| `--ssh-key FILE` | Public key for `labadmin` (repeatable). Required for `deploy`. |
| `--action` | `deploy` (default), `check`, `status`, `remove-build-nics`, `snapshot`, `restore`, or `remove`. `check` tests what a deploy needs on the node and changes nothing. `snapshot` takes the baseline snapshot of every machine, and refuses while a machine still has its build NIC (`net0`). `restore` rolls every machine back to that snapshot and starts it, the gateway first. |
| `--wait`, `--wait-minutes N` | With `--action status`: keep checking until every machine reports that its first boot has finished, for at most N minutes (30 by default). |
| `--snapshot-name NAME` | The snapshot that `snapshot` and `restore` use (default `baseline-201`). |
| `--storage`, `--snippets-storage` | Storage for disks and storage for snippets. |
| `--bridge-wan`, `--bridge-oob`, `--bridge-t1`, `--bridge-t2`, `--bridge-mcast` | The bridge for each network. |
| `--vmid-base` | The ID offset (default 20100). |
| `--workdir` | Where the images and the rendered seeds go (default `/var/tmp/lab201`). |
| `--rhel-image FILE` | The Red Hat Enterprise Linux 10 qcow2 image, needed for the `rhel-10` flavors. |
| `--license-file FILE` | JSON file with keys to apply: Red Hat, Ubuntu Pro, a Windows product key, and a Proxmox subscription key (Chapter 09). |
| `--iso FLAVOR=VOLUME` | The install ISO of a Windows, Linux Mint, or Tiny Core flavor, as a Proxmox volume such as `local:iso/Server2025.iso` (repeatable). |
| `--iso-sum FLAVOR=CHECKSUM` | The checksum that the publisher of that ISO gives (repeatable). `check` and `deploy` compare the file with it and stop when it differs. SHA-256, SHA-512, SHA-1, and MD5 are told apart by their length. |
| `--iso-storage NAME` | Storage with the `iso` content type, where the script puts each machine's answer-file CD (default `local`). |
| `--dry-run` | Print each command instead of running it. |

## Validation and Troubleshooting

| Check | Command | Expected |
| --- | --- | --- |
| The node is ready | `./deploy-lab201-proxmox.sh --action check --ssh-key ~/lab201.pub` | `Ready`, or a line for each thing to fix |
| The first boot finished | `./deploy-lab201-proxmox.sh --action status --wait` | Thirteen machines with `ok`. The guest agent runs `lab201-status` in each machine. A Rocky, AlmaLinux, Fedora, or Red Hat machine shows `unknown`, because its agent runs no commands |
| Cloud-init finished | In a guest: `lab201-status`, then `cloud-init status --long` | A line that starts `lab201 ok`, and `status: done` |
| The seed is what you expect | `qm cloudinit dump 20102 network` | The netplan for `svc-201a` with its MAC addresses |
| Guest agent | `qm agent 20102 ping` | No error once the agent runs |
| Addresses | In a guest: `ip -br addr` | The Chapter 999 addresses |
| Tags on the trunk | On `gw-201`: `sudo tcpdump -e -n -i nic2 vlan` | Tagged frames from the switch |

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| `Bridge vmbr2 is not VLAN-aware` | `bridge-vlan-aware yes` missing | Add it and run `ifreload -a` |
| `Storage local has no snippets content type` | Snippets not enabled | Enable the content type on the storage |
| `qm set ... import-from` is not accepted | Proxmox VE older than the script expects | Upgrade, or use `qm importdisk` |
| `its image is <SIZE>, larger than the <N> GB the manifest asks for` | The manifest asks for a disk smaller than the cloud image of the flavor. Every machine has at least 10 GB, the size of the Ubuntu OVA, so this comes only from a smaller size set with **Override** or from a larger image | Nothing to fix. A disk cannot shrink, so the machine keeps the size of the image. The Lab Selector raises such a disk to the image size for you |
| A machine boots with the wrong network settings | A custom snippet was ignored or overridden | Compare `qm cloudinit dump` with the snippet; clear fields in the web interface's Cloud-Init tab |
| `gw-201` passes no tagged frames | `trunks=` did not apply, or the bridge is not VLAN-aware | Run `bridge vlan show dev tap20101i2`; check the NIC line with `qm config 20101` |
| The lab loops or floods | Both trunk NICs were put in one host bridge | Give each NIC its own bridge |
| A Rocky, AlmaLinux, or RHEL 10 machine shows nothing after `Probing EDD` and never boots | The CPU model is below x86-64-v3, which Red Hat 10 requires | The script sets `x86-64-v3` for these flavors. Check `qm config` for `cpu:`, and use `host` if the physical CPU is older than v3 |
| A machine has its lab addresses but never installs its packages, and the guest agent never starts | The build NIC has no DHCP or no internet. With the lab default route ahead of the build NIC's, a machine also sends package traffic to a gateway that is not built yet | Point `--bridge-wan` at a bridge with DHCP and internet (the host's management bridge works). The build NIC's default route has metric 50, so it wins until you remove it |

## Security and Best Practices

- **Run as root, review first.** The script needs `root` on the node. Read it, run it with `--dry-run`, and do not run it on a production cluster node that you cannot afford to disturb.
- **Keep the build NIC short-lived.** `--action remove-build-nics` removes `net0` from every machine. That is the only NIC on the WAN bridge, and for `gw-201` it is also the uplink, so the gateway loses its internet access too. Run it when the packages are in, and put its first NIC back with the same MAC address, so the seed's netplan still matches it (`qm set 20101 --net0 virtio=00:50:56:2d:01:00,bridge=vmbr0,firewall=0`), when you next need packages. When the manifest has `uplink` (the **Uplink** box of the Lab Selector, [Chapter 09](09-esxi-7-8-and-9-lab-virtual-machine-automation.md)), `remove-build-nics` and `snapshot` leave `net0` of the gateway in place, because it is the uplink to the external firewall.
- **Snippet permissions.** Snippets are readable by anyone who can read the storage. They hold public keys and, if you set one, a password hash. Do not put secrets in them, and delete them at the end.
- **Cloud-init privilege.** Treat the Proxmox permission that lets a user edit cloud-init settings as administrator access to the guests, because the settings run as root on first boot.
- **Firewall on the host.** Keep the node's management interface off the lab bridges and behind the Proxmox firewall or your network firewall.
- **Updates.** Keep Proxmox VE patched, because lab machines with test attacks run on the same kernel as the node.

## References and Knowledge Checks

**References:**

- Proxmox VE documentation, the `qm` manual and the Cloud-Init Support chapter (`cicustom`, snippets, `qm cloudinit dump`).
- Proxmox VE documentation, Network Configuration: Linux bridges, VLAN-aware bridges, and `ifreload`.
- Canonical, [Ubuntu cloud images](https://cloud-images.ubuntu.com/noble/current/) (the qcow2 `.img` and `SHA256SUMS`).
- Cloud-init documentation, NoCloud data source and network configuration version 2.
- [Chapter 09](09-esxi-7-8-and-9-lab-virtual-machine-automation.md) for the manifest, seeds, and the gateway bridge, and [Chapter 999](999-shared-lab-infrastructure.md) for the lab.

**Knowledge checks:**

1. Why does the script refuse to create the bridges itself?
2. What happens if you put the T1 and T2 NICs in a single VLAN-aware host bridge as well as bridging them in `gw-201`?
3. What does a custom `user=` snippet replace, and how do you see what a machine will get?
4. Why does `gw-201`'s trunk NIC use `trunks=` and not `tag=`?
5. Which command removes a machine's build NIC, and what happens to the gateway's internet access afterward?

## Hands-On Lab

**Prerequisites.** A Proxmox VE 8.1 or later node with 24 GiB of free memory, 270 GB of storage, and four NICs for the lab (T1, T2, out-of-band, WAN), root access, `python3` (installed by default), the lab-scripts zip unpacked on the node (for example in `/root/lab201`), and an SSH key pair on your workstation. Switch-side configuration is Chapter 999, Lab 999.3 and later.

### Lab 12.1: Create the bridges

1. Add the bridge blocks above for T1, T2, out-of-band, and segment 12, using your NIC names, to `/etc/network/interfaces`, and run `ifreload -a` from the console.
2. Enable the Snippets content type on the `local` storage.
3. Check: `bridge vlan show` lists VLANs 2 to 4094 on `enp3s0` and `enp4s0` (or your names).

**Expected result.** Each bridge exists, and both trunk bridges report VLAN filtering on.

### Lab 12.2: Build the lab

1. Copy your public key to the node, change to the `proxmox` folder, and run the readiness check, then a dry run. Neither changes anything:

   ```bash
   ./deploy-lab201-proxmox.sh --action check --ssh-key ~/lab201.pub
   ./deploy-lab201-proxmox.sh --ssh-key ~/lab201.pub --dry-run
   ```

2. Read the output, then run it without `--dry-run`. Add the `--bridge-…` options if your bridge names differ.
3. Run `./deploy-lab201-proxmox.sh --action status --wait`. It ends when every machine reports that its first boot has finished. Then check `qm cloudinit dump` and `cloud-init status --long` for three machines.

**Expected result.** Thirteen running machines with `ok`, the Chapter 999 addresses, and cloud-init `done`.

### Lab 12.3: Remove the build NICs and take the baseline

1. Run `./deploy-lab201-proxmox.sh --action remove-build-nics`. It removes `net0` from every machine, including the gateway.
2. Snapshot every machine. The script refuses, and names the machines, if one of them still has `net0`:

   ```bash
   ./deploy-lab201-proxmox.sh --action snapshot
   ```

3. Between labs, return every machine to that snapshot. It discards what changed on the machines since the snapshot and starts them, the gateway first:

   ```bash
   ./deploy-lab201-proxmox.sh --action restore
   ```

   A machine that restarts without its build NIC reports `cloud-init-notes=recoverable-errors` in its status line, because cloud-init can no longer find that NIC. The machine is still `ok`.

**Negative test.** From `static-1`, run `curl -m 5 https://cloud-images.ubuntu.com`. It must fail.

**Evidence.** The `status` output, `qm cloudinit dump 20102 network`, a tagged `tcpdump` capture on `gw-201`, and the failed `curl`.

### Cleanup

Run `./deploy-lab201-proxmox.sh --action remove`, delete the snippet files (`/var/lib/vz/snippets/lab201-*`), and delete `/var/tmp/lab201`.

## Lab Verification

Complete this sign-off once Labs 12.1 to 12.3 have been run end to end on a real Proxmox VE node with a real switch trunk. One machine (`ca-201`) was built, checked, and removed with the script on Proxmox VE 9.2.9 for Ubuntu 24.04 and 26.04, Debian 13, Rocky 10, AlmaLinux 10, and Fedora 43. Those tests confirmed the `import-from` disk import, the `--cicustom` snippets, the cloud-init drive, the guest agent, the lab addresses (IPv4 and IPv6), and the `status`, `remove-build-nics`, and `remove` actions. It used the host's management bridge for the build NIC and an isolated bridge for the lab NIC, so it did not test the gateway, the `trunks=2-4094` range, VLANs on a real trunk, the other eleven machines, or the hardened, Red Hat subscription, and ISO flavors.

A later run on Proxmox VE 9.2 built all twelve machines (eleven on Ubuntu 24.04, and `static-2` on Rocky Linux 10) and ran the `check`, `status --wait`, `remove-build-nics`, `snapshot`, and `restore` actions. The status read `ok` from each Ubuntu machine through the guest agent, with its counts of packages and services, and `unknown` from the Rocky machine, whose guest agent runs no commands. A service stopped by hand showed as `failed`, and `restore` returned that machine to the snapshot. With a manifest that names another machine for a VM ID, `status`, `snapshot`, `remove`, and `deploy` left that ID alone. The checksum check of `--iso-sum` was run with a small test file in the ISO storage, not with an install ISO, and that run found that the script could not locate an ISO storage folder at all, which is now fixed. No ISO flavor has been built yet. A Rocky Linux machine whose manifest asked for an 8 GB disk kept the 10 GB of its image, with a note, and an Ubuntu machine beside it grew to 8 GB. That run used one VLAN-aware bridge for both trunks and the host's management bridge for the build NIC, so VLANs on a real trunk are still untested. A further run with two machines (`static-1` on Ubuntu 24.04 and `static-2` on Rocky Linux 10) tested the order of the baseline steps. `snapshot` refused while the machines had `net0`, named both, and took no snapshot. After `remove-build-nics` it took the snapshots, and after `restore` both machines ran without `net0`. `status --wait` ended by saying that one of the two machines had reported, with a line for the Rocky machine. With `static-1` stopped, it said that one machine was not checked. With a `--vmid-base` that holds no lab machine, it said that no lab machine runs at those VM IDs.

- **Lab verified by:** *pending*
- **Date:** *pending*

## Summary and Completion Checklist

This chapter built the lab on Proxmox VE. The bridges are a manual prerequisite, and the script then creates the thirteen machines with `qm`, tags each adapter on a VLAN-aware bridge, imports the cloud image directly, and passes the shared seeds as cloud-init snippets. `gw-201` bridges the two trunks, so the host must not.

- [ ] Can create VLAN-aware trunk bridges and say why T1 and T2 stay in separate host bridges.
- [ ] Can explain `--cicustom` and check the result with `qm cloudinit dump`.
- [ ] Has run the script with `--dry-run` and then for real.
- [ ] Has removed the build NICs and taken the `baseline-201` snapshots.
- [ ] Can say where Proxmox differs from the VMware chapters.

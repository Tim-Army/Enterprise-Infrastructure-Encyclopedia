#!/usr/bin/env python3
"""Render cloud-init NoCloud seeds for the Volume CCI lab virtual machines.

Reads lab201-vms.json and writes, for each virtual machine, the three files a
NoCloud seed needs (user-data, meta-data, network-config) and, with --iso, a
seed ISO named <vm>-seed.iso with the volume label "cidata".

The addresses come only from the IPv4 values in the manifest and from its
segments list, which gives the IPv4 block of every lab network. An IPv4 address
belongs to the segment whose block holds it, and its host number is its place
in that block. Its IPv6 address is fd00:db8:201::<segment><host number> in
hexadecimal, with a prefix length of 127 for a /31, 128 for a /32, and 120 for
every other network, exactly as in Chapter 999.

Each machine can use its own Linux flavor (flavor in the manifest, or
default_flavor). flavors.json lists the flavors, the package names for each
family (apt or dnf), and which machine types each flavor can run. With
--license-file, a JSON file with keys the scripts apply (a Red Hat activation key
and organization, an Ubuntu Pro token) is read and written into the seeds of the
machines that need them. The file is never printed.

Flavors that install from an ISO (Windows, Linux Mint, Tiny Core) get different
media instead of cloud-init files: Windows gets autounattend.xml and
lab201-setup.ps1 (the admin password comes from LAB201_WINDOWS_ADMIN_PASSWORD
and is written into the answer file, so delete the media after the first boot),
Linux Mint gets lab201-firstlogin.sh, and Tiny Core gets lab201-tc.sh. With --iso
these go on a CD labeled LAB201 that the platform script attaches beside the
install ISO.

The passwords come from environment variables: LAB201_CONSOLE_PASSWORD (console
and sudo), LAB201_WINDOWS_ADMIN_PASSWORD, and, for a hardened flavor, either
LAB201_ADMIN_PASSWORD_HASH (a crypt hash) or LAB201_ADMIN_PASSWORD, which is
turned into a SHA-512 crypt hash here. LAB201_PROMPT names the ones to ask for
instead, with hidden input, as a comma-separated list of console, windows,
hardened, and key.

An SSH public key file that does not exist is made with --make-keys: its folder
is created and ssh-keygen makes an Ed25519 key pair, with the passphrase in
LAB201_SSH_KEY_PASSPHRASE (none when it is empty or unset), or asked for when
LAB201_PROMPT names key. With --preview a missing key is left out instead, so a
preview changes nothing.

Only the Python standard library is needed, except for --iso, which uses the
pycdlib package (pip install pycdlib) or, if it is missing, xorriso,
genisoimage, or mkisofs from the PATH.
"""

import argparse
import base64
import getpass
import hashlib
import ipaddress
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from xml.sax.saxutils import escape as xml_escape

HERE = os.path.dirname(os.path.abspath(__file__))
V6_PREFIX = "fd00:db8:201::"
# The IPv4 block of each lab network of the manifest, by segment number. configure() fills it.
SEGMENTS = {}
# The segment of the lab services in Chapter 999 (Lab-Services). The DHCP server has no scope there, and the
# gateway address of that segment is the DNS server that the scopes hand out.
SERVICES_SEGMENT = 2
# The MTU of a VLAN interface that the machine tags itself. A hypervisor's bridge to a physical NIC (VMware
# Workstation's bridged network, for one) can drop a full 1500-byte frame once the guest adds the 4-byte tag,
# which breaks TLS and SFTP to the lab switches (Lab 202, 2026-12-09). 1496 leaves room for the tag.
GUEST_VLAN_MTU = 1496
# The other segments that the firewall of the gateway names (Lab 999.1): the switches are managed from the
# out-of-band network and from Switch-Mgmt, and the administrator workstation is in Admin.
MGMT_SEGMENTS = (0, 4)
ADMIN_SEGMENT = 3
# The segment of the static test hosts (static-1, static-2, attacker-201). Their NTP requests to the lab
# servers need the rule that the firewall names for it (Lab 999.2 step 2).
STATIC_SEGMENT = 7
# The DHCP scope of a user segment: its first and its last host number (Chapter 999).
DHCP_SCOPE = (3, 9)
# Set from the environment in main(). A plain-text password for the admin user at the console and for sudo.
OPTIONS = {"console_password": None}
FLAVOR_DATA = {"default": "ubuntu-24.04", "role_keys": [], "families": {}, "flavors": {}}

NFT_RULES = """#!/usr/sbin/nft -f
flush ruleset
table inet lab201 {
  set svc4 { type ipv4_addr; flags interval; elements = { __SVC4__ } }
  set mgmt4 { type ipv4_addr; flags interval; elements = { __MGMT4__ } }
  set static4 { type ipv4_addr; flags interval; elements = { __STATIC4__ } }
  set svc6 { type ipv6_addr; flags interval; elements = { __SVC6__ } }
  set mgmt6 { type ipv6_addr; flags interval; elements = { __MGMT6__ } }
  # TFTP data comes back from a new server port. The helper makes that flow related, so the first rule carries it.
  ct helper tftp-helper { type "tftp" protocol udp; }
  chain forward {
    type filter hook forward priority 0; policy drop;
    # TCP sessions through the gateway fit the smaller MTU of its tagged VLAN interfaces (GUEST_VLAN_MTU).
    tcp flags syn tcp option maxseg size set rt mtu
    ct state established,related accept
    udp dport 69 ct helper set "tftp-helper"
    ip saddr __ADMIN4__ accept
    ip6 saddr __ADMIN6__ accept
    ip saddr @mgmt4 ip daddr @svc4 tcp dport { 22, 389, 514, 636, 6514 } accept
    ip saddr @mgmt4 ip daddr @svc4 udp dport { 69, 123, 161, 162, 514, 1812, 1813, 2055, 4739, 6343 } accept
    ip saddr @static4 ip daddr @svc4 udp dport 123 accept
    ip6 saddr @mgmt6 ip6 daddr @svc6 tcp dport { 22, 389, 514, 636, 6514 } accept
    ip6 saddr @mgmt6 ip6 daddr @svc6 udp dport { 69, 123, 161, 162, 514, 1812, 1813, 2055, 4739, 6343 } accept
    ip saddr @svc4 ip daddr @mgmt4 accept
    ip6 saddr @svc6 ip6 daddr @mgmt6 accept
    icmp type echo-request accept
    icmpv6 type { echo-request, nd-neighbor-solicit, nd-neighbor-advert } accept
  }
}
"""

SYSCTL_FORWARD = "net.ipv4.ip_forward=1\nnet.ipv6.conf.all.forwarding=1\n"
# For a gateway that keeps its uplink. Without these two lines a Linux router answers ARP for any of its addresses on
# every NIC, so a network that reaches two of its NICs could send to the uplink address through the other one.
SYSCTL_UPLINK = ("# The gateway answers ARP for an address only on the NIC that has it, and announces an address from its own NIC.\n"
                 "net.ipv4.conf.all.arp_ignore=1\nnet.ipv4.conf.all.arp_announce=2\n")

# The first line this script prints is "lab201 STATE NAME details". STATE is running (the first boot is not
# finished), ok, or failed. The platform scripts read that line for --action status. The lists of packages and
# units are filled in for each machine.
STATUS_SCRIPT = """#!/bin/sh
# Written by make-seed.py. Says whether this machine's first boot finished and its lab services run.
# Usage: lab201-status [--publish]
#   --publish also hands the first line to a VMware hypervisor as guestinfo.lab201 (needs root).
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin; export PATH
NAME=__NAME__
PKG_TOOL=__PKG_TOOL__
PKGS="__PKGS__"
UNITS="__UNITS__"
# 0 on a hardened flavor, where the STIG can stop a lab service on purpose: the unit is then only named.
UNIT_FAIL=__UNIT_FAIL__
has_pkg() {
  if [ "$PKG_TOOL" = dnf ]; then rpm -q "$1" >/dev/null 2>&1 || rpm -q --whatprovides "$1" >/dev/null 2>&1
  else dpkg-query -W -f='${Status}' "$1" 2>/dev/null | grep -q 'install ok installed'; fi
}
long=$(cloud-init status --long 2>/dev/null)
ci=$(printf '%s\\n' "$long" | sed -n 's/^status: *//p' | head -n 1)
[ -n "$ci" ] || ci=unknown
ext=$(printf '%s\\n' "$long" | sed -n 's/^extended_status: *//p' | head -n 1)
total=0; have=0; missing=""
for p in $PKGS; do
  total=$((total + 1))
  if has_pkg "$p"; then have=$((have + 1)); else missing="$missing,$p"; fi
done
utotal=0; uok=0; inactive=""
for u in $UNITS; do
  utotal=$((utotal + 1))
  if systemctl is-active --quiet "$u" 2>/dev/null; then uok=$((uok + 1)); else inactive="$inactive,$u"; fi
done
srcfail=$(sed -n 's/^source_build_failed=//p' /etc/lab201-vm 2>/dev/null | tr '\\n' ',' | sed 's/,$//')
detail="packages=$have/$total services=$uok/$utotal cloud-init=$ci"
case "$ext" in *degraded*) detail="$detail cloud-init-notes=recoverable-errors" ;; esac
if [ ! -f /var/lib/cloud/instance/boot-finished ] && [ "$ci" != error ]; then
  state=running
else
  state=ok
  [ "$ci" = error ] && state=failed
  if [ -n "$missing" ]; then state=failed; detail="$detail missing=${missing#,}"; fi
  if [ -n "$inactive" ]; then detail="$detail inactive=${inactive#,}"; [ "$UNIT_FAIL" = 1 ] && state=failed; fi
  if [ -n "$srcfail" ]; then state=failed; detail="$detail source_build_failed=$srcfail"; fi
fi
line="lab201 $state $NAME $detail"
echo "$line"
if [ "$state" = failed ]; then
  echo "Look at: sudo cloud-init status --long, and /var/log/cloud-init-output.log"
fi
if [ "$1" = "--publish" ]; then
  stamp=$(date -u +%Y-%m-%dT%H:%MZ)
  if command -v vmware-rpctool >/dev/null 2>&1; then vmware-rpctool "info-set guestinfo.lab201 $line at=$stamp" >/dev/null 2>&1 || true
  elif command -v vmtoolsd >/dev/null 2>&1; then vmtoolsd --cmd "info-set guestinfo.lab201 $line at=$stamp" >/dev/null 2>&1 || true
  fi
fi
[ "$state" != failed ]
"""

STATUS_SERVICE = """[Unit]
Description=Report the lab 201 build state to the hypervisor

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/lab201-status --publish
SuccessExitStatus=1
"""

STATUS_TIMER = """[Unit]
Description=Report the lab 201 build state every minute

[Timer]
OnBootSec=30s
OnUnitActiveSec=1min

[Install]
WantedBy=timers.target
"""


def configure(manifest):
    """Take the IPv6 prefix and the IPv4 block of every lab network from the manifest."""
    global V6_PREFIX, SEGMENTS
    V6_PREFIX = manifest.get("ipv6_prefix", V6_PREFIX)
    if "segments" not in manifest:
        raise SystemExit("make-seed: the manifest has no segments list, so it was made for an older make-seed.py. "
                         "Use the manifest that came with this script, or make the zip again with the Lab Selector.")
    try:
        SEGMENTS = dict((int(s["id"]), ipaddress.IPv4Network(s["ipv4"])) for s in manifest["segments"])
    except (KeyError, TypeError, ValueError) as err:
        raise SystemExit("make-seed: the segments list of the manifest cannot be used: %s" % err)


def load_flavors(path):
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    FLAVOR_DATA["default"] = data.get("default", FLAVOR_DATA["default"])
    FLAVOR_DATA["role_keys"] = data["role_keys"]
    FLAVOR_DATA["families"] = data["families"]
    FLAVOR_DATA["source_builds"] = data.get("source_builds", {})
    FLAVOR_DATA["flavors"] = dict((f["id"], f) for f in data["flavors"])


def flavor_of(manifest, vm):
    fid = vm.get("flavor") or manifest.get("default_flavor") or FLAVOR_DATA["default"]
    if fid not in FLAVOR_DATA["flavors"]:
        raise SystemExit("make-seed: %s uses an unknown flavor %s" % (vm["name"], fid))
    return FLAVOR_DATA["flavors"][fid]


def role_key(role):
    return "routing peer" if role.startswith("routing peer") else role


def rating(flavor, role):
    keys = FLAVOR_DATA["role_keys"]
    key = role_key(role)
    if key not in keys:
        return "y"
    return flavor["roles"][keys.index(key)]


def map_packages(pkgs, flavor):
    """Translate the manifest's package names (Ubuntu names) for a flavor.

    Returns the packages to install, whether a package needs EPEL, and the
    packages the flavor does not have.
    """
    fam = FLAVOR_DATA["families"].get(flavor["family"], {"map": {}})
    mapping = fam.get("map", {})
    epel = set(fam.get("epel_packages", []))
    install, missing, needs_epel = [], [], False
    for p in pkgs:
        target = mapping.get(p, p)
        if target is None:
            missing.append(p)
            continue
        if target not in install:
            install.append(target)
        if (p in epel or target in epel) and flavor.get("epel"):
            needs_epel = True
    return install, needs_epel, missing


def family_of(flavor):
    """The package family record of a flavor. A flavor of an unknown family is treated as an apt one."""
    return FLAVOR_DATA["families"].get(flavor["family"], {"admin_group": "sudo", "map": {}, "install": "apt"})


def source_builds_for(missing, fam):
    """The packages in missing that this family can compile from source, as (name, build record) pairs."""
    out = []
    for p in missing:
        sb = FLAVOR_DATA.get("source_builds", {}).get(p)
        if sb and sb.get("deps", {}).get(fam.get("install")):
            out.append((p, sb))
    return out


def segment_block(seg):
    """The IPv4 block of a lab network of the manifest."""
    if seg not in SEGMENTS:
        raise SystemExit("make-seed: the segments list of the manifest has no block for segment %s" % seg)
    return SEGMENTS[seg]


def segment_gateway(seg):
    """The gateway address of a segment with its prefix length. The gateway is host number 1 (Chapter 999)."""
    net = segment_block(seg)
    return "%s/%d" % (net.network_address + 1, net.prefixlen)


def segment_v6(seg):
    """The IPv6 /120 of a segment."""
    return "%s/120" % ipaddress.IPv6Address("%s%x" % (V6_PREFIX, seg << 8))


def host_of(address):
    """The segment of a lab IPv4 address and its host number, which is its place in the block of the segment."""
    ip = ipaddress.IPv4Address(str(address).split("/")[0])
    for seg, net in SEGMENTS.items():
        if ip in net:
            return seg, int(ip) - int(net.network_address)
    raise SystemExit("make-seed: %s is in no lab network of the segments list of the manifest" % ip)


def uplink_of(manifest, vm):
    """The uplink of this machine to the external firewall, or None.

    The Lab Selector writes "uplink" into the manifest when the build keeps one: "vm" names the gateway, and
    "internet" lists the lab addresses whose traffic the gateway forwards to the uplink. "address", "gateway",
    and "dns" are there when the address was set. Without them the uplink takes its address from DHCP, like a
    build NIC. The uplink is the build NIC of that machine, which the platform scripts then leave in place.
    "masquerade" is true when no external firewall routes back to the lab: the gateway then translates the
    addresses of the machines with internet access to its own uplink address.
    """
    up = manifest.get("uplink") or {}
    return up if up.get("vm") == vm["name"] else None


def uplink_nic(vm):
    """The interface name of the uplink of a machine: its build NIC."""
    for n, nic in enumerate(vm["nics"]):
        if nic.get("build"):
            return "nic%d" % n
    return None


def check_uplink(manifest):
    """Stop with a clear message when the uplink in the manifest cannot be built."""
    up = manifest.get("uplink")
    if not up:
        return
    vm = next((x for x in manifest["vms"] if x["name"] == up.get("vm")), None)
    if vm is None or vm.get("role") != "gateway" or uplink_nic(vm) is None:
        raise SystemExit("make-seed: the uplink names %r, which is not the gateway of this manifest with a build NIC." % up.get("vm"))
    try:
        for a in up.get("internet", []):
            ipaddress.IPv4Address(a)
        if up.get("address") or up.get("gateway"):
            iface = ipaddress.IPv4Interface(up["address"])
            gateway = ipaddress.IPv4Address(up["gateway"])
            if gateway not in iface.network or gateway == iface.ip:
                raise ValueError("the external firewall %s is not another address in %s" % (gateway, iface.network))
            for a in up.get("dns", []):
                ipaddress.IPv4Address(a)
        for x in manifest["vms"]:
            for nic in x["nics"]:
                for a in nic.get("dns", []):
                    ipaddress.IPv4Address(a)
        for a in manifest.get("ntp_servers", []):
            ipaddress.IPv4Address(a)
    except (KeyError, ValueError) as err:
        raise SystemExit("make-seed: the uplink in the manifest cannot be used: %s" % err)


def nft_rules(uplink=None, ifname=None, host_link=None):
    """The firewall of the gateway (Lab 999.1), with the addresses of this build.

    With an uplink to the external firewall, the gateway forwards to it only the traffic of the machines with
    internet access, and lets nothing new in from it. Answers come back through the first rule. The gateway itself
    takes from the uplink only answers, ping, neighbor discovery, and the DHCP answer when its address comes from
    DHCP, so its own services, such as SSH, do not answer there.

    With "masquerade" in the uplink, no external firewall routes back to the lab (the NAT network of VMware
    Workstation, for example), so the gateway translates the addresses of the machines with internet access to
    its own uplink address. That is a table of its own at the end of the file.
    """
    text = NFT_RULES
    for mark, segs in (("SVC", [SERVICES_SEGMENT]), ("MGMT", MGMT_SEGMENTS), ("ADMIN", [ADMIN_SEGMENT]), ("STATIC", [STATIC_SEGMENT])):
        text = text.replace("__%s4__" % mark, ", ".join(str(segment_block(s)) for s in segs))
        text = text.replace("__%s6__" % mark, ", ".join(segment_v6(s) for s in segs))
    # The host link forwards like the Admin segment.
    if host_link and host_link.get("subnet"):
        net = ipaddress.IPv4Network(host_link["subnet"])
        admin = "    ip saddr %s accept\n" % ", ".join(str(segment_block(s)) for s in [ADMIN_SEGMENT])
        text = text.replace(admin, admin + "    ip saddr %s accept\n" % net, 1)
    if uplink and ifname:
        hosts = [str(ipaddress.IPv4Address(a)) for a in uplink.get("internet", [])]
        rules = ["    # The uplink to the external firewall: only the machines with internet access go out, and nothing new comes in."]
        if hosts:
            rules.append('    oifname "%s" ip saddr @inet4 accept' % ifname)
            text = text.replace("  chain forward {\n", "  set inet4 { type ipv4_addr; elements = { %s } }\n  chain forward {\n" % ", ".join(hosts), 1)
        rules += ['    oifname "%s" drop' % ifname, '    iifname "%s" drop' % ifname]
        first = "    ct state established,related accept\n    udp dport 69 ct helper set \"tftp-helper\"\n"
        text = text.replace(first, first + "\n".join(rules) + "\n", 1)
        guard = ["  chain input {", "    type filter hook input priority 0; policy accept;",
                 "    # The gateway itself on its uplink: answers, ping, and neighbor discovery come in, and nothing else that is new.",
                 '    iifname "%s" ct state established,related accept' % ifname]
        if not uplink.get("address"):
            guard.append('    iifname "%s" udp sport 67 udp dport 68 accept' % ifname)
        guard += ['    iifname "%s" icmp type echo-request accept' % ifname,
                  '    iifname "%s" icmpv6 type { echo-request, nd-neighbor-solicit, nd-neighbor-advert } accept' % ifname,
                  '    iifname "%s" drop' % ifname, "  }"]
        text = text.replace("  chain forward {\n", "\n".join(guard) + "\n  chain forward {\n", 1)
        if uplink.get("masquerade") and hosts:
            text = text.rstrip("\n") + "\n" + "\n".join([
                "# No external firewall routes back to the lab, so the gateway translates the machines with internet access itself.",
                "table ip lab201nat {",
                "  chain postrouting {",
                "    type nat hook postrouting priority srcnat; policy accept;",
                '    oifname "%s" ip saddr { %s } masquerade' % (ifname, ", ".join(hosts)),
                "  }", "}"]) + "\n"
    return text


def q(value):
    """Quote a YAML scalar. JSON strings are valid YAML."""
    return json.dumps(value)


def v6_of(v4_cidr):
    """Return the Chapter 999 IPv6 address (with prefix length) for an IPv4 CIDR."""
    iface = ipaddress.ip_interface(v4_cidr)
    seg, host = host_of(iface.ip)
    prefix = {31: 127, 32: 128}.get(iface.network.prefixlen, 120)
    addr = ipaddress.IPv6Address("%s%x" % (V6_PREFIX, (seg << 8) | host))
    return "%s/%d" % (addr, prefix)


def gateway_v6(gateway4):
    seg, host = host_of(gateway4)
    return str(ipaddress.IPv6Address("%s%x" % (V6_PREFIX, (seg << 8) | host)))


def mac_of(manifest, vm_index, nic_index):
    return "%s:%02x:%02x" % (manifest["mac_prefix"], vm_index + 1, nic_index)


def addresses_of(v4_list):
    out = []
    for v4 in v4_list:
        out.append(v4)
        out.append(v6_of(v4))
    return out


def yaml_list(items, indent):
    pad = " " * indent
    return "".join("%s- %s\n" % (pad, q(i)) for i in items)


def routes_in_netplan(flavor):
    """Red Hat family images render the network with NetworkManager, whose cloud-init renderer
    fails on a netplan route that has both an IPv4 and an IPv6 default (KeyError: ipv6), so
    those flavors get their default routes from nmcli in user-data instead."""
    return not (flavor and flavor.get("family") == "dnf")


def network_config(manifest, vm_index, vm, tagging, flavor=None):
    routes = routes_in_netplan(flavor)
    lines = ["network:", "  version: 2"]
    if flavor is None or flavor.get("renderer") == "networkd":
        lines.append("  renderer: networkd")
    eth, vlans, bridges, dummies = [], [], [], []
    for n, nic in enumerate(vm["nics"]):
        name = "nic%d" % n
        mac = mac_of(manifest, vm_index, n)
        body = ["    %s:" % name,
                "      match:", "        macaddress: %s" % q(mac),
                "      set-name: %s" % name]
        up = uplink_of(manifest, vm) if nic.get("build") else None
        if up and up.get("address"):
            # The uplink of the gateway to the external firewall, with the address that was set on the Lab Selector.
            body += ["      dhcp4: false", "      dhcp6: false", "      accept-ra: false", "      addresses:", "        - %s" % q(up["address"])]
            if up.get("dns"):
                body += ["      nameservers:", "        addresses: [%s]" % ", ".join(q(a) for a in up["dns"])]
            if routes:
                body += ["      routes:", "        - to: 0.0.0.0/0", "          via: %s" % q(up["gateway"]), "          metric: 50"]
        elif nic.get("build"):
            body += ["      dhcp4: true", "      dhcp6: false", "      accept-ra: false",
                     "      dhcp4-overrides:", "        route-metric: 50"]
        elif nic.get("mgmt"):
            # The host-only side door (VMnet1, DHCP on). It takes an address from DHCP but never the default route.
            body += ["      dhcp4: true", "      dhcp6: false", "      accept-ra: false",
                     "      dhcp4-overrides:", "        use-routes: false"]
        elif nic.get("trunk"):
            body += ["      dhcp4: false", "      dhcp6: false", "      accept-ra: false", "      link-local: []"]
        else:
            body += ["      dhcp6: false", "      accept-ra: false"]
            vlan = nic.get("vlan")
            tagged_in_guest = tagging == "guest" and vlan
            if tagged_in_guest:
                body += ["      dhcp4: false", "      link-local: []"]
                vname = "%sv%d" % (name, vlan)
                vbody = ["    %s:" % vname, "      id: %d" % vlan, "      link: %s" % name,
                         "      mtu: %d" % GUEST_VLAN_MTU, "      dhcp6: false", "      accept-ra: false"]
                vbody += address_block(nic, routes) + dns_block(nic)
                vlans.append(vbody)
            else:
                body += address_block(nic, routes) + dns_block(nic)
        eth.append(body)
    trunk = vm.get("bridge_trunks")
    if trunk:
        ports = []
        for n, nic in enumerate(vm["nics"]):
            if nic.get("trunk") and nic["net"] in trunk["ports"]:
                ports.append("nic%d" % n)
        bridges.append(["    %s:" % trunk["name"], "      interfaces: [%s]" % ", ".join(ports),
                        "      parameters:", "        stp: false", "      dhcp4: false", "      dhcp6: false",
                        "      accept-ra: false", "      link-local: []"])
        # The host link of the Lab Selector: the computer that runs the lab reaches it over a subnet of its own, untagged on the
        # trunk, because VMware delivers host-to-guest frames untagged (Lab 202).
        link = manifest.get("host_link")
        if link and link.get("address"):
            bridges[-1] += ["      addresses:", "        - %s" % ipaddress.IPv4Interface(link["address"]).with_prefixlen]
        for vid in trunk["vlans"]:
            seg = int(manifest.get("vlan_segments", {}).get(str(vid), vid))
            v4 = segment_gateway(seg)
            vlans.append(["    vlan%d:" % vid, "      id: %d" % vid, "      link: %s" % trunk["name"],
                          "      mtu: %d" % GUEST_VLAN_MTU, "      dhcp6: false", "      accept-ra: false", "      addresses:"]
                         + [x.rstrip("\n") for x in yaml_list(addresses_of([v4]), 8).splitlines()])
    for d in vm.get("dummies", []):
        dummies.append(["    %s:" % d["name"], "      addresses:"]
                       + yaml_list(addresses_of(d["ipv4"]), 8).splitlines())
    lines.append("  ethernets:")
    for b in eth:
        lines += b
    if bridges:
        lines.append("  bridges:")
        for b in bridges:
            lines += b
    if vlans:
        lines.append("  vlans:")
        for b in vlans:
            lines += b
    if dummies:
        lines.append("  dummy-devices:")
        for b in dummies:
            lines += b
    return "\n".join(lines) + "\n"


def address_block(nic, routes=True):
    out = []
    if nic.get("ipv4"):
        out += ["      dhcp4: false", "      addresses:"]
        out += yaml_list(addresses_of(nic["ipv4"]), 8).splitlines()
    gw = nic.get("gateway4")
    if gw and routes:
        out += ["      routes:",
                "        - to: 0.0.0.0/0", "          via: %s" % q(gw), "          metric: 100",
                "        - to: \"::/0\"", "          via: %s" % q(gateway_v6(gw)), "          metric: 100"]
    return out


def dns_block(nic):
    """The DNS servers of a lab NIC ("dns" in the manifest), or nothing.

    They stand on the interface that holds the addresses, because systemd-resolved does not use the servers of
    a link that has no address. A machine needs them when it reaches the internet through the gateway, since no
    DHCP answer names a DNS server once its build NIC is removed.
    """
    dns = nic.get("dns")
    if not dns or not nic.get("ipv4"):
        return []
    return ["      nameservers:", "        addresses: [%s]" % ", ".join(q(a) for a in dns)]


def takes_lab_time(manifest, vm, fam):
    """Whether a machine's systemd-timesyncd is pointed at the NTP servers of the lab.

    The two chrony hosts (role "services") are the servers, and the Red Hat family runs chrony, not timesyncd.
    """
    return bool(manifest.get("ntp_servers")) and fam.get("install") == "apt" and vm.get("role") != "services"


def timesyncd_conf(manifest):
    """The NTP servers of the lab for systemd-timesyncd ("ntp_servers" in the manifest, the chrony hosts of Lab 999.2).

    Ubuntu's default server, ntp.ubuntu.com, is out of reach once the build NIC is gone, so without this file a lab
    machine never synchronizes. The chrony "allow" lines of the servers admit the plain SNTP queries of timesyncd.
    """
    return ("# Written by make-seed.py. The NTP servers of the lab (Lab 999.2 step 2).\n[Time]\nNTP=%s\nFallbackNTP=\n"
            % " ".join(str(ipaddress.IPv4Address(a)) for a in manifest["ntp_servers"]))


def install_retry(command, refresh):
    """A runcmd line that runs a package install until it succeeds, ten tries 30 seconds apart.

    The packages step of cloud-init runs once. A machine whose build NIC has no DNS server yet when that step runs,
    as when a dozen machines start at once on the NAT network of Workstation, gets no package lists and none of its
    packages. A try that fails refreshes the lists (refresh) before the next one. Installed packages pass at once.
    """
    return ("for i in 1 2 3 4 5 6 7 8 9 10; do %s && break; echo lab201: package install try $i of 10 failed; "
            "sleep 30; %s; done" % (command, refresh))


def user_data(manifest, vm, ssh_keys, guest_agent, password_hash, flavor=None, licenses=None):
    flavor = flavor or FLAVOR_DATA["flavors"].get(FLAVOR_DATA["default"]) or {"family": "apt"}
    fam = family_of(flavor)
    licenses = licenses or {}
    stig = flavor.get("stig")
    user = manifest["admin_user"]
    pkgs = list(vm.get("packages", []))
    agent = {"qemu": "qemu-guest-agent", "vmware": "open-vm-tools"}.get(guest_agent)
    if agent and agent not in pkgs:
        pkgs.append(agent)
    install, needs_epel, missing = map_packages(pkgs, flavor)
    # A package with no repository build is compiled from source when the flavor can.
    source_built = source_builds_for(missing, fam)
    for p, sb in source_built:
        missing.remove(p)
        install += [d for d in sb["deps"][fam.get("install")] if d not in install]
    if stig == "rhel-oscap":
        install += ["scap-security-guide", "openscap-scanner"]
    sudo_rule = "ALL=(ALL) ALL" if flavor.get("needs_password") else "ALL=(ALL) NOPASSWD:ALL"
    L = ["#cloud-config",
         "hostname: %s" % vm["name"],
         "manage_etc_hosts: true",
         "timezone: UTC",
         "ssh_pwauth: %s" % ("true" if password_hash else "false"),
         "users:",
         "  - name: %s" % user,
         "    groups: [%s]" % fam.get("admin_group", "sudo"),
         "    shell: /bin/bash",
         "    sudo: %s" % q(sudo_rule),
         "    lock_passwd: %s" % ("false" if password_hash or OPTIONS["console_password"] else "true")]
    if password_hash:
        L.append("    passwd: %s" % q(password_hash))
    if ssh_keys:
        L.append("    ssh_authorized_keys:")
        L += yaml_list(ssh_keys, 6).splitlines()
    rh = licenses.get("redhat") or {}
    if flavor.get("subscription") and rh.get("activation_key") and rh.get("org"):
        L += ["rh_subscription:", "  activation-key: %s" % q(rh["activation_key"]), "  org: %s" % q(str(rh["org"])), "  auto-attach: true"]
    pro = licenses.get("ubuntu_pro") or {}
    if flavor.get("ubuntu_pro") and pro.get("token"):
        L += ["ubuntu_pro:", "  token: %s" % q(pro["token"])]
    if OPTIONS["console_password"] and not password_hash:
        # A console password. ssh_pwauth stays false, so SSH still takes only the key.
        L += ["chpasswd:", "  expire: false", "  users:", "    - name: %s" % user,
              "      password: %s" % q(OPTIONS["console_password"]), "      type: text"]
    L += ["package_update: true", "package_upgrade: false"]
    if fam.get("install") == "apt" and install:
        L.append("packages:")
        L += yaml_list(install, 2).splitlines()
    files = []
    if vm.get("forwarding"):
        files.append(("/etc/sysctl.d/60-lab201.conf", SYSCTL_FORWARD))
    uplink = uplink_of(manifest, vm)
    if uplink and vm.get("forwarding"):
        files.append(("/etc/sysctl.d/61-lab201-uplink.conf", SYSCTL_UPLINK))
    if vm.get("role") == "gateway":
        files.append(("/etc/nftables.conf", nft_rules(uplink, uplink_nic(vm), manifest.get("host_link"))))
    if takes_lab_time(manifest, vm, fam):
        files.append(("/etc/systemd/timesyncd.conf.d/lab201.conf", timesyncd_conf(manifest)))
    info = "name=%s\nrole=%s\nflavor=%s\n" % (vm["name"], vm["role"], flavor["id"])
    if missing:
        info += "unavailable_packages=%s\n" % " ".join(missing)
    if source_built:
        info += "source_built=%s" % " ".join("%s-%s" % (p, sb["tag"]) for p, sb in source_built) + chr(10)
    service_files, service_run = lab999_2_settings(vm)
    files += service_files
    files.append(("/etc/lab201-vm", info))
    if stig:
        files.append(("/root/LAB201-STIG-NOTES.txt", stig_notes(vm, flavor, missing)))
    files.append(("/usr/local/sbin/lab201-status", status_script(vm, flavor, fam, install, source_built), "0755"))
    if guest_agent == "vmware":
        # A VMware guest hands its build state to the hypervisor, where --action Status reads it with no login.
        files.append(("/etc/systemd/system/lab201-status.service", STATUS_SERVICE))
        files.append(("/etc/systemd/system/lab201-status.timer", STATUS_TIMER))
    L.append("write_files:")
    for entry in files:
        path, content, mode = entry[0], entry[1], (entry[2] if len(entry) > 2 else "0644")
        L += ["  - path: %s" % path, "    permissions: \"%s\"" % mode, "    content: %s" % q(content)]
    run = []
    if fam.get("install") == "apt" and install:
        run.append(install_retry("DEBIAN_FRONTEND=noninteractive apt-get install -y %s" % " ".join(install),
                                 "apt-get update"))
    if not routes_in_netplan(flavor):
        for n, nic in enumerate(vm["nics"]):
            if nic.get("build") and uplink and uplink.get("address"):
                run.append('c=$(nmcli -g GENERAL.CONNECTION dev show nic%d) && nmcli con mod "$c" ipv4.gateway %s ipv4.route-metric 50 && nmcli con up "$c" || true' % (n, uplink["gateway"]))
            elif nic.get("build"):
                run.append('c=$(nmcli -g GENERAL.CONNECTION dev show nic%d) && nmcli con mod "$c" ipv4.route-metric 50 && nmcli con up "$c" || true' % n)
            if nic.get("gateway4") and not nic.get("build"):
                dev = "nic%d" % n
                run.append('c=$(nmcli -g GENERAL.CONNECTION dev show %s) && nmcli con mod "$c" ipv4.gateway %s ipv4.route-metric 100 ipv6.gateway %s ipv6.route-metric 100 && nmcli con up "$c" || true'
                           % (dev, nic["gateway4"], gateway_v6(nic["gateway4"])))
    if fam.get("install") == "dnf" and install:
        if needs_epel:
            epel = flavor["epel"]
            run.append("dnf -y install %s" % epel)
            if not epel.startswith("http"):
                run.append("dnf -y config-manager --set-enabled crb || true")
            elif flavor.get("subscription"):
                run.append("subscription-manager repos --enable codeready-builder-for-rhel-10-$(arch)-rpms || true")
        run.append(install_retry("dnf -y install %s" % " ".join(install), "dnf -y makecache"))
        # Debian and Ubuntu start a package's service on install. The Red Hat family does not.
        for p in vm.get("packages", []):
            unit = fam.get("services", {}).get(p)
            if unit and fam.get("map", {}).get(p, p) in install:
                prep = fam.get("service_prep", {}).get(p)
                if prep:
                    run.append("%s || true" % prep)
                run.append("systemctl enable --now %s || true" % unit)
    for p, sb in source_built:
        src = "/usr/local/src/" + p
        run.append("(set -e; rm -rf %s; git clone --depth 1 --branch %s %s %s; cd %s; %s) || echo source_build_failed=%s >> /etc/lab201-vm"
                   % (src, sb["tag"], sb["repo"], src, src, sb["build"], p))
    if vm.get("forwarding"):
        run.append("sysctl --system")
    if vm.get("role") == "gateway":
        run.append("systemctl enable --now nftables")
    if vm.get("role") == "services":
        run += backup_home(ssh_keys)
    run += service_run
    if takes_lab_time(manifest, vm, fam):
        run.append("systemctl restart systemd-timesyncd || true")
    if guest_agent == "qemu":
        run.append("systemctl enable --now qemu-guest-agent || systemctl start qemu-guest-agent || true")
    if guest_agent == "vmware":
        run.append("systemctl enable --now open-vm-tools || systemctl start open-vm-tools || true")
        run.append("systemctl daemon-reload; systemctl enable --now lab201-status.timer || true")
    if stig == "ubuntu-usg":
        run += ["pro enable usg || true", "apt-get install -y usg || true", "usg fix disa_stig || true"]
    if stig == "rhel-oscap":
        run.append("oscap xccdf eval --remediate --profile xccdf_org.ssgproject.content_profile_stig "
                   "--results /root/stig-results.xml --report /root/stig-report.html "
                   "/usr/share/xml/scap/ssg/content/ssg-rhel10-ds.xml || true")
    if run:
        L.append("runcmd:")
        L += ["  - %s" % q(c) for c in run]
    if stig:
        L += ["power_state:", "  mode: reboot", "  message: Rebooting once after hardening", "  timeout: 600", "  condition: true"]
    return "\n".join(L) + "\n"


def service_address(vm, index):
    """The address of a service host on the lab-services segment, from the manifest.

    The manifest lists the addresses of each service host in the order of the Lab 999.2 plan, so an address is
    taken by its place in that list. A build that moved its address block gets its own addresses this way.
    The NIC is found by its address, not by its VLAN ID, because a build may tag the segment with another
    VLAN ID (vlan_segments), as a second lab on the same switches does.
    """
    block = segment_block(SERVICES_SEGMENT)
    for nic in vm.get("nics", []):
        if nic.get("vlan") and nic.get("ipv4") and ipaddress.IPv4Interface(nic["ipv4"][0]).ip in block:
            return nic["ipv4"][index].split("/")[0]
    raise ValueError("%s has no lab-services address" % vm.get("name"))


def lab999_2_settings(vm):
    """The Lab 999.2 settings of the service hosts that need no secret and no CA: the trap listener of
    svc-201a (step 8) and the TFTP, SFTP and flow collectors of svc-201b (step 5).

    Returns (files, run). The parts that need a secret or the CA stay manual: the createUser lines of
    snmptrapd.conf, the Directory Server, the RADIUS secrets, the step-ca install, and the rsyslog TLS certificates.
    The addresses come from the manifest (service_address), so a moved build keeps them in its own block.
    """
    files, run = [], []
    if vm.get("name") == "svc-201a":
        trap = service_address(vm, 4)  # the fifth address of svc-201a: the SNMP trap listener
        files += [
            ("/etc/systemd/system/snmptrapd.socket.d/lab201.conf",
             "[Socket]\nListenDatagram=\nListenDatagram=%s:162\n" % trap),
            ("/etc/systemd/system/snmptrapd.service.d/lab201.conf",
             "[Service]\nExecStart=\nExecStart=/usr/sbin/snmptrapd -Lsd -f\n"),
            ("/etc/rsyslog.d/20-lab201-snmptrap.conf",
             "if $programname == 'snmptrapd' then /var/log/lab201/snmp/snmptrap.log\n"),
        ]
        run += [
            # rsyslog runs as the user syslog, so the trap log folder must be its own, or snmptrap.log is never written.
            "install -d -m 750 -o syslog -g adm /var/log/lab201/snmp",
            "systemctl daemon-reload",
            "systemctl restart rsyslog || true",
            # The service must stop before its socket restarts, or the socket cannot bind UDP 162 (errno 13).
            "systemctl stop snmptrapd.service || true",
            "systemctl restart snmptrapd.socket || true",
            "systemctl start snmptrapd.service || true",
        ]
    if vm.get("name") == "svc-201b":
        nfcapd = service_address(vm, 3)  # the fourth address of svc-201b: the NetFlow collector
        tftp = service_address(vm, 4)    # the fifth address of svc-201b: TFTP
        files += [
            ("/etc/default/tftpd-hpa",
             'TFTP_USERNAME="tftp"\nTFTP_DIRECTORY="/srv/tftp"\nTFTP_ADDRESS="%s:69"\nTFTP_OPTIONS="--secure --create"\n' % tftp),
            ("/etc/ssh/sshd_config.d/60-lab201-sftp.conf",
             "Match User backup\n    ChrootDirectory /home/backup\n    ForceCommand internal-sftp\n"
             "    AuthorizedKeysFile /home/backup/.ssh/authorized_keys\n"
             "    PasswordAuthentication yes\n    AllowTcpForwarding no\n    X11Forwarding no\n"),
            ("/etc/systemd/system/lab201-nfcapd.service",
             "[Unit]\nDescription=Lab 201 NetFlow collector (nfcapd)\nAfter=network-online.target\n"
             "[Service]\nExecStart=/bin/sh -c 'exec nfcapd -b %s -p 2055 -w /var/lib/lab201/nfcapd'\n" % nfcapd +
             "Restart=on-failure\n[Install]\nWantedBy=multi-user.target\n"),
            ("/etc/systemd/system/lab201-sflowtool.service",
             "[Unit]\nDescription=Lab 201 sFlow collector (sflowtool)\nAfter=network-online.target\n"
             "[Service]\nExecStart=/bin/sh -c 'exec sflowtool -4 -p 6343 -l >> /var/log/lab201/sflow.log'\n"
             "Restart=on-failure\n[Install]\nWantedBy=multi-user.target\n"),
        ]
        run += [
            "mkdir -p /srv/tftp /var/lib/lab201/nfcapd /var/log/lab201",
            # tftpd-hpa runs as tftp; with --create it can write a new file only into a folder that tftp owns.
            "chown tftp:tftp /srv/tftp || true",
            "systemctl disable --now nfdump || true",
            "systemctl daemon-reload",
            "sshd -t && systemctl reload ssh || true",
            "systemctl restart tftpd-hpa || true",
            "systemctl enable --now lab201-nfcapd.service || true",
            "systemctl enable --now lab201-sflowtool.service || true",
        ]
    return files, run


def backup_home(ssh_keys=None):
    """The chroot of the SFTP-only user "backup" of Lab 999.2 step 5, on the service hosts.

    Debian and Ubuntu have a system user "backup" whose home is /var/backups, so the lab's "useradd -m" does
    nothing there, and sshd needs a chroot directory that root owns and nobody else can write. The commands
    make that directory and, when the user exists, the writable place below it. The lab moves the user and
    sets its password itself.

    The build's SSH keys also go into /home/backup/.ssh/authorized_keys, the file the sshd drop-in names, so the
    SFTP check of Lab 999.2 works from the administrator's computer. sshd reads that file before the chroot.
    """
    run = [
        "install -d -m 755 -o root -g root /home/backup",
        "id backup >/dev/null 2>&1 && install -d -m 750 -o backup -g backup /home/backup/upload || true",
    ]
    if ssh_keys:
        run.append("id backup >/dev/null 2>&1 && install -d -m 700 -o backup -g backup /home/backup/.ssh"
                   " && printf '%%s\\n' %s > /home/backup/.ssh/authorized_keys"
                   " && chown backup:backup /home/backup/.ssh/authorized_keys"
                   " && chmod 600 /home/backup/.ssh/authorized_keys || true"
                   % " ".join(shlex.quote(k) for k in ssh_keys))
    return run


def status_script(vm, flavor, fam, install, source_built):
    """The lab201-status script for one machine: the packages it must have and the units that must run.

    A unit is listed only when a real build showed it active after the first boot: the units the Red Hat
    family seed enables (services), the units of the apt family in expect_active, and nftables on the gateway.
    """
    tool = "dnf" if fam.get("install") == "dnf" else "apt"
    built = set(p for p, _ in source_built)
    for _, sb in source_built:
        built.update(sb.get("deps", {}).get(fam.get("install"), []))
    # Packages that were added only to compile a source build are not part of the lab, so they are not checked.
    pkgs = [p for p in install if p not in built]
    expect = fam.get("expect_active") or fam.get("services") or {}
    units = []
    for p in vm.get("packages", []):
        unit = expect.get(p)
        if unit and fam.get("map", {}).get(p, p) in install and unit not in units:
            units.append(unit)
    if vm.get("role") == "gateway" and "nftables" not in units:
        units.append("nftables")
    text = STATUS_SCRIPT
    for key, value in (("__NAME__", vm["name"]), ("__PKG_TOOL__", tool), ("__PKGS__", " ".join(pkgs)), ("__UNITS__", " ".join(units)),
                       ("__UNIT_FAIL__", "0" if flavor.get("stig") else "1")):
        text = text.replace(key, value)
    return text


def stig_notes(vm, flavor, missing):
    lines = ["Lab 201 STIG hardening notes for %s (%s)" % (vm["name"], flavor["name"]),
             "The STIG is applied on first boot, then the machine reboots once.",
             "Review the scan results (/root/stig-results.xml and /root/stig-report.html on Red Hat; the usg report on Ubuntu).",
             "Accepted findings, because the lab needs the behavior:"]
    if vm.get("forwarding"):
        lines.append("- IP forwarding is on: this machine routes between lab segments.")
    if vm.get("role") == "services":
        lines += ["- Services that STIG baselines discourage run here by design: RADIUS, syslog, NTP, SNMP, TFTP, NetFlow collection."]
    if vm.get("role") == "gateway":
        lines.append("- The gateway bridges two trunks and forwards traffic by the lab firewall policy.")
    if missing:
        lines.append("- Packages this flavor does not have, so the matching lab tools are absent: %s" % ", ".join(missing))
    lines.append("- sudo asks for a password. Set LAB201_ADMIN_PASSWORD_HASH before building.")
    return "\n".join(lines) + "\n"


def meta_data(vm):
    return "instance-id: lab201-%s\nlocal-hostname: %s\n" % (vm["name"], vm["name"])


def build_iso_external(out_iso, files, label="cidata"):
    """Write the seed ISO with xorriso, genisoimage, or mkisofs."""
    for tool in ("xorriso", "genisoimage", "mkisofs"):
        exe = shutil.which(tool)
        if exe:
            cmd = [exe] + (["-as", "mkisofs"] if tool == "xorriso" else []) + [
                "-quiet", "-output", out_iso, "-volid", label, "-joliet", "-rock"] + list(files.values())
            subprocess.run(cmd, check=True)
            return
    raise SystemExit("make-seed: --iso needs pycdlib (pip install pycdlib), xorriso, genisoimage, or mkisofs")


def iso_name(fname):
    """An ISO 9660 name for a file. The real name is kept for Rock Ridge and Joliet."""
    base = re.sub(r"[^A-Z0-9_.]", "_", fname.upper())
    if "." not in base:
        base += "."
    return "/%s;1" % base


def write_iso(out_iso, files, label="cidata"):
    """Write the seed ISO with pycdlib, or with an external tool."""
    try:
        import pycdlib
    except ImportError:
        pycdlib = None
    if not pycdlib:
        return build_iso_external(out_iso, files, label)
    iso = pycdlib.PyCdlib()
    iso.new(interchange_level=3, joliet=3, rock_ridge="1.09", vol_ident=label)
    handles = []
    try:
        for fname, path in files.items():
            fh = open(path, "rb")
            handles.append(fh)
            iso.add_fp(fh, os.path.getsize(path), iso_name(fname), rr_name=fname, joliet_path="/" + fname)
        iso.write(out_iso)
    finally:
        iso.close()
        for fh in handles:
            fh.close()


def nic_plan(manifest, vm_index, vm):
    """For the ISO-based flavors: each adapter's MAC address, kind, and addresses (IPv4 and IPv6)."""
    out = []
    for n, nic in enumerate(vm["nics"]):
        if nic.get("trunk"):
            continue
        out.append({"mac": mac_of(manifest, vm_index, n), "build": bool(nic.get("build")), "vlan": nic.get("vlan"),
                    "addrs": addresses_of(nic.get("ipv4", [])), "gw4": nic.get("gateway4"),
                    "gw6": gateway_v6(nic["gateway4"]) if nic.get("gateway4") else None})
    return out


def windows_setup_script(manifest, vm_index, vm, flavor, ssh_keys):
    L = ["# Written by make-seed.py. Runs once, at the first logon, from the answer-file CD.",
         "$ErrorActionPreference = 'Continue'",
         "Start-Transcript -Path C:\\lab201-setup.log -Append | Out-Null",
         "function Set-LabAdapter {",
         "  param([string] $Mac, [string[]] $Addresses, [string] $Gw4, [string] $Gw6, [switch] $Dhcp)",
         "  $a = Get-NetAdapter | Where-Object { ($_.MacAddress -replace '-', ':') -ieq $Mac } | Select-Object -First 1",
         "  if (-not $a) { Write-Warning \"No adapter has MAC $Mac\"; return }",
         "  if ($Dhcp) { Set-NetIPInterface -InterfaceIndex $a.ifIndex -Dhcp Enabled; return }",
         "  Set-NetIPInterface -InterfaceIndex $a.ifIndex -Dhcp Disabled",
         "  foreach ($c in $Addresses) { $ip, $len = $c.Split('/'); New-NetIPAddress -InterfaceIndex $a.ifIndex -IPAddress $ip -PrefixLength ([int]$len) | Out-Null }",
         "  if ($Gw4) { New-NetRoute -InterfaceIndex $a.ifIndex -DestinationPrefix 0.0.0.0/0 -NextHop $Gw4 -RouteMetric 100 | Out-Null }",
         "  if ($Gw6) { New-NetRoute -InterfaceIndex $a.ifIndex -DestinationPrefix ::/0 -NextHop $Gw6 -RouteMetric 100 | Out-Null }",
         "}"]
    for nic in nic_plan(manifest, vm_index, vm):
        if nic["build"]:
            L.append("Set-LabAdapter -Mac %s -Dhcp" % "'%s'" % nic["mac"])
        else:
            addrs = ", ".join("'%s'" % x for x in nic["addrs"])
            line = "Set-LabAdapter -Mac '%s' -Addresses @(%s)" % (nic["mac"], addrs)
            if nic["gw4"]:
                line += " -Gw4 '%s' -Gw6 '%s'" % (nic["gw4"], nic["gw6"])
            L.append(line)
    L += ["New-NetFirewallRule -Name lab201-icmp4 -DisplayName 'Lab ICMPv4' -Protocol ICMPv4 -IcmpType 8 -Direction Inbound -Action Allow | Out-Null",
          "New-NetFirewallRule -Name lab201-icmp6 -DisplayName 'Lab ICMPv6' -Protocol ICMPv6 -IcmpType 128 -Direction Inbound -Action Allow | Out-Null",
          "# OpenSSH server, with your key. It needs the build adapter to reach Windows Update, so it retries.",
          "for ($i = 0; $i -lt 10; $i++) {",
          "  Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0 -ErrorAction SilentlyContinue | Out-Null",
          "  if (Get-Service sshd -ErrorAction SilentlyContinue) { break }",
          "  Start-Sleep -Seconds 30",
          "}"]
    if ssh_keys:
        L += ["$keys = @(" + ", ".join("'%s'" % k.replace("'", "''") for k in ssh_keys) + ")",
              "$keyFile = 'C:\\ProgramData\\ssh\\administrators_authorized_keys'",
              "New-Item -ItemType Directory -Force -Path (Split-Path $keyFile) | Out-Null",
              "Set-Content -Path $keyFile -Value $keys -Encoding ascii",
              "icacls.exe $keyFile /inheritance:r /grant 'Administrators:F' /grant 'SYSTEM:F' | Out-Null"]
    L += ["if (Get-Service sshd -ErrorAction SilentlyContinue) { Set-Service sshd -StartupType Automatic; Start-Service sshd; Enable-NetFirewallRule -Name 'OpenSSH-Server-In-TCP' -ErrorAction SilentlyContinue }"]
    if not (flavor.get("windows") or {}).get("client"):
        role = vm.get("role")
        if role == "certificate authority":
            L += ["Install-WindowsFeature -Name ADCS-Cert-Authority -IncludeManagementTools | Out-Null",
                  "Install-AdcsCertificationAuthority -CAType StandaloneRootCa -CACommonName '%s' -ValidityPeriod Years -ValidityPeriodUnits 5 -Force | Out-Null" % vm["name"]]
        if role == "DHCP server":
            L.append("Install-WindowsFeature -Name DHCP -IncludeManagementTools | Out-Null")
            for nic in nic_plan(manifest, vm_index, vm):
                if nic["build"] or not nic["vlan"] or int(manifest.get("vlan_segments", {}).get(str(nic["vlan"]), nic["vlan"])) == SERVICES_SEGMENT or not nic["addrs"]:
                    continue
                # The scope of a user segment: its host numbers from the first to the last of DHCP_SCOPE.
                net = ipaddress.ip_interface(nic["addrs"][0]).network
                seg, base = host_of(net.network_address)[0], net.network_address
                L += ["Add-DhcpServerv4Scope -Name 'lab201-seg%s' -StartRange %s -EndRange %s -SubnetMask %s -State Active"
                      % (seg, base + DHCP_SCOPE[0], base + DHCP_SCOPE[1], net.netmask),
                      "Set-DhcpServerv4OptionValue -ScopeId %s -Router %s -DnsServer %s"
                      % (base, base + 1, segment_block(SERVICES_SEGMENT).network_address + 1)]
    L += ["Write-Host 'Lab 201 setup finished.'", "Stop-Transcript | Out-Null"]
    return "\r\n".join(L) + "\r\n"


def windows_unattend(vm, flavor, password, product_key, image_index):
    pw = xml_escape(password)
    ns = ('xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State" '
          'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"')
    comp = 'processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS" ' + ns
    bypass = ""
    if (flavor.get("windows") or {}).get("bypass_checks"):
        keys = ("BypassTPMCheck", "BypassSecureBootCheck", "BypassRAMCheck", "BypassCPUCheck")
        bypass = "<RunSynchronous>" + "".join(
            '<RunSynchronousCommand wcm:action="add"><Order>%d</Order><Path>reg add HKLM\\SYSTEM\\Setup\\LabConfig /v %s /t REG_DWORD /d 1 /f</Path></RunSynchronousCommand>' % (i + 1, k)
            for i, k in enumerate(keys)) + "</RunSynchronous>"
    key_xml = "<ProductKey><Key>%s</Key></ProductKey>" % xml_escape(product_key) if product_key else ""
    find = ('Get-PSDrive -PSProvider FileSystem | ForEach-Object { Join-Path $_.Root \'lab201-setup.ps1\' } | '
            'Where-Object { Test-Path $_ } | Select-Object -First 1 | ForEach-Object { . $_ }')
    return """<?xml version="1.0" encoding="utf-8"?>
<unattend xmlns="urn:schemas-microsoft-com:unattend">
  <settings pass="windowsPE">
    <component name="Microsoft-Windows-International-Core-WinPE" %(comp)s>
      <SetupUILanguage><UILanguage>en-US</UILanguage></SetupUILanguage>
      <InputLocale>en-US</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>en-US</UserLocale>
    </component>
    <component name="Microsoft-Windows-Setup" %(comp)s>
      %(bypass)s
      <DiskConfiguration>
        <Disk wcm:action="add"><DiskID>0</DiskID><WillWipeDisk>true</WillWipeDisk>
          <CreatePartitions><CreatePartition wcm:action="add"><Order>1</Order><Type>Primary</Type><Extend>true</Extend></CreatePartition></CreatePartitions>
          <ModifyPartitions><ModifyPartition wcm:action="add"><Order>1</Order><PartitionID>1</PartitionID><Format>NTFS</Format><Label>Windows</Label><Letter>C</Letter><Active>true</Active></ModifyPartition></ModifyPartitions>
        </Disk>
      </DiskConfiguration>
      <ImageInstall><OSImage>
        <InstallFrom><MetaData wcm:action="add"><Key>/IMAGE/INDEX</Key><Value>%(index)d</Value></MetaData></InstallFrom>
        <InstallTo><DiskID>0</DiskID><PartitionID>1</PartitionID></InstallTo>
      </OSImage></ImageInstall>
      <UserData><AcceptEula>true</AcceptEula>%(key)s</UserData>
    </component>
  </settings>
  <settings pass="specialize">
    <component name="Microsoft-Windows-Shell-Setup" %(comp)s>
      <ComputerName>%(name)s</ComputerName><TimeZone>UTC</TimeZone>
    </component>
  </settings>
  <settings pass="oobeSystem">
    <component name="Microsoft-Windows-Shell-Setup" %(comp)s>
      <OOBE><HideEULAPage>true</HideEULAPage><HideLocalAccountScreen>true</HideLocalAccountScreen><HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><ProtectYourPC>3</ProtectYourPC><SkipMachineOOBE>true</SkipMachineOOBE><SkipUserOOBE>true</SkipUserOOBE></OOBE>
      <UserAccounts>
        <AdministratorPassword><Value>%(pw)s</Value><PlainText>true</PlainText></AdministratorPassword>
        <LocalAccounts><LocalAccount wcm:action="add"><Name>labadmin</Name><Group>Administrators</Group><Password><Value>%(pw)s</Value><PlainText>true</PlainText></Password></LocalAccount></LocalAccounts>
      </UserAccounts>
      <AutoLogon><Enabled>true</Enabled><LogonCount>1</LogonCount><Username>labadmin</Username><Password><Value>%(pw)s</Value><PlainText>true</PlainText></Password></AutoLogon>
      <FirstLogonCommands>
        <SynchronousCommand wcm:action="add"><Order>1</Order><CommandLine>%(cmd)s</CommandLine><Description>Lab 201 setup</Description></SynchronousCommand>
      </FirstLogonCommands>
    </component>
  </settings>
</unattend>
""" % {"comp": comp, "bypass": bypass, "index": image_index, "key": key_xml, "name": xml_escape(vm["name"][:15]), "pw": pw,
       "cmd": xml_escape('powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "%s"' % find)}


def mint_firstlogin(manifest, vm_index, vm, flavor, ssh_keys):
    user = manifest["admin_user"]
    pkgs, _, missing = map_packages(vm.get("packages", []), flavor)
    L = ["#!/bin/sh", "# Written by make-seed.py. Run as root after the Linux Mint installer finishes.", "set -eu",
         "hostnamectl set-hostname %s" % vm["name"],
         "id %s >/dev/null 2>&1 || useradd -m -s /bin/bash -G sudo %s" % (user, user),
         "install -d -m 700 -o %s -g %s /home/%s/.ssh" % (user, user, user)]
    if ssh_keys:
        L += ["cat > /home/%s/.ssh/authorized_keys <<'LAB201_KEYS'" % user] + ssh_keys + ["LAB201_KEYS",
              "chown %s:%s /home/%s/.ssh/authorized_keys && chmod 600 /home/%s/.ssh/authorized_keys" % (user, user, user, user)]
    for n, nic in enumerate(nic_plan(manifest, vm_index, vm)):
        con = "lab201-%d" % n
        if nic["build"]:
            L.append("nmcli connection add type ethernet con-name %s ifname '*' 802-3-ethernet.mac-address %s ipv4.method auto ipv6.method disabled ipv4.route-metric 50" % (con, nic["mac"]))
            continue
        v4 = ",".join(a for a in nic["addrs"] if ":" not in a)
        v6 = ",".join(a for a in nic["addrs"] if ":" in a)
        cmd = "nmcli connection add type ethernet con-name %s ifname '*' 802-3-ethernet.mac-address %s ipv4.method manual ipv4.addresses '%s' ipv6.method manual ipv6.addresses '%s'" % (con, nic["mac"], v4, v6)
        if nic["gw4"]:
            cmd += " ipv4.gateway %s ipv6.gateway %s ipv4.route-metric 100" % (nic["gw4"], nic["gw6"])
        L.append(cmd)
    L.append("nmcli connection reload || true")
    if pkgs:
        L += ["apt-get update", "apt-get install -y %s" % " ".join(pkgs)]
    L.append("echo 'Lab 201 first-login setup finished.'")
    return "\n".join(L) + "\n"


def tc_script(manifest, vm_index, vm, flavor):
    pkgs, _, missing = map_packages(vm.get("packages", []), flavor)
    L = ["#!/bin/sh", "# Written by make-seed.py. Run as root on Tiny Core: mount the lab CD, then sh lab201-tc.sh",
         "hostname %s" % vm["name"],
         "devfor() { for d in /sys/class/net/*; do [ \"$(cat \"$d\"/address)\" = \"$1\" ] && basename \"$d\" && return; done; }"]
    for n, nic in enumerate(nic_plan(manifest, vm_index, vm)):
        L.append("D=$(devfor %s)" % nic["mac"])
        L.append("ip link set \"$D\" up")
        if nic["build"]:
            L.append("udhcpc -i \"$D\" -n -q || true")
            continue
        for a in nic["addrs"]:
            L.append("ip addr add %s dev \"$D\"" % a)
        if nic["gw4"]:
            L.append("ip route add default via %s metric 100 || true" % nic["gw4"])
    if pkgs:
        L.append("su tc -c 'tce-load -wi %s' || true" % " ".join(p.replace("tcpdump", "tcpdump") for p in pkgs))
    if missing:
        L.append("# Not available on Tiny Core: %s" % " ".join(missing))
    L.append("echo 'Lab 201 Tiny Core setup finished. Save it with: filetool.sh -b'")
    return "\n".join(L) + "\n"


def iso_media(manifest, vm_index, vm, flavor, ssh_keys, licenses, windows_password):
    """The files for a flavor that installs from an ISO. Returns {file name: text}."""
    fam = flavor["family"]
    if fam == "windows":
        if not windows_password:
            raise SystemExit("make-seed: %s is a Windows machine, so the admin password is needed. Set LAB201_WINDOWS_ADMIN_PASSWORD." % vm["name"])
        w = flavor.get("windows") or {}
        key = (licenses.get("windows") or {}).get("product_key", "")
        index = int(vm.get("image_index") or (licenses.get("windows") or {}).get("image_index") or w.get("image_index", 1))
        return {"autounattend.xml": windows_unattend(vm, flavor, windows_password, key, index),
                "lab201-setup.ps1": windows_setup_script(manifest, vm_index, vm, flavor, ssh_keys)}
    if fam == "mint":
        return {"lab201-firstlogin.sh": mint_firstlogin(manifest, vm_index, vm, flavor, ssh_keys)}
    if fam == "tce":
        return {"lab201-tc.sh": tc_script(manifest, vm_index, vm, flavor)}
    raise SystemExit("make-seed: no ISO media for the flavor family %s" % fam)


def wsl_net_script(vm):
    """Idempotent script that puts a host's lab addresses on VLAN interfaces of one dummy device.

    All WSL 2 distributions share one network namespace, so every host's
    addresses live in the same namespace. If the kernel lacks 802.1Q support the
    addresses go on the dummy device itself.
    """
    L = ["#!/bin/sh",
         "# Written by make-seed.py. Safe to run more than once.",
         "ip link show lab201 >/dev/null 2>&1 || ip link add lab201 type dummy || exit 0",
         "ip link set lab201 up",
         "vl() {",
         "  if ip link show lab201.$1 >/dev/null 2>&1 || ip link add link lab201 name lab201.$1 type vlan id $1 2>/dev/null; then",
         "    ip link set lab201.$1 up; echo lab201.$1",
         "  else echo lab201; fi",
         "}"]
    for nic in vm["nics"]:
        if nic.get("build") or nic.get("trunk") or not nic.get("ipv4"):
            continue
        vlan = nic.get("vlan")
        L.append("dev=$(vl %d)" % vlan if vlan else "dev=lab201")
        for a in addresses_of(nic["ipv4"]):
            L.append("ip addr replace %s dev $dev" % a)
    return "\n".join(L) + "\n"


def wsl_provision(manifest, vm, ssh_keys):
    user = manifest["admin_user"]
    name = vm["name"]
    pkgs = " ".join(["iproute2", "iputils-ping", "sudo", "openssh-server"] + [p for p in vm.get("packages", []) if p != "openssh-server"])
    L = ["#!/bin/bash",
         "# Written by make-seed.py. Run as root inside the new distribution.",
         "set -euo pipefail",
         "export DEBIAN_FRONTEND=noninteractive",
         "cat > /etc/wsl.conf <<'LAB201_WSLCONF'",
         "[boot]", "systemd=true", "command=/usr/local/sbin/lab201-net.sh",
         "[network]", "hostname=%s" % name, "generateHosts=true",
         "[user]", "default=%s" % user,
         "LAB201_WSLCONF",
         "id %s >/dev/null 2>&1 || useradd -m -s /bin/bash -G sudo %s" % (user, user),
         "echo '%s ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/90-lab201" % user,
         "chmod 440 /etc/sudoers.d/90-lab201",
         "install -d -m 700 -o %s -g %s /home/%s/.ssh" % (user, user, user)]
    if ssh_keys:
        L += ["cat > /home/%s/.ssh/authorized_keys <<'LAB201_KEYS'" % user] + ssh_keys + ["LAB201_KEYS",
              "chown %s:%s /home/%s/.ssh/authorized_keys" % (user, user, user), "chmod 600 /home/%s/.ssh/authorized_keys" % user]
    L += ["cat > /usr/local/sbin/lab201-net.sh <<'LAB201_NET'", wsl_net_script(vm).rstrip("\n"), "LAB201_NET",
          "chmod 755 /usr/local/sbin/lab201-net.sh",
          "apt-get update",
          "apt-get install -y %s" % pkgs]
    if vm.get("role") == "services":
        L += backup_home()
    L.append("echo '%s provisioned'" % name)
    return "\n".join(L) + "\n"


PROMPT_ENV = "LAB201_PROMPT"
KEY_PASSPHRASE_ENV = "LAB201_SSH_KEY_PASSPHRASE"


def prompts():
    """The passwords that LAB201_PROMPT says to ask for: console, windows, hardened, key."""
    return {x.strip().lower() for x in os.environ.get(PROMPT_ENV, "").split(",") if x.strip()}


def ask(what):
    """Ask for a password twice, with hidden input, until the two agree and it is not empty."""
    while True:
        first = getpass.getpass("%s: " % what)
        if first and first == getpass.getpass("%s (again): " % what):
            return first
        print("make-seed: the two did not agree, or the password was empty. Try again.", file=sys.stderr)


def make_key(pub):
    """Make the SSH key pair of the public key file pub, and its folder."""
    if not pub.endswith(".pub"):
        raise SystemExit("make-seed: %s does not exist. A key is made only for a public key file name that ends in .pub" % pub)
    keygen = shutil.which("ssh-keygen")
    if not keygen:
        raise SystemExit("make-seed: %s does not exist, and ssh-keygen was not found to make it. Install the OpenSSH client" % pub)
    priv = pub[:-4]
    os.makedirs(os.path.dirname(pub) or ".", exist_ok=True)
    phrase = None if "key" in prompts() else os.environ.get(KEY_PASSPHRASE_ENV, "")
    if os.path.exists(priv):
        # The private key is there without its public key: write the public key from it. ssh-keygen asks for the
        # passphrase of the key when it has one and none is given.
        cmd = [keygen, "-y", "-f", priv] + (["-P", phrase] if phrase else [])
        out = subprocess.run(cmd, check=True, stdout=subprocess.PIPE).stdout
        with open(pub, "wb") as fh:
            fh.write(out)
        print("make-seed: wrote %s from the private key beside it" % pub, file=sys.stderr)
    else:
        # Without -N, ssh-keygen asks for the passphrase itself.
        subprocess.run([keygen, "-q", "-t", "ed25519", "-f", priv] + ([] if phrase is None else ["-N", phrase]), check=True)
        print("make-seed: made the SSH key pair %s and %s" % (priv, pub), file=sys.stderr)


def read_keys(paths, make=False, preview=False):
    keys = []
    for p in paths:
        p = os.path.expanduser(p)
        if not os.path.exists(p):
            if preview:
                print("make-seed: note: %s does not exist yet. The build makes it." % p, file=sys.stderr)
                continue
            if make:
                make_key(p)
        with open(p, "r", encoding="utf-8") as fh:
            keys += [ln.strip() for ln in fh if ln.strip() and not ln.startswith("#")]
    return keys


B64 = "./0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"


def sha512_crypt(password, salt=None, rounds=5000):
    """The SHA-512 crypt hash of a password ($6$), as openssl passwd -6 and mkpasswd write it."""
    if salt is None:
        salt = "".join(B64[b % 64] for b in os.urandom(16))
    salt = salt[:16]
    pw, sl = password.encode("utf-8"), salt.encode("ascii")
    b = hashlib.sha512(pw + sl + pw).digest()
    a = hashlib.sha512(pw + sl)
    n = len(pw)
    while n > 64:
        a.update(b)
        n -= 64
    a.update(b[:n])
    n = len(pw)
    while n:
        a.update(b if n & 1 else pw)
        n >>= 1
    a = a.digest()
    dp = hashlib.sha512(pw * len(pw)).digest()
    p = (dp * (len(pw) // 64 + 1))[:len(pw)]
    ds = hashlib.sha512(sl * (16 + a[0])).digest()
    s = (ds * (len(sl) // 64 + 1))[:len(sl)]
    c = a
    for i in range(rounds):
        h = hashlib.sha512()
        h.update(p if i & 1 else c)
        if i % 3:
            h.update(s)
        if i % 7:
            h.update(p)
        h.update(c if i & 1 else p)
        c = h.digest()
    order = [(0, 21, 42), (22, 43, 1), (44, 2, 23), (3, 24, 45), (25, 46, 4), (47, 5, 26), (6, 27, 48), (28, 49, 7),
             (50, 8, 29), (9, 30, 51), (31, 52, 10), (53, 11, 32), (12, 33, 54), (34, 55, 13), (56, 14, 35), (15, 36, 57),
             (37, 58, 16), (59, 17, 38), (18, 39, 60), (40, 61, 19), (62, 20, 41)]
    out = ""
    for x, y, z in order:
        v = (c[x] << 16) | (c[y] << 8) | c[z]
        for _ in range(4):
            out += B64[v & 63]
            v >>= 6
    v = c[63]
    for _ in range(2):
        out += B64[v & 63]
        v >>= 6
    return ("$6$%s$" if rounds == 5000 else "$6$rounds=%d$%%s$" % rounds) % salt + out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--manifest", default=os.path.join(HERE, "lab201-vms.json"))
    ap.add_argument("--out", default="seeds", help="output directory (default: seeds)")
    ap.add_argument("--vm", action="append", help="render only this VM (repeatable)")
    ap.add_argument("--ssh-key", action="append", default=[], help="public key file (repeatable)")
    ap.add_argument("--tagging", choices=["hypervisor", "guest"], default="hypervisor",
                    help="hypervisor: the virtual switch applies VLAN tags; guest: the guest creates VLAN interfaces")
    ap.add_argument("--guest-agent", choices=["qemu", "vmware", "none"], default="none")
    ap.add_argument("--console-password-env", default="LAB201_CONSOLE_PASSWORD",
                    help="environment variable with a plain-text console password for the admin user "
                         "(console and sudo only; SSH stays key-only). Ignored when the password hash is set")
    ap.add_argument("--password-hash-env", default="LAB201_ADMIN_PASSWORD_HASH",
                    help="environment variable that holds a crypt hash for the admin user (optional)")
    ap.add_argument("--iso", action="store_true", help="also write <vm>-seed.iso")
    ap.add_argument("--wsl", action="store_true",
                    help="write wsl-provision.sh for the VMs marked wsl in the manifest, instead of cloud-init files")
    ap.add_argument("--list", action="store_true", help="print the VM names and exit")
    ap.add_argument("--flavors", default=os.path.join(HERE, "flavors.json"), help="flavor catalog (default: flavors.json beside this script)")
    ap.add_argument("--license-file", help="JSON file with keys to apply (never printed or copied elsewhere)")
    ap.add_argument("--windows-password-env", default="LAB201_WINDOWS_ADMIN_PASSWORD", help="environment variable that holds the Windows admin password")
    ap.add_argument("--password-env", default="LAB201_ADMIN_PASSWORD",
                    help="environment variable with a plain-text password for a hardened flavor, used when the hash is not set")
    ap.add_argument("--make-keys", action="store_true", help="make a --ssh-key file that does not exist, with ssh-keygen")
    ap.add_argument("--preview", action="store_true",
                    help="a preview: leave out a --ssh-key file that does not exist, and ask for no password")
    a = ap.parse_args()

    with open(a.manifest, "r", encoding="utf-8") as fh:
        manifest = json.load(fh)
    configure(manifest)
    check_uplink(manifest)
    load_flavors(a.flavors)
    licenses = {}
    if a.license_file:
        with open(a.license_file, "r", encoding="utf-8") as fh:
            licenses = json.load(fh)
    if a.list:
        print("\n".join(v["name"] for v in manifest["vms"]))
        return 0
    keys = read_keys(a.ssh_key, make=a.make_keys, preview=a.preview)
    ask_for = set() if a.preview else prompts()
    flavors_used = [flavor_of(manifest, vm) for vm in manifest["vms"] if not a.vm or vm["name"] in a.vm]
    pw = os.environ.get(a.password_hash_env) or None
    if not pw and any(f.get("needs_password") for f in flavors_used):
        plain = ask("Password of the admin user on the hardened machines") if "hardened" in ask_for else os.environ.get(a.password_env)
        if a.preview and not plain and "hardened" in prompts():
            plain = "preview"
        pw = sha512_crypt(plain) if plain else None
    OPTIONS["console_password"] = ask("Console password of the admin user") if "console" in ask_for else (os.environ.get(a.console_password_env) or None)
    if not OPTIONS["console_password"] and not a.wsl and not a.preview:
        print("make-seed: warning: no console password (%s is not set), so %s cannot log in at the machine console. "
              "SSH with the key is then the only way in." % (a.console_password_env, manifest["admin_user"]), file=sys.stderr)
    win_pw = os.environ.get(a.windows_password_env)
    if any(f.get("iso") and f.get("family") == "windows" for f in flavors_used):
        if "windows" in ask_for:
            win_pw = ask("Windows admin password")
        elif a.preview and not win_pw and "windows" in prompts():
            win_pw = "preview"
    if a.wsl:
        for vm in manifest["vms"]:
            if not vm.get("wsl") or (a.vm and vm["name"] not in a.vm):
                continue
            if flavor_of(manifest, vm)["id"] != "ubuntu-24.04":
                raise SystemExit("make-seed: WSL hosts use Ubuntu 24.04 only (%s asks for %s)" % (vm["name"], flavor_of(manifest, vm)["id"]))
            d = os.path.join(a.out, vm["name"])
            os.makedirs(d, exist_ok=True)
            with open(os.path.join(d, "wsl-provision.sh"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write(wsl_provision(manifest, vm, keys))
            print("rendered %s (WSL)" % vm["name"])
        return 0
    if not keys and not pw and not a.preview:
        raise SystemExit("make-seed: give at least one --ssh-key file, or set %s" % a.password_hash_env)
    agent = None if a.guest_agent == "none" else a.guest_agent
    wanted = set(a.vm or [])
    for i, vm in enumerate(manifest["vms"]):
        if wanted and vm["name"] not in wanted:
            continue
        flavor = flavor_of(manifest, vm)
        if flavor["status"] == "planned":
            raise SystemExit("make-seed: %s uses %s, which is planned and has no script support. %s" % (vm["name"], flavor["name"], flavor.get("why", "")))
        if rating(flavor, vm["role"]) == "n":
            raise SystemExit("make-seed: %s cannot run %s (%s). Pick another flavor for it." % (flavor["name"], vm["name"], vm["role"]))
        if flavor.get("iso"):
            media = iso_media(manifest, i, vm, flavor, keys, licenses, win_pw)
            d = os.path.join(a.out, vm["name"])
            os.makedirs(d, exist_ok=True)
            files = {}
            for fname, text in media.items():
                path = os.path.join(d, fname)
                with open(path, "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
                files[fname] = path
            if a.iso:
                write_iso(os.path.join(a.out, "%s-seed.iso" % vm["name"]), files, "LAB201")
            print("rendered %s (%s)" % (vm["name"], flavor["name"]))
            continue
        if flavor.get("needs_password") and not pw:
            raise SystemExit("make-seed: %s is hardened, so sudo needs a password. Set %s, or %s to a crypt hash, or add hardened to %s." % (vm["name"], a.password_env, a.password_hash_env, PROMPT_ENV))
        if flavor.get("subscription") and not (licenses.get("redhat") or {}).get("activation_key"):
            print("make-seed: warning: %s needs a Red Hat subscription. Pass --license-file with a redhat activation_key and org, or register by hand." % vm["name"], file=sys.stderr)
        if flavor.get("ubuntu_pro") and not (licenses.get("ubuntu_pro") or {}).get("token"):
            print("make-seed: warning: %s needs an Ubuntu Pro token for the STIG tools. Pass --license-file with ubuntu_pro token." % vm["name"], file=sys.stderr)
        _, _, missing = map_packages(vm.get("packages", []), flavor)
        # A missing package is either compiled from source on the first boot, or left out.
        built = [p for p, _ in source_builds_for(missing, family_of(flavor))]
        missing = [p for p in missing if p not in built]
        if built:
            print("make-seed: note: %s has no package for %s, so %s builds it from source on its first boot." % (flavor["name"], ", ".join(built), vm["name"]), file=sys.stderr)
        if missing:
            print("make-seed: note: %s does not have %s on %s, so those tools are left out of %s." % (flavor["name"], ", ".join(missing), vm["role"], vm["name"]), file=sys.stderr)
        d = os.path.join(a.out, vm["name"])
        os.makedirs(d, exist_ok=True)
        files = {}
        for fname, text in (("user-data", user_data(manifest, vm, keys, agent, pw, flavor, licenses)),
                            ("meta-data", meta_data(vm)),
                            ("network-config", network_config(manifest, i, vm, a.tagging, flavor))):
            path = os.path.join(d, fname)
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(text)
            files[fname] = path
        if a.iso:
            write_iso(os.path.join(a.out, "%s-seed.iso" % vm["name"]), files)
        print("rendered %s" % vm["name"])
    return 0


if __name__ == "__main__":
    sys.exit(main())

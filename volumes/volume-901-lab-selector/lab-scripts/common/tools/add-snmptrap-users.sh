#!/usr/bin/env bash
# add-snmptrap-users.sh: Lab 999.2 step 8 on svc-201a, after Lab 999.4 has given each switch its
# SNMPv3 user. snmptrapd decodes a trap only from an engine ID that has a createUser line, so this
# adds one line per switch, and the authUser line, to /etc/snmp/snmptrapd.conf.
#
#   ./add-snmptrap-users.sh <user> <engine ID of switch A> [<engine ID of switch B> ...]
#
# The user is the one Lab 999.4 sets on the switches (lab-snmp). An engine ID is 0x8000304404
# followed by the switch's serial number in hex ASCII: `get system snmp sysinfo` shows it once
# SNMP is enabled. The two passwords are read at hidden prompts and never shown. The protocols
# match the switches: SHA-256 and AES-256.
set -euo pipefail
U=${1:?Give the SNMPv3 user name, then one engine ID per switch}
shift
[ $# -ge 1 ] || { echo 'Give at least one engine ID.' >&2; exit 1; }
for e in "$@"; do
  [[ $e =~ ^0x[0-9A-Fa-f]{10,64}$ ]] || { echo "Not an engine ID: $e (it starts with 0x and is hex)." >&2; exit 1; }
done
F=/etc/snmp/snmptrapd.conf
read -rsp "SNMP auth password for $U: " A; echo
read -rsp "SNMP priv password for $U: " P; echo
if [ ${#A} -lt 8 ] || [ ${#P} -lt 8 ]; then echo "Each password needs 8 characters or more." >&2; exit 1; fi
sudo cp -p "$F" "$F.bak-$(date +%Y%m%d%H%M%S)"
{
  echo "# Lab switches, added $(date -I) by add-snmptrap-users.sh"
  for e in "$@"; do echo "createUser -e $e $U SHA-256 $A AES-256 $P"; done
  echo "authUser log,execute $U priv"
} | sudo tee -a "$F" >/dev/null
unset A P
sudo chown Debian-snmp:Debian-snmp "$F"
sudo chmod 600 "$F"
# The service must stop before its socket restarts, or the socket cannot bind UDP 162.
sudo systemctl stop snmptrapd.service
sudo systemctl restart snmptrapd.socket
sudo systemctl start snmptrapd.service
echo "snmptrapd: $(systemctl is-active snmptrapd.socket) / $(systemctl is-active snmptrapd.service)"
echo "createUser lines: $(sudo grep -c '^createUser' "$F")"
sudo grep -E '^authUser' "$F"

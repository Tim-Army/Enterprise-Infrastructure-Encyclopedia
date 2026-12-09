#!/usr/bin/env bash
# reset-labtest.sh: set the password of the RADIUS test user labtest (Lab 999.2 step 4) on this
# service host. Run it on svc-201a and on svc-201b, as the admin user (it uses sudo).
#
# The password is read at a hidden prompt and never shown. The script keeps a backup of the
# users file, checks the new file with freeradius -C, puts the backup back if the check fails,
# restarts FreeRADIUS, and sends one radtest to show the result (Access-Accept or not).
# Use a password of its own: one that no other lab account shares makes a test's proof clear.
set -euo pipefail
f=/etc/freeradius/3.0/mods-config/files/authorize

if ! sudo head -n 1 "$f" | grep -q '^labtest '; then
  echo "Line 1 of $f is not the labtest entry. Nothing changed."; exit 1
fi

read -rsp 'New password for labtest: ' P; echo
read -rsp 'Same password again: ' P2; echo
[ "$P" = "$P2" ] || { echo 'The two entries differ. Nothing changed.'; exit 1; }
[ -n "$P" ] || { echo 'Empty password. Nothing changed.'; exit 1; }
case "$P" in *'"'*|*'\'*) echo 'Do not use " or \ in the password. Nothing changed.'; exit 1;; esac

bak="$f.bak-$(date +%Y%m%d-%H%M%S)"
sudo cp -a "$f" "$bak"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
{ printf 'labtest Cleartext-Password := "%s"\n' "$P"; sudo tail -n +2 "$f"; } > "$tmp"
sudo cp "$tmp" "$f"   # cp onto the existing file keeps its owner and mode

if ! sudo freeradius -C >/dev/null 2>&1; then
  sudo cp -a "$bak" "$f"
  echo 'freeradius -C failed. The old file is back. Nothing else changed.'; exit 1
fi
sudo systemctl restart freeradius
sleep 1
echo "Backup: $bak"
radtest labtest "$P" 127.0.0.1 0 testing123 2>&1 | grep Received || echo NO_REPLY
unset P P2

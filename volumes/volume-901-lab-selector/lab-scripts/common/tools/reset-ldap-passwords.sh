#!/bin/bash
# cspell:ignore nchangetype
# reset-ldap-passwords.sh: Lab 999.2 step 8a. Set new passwords for uid=switchbind,ou=services and
# uid=ldaptest,ou=people on ldap-201, then run the walkthrough's two bind tests over LDAPS.
# Run it on ldap-201 as the admin user, with the LDAPS address of ldap-201 (LAB-VALUES.md):
#   ./reset-ldap-passwords.sh <ldap-201 address>
# Give the two accounts different passwords, and different from the other lab accounts.
# Binds as Directory Manager through LDAPI root autobind (sudo), so the Directory Manager
# password is not needed. Passwords are read without echo and never printed.
set -euo pipefail
addr=${1:?Give the LDAPS address of ldap-201, as LAB-VALUES.md lists it}
base='dc=lab201,dc=lab'
sb_dn="uid=switchbind,ou=services,$base"
lt_dn="uid=ldaptest,ou=people,$base"

sock=''
for s in /run/slapd-lab201.socket /run/dirsrv/slapd-lab201.socket; do
  if sudo test -S "$s"; then sock=$s; fi
done
[ -n "$sock" ] || { echo 'No LDAPI socket for instance lab201. Nothing changed.'; exit 1; }
uri="ldapi://$(printf '%s' "$sock" | sed 's,/,%2F,g')"

echo 'Entries found:'
found=$(sudo ldapsearch -Q -LLL -Y EXTERNAL -H "$uri" -b "$base" '(|(uid=switchbind)(uid=ldaptest))' dn)
echo "$found"
echo "$found" | grep -qi "^dn: $sb_dn" || { echo 'switchbind entry missing. Nothing changed.'; exit 1; }
echo "$found" | grep -qi "^dn: $lt_dn" || { echo 'ldaptest entry missing. Nothing changed.'; exit 1; }

ask() {
  local a b
  read -rsp "New password for $1: " a; echo >&2
  read -rsp "Same password again: " b; echo >&2
  if [ "$a" != "$b" ] || [ -z "$a" ]; then echo 'Entries differ or are empty. Nothing changed.' >&2; return 1; fi
  printf '%s' "$a"
}
SB=$(ask switchbind)
LT=$(ask ldaptest)

printf 'dn: %s\nchangetype: modify\nreplace: userPassword\nuserPassword:: %s\n\ndn: %s\nchangetype: modify\nreplace: userPassword\nuserPassword:: %s\n' \
  "$sb_dn" "$(printf '%s' "$SB" | base64 -w0)" "$lt_dn" "$(printf '%s' "$LT" | base64 -w0)" \
  | sudo ldapmodify -Q -Y EXTERNAL -H "$uri" >/dev/null
echo 'Passwords set.'

umask 077
f1=$(mktemp); f2=$(mktemp)
trap 'rm -f "$f1" "$f2"' EXIT
printf '%s' "$SB" > "$f1"; printf '%s' "$LT" > "$f2"
unset SB LT
export LDAPTLS_CACERT=/etc/ssl/lab201/ca.pem

echo '--- switchbind search for ldaptest (expect its dn and memberOf cn=netadmins):'
ldapsearch -x -LLL -H "ldaps://$addr:636" -D "$sb_dn" -y "$f1" -b "$base" '(uid=ldaptest)' dn memberOf
echo '--- ldaptest whoami (expect its dn):'
ldapwhoami -x -H "ldaps://$addr:636" -D "$lt_dn" -y "$f2"

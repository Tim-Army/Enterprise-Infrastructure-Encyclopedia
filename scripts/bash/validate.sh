#!/usr/bin/env bash
# Non-networked structural validation: every volume has README/INDEX/GLOSSARY,
# a contiguous chapters/ sequence (plus an optional 90-as-built-*.md and 999-*.md), book.yml matches the chapters on disk, and
# every relative Markdown link resolves to a real file.
set -euo pipefail

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
cd "$repo_root"

fail=0

for volume_dir in volumes/*/; do
  volume="${volume_dir%/}"
  for required in README.md INDEX.md GLOSSARY.md; do
    if [[ ! -f "$volume/$required" ]]; then
      echo "MISSING: $volume/$required"
      fail=1
    fi
  done

  if [[ ! -d "$volume/chapters" ]]; then
    echo "MISSING: $volume/chapters/"
    fail=1
    continue
  fi

  expected=1
  for chapter in "$volume"/chapters/*.md; do
    [[ -e "$chapter" ]] || continue
    base="$(basename "$chapter")"
    number="${base%%-*}"
    # 90-as-built-*.md is a volume's as-built chapter: reserved, always last.
    [[ "$base" == 90-as-built-*.md ]] && continue
    # 999-*.md is a volume's shared lab infrastructure chapter: reserved, always last.
    [[ "$base" == 999-*.md ]] && continue
    printf -v want "%02d" "$expected"
    if [[ "$number" != "$want" ]]; then
      echo "GAP: $volume/chapters expected ${want}-*.md next, found $base"
      fail=1
    fi
    expected=$((expected + 1))
  done
done

if [[ -f book.yml ]]; then
  python3 scripts/python/check_book_yml.py || fail=1
fi

python3 scripts/python/check_internal_links.py || fail=1

# The Lab Selector page carries a copy of the lab manifest, the flavors, and the lab data of the
# lab chapters that lab-catalog.json names. The copies must match their sources.
# The same script compares the numbers that the volumes state in their text (SRG requirements,
# self-test checks) with the lab chapters and the page.
if [[ -f scripts/python/sync_lab_selector.py ]]; then
  python3 scripts/python/sync_lab_selector.py --check || fail=1
fi

# The Approved Scoping Memo Builder page carries a copy of each memo record and lab diagram in
# publishing/interactive/scoping-memo/. The copies must match their sources.
if [[ -f scripts/python/sync_scoping_memo.py ]]; then
  python3 scripts/python/sync_scoping_memo.py --check || fail=1
fi

# The lab automation scripts: Python compiles, Bash and PowerShell parse, and
# the seed generator writes a seed for every machine with every cloud-image flavor.
if [[ -f scripts/python/check_lab_scripts.py ]]; then
  python3 scripts/python/check_lab_scripts.py || fail=1
fi

if command -v pnpm >/dev/null 2>&1 && [[ -f package.json ]]; then
  pnpm exec markdownlint-cli2 "**/*.md" || fail=1
  pnpm exec cspell lint --no-progress "**/*.md" || fail=1
fi

if [[ "$fail" -ne 0 ]]; then
  echo "validate.sh: FAILED"
  exit 1
fi

echo "validate.sh: OK"

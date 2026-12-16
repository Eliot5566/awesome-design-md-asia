#!/usr/bin/env bash
# Lint every DESIGN.md with the official CLI.
# Fails on errors, and on YAML parse warnings (which otherwise leave the tokens empty).
set -euo pipefail
cd "$(dirname "$0")/.."
status=0
for f in design-md/*/DESIGN.md; do
  if ! npx -y @google/design.md@0.5.0 lint "$f" > /tmp/lint.json; then
    echo "FAIL  $f"; cat /tmp/lint.json; status=1; continue
  fi
  if grep -qiE 'mapping|yaml|front ?matter' /tmp/lint.json || ! grep -q '"token-summary"' /tmp/lint.json; then
    echo "FAIL  $f (YAML could not be parsed)"; grep -iE 'message' /tmp/lint.json | head -3; status=1; continue
  fi
  echo "ok    $f  $(grep -o '"warnings": [0-9]*' /tmp/lint.json)"
done
exit $status

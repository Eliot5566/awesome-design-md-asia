#!/usr/bin/env bash
# Lint every DESIGN.md with the official CLI. Fails on errors; warnings are printed but allowed.
set -euo pipefail
cd "$(dirname "$0")/.."
status=0
for f in design-md/*/DESIGN.md; do
  if npx -y @google/design.md@0.5.0 lint "$f" > /tmp/lint.json; then
    echo "ok    $f  $(grep -o '"warnings": [0-9]*' /tmp/lint.json)"
  else
    echo "FAIL  $f"; cat /tmp/lint.json; status=1
  fi
done
exit $status

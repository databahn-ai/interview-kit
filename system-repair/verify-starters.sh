#!/usr/bin/env bash
# Expect failing incident tests in every exercise (starters are broken on purpose).
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
failed=0
for dir in "$root"/[0-9][0-9]-*/; do
  name="$(basename "$dir")"
  if [[ "$name" == 08-* ]]; then
    ok_test=0
    (cd "$dir" && go test -race ./... -count=1 >/dev/null 2>&1) || ok_test=1
  else
    ok_test=0
    (cd "$dir" && go test ./... -count=1 >/dev/null 2>&1) || ok_test=1
  fi
  if [[ "$ok_test" -ne 0 ]]; then
    echo "OK  $name (tests fail as expected)"
  else
    echo "BAD $name — go test ./... passed; starter should be broken"
    failed=1
  fi
done
if [[ "$failed" -ne 0 ]]; then
  exit 1
fi
echo "All $(find "$root" -maxdepth 1 -type d -name '[0-9][0-9]-*' | wc -l | tr -d ' ') exercises have failing tests."
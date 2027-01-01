#!/usr/bin/env bash
# Run every offline test in the repo. No lab needed.   bash tools/run-tests.sh
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
failed=0; count=0
while IFS= read -r t; do
  count=$((count + 1)); echo "== $t"
  python3 -B "$t" || failed=$((failed + 1))
done < <(find . -name 'test_*.py' -not -path './.git/*' | sort)
echo
if [ "$count" -eq 0 ]; then echo "No tests found. That is a failure, not a success."; exit 1; fi
if [ "$failed" -gt 0 ]; then echo "$failed of $count test files FAILED"; exit 1; fi
echo "All $count test files passed"

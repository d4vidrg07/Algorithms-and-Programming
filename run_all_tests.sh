#!/usr/bin/env bash
# Runs the tests of every exercise. Each folder has its own solve.py, so pytest
# is started once per folder to keep them from being mixed up.
set -uo pipefail
cd "$(dirname "$0")"

status=0
while IFS= read -r folder; do
    echo "== ${folder#./}"
    (cd "$folder" && python3 -m pytest -q -rs -p no:cacheprovider) || status=1
done < <(find . -name 'test_*.py' -not -path './.*' -exec dirname {} \; | sort -u)
exit $status

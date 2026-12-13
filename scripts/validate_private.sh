#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
PYTHON=${PYTHON:-python}
# Never run against missing reference data or stale generated files.
test -d results/reference
if [ -d results/generated ]; then
    mv results/generated "results/generated.backup.$(date +%s).$$"
fi
"$PYTHON" -W error::FutureWarning scripts/reproduce_parameterized.py
"$PYTHON" tests/verify_regression.py

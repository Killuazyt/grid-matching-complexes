#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHON=${PYTHON:-python3}
"$PYTHON" -B exact.py
"$PYTHON" -B chart.py
"$PYTHON" -B stability.py --exhaust
"$PYTHON" -B interpolate.py
"$PYTHON" -B states_check.py
"$PYTHON" -B joined.py
"$PYTHON" -B mixed_chain.py

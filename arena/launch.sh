#!/usr/bin/env bash
# Run one frozen solution through training-only mutation search then untouched seed groups on dev.
set -eo pipefail
t=$1
[[ "$t" =~ ^(a|b|c|ref)$ ]]
if [[ ! -e "$O/$t-search.json" ]]; then
    python -u arena/evolve.py "$t" | tee "$O/$t-search.log"
fi
date -Is
python -u arena/measure.py "$t-dev" dev "arena/${t}0.js" "arena/${t}1.js" "arena/${t}2.js" "arena/${t}3.js" | tee "$O/$t-dev.log"
date -Is

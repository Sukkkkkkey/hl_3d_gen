#!/usr/bin/env bash
# Compare frozen solvers with paired seed runs, then reopen and audit the saved outputs.
set -eo pipefail
test -f "$O/freeze.json"
export CUDA_MODULE_LOADING=LAZY
pids=()
for tag in a b c ref abl; do
    if [[ ! -e "$O/$tag-test.json" ]]; then
        (python -u arena/match.py "$tag" > "$O/$tag-test.log" 2>&1) &
        echo "$tag" "$!"
        pids+=("$!")
    fi
done
fail=0
for pid in "${pids[@]}";do wait "$pid" || fail=1; done
if (( fail )); then echo "Check logs in $O"; exit 1; fi
if [[ ! -e "$O/results.json" ]];then python arena/results.py | tee "$O/results.log"; fi
date -Is

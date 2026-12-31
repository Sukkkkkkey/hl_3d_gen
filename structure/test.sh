#!/usr/bin/env bash
set -eo pipefail
pids=()
for v in "$@";do
    if [[ ! -f "$O/$v-test.json" ]];then
        python -u arena/measure.py "$v-test" test "structure/$v.js" > "$O/$v-test.log" 2>&1 &
        echo "$v" "$!"
        pids+=("$!")
    fi
done
fail=0
for p in "${pids[@]}";do wait "$p" || fail=1; done
for v in "$@";do tail -2 "$O/$v-test.log";done
exit "$fail"

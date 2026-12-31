#!/usr/bin/env bash
set -eo pipefail
date -Is
python -u micro/pages.py
python -u micro/checks.py -v
python -u micro/gallery.py "$O/series" b1 b2 b4 > "$O/series.log" 2>&1 &
p=$!
python -u micro/probe.py b1 | tee "$O/probe-b1.log" &
q=$!
python -u micro/corpus.py b1 --workers 4 | tee "$O/corpus-b1.log" | tail -3
python -u micro/diagnostic.py b1 | tee "$O/diag-b1.log"
python -u micro/sweep.py all-b1 b1 | tee "$O/all-b1.log" | tail -1
wait "$p";wait "$q"
tail -2 "$O/series.log";date -Is

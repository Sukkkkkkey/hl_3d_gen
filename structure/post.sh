#!/usr/bin/env bash
set -eo pipefail
python structure/snap.py | tee "$O/snap.log"
python structure/pages.py snap
bash structure/dev.sh snap &
p1=$!
python -u structure/gallery.py "$O/snapview" snap > "$O/snap-gallery.log" 2>&1 &
p2=$!
python -u structure/corpus.py snap --workers 4 | tee "$O/corpus-snap.log"
wait "$p1";wait "$p2"
python -u structure/diagnostic.py snap | tee "$O/diag-snap.log"
python -u structure/sweep.py snap-all snap > "$O/snap-all.log" 2>&1
tail -1 "$O/snap-all.log"

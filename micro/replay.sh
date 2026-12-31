#!/usr/bin/env bash
# Run from the checkout root.
set -eo pipefail
source ./paths.sh
export O=$VOUT/micro31 T=$VT/micro31
export PYTHONPATH="$PWD/micro:$PWD/structure:$PWD/arena:$PWD/full55:$PWD:$PWD/.deps:$PWD/.deps/js:$PWD/.deps/io"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mode=${1:-verify}
if [[ -n "$2" ]];then
    [[ "$2" =~ ^micro[0-9a-z_-]+$ ]] || exit 2
    export O="$VOUT/$2" T="$VT/$2"
fi
if [[ "$mode" == run ]];then
    [[ ! -e "$O" && ! -e "$T" ]] || { echo 'Choose a fresh run ID';exit 1; }
    mkdir -p "$O" "$T"
    python -u micro/box.py
    python -u micro/rings.py | tee "$O/rings.log"
    python -u micro/fusion.py | tee "$O/fusion.log"
    bash micro/launch.sh
    python -u micro/probe.py | tee "$O/probe.log"
    python -u micro/gallery.py "$O/preview" j1 j2 b4 guard a1 b2 j4 r1 | tee "$O/gallery.log"
    bash micro/series.sh
elif [[ "$mode" != verify ]];then
    echo 'Use verify or run micro31-r2';exit 2
fi
python -u micro/race.py freeze
python -u micro/results.py
python -u micro/viewer.py
python -u micro/checks.py -v
python -u micro/corpus.py --audit $(python -c 'from mini import *;print(*showcase(),"b1")')
python -u micro/verify.py

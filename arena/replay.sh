#!/usr/bin/env bash
# bash arena/replay.sh verify | bash arena/replay.sh run UNIQUE_NAME
set -eo pipefail
source ./paths.sh
export O=$VOUT/arena31 T=$VT/arena31
export PYTHONPATH="$PWD/arena:$PWD/full55:$PWD:$PWD/.deps:$PWD/.deps/js:$PWD/.deps/io"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
test -f arena/rank.py
mode=${1:-verify}
if [[ $mode == run ]]; then
    [[ ${2-} =~ ^[a-zA-Z0-9_-]+$ ]] || exit 2
    export O="$VOUT/$2" T="$VT/$2"
    [[ ! -e "$O" && ! -e "$T" ]]
    mkdir "$O" "$T"
    for tag in a b c ref; do bash arena/launch.sh "$tag"; done
    python arena/rank.py
    bash arena/matches.sh
    python arena/sensitivity.py
    python -u arena/corpus.py | tee "$O/batch.log"
    python -u arena/sweep.py all | tee "$O/all.log"
    python -u arena/corpus.py a3 c3 | tee "$O/extra.log"
    python -u arena/sweep.py extra a3 c3 | tee "$O/extra-all.log"
    python -u arena/gallery_arena.py "$O/other" --extra
    python -u arena/gallery_arena.py "$O/view"
elif [[ $mode != verify ]]; then exit 2
fi
python arena/bundle.py
python arena/viewer.py
python arena/test_arena.py -v
python arena/corpus.py a3 b2 c3 ref2 --audit

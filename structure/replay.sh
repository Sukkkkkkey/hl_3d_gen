#!/usr/bin/env bash
# Run from the checkout root.
set -eo pipefail
source ./paths.sh
export O=$VOUT/struct31 T=$VT/struct31
export PYTHONPATH="$PWD/structure:$PWD/arena:$PWD/full55:$PWD:$PWD/.deps:$PWD/.deps/js:$PWD/.deps/io"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
if [[ ! -f arena/b2.js || ! -d structure ]]; then echo "Run from mini3dgen" >&2; exit 2;fi
mode=${1:-verify}
if [[ -n "$2" ]];then
    [[ "$2" =~ ^struct[0-9a-z_-]+$ ]] || exit 2
    export O="$VOUT/$2" T="$VT/$2"
fi
if [[ $mode == run ]];then
    [[ ! -e "$O" && ! -e "$T" ]] || { echo "Use run with a fresh run ID, e.g. struct31-r2" >&2;exit 1; }
    mkdir -p "$O" "$T"
    python -u structure/mining.py | tee "$O/mining.log"
    python -u structure/assembler.py | tee "$O/layout-check.log"
    python -u structure/search.py | tee "$O/search.log"
    python -u structure/mix.py pool parts tight first mono | tee "$O/mix.log"
    bash structure/dev.sh mono pool first parts tight
    python -u structure/guard.py | tee "$O/guard.log"
    bash structure/dev.sh equal guard safe
    python -u structure/joint.py | tee "$O/joint.log"
    bash structure/dev.sh joint
    bash structure/launch.sh
    python -u structure/diagnostic.py | tee "$O/diag.log"
    bash structure/post.sh
    python -u structure/gallery.py "$O/preview" b2 pool parts guard snap | tee "$O/preview.log"
elif [[ $mode != verify ]]; then
    echo 'Usage: bash structure/replay.sh verify | run struct31-r2' >&2
    exit 2
fi
python structure/checks.py -v
python structure/results.py
python structure/viewer.py
python structure/corpus.py --audit guard parts pool snap
python structure/diagnostic.py
python structure/diagnostic.py snap
python structure/snap.py
python structure/verify.py

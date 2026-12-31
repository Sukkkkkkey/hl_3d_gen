#!/usr/bin/env bash
# From mini3dgen root: bash refine/replay.sh verify | bash refine/replay.sh run UNIQUE_NAME
set -eo pipefail
source ./paths.sh
export O=$VOUT/dec31 T=$VT/dec31
export PYTHONPATH="$PWD/full55:$PWD:$PWD/.deps:$PWD/.deps/js:$PWD/.deps/io"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
test -f refine/plus.js
mode=${1:-verify}
if [[ $mode == run ]]; then
    [[ ${2-} =~ ^[a-zA-Z0-9_-]+$ ]] || exit 2
    export O="$VOUT/$2" T="$VT/$2"
    [[ ! -e "$O" && ! -e "$T" ]]
    mkdir "$O" "$T"
elif [[ $mode != verify ]]; then exit 2
fi
python refine/build.py plus
python refine/ablate.py
python refine/one.py
python refine/detail.py
python refine/test_refine.py -v
python refine/corpus.py v3 audit
if [[ $mode == verify ]]; then
    for v in plus candidate detail; do python refine/corpus.py "$v" audit; done
    exit
fi
python refine/profile_data.py > "$T/profile.log"
python refine/build.py adapt broad geo mix trim soft
python refine/bench.py d1 dev full55/hl3.js "$T/adapt.js"
python refine/bench.py d2 dev "$T/broad.js"
python refine/bench.py d3 dev "$T/geo.js"
python refine/bench.py d4 dev "$T/mix.js"
python refine/bench.py d5 dev "$T/trim.js" "$T/soft.js"
python refine/bench.py d6 dev refine/plus.js
python refine/bench.py held test full55/hl3.js refine/plus.js
python refine/bench.py discovery test discovery/candidate.js refine/manual.js
python refine/bench.py intervention test refine/mean.js refine/spread.js
python refine/bench.py corrected test refine/detail.js
for v in plus candidate detail; do python -u refine/corpus.py "$v" | tee "$O/$v.log"; done
python refine/sweep.py coverage v3 plus
python refine/sweep.py coverage-agent candidate
python refine/sweep.py coverage-detail detail
python refine/summary_final.py
python refine/gallery_plus.py "$O/preview"
python refine/detail_gallery.py "$O/detail-view"

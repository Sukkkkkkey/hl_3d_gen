#!/usr/bin/env bash
set -eo pipefail
date -Is
if [[ ! -f "$O/freeze.json" ]];then
    python -u micro/race.py dev
    python -u micro/race.py freeze | tee "$O/freeze.log"
fi
python -u micro/race.py test > "$O/test.log" 2>&1 &
p=$!
echo eval $p
mapfile -t versions < <(python -c 'from mini import *; print(*showcase(),sep="\n")')
echo "corpora ${versions[@]}"
for v in "${versions[@]}";do
   if [[ ! -f "$O/corpus-$v/manifest.json" ]]; then
      python -u micro/corpus.py "$v" --workers 5 > "$O/corpus-$v.log" 2>&1 || { tail "$O/corpus-$v.log"; exit 1; }
      tail -3 "$O/corpus-$v.log"
   fi
done
wait "$p" || { tail "$O/test.log"; exit 1; }
python -u micro/diagnostic.py | tee "$O/diagnostic.log"
if [[ ! -f "$O/all.json" ]];then
    python -u micro/sweep.py all "${versions[@]}" > "$O/all.log" 2>&1 || { tail "$O/all.log";exit 1; }
fi
tail -1 "$O/all.log";date -Is

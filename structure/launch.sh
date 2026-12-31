#!/usr/bin/env bash
set -eo pipefail
python -u structure/freeze.py | tee "$O/freeze.log"
champ=$(python -c 'from pages import load;print(load("freeze")["winner"])')
bash structure/test.sh $(python -c 'from pages import load;print(*load("freeze")["test"])') > "$O/test.log" 2>&1 &
pid=$!
echo test "$pid" champion "$champ" corpus "$$"
for v in "$champ" parts pool;do
    if [[ ! -f "$O/corpus-$v/manifest.json" ]];then
        python -u structure/corpus.py "$v" --workers 4 > "$O/corpus-$v.log" 2>&1 || { tail "$O/corpus-$v.log";exit 1; }
        tail -3 "$O/corpus-$v.log"
    fi
done
wait "$pid" || { tail "$O/test.log";exit 1; }
if [[ ! -f "$O/all.json" ]];then
    python -u structure/sweep.py all "$champ" parts pool > "$O/all.log" 2>&1 || { tail "$O/all.log"; exit 1; }
fi
tail -1 "$O/all.log";date -Is

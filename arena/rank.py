"""Rank generative programs on dev only. Pre-registered winner retained even on test reversal."""
from genetics import *
from preview import check
import sys,time
from collections import Counter
def load(name):return json.loads((O/(name+'.json')).read_text())
def valid(src):
    m=Model(add_adapter(src))
    for i in range(55):
        for s in (0,399,840):
            text=m.ctx.eval(f'obj(generate({i},{s}))')
            assert check(text)==m.call(f'generate({i},{s})'),(i,s)
def rank(tags):
    per={};allscores={};shas={}
    for tag in tags:
        dev=load(tag+'-dev')
        train=load(tag+'-search')
        assert dev['split']=='dev' and dev['seeds']==[512,816]
        assert len(dev['sha256'])==4
        for key,digest in dev['sha256'].items():
            record=train['models'][key]
            row=np.mean([r[key] for r in dev['macro'].values()],axis=0)
            src=(D/(key+'.js')).read_text()
            assert sha(src)==digest==record['sha256'] and record['size']==size(src)
            shas[key]=digest
            assert src==(source(tag) if key.endswith('0') else emit(source(tag),np.asarray(record['instructions'])))
            score=float(row[0]+.15*(row[1]+row[2]))
            allscores[key]=[score,*row.tolist(),*size(src)]
        order=sorted(dev['sha256'],key=lambda name:(allscores[name][0],allscores[name][-2]))
        per[tag]=dict(best=order[0],mutant=next(v for v in order if not v.endswith('0')))
        print(tag,per[tag],order,flush=True)
    wins=[p['best'] for k,p in per.items() if k!='ref']
    winner=min(wins,key=lambda key:(allscores[key][0],allscores[key][-2]))
    control=per['ref']['best']
    for key in [winner,control]:
        valid((D/(key+'.js')).read_text())
    # Shuffle the selected class programs as a matched negative control. Same operator frequencies.
    t=winner[:-1]
    active=per[t]['mutant']
    instructions=np.asarray(load(t+'-search')['models'][active]['instructions'])
    indices=np.random.default_rng(73).permutation(55)
    perm=emit(source(t),instructions[indices])
    shas['shuffle']=save(D/'shuffle.js',perm)
    size(perm)
    test={k:list(dict.fromkeys([k+'0',v['mutant']])) for k,v in per.items()}
    test['abl']=['shuffle']
    out=dict(entries=per,ranking=allscores,sha256=shas,winner=winner,incumbent=control,
             shuffle_of=active,permutation=indices.tolist(),paired_tests=test)
    print('frozen',winner,control,time.strftime('%F %T'),flush=True)
    save(O/'freeze.json',json.dumps(out,indent=2))
if __name__=='__main__':rank(['a','b','c','ref'])

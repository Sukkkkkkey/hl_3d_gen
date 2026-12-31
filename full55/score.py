"""Class-balanced, same seeds per generator. Do not tune against test."""
import sys,os,hashlib,json
from pathlib import Path
import numpy as np
from base55 import dataset,HERE,NAMES,Model
from common import signature,surface
from evaluate import distance,k,off_diagonal


def score(tag,split,versions):
    file=Path(os.environ['VOUT'])/(tag+'.json')
    assert not file.exists()
    models={}
    digests={}
    for version in versions:
        source=Path(os.environ['VT'])/'gmm8.js' if version=='gmm8' else HERE/('v2.js' if version=='fixed' else f'{version}.js')
        body=source.read_bytes()
        digests[version]=hashlib.sha256(body).hexdigest()
        models[version]=Model(body.decode())
    a,y=dataset(split)
    seeds=range(200,224) if split=='dev' else range(1200,1264)
    ans={'split':split,'range':[min(seeds),max(seeds)],'sha256':digests,'by_class':{}}
    print('pid',os.getpid(),split,len(a),versions,flush=True)
    features=signature(a)
    for i,name in enumerate(NAMES):
        target=features[y==i]
        tt=distance(target,target)
        extent=np.ptp(a[y==i],axis=1)
        row={'ref':[float(off_diagonal(tt)),len(target)],'size':np.median(extent,axis=0).tolist()}
        for ver,m in models.items():
            expr='mesh(%d,Array(11).fill(0))'%i
            def getmesh(seed):
                return m.geometry(expr if ver=='fixed' else f'generate({i},{seed})')
            meshes=[getmesh(s) for s in seeds]
            pts=np.stack([surface(v,f,2048,np.random.default_rng(2026)) for v,f in meshes])
            pred=signature(pts)
            pp=distance(pred,pred)
            pt=distance(pred,target)
            row[ver]=[float(k(pp).mean()+k(tt).mean()-2*k(pt).mean()),float(pt.min(0).mean()),
                      float(pt.min(1).mean()),float(off_diagonal(pp)),len({np.round(v,5).tobytes() for v,f in meshes}),
                      *np.median(np.ptp(pts,axis=1),axis=0).tolist()]
        ans['by_class'][name]=row
        print(i,name,*[round(row[v][0],4) for v in versions],flush=True)
    ans['macro']={v:np.mean([r[v][:5] for r in ans['by_class'].values()],axis=0).tolist() for v in versions}
    ans['real_diversity']=float(np.mean([r['ref'][0] for r in ans['by_class'].values()]))
    print(ans['macro'],ans['real_diversity'])
    assert all(np.isfinite(x).all() for x in ans['macro'].values())
    with file.open('x') as out:json.dump(ans,out,indent=2)


if __name__=='__main__':
    score(sys.argv[1],sys.argv[2],sys.argv[3:])

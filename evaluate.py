"""Held-out comparison of the literal JS samplers; no retrieval during inference."""
from pathlib import Path
import numpy as np
import json,sys,hashlib
from shapes import NAMES
from common import Model,signature,surface,data


def distance(a,b):
    return np.maximum(0,1-(a@b.T))


def off_diagonal(matrix):
    return (matrix.sum()-matrix.trace())/(len(matrix)*(len(matrix)-1))


def k(d):
    return .5*(np.exp(-d/.1)+np.exp(-d/.4))


def evaluate(folder):
    folder.mkdir(parents=True,exist_ok=False)
    js=Path('mini3d.js').read_text()
    model=Model(js)
    one=Model(js.replace('t==8?', 't==0?'))
    assert 't==0?' in one.ctx.eval('diffuse.toString()')
    model.ctx.eval("""
        function direct(c,seed){
          let noise=diffuse(c,seed,0), q=unpack(density.slice(184*c,184*c+184));
          let p=seq(8,i=>exp(-q[i*23]/8)), t=(((Math.imul(seed,2654435761)>>>0)+.5)/4294967296)*p.reduce((a,b)=>a+b);
          let a=23*p.findIndex(x=>(t-=x)<0);
          return mesh(c,noise.map((x,j)=>(q[a+1+j]-32)/12+x/8*(q[a+12+j]+1)/64))
        }
    """)
    real,y=data('test')
    features=signature(real)
    results={}
    print('test counts',np.bincount(y),flush=True)
    for c,name in enumerate(NAMES):
        ref=features[y==c]
        yy=distance(ref,ref)
        record={'n_test':len(ref),'real_diversity':float(off_diagonal(yy))}
        for method,engine,call in [
                ('fixed',model,'mesh({c},Array(11).fill(0))'),
                ('one',one,'generate({c},{seed},1)'),
                ('direct',model,'direct({c},{seed})'),
                ('ddim9',model,'generate({c},{seed})')]:
            meshes=[engine.geometry(call.format(c=c,seed=s)) for s in range(398,462)]
            # Same base quadrature stream, including for the repeated fixed geometry.
            cloud=np.stack([surface(v,f,2048,np.random.default_rng(2026)) for v,f in meshes])
            xx=signature(cloud)
            xy=distance(xx,ref)
            grid=distance(xx,xx)
            pred=y[distance(xx,features).argmin(1)]
            record[method]=dict(mmd2=float(k(grid).mean()+k(yy).mean()-2*k(xy).mean()),
                recall_distance=float(xy.min(0).mean()), precision_distance=float(xy.min(1).mean()),
                diversity=float(off_diagonal(grid)), nn_label=float(np.mean(pred==c)),
                unique=len({np.round(v,5).tobytes() for v,f in meshes}),
                face_counts=sorted({len(f) for v,f in meshes}))
        results[name]=record
        print(name,*(round(record[m]['mmd2'],4) for m in ('fixed','one','direct','ddim9')),flush=True)
    metrics=['mmd2','recall_distance','precision_distance','diversity','nn_label','unique']
    macro={m:{q:float(np.mean([item[m][q] for item in results.values()])) for q in metrics}
           for m in ('fixed','one','direct','ddim9')}
    avg=float(np.mean([item['real_diversity'] for item in results.values()]))
    print(json.dumps(macro,indent=2),'real_diversity',avg)
    out={'sha256':hashlib.sha256(js.encode()).hexdigest(),'seeds':[398,461],
         'real_diversity':avg,'macro':macro,'classes':results}
    (folder/'metrics.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    evaluate(Path(sys.argv[1]))

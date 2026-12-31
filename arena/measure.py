"""Class macro evaluation. Validation and frozen test only. Same JS entry as the demos."""
import os,json,sys,time
from base55 import *
from common import signature,surface
from evaluate import distance,k,off_diagonal
def run(tag,split,paths,starts,n,cd=False):
    print(os.getpid(),split,paths,flush=True)
    dev=split=='dev'
    out=Path(os.environ['O'])/(tag+'.json')
    assert not out.exists()
    engines={}
    digests={}
    for path in paths:
        body=Path(path).read_bytes()
        ver=Path(path).stem
        digests[ver]=hashlib.sha256(body).hexdigest()
        engines[ver]=Model(body.decode())
    if cd:
        from chamfer import measure,torch
        torch.backends.cuda.matmul.allow_tf32=False
    ref,y=dataset(split)
    targets=signature(ref)
    cols=['mmd2','r2g','g2r','div','real_div','cd_r2g','cd_g2r'][:7 if cd else 5]
    result=dict(split=split,seeds=starts,n=n,columns=cols,sha256=digests,by_class={},macro={})
    for start in starts:
        rows={}
        for i,name in enumerate(NAMES):
            t=targets[y==i]
            tt=distance(t,t)
            row={}
            for ver,m in engines.items():
                meshes=[m.geometry(f'generate({i},{s})') for s in range(start,start+n)]
                for s,(v,f) in zip(range(start,start+n),meshes):
                    assert f.min()>=0 and f.max()<len(v) and np.isfinite(v).all() and abs(np.abs(v).max()-.5)<1.e-6,(ver,i,s)
                    u,w,z=v[f].transpose(1,0,2)
                    assert (np.linalg.norm(np.cross(w-u,z-u),axis=1)>1.e-10).all(),(ver,i,s)
                pts=np.stack([surface(v,f,2048,np.random.default_rng(2026)) for v,f in meshes])
                pred=signature(pts)
                pp=distance(pred,pred)
                pt=distance(pred,t)
                metrics=[float(k(pp).mean()+k(tt).mean()-2*k(pt).mean()),float(pt.min(0).mean()),float(pt.min(1).mean()),float(off_diagonal(pp)),float(off_diagonal(tt))]
                if cd:metrics+=measure(ref[y==i,:512].copy(),pts[:,:512],'cuda')
                assert np.isfinite(metrics).all()
                row[ver]=metrics
            rows[name]=row
        result['by_class'][start]=rows
        result['macro'][start]={v:np.mean([r[v] for r in rows.values()],0).tolist() for v in engines}
        print(start,result['macro'][start],flush=True)
    with out.open('x') as stream:json.dump(result,stream,indent=2)
if __name__=='__main__':
    dev=sys.argv[2]=='dev'
    run(sys.argv[1],sys.argv[2],sys.argv[3:],[512,816] if dev else [1200,2200,3200],32 if dev else 64, not dev)

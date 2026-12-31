"""Train-only structural search. Generate each base mesh in JS then score exact vertex edits on CUDA."""
from assembler import *
from mutations import gaps,propose
from evolve import torch,tensor,dist,kernel,splat,Population
from lab import data,signature,surface
from itertools import combinations
import io,sys,math
from preview import check

def prepare(m,c,seeds):
    raw=m.call(f'[{",".join(f"scale({c},{s})" for s in seeds)}]')
    a,b,u=map(np.array,zip(*raw))
    return tensor(a/a.max(-1,keepdims=True)),tensor(b)

class Judge:
    def __init__(self,lib,c,ref,ns=40):
        self.c=c
        self.seeds=np.arange(1584,1584+ns)
        self.js=Model(template(lib['profiles']))
        self.target=tensor(ref)
        self.self_score=kernel(dist(self.target,self.target)).mean().item()
        self.scale,self.bend=prepare(self.js,c,self.seeds)
        rng=np.random.default_rng(2026)
        self.u=tensor(rng.random(2048))
        a,b=tensor(rng.random((2,2048,1)))
        self.a,self.b=a.sqrt(),b
        self.gen=[];self.pen=[];self.r2g=[];self.g2r=[];self.kernel=[]
    def surface_batch(self,meshes):
        n=len(self.seeds)
        v=np.zeros((len(meshes),max(len(v) for v,f in meshes),3))
        f=np.zeros((len(meshes),max(len(f) for v,f in meshes),3),dtype='int64')
        for k,(x,y) in enumerate(meshes):
            v[k,:len(x)]=x;f[k,:len(y)]=y
        v=tensor(v)[:,None]
        amp=.5-v.abs()
        amp[...,2]*=2*v[...,2]
        v=(v+amp*self.bend[None,:,None])*self.scale[None,:,None]
        # One topology per layout, identical for all seeds of this candidate.
        f=tensor(f)
        idx=torch.arange(len(f),device='cuda')[:,None,None]
        seed=torch.arange(n,device='cuda')[None,:,None]
        va,vb,vc=[v[idx,seed,k[:,None,:]] for k in f.unbind(-1)]
        area=torch.linalg.vector_norm(torch.linalg.cross(vb-va,vc-va),dim=-1)
        cdf=area.cumsum(-1)
        ids=torch.searchsorted(cdf/cdf[...,-1:],self.u.expand(len(f),n,-1).contiguous(),right=True)
        a,b,c=[arr[idx,seed,ids] for arr in (va,vb,vc)]
        return a*(1-self.a)+self.a*(self.b*b+(1-self.b)*c)
    def plus(self,candidates,lib,check_path=False):
        meshes=[];valid=[]
        for x in candidates:
            code=layout(x['parts'])
            v,f=self.js.geometry(f"loft('{code}')")
            if not mesh_ok(v,f) or len(v)>620:continue
            meshes.append((v,f));valid.append(x)
            x.update(code=code,gap=gaps(x['parts'])[0],nv=len(v),nf=len(f))
        assert meshes
        for j in range(0,len(meshes),12):
            pts=self.surface_batch(meshes[j:j+12])
            if check_path and j==0:
                runtime=Model(add_adapter(template(lib['profiles'],'|'.join([valid[0]['code']]*55))))
                v,f=check(runtime.ctx.eval(f'obj(generate({self.c},{self.seeds[0]}))'))
                ref=surface(np.asarray(v),np.asarray(f),2048,np.random.default_rng(2026))
                np.testing.assert_allclose(pts[0,0].cpu().numpy(),ref,atol=1e-7)
            g=splat(pts)
            pg=dist(g,self.target)
            loss=kernel(dist(g,g)).mean((1,2))+self.self_score-2*kernel(pg).mean((1,2))
            rec=pg.amin(1);prec=pg.amin(2).mean(1)
            tmp=torch.stack((loss,rec.mean(1),prec),dim=1).cpu().numpy()
            self.gen.append(g);self.r2g.append(rec);self.g2r.append(prec)
            self.kernel.append(kernel(pg).mean((1,2)))
            for x,(l,r,p) in zip(valid[j:],tmp):
                x.update(mmd=float(l),rec=float(r),prec=float(p))
                x['pen']=min(.12,x['gap']*.005)+.00015*len(x['parts'])
                x['score']=float(l+.15*r+.55*p+x['pen'])
                assert math.isfinite(x['score'])
        return valid
    def matrices(self,items):
        g=torch.cat(self.gen)
        u=g.flatten(0,1)
        n=g.shape[1]
        K=torch.cat([kernel(dist(sub,u)).reshape(len(sub),n,len(g),n).mean((1,3)) for sub in g.split(8)])
        return dict(K=K.cpu().numpy().astype('d'),cross=torch.cat(self.kernel).cpu().numpy().astype('d'),
            prec=torch.cat(self.g2r).cpu().numpy().astype('d'),rec=torch.cat(self.r2g).cpu().numpy().astype('d'),
            pen=np.array([x['pen'] for x in items]),rr=self.self_score)
def search(lib,c,target):
    rng=np.random.default_rng([1942,c])
    J=Judge(lib,c,target)
    initial=[dict(tag=t,seed=s,parts=tuple(map(tuple,p)),op='source',generation=0,parent=None,donor=None) for t,s,p in lib['traces'][c]]
    items=J.plus(initial,lib,True)
    for generation in (1,2):
        rank=sorted(range(len(items)),key=lambda j:items[j]['score'])
        keep=rank[:5]
        for t in 'abc':
            a=next((i for i in rank if items[i]['tag']==t),None)
            if a is not None and a not in keep:keep.append(a)
        # Diverse structures have a chance to survive the first round.
        keep.extend(map(int,rng.choice(rank,size=3,replace=False)))
        candidates=propose(items,keep,rng,lib['profiles'],36)
        if candidates:
            valid=J.plus(candidates,lib)
            for x in valid:x['generation']=generation
            items+=valid
    result=J.matrices(items)
    return dict(items=items,**{k:(v.tolist() if isinstance(v,np.ndarray) else v) for k,v in result.items()})
if __name__=='__main__':
    print('start',os.getpid(),time.strftime('%F %T'),torch.__version__,flush=True)
    lib=library()
    a,y=data('train')
    out=[]
    since=time.monotonic()
    for c in range(55):
        ids=np.flatnonzero(y==c)
        subset=np.random.default_rng([398,c]).choice(ids,min(192,len(ids)),replace=False)
        result=search(lib,c,signature(a[subset]))
        out.append(result)
        items=result['items']
        best=[min(z['score'] for z in items if z['generation']<=j) for j in range(3)]
        print(c,NAMES[c],len(items),np.round(best,4),round(time.monotonic()-since,1),flush=True)
    msg=json.dumps(out,separators=(',',':')).encode()
    with (OUT/'search.json.gz').open('xb') as out:out.write(gzip.compress(msg,3,mtime=0))
    print('done',time.strftime('%F %T'),torch.cuda.max_memory_allocated(),flush=True)

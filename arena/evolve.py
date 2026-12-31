"""Batched search over geometry edits. CUDA search uses train only. Re-evaluate emitted JS elsewhere."""
from genetics import *
from lab import data,signature,surface
import torch,sys,time
from preview import check
torch.backends.cuda.matmul.allow_tf32=False
torch.set_num_threads(1)
device='cuda'
def tensor(x):return torch.as_tensor(x,device=device)
def noise(seeds):
    s=seeds.astype('int64')
    out=[]
    for _ in range(6):
        s=(((s^(s>>16))*1597334677)&0xffffffff)
        out.append(s/2147483648-1)
    return np.stack(out,-1).reshape(-1,3,2)
def splat(pts):
    v=((pts+.5)*9).clamp(0,8.99999)
    low=v.long()
    frac=v-low
    ix=low[...,0]+10*low[...,1]+100*low[...,2]
    out=pts.new_zeros((*ix.shape[:-1],1000))
    for i in range(8):
        w=1.
        for j in range(3):
            t=frac[...,j]
            w=w*(t if i>>j&1 else 1-t)
        out.scatter_add_(-1,ix+((i&1)+10*(i>>1&1)+100*(i>>2)),w)
    return (out/pts.shape[-2]).sqrt().float()
def kernel(d):return .5*((-d/.1).exp()+(-d/.4).exp())
def dist(a,b):return (1-a@b.transpose(-1,-2)).clamp_min_(0)

class Population:
    def __init__(self,model,c,seeds,reference):
        self.c=c
        self.seeds=seeds
        self.meshes=[model.geometry(f'generate({c},{s})') for s in seeds]
        n=len(seeds)
        nv=max(len(v) for v,f in self.meshes)
        nf=max(len(f) for v,f in self.meshes)
        V=np.zeros((n,nv,3)); F=np.zeros((n,nf,3),dtype='int64')
        for i,(v,f) in enumerate(self.meshes):
            assert np.isfinite(v).all() and np.allclose(v.min(0),-v.max(0),atol=2e-6) and abs(v.max()-.5)<1e-6,(c,i,v.min(0),v.max(0))
            assert f.min()==0 and f.max()<len(v)
            V[i,:len(v)]=v
            F[i,:len(f)]=f
        self.v=tensor(V)
        self.f=tensor(F)
        self.h=self.v.amax(1)
        self.noise=tensor(noise(seeds))
        self.target=tensor(reference)
        self.rr=kernel(dist(self.target,self.target)).mean()
        rng=np.random.default_rng(2026)
        self.u=tensor(rng.random(2048))
        a,b=tensor(rng.random((2,2048,1)))
        self.a,self.b=a.sqrt(),b
    def vertices(self,dna):
        # Edit selectors (scale and warp), identical in arena/edit.js
        shape=(len(dna),len(self.v),3)
        x=tensor(dna[:,None,:3]).expand(shape)
        y=tensor(dna[:,None,3:]).expand(shape)
        a=tensor(np.array([1.,.87,1.15,1.]))[x]
        a=torch.where(x==3,(.37*self.noise[...,0]).exp(),a)
        b=tensor(np.array([0.,-.22,.22,0.]))[y]
        b=torch.where(y==3,.55*self.noise[...,1],b)
        n=(a*self.h).amax(-1,keepdim=True)
        v=self.v[None]
        amp=self.h[None,:,None,:]-v.abs()
        amp[...,2]*=v[...,2]/self.h[None,:,None,2]
        return (v+amp*b[:,:,None,:])*(a/n/2)[:,:,None,:]
    def sample(self,v):
        p,n,nv,_=v.shape
        batch=torch.arange(p,device=device)[:,None,None]
        index=torch.arange(n,device=device)[None,:,None]
        va,vb,vc=[v[batch,index,k] for k in self.f.unbind(-1)]
        area=torch.linalg.vector_norm(torch.linalg.cross(vb-va,vc-va),dim=-1)
        cdf=area.cumsum(-1)
        cdf=cdf/cdf[...,-1:]
        idx=torch.searchsorted(cdf,self.u.expand(p,n,-1).contiguous(),right=True)
        a,b,c=[arr[batch,index,idx] for arr in (va,vb,vc)]
        return a*(1-self.a)+self.a*(self.b*b+(1-self.b)*c)
    def evaluate(self,dna):
        a=self.sample(self.vertices(dna))
        pred=splat(a)
        pp=dist(pred,pred)
        pt=dist(pred,self.target)
        result=torch.stack([kernel(pp).mean((1,2))+self.rr-2*kernel(pt).mean((1,2)),pt.amin(1).mean(1),pt.amin(2).mean(1),
            (pp.sum((1,2))-pp.diagonal(dim1=-2,dim2=-1).sum(-1))/(pp.shape[1]*(pp.shape[1]-1))],-1)
        return result.cpu().numpy()
    def verify(self,src,dna):
        # Compare a compiled mutation with the search tensor path using identical surface draws.
        test=Model(emit(src,np.tile(dna,(55,1))))
        v,f=test.geometry(f'generate({self.c},{self.seeds[0]})')
        ref=surface(v,f,2048,np.random.default_rng(2026))
        q=self.vertices(dna[None])
        assert np.array_equal(f,self.meshes[0][1])
        np.testing.assert_allclose(v,q[0,0,:len(v)].cpu().numpy(),atol=1.e-10)
        pv=self.sample(q)
        np.testing.assert_allclose(pv[0,0].cpu().numpy(),ref,atol=1.e-8)
        np.testing.assert_allclose(splat(pv)[0,0].cpu().numpy(),signature(ref[None])[0],atol=1.e-6)

def optimize(src,features,labels,tag,n=48,rounds=3):
    start=time.monotonic()
    m=Model(src)
    seeds=np.arange(640,640+n)
    history=[];dna=[];unique=0
    for c in range(55):
        rng=np.random.default_rng([398,c])
        ref=features[labels==c]
        ref=ref[rng.choice(len(ref),min(len(ref),192),replace=False)]
        pop=Population(m,c,seeds,ref)
        if c in (0,10,19,25,41,54):pop.verify(src,np.array([1,2,3,3,1,2]))
        # Keep the previous solution, mutate one slot, cross with the second parent, inject random edits.
        parent=np.zeros(6,dtype=int)
        second=parent.copy()
        rows=[];seen={}
        for j in range(rounds):
            pool=mutate(parent,second,rng)
            missing=list(dict.fromkeys(tuple(map(int,p)) for p in pool if tuple(p) not in seen))
            if missing:
                for lo in range(0,len(missing),12):
                    batch=missing[lo:lo+12]
                    vals=pop.evaluate(np.array(batch))
                    assert np.isfinite(vals).all(),(tag,c)
                    for gene,v in zip(batch,vals):
                        # A small tie penalty favors shorter instruction paths and guards both directions.
                        score=float(v[0]+.15*(v[1]+v[2])+.0015*np.count_nonzero(gene))
                        seen[gene]=[score,*map(float,v)]
                unique+=len(missing)
            if j==0:rows.append([parent.tolist(),seen[tuple(parent)]])
            best=sorted(seen,key=lambda g:(seen[g][0],g))[:2]
            parent,second=map(np.asarray,best)
            rows.append([parent.tolist(),seen[tuple(parent)]])
        history.append(rows)
        dna.append([r[0] for r in rows])
        if c%10==0:print(tag,c,unique,round(time.monotonic()-start,1),flush=True)
    files={}
    for k,instr in enumerate(np.array(dna).transpose(1,0,2)):
        body=src if not k else emit(src,instr)
        name=tag+str(k)
        files[name]=dict(size=size(body),sha256=save(D/(name+'.js'),body),instructions=instr.tolist())
    stats=np.mean([[r[1] for r in row] for row in history],axis=0)
    print(tag,unique,stats,'peak MB',torch.cuda.max_memory_allocated()//10**6,flush=True)
    with (O/(tag+'-search.json')).open('x') as stream:json.dump(dict(pid=os.getpid(),seeds=seeds.tolist(),models=files,scores=history,macro=stats.tolist(),unique=unique),stream)

if __name__=='__main__':
    print('pid',os.getpid(),time.strftime('%F %T'),torch.__version__,flush=True)
    a,y=data('train')
    rng=np.random.default_rng(398)
    # Keep all small classes. Avoid featurizing unused clouds.
    ids=np.concatenate([np.flatnonzero(y==c) if sum(y==c)<=192 else np.random.default_rng([398,c]).choice(np.flatnonzero(y==c),192,replace=False) for c in range(55)])
    features=signature(a[ids])
    print('train subset',len(ids),flush=True)
    for tag in sys.argv[1:]:
        src=source(tag)
        assert len(src.encode())<=8800
        optimize(src,features,y[ids],tag)
    print('done',time.strftime('%F %T'),flush=True)

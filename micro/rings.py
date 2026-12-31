"""Train-only control. Kernel herding over three-ring solids with quantized aspect codes."""
from mini import *
from common import signature
from evolve import torch,dist,tensor,kernel,splat
from itertools import product
counts=(2,8,20)
def emit(codes,n):
    body=(D/'rings.in.js').read_text().rstrip()
    return body.replace('3*K+1',str(3*n+1)).replace('3*K',str(3*n)).replace('%K','%'+str(n)).replace('@',codes)
def word(a,h):return ''.join(chr(i+35) for i in [a//57,a%57,h])
def basis():
    model=Model(emit(''.join(word(0,h)+'#' for h in range(54)),1))
    vs=[];fs=[]
    for h in range(54):
        v,f=model.geometry(f'generate({h},0)')
        vs.append(np.pad(v,((0,24-len(v)),(0,0))))
        fs.append(np.pad(f,((0,44-len(f)),(0,0))))
    return tensor(np.array(vs)),tensor(np.array(fs))
def size_code(x):
    j=x.argmin()
    u,v=np.rint((x[[(j+1)%3,(j+2)%3]]-x[j])/.114).clip(0,31).astype(int)
    return int(((3-j)%3)*1024+32*v+u)
def initialize(x,c):
    # Directors include medians, recursively split centroids and random train objects.
    rng=np.random.default_rng([722,c]);states=[x];codes=[]
    for _ in range(5):
        codes.extend(size_code(np.median(s,axis=0)) for s in states if len(s))
        states=[u for s in states if len(s)>1 for u in np.array_split(s[np.argsort(s[:,s.var(0).argmax()])],2)]
    codes.extend(size_code(x[i]) for i in rng.permutation(len(x))[:30])
    codes=list(dict.fromkeys(codes))[:24]
    rate=int(np.clip(np.std(x-x.mean(1,keepdims=True),axis=0).mean()*92,12,46))
    return list(product(codes,range(54))),rate
def features(V,F,items,rate,num=6):
    rng=np.random.default_rng(2026)
    u=tensor(rng.random(1024))
    a,b=tensor(rng.random((2,1024,1)))
    a=a.sqrt()
    s=np.arange(1584,1584+num)
    noise=[]
    for _ in range(3):
        s=((s^(s>>16))*1597334677).astype('i').astype('int64')
        if s.min()<0:s=s&0xffffffff
        noise.append(s.astype('i').astype(float)/2.15e11*rate)
    q=np.exp(np.stack(noise,1))
    vals=np.array([np.roll(np.exp(-.114*np.array([0,w&31,w>>5&31]))[None,:]*q,-(w>>10),axis=1) for w,h in items])
    vals=tensor(vals/vals.max(2,keepdims=True))
    idx=torch.arange(num,device='cuda')[None,:,None]
    tr=[]
    for off in range(0,len(items),192):
        hs=tensor(np.array([h for w,h in items[off:off+192]]))
        P=V[hs,None]*vals[off:off+192,:,None]
        rs=torch.arange(len(hs),device='cuda')[:,None,None]
        va,vb,vc=[P[rs,idx,k[:,None,:]] for k in F[hs].unbind(-1)]
        area=torch.linalg.vector_norm(torch.linalg.cross(vb-va,vc-va),dim=-1)
        cum=area.cumsum(-1)
        ids=torch.searchsorted(cum/cum[...,-1:],u.expand(len(hs),num,-1).contiguous(),right=True)
        x,y,z=[arr[rs,idx,ids] for arr in (va,vb,vc)]
        tr.append(splat(x*(1-a)+a*(y*b+z*(1-b))))
    return torch.cat(tr)
def pick(g,real,budgets=counts):
    pg=dist(g,real)
    recur=pg.amin(1)
    each=-2*kernel(pg).mean((1,2))+.55*pg.amin(2).mean(1)
    diag=kernel(dist(g,g)).mean((1,2))
    cache={}
    def contribution(i):
        if i not in cache:cache[i]=kernel(dist(g,g[i])).mean((1,2))
        return cache[i]
    result=[]
    for n in budgets:
        ids=[]
        for r in range(3*n):
            if r>=n:old=ids.pop(0)
            linear=each+(diag+2*sum(contribution(i) for i in ids))/(len(ids)+1)
            cover=torch.minimum(recur,recur[ids].amin(0)).mean(1) if ids else recur.mean(1)
            ids.append(int((linear+.15*(len(ids)+1)*cover).argmin()))
        result.append(ids)
    return result
if __name__=='__main__':
    print(stamp(),flush=True)
    V,F=basis()
    x,y=dataset('train')
    lengths=-np.log(np.ptp(x,axis=1).clip(.01,1))
    rows=[]
    for c in range(55):
        ids=np.flatnonzero(y==c)
        ref=np.random.default_rng([398,c]).choice(ids,min(len(ids),192),replace=False)
        items,rate=initialize(lengths[ids],c)
        g=features(V,F,items,rate)
        picked=pick(g,tensor(signature(x[ref]).astype('f')))
        rows.append(dict(rate=rate,n=len(items),words=[[items[i] for i in seq] for seq in picked]))
        print(c,NAMES[c],rate,len(items),[len(set(a)) for a in picked],flush=True)
    for k,j,n in zip(levels,range(3),counts):
        codes=''.join(''.join(word(*t) for t in r['words'][j])+chr(35+r['rate']) for r in rows)
        src=emit(codes,n)
        assert len(src.encode())<=k*1000
        save(D/f'r{k}.js',src)
        print(k,len(src.encode()),len(codes))
    log('rings',rows)
    print(stamp(),torch.cuda.max_memory_allocated())

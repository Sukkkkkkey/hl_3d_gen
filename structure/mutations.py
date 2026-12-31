"""Typed structural edits. Keep paired members together, reason on unrolled part boxes."""
from mining import *
from itertools import product

def boxes(parts):
    ans=[];index=[]
    for j,p in enumerate(parts):
        kind=p[0]//6
        for z,x in product(range(1+(kind&1)),range(1+((kind>>1)&1))):
            b=np.array(p[2:8]).reshape(2,3).astype(float)
            if z:b[:,2]=63-b[::-1,2]
            if x:b[:,0]=63-b[::-1,0]
            ans.append(b);index.append(j)
    return np.array(ans),np.array(index)
def gaps(parts):
    b,idx=boxes(parts)
    if len(b)==1:return 0.,None
    lo=b[:,0];hi=b[:,1]
    dis=np.maximum(0,np.maximum(lo[None]-hi[:,None],lo[:,None]-hi[None]))
    d=np.linalg.norm(dis,axis=-1)
    # A minimum spanning tree of the bounding boxes gives an optimistic separation estimate.
    on=np.zeros(len(b),bool);on[0]=True
    peak=penalty=0.;info=None
    for _ in range(len(b)-1):
        avail=np.where(on[:,None]&~on[None],d,np.inf)
        j,k=np.unravel_index(avail.argmin(),avail.shape)
        on[k]=True
        dist=d[j,k]
        if dist>peak and idx[j]!=idx[k]:
            info=(b[j],b[k],idx[j],idx[k])
            peak=dist
        penalty+=max(0,dist-1)
    return float(penalty),info

def overlap(p,q):
    p0=np.array(p[2:5]);p1=np.array(p[5:8])
    q0=np.array(q[2:5]);q1=np.array(q[5:8])
    v=np.maximum(0,np.minimum(p1,q1)-np.maximum(p0,q0)).prod()
    return v/((p1-p0).prod()+(q1-q0).prod()-v)

def bridge(info):
    a,b,*_=info
    low=np.maximum(a[0],b[0])
    high=np.minimum(a[1],b[1])
    gap=np.maximum(0,low-high)
    ax=int(gap.argmax())
    center=(low+high)/2
    size=np.maximum(gap+2,np.minimum(5,np.maximum(2,(high-low)*.35)))
    p=np.rint(center-size/2).astype(int).clip(0,62)
    q=np.maximum(p+1,np.rint(center+size/2).astype(int).clip(1,63))
    return (ax,0,*p.tolist(),*q.tolist())

def edit(src,other,op,rng,profiles):
    p=list(src);n=len(p)
    ids=np.arange(n);j=int(rng.integers(n));q=p[j]
    def pick(pool):return pool[int(rng.integers(len(pool)))]
    def weight(piece):return np.prod([piece[k+5]-piece[k+2] for k in range(3)])*(2**((piece[0]//6&3).bit_count()))
    major=max(ids,key=lambda i:weight(p[i]))
    if op=='drop':
        if n<3:return
        eligible=[i for i in ids if i!=major and weight(p[i])<.35*weight(p[major])]
        if not eligible:return
        p.pop(pick(eligible))
    elif op=='insert':
        cand=[v for v in other if weight(v)<weight(p[major])*.75 and max(overlap(v,u) for u in p)<.38]
        if not cand:return
        p.append(pick(cand))
    elif op=='graft':
        # Replace the matching part of one program by a whole part from a donor.
        eligible=[(a,b) for a,u in enumerate(src) for b in other if
                  u!=b and (u[0]//6&3)==(b[0]//6&3) and overlap(u,b)>.18]
        if not eligible:return
        j,new=pick(eligible);p[j]=new
    elif op=='profile':
        # Reuse a shared cross-section function without changing external bounds.
        j=major if rng.random()<.6 else j;q=p[j]
        supported=[x for x,curve in enumerate(profiles) if len(curve)<=10 and x!=q[1]]
        opts=[v[1] for v in other if v[1]!=q[1] and v[0]%3==q[0]%3]
        if not opts and len(profiles[q[1]])>10:return
        p[j]=(q[0],pick(opts or supported),*q[2:])
    elif op=='section':
        j=major if rng.random()<.45 else j;q=p[j]
        p[j]=(q[0]+(3 if q[0]//3%2==0 else -3),*q[1:])
    elif op=='bridge':
        _,info=gaps(src)
        if info is None:return
        p.append(bridge(info))
    elif op=='split':
        # Split a solid into two adjoining runs with different sections.
        solid=[a for a in ids if p[a][1]==0 and len(p[a])==8 and p[a][0]<6 and p[a][5+p[a][0]%3]-p[a][2+p[a][0]%3]>12]
        if not solid:return
        j=pick(solid);q=p[j];b=q[0]%3
        cut=int(round(.5*(q[2+b]+q[5+b])))
        u=list(q);v=list(q)
        u[5+b]=cut;v[2+b]=cut
        v[0]=(v[0]+3)%6
        p[j]=tuple(u);p.append(tuple(v))
    else:raise KeyError(op)
    if len(set(p))!=len(p) or tuple(p)==src:return
    if gaps(p)[0]>max(2.,gaps(src)[0]+.5):return
    return tuple(p)

def propose(items,elite,rng,profiles,cap):
    seen={z['parts'] for z in items}
    ops=['section','profile','graft','insert','drop','split','bridge']
    ret=[]
    donors=[k for k,z in enumerate(items) if z['generation']==0]
    for j in range(4*cap):
        i=int(rng.choice(elite))
        other=int(rng.choice(donors))
        op=ops[j%len(ops)]
        candidate=edit(items[i]['parts'],items[other]['parts'],op,rng,profiles)
        if not candidate or candidate in seen:continue
        seen.add(candidate)
        uses=op in ['insert','graft']
        ret.append(dict(parts=candidate,tag=items[i]['tag'],seed=items[i]['seed'],op=op,parent=i,
                        donor=other if uses else None,generation=items[i]['generation']+1))
        if len(ret)>=cap:break
    return ret

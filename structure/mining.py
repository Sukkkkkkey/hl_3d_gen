"""Identify loft subroutines and mirror calls from three independent, frozen JS parents."""
from pathlib import Path
from base55 import Model,NAMES
from collections import Counter
import os,json,hashlib,numpy as np,time
S=Path(__file__).resolve().parent
OUT=Path(os.environ["O"])
TMP=Path(os.environ["T"])
ABC="0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz-_"
def enc(nums):
    assert max(nums)<=63 and min(nums)>=0
    return ''.join(ABC[v] for v in nums)
def save(path,s):
    if path.exists():assert path.read_text()==s,path
    else:
        with path.open("x") as f:f.write(s)
def machine(tag):
    src=Path(f'arena/{tag}0.js').read_text()
    old,new={
     'a':('w*=r(1.07','_parts.push([V.length,[1,2,0][a],N]);w*=r(1.07'),
     'b':('let m=V.length','_parts.push([V.length,[1,0,2][a],n]);let m=V.length'),
     'c':('let o=V.length\np=p||','_parts.push([V.length,[1,0,2][k],m]);let o=V.length\np=p||')
    }[tag]
    assert src.count(old)==1
    return Model('let _parts=[];'+src.replace(old,new)+'\nfunction trace(c,s){_parts=[];return [generate(c,s)[0],_parts]}')

def extract(m,i,seed):
    v,marks=m.call(f'trace({i},{seed})')
    v=np.asarray(v)
    v=(v-v.min(0))/np.ptp(v,axis=0)*63
    marks.append((len(v),None,None))
    ret=[]
    for j,(offset,a,n) in enumerate(marks[:-1]):
        pts=v[offset:marks[j+1][0]].reshape(-1,n,3)
        if np.ptp(pts[:,:,a],axis=1).max()>.05:return None
        hi,lo=pts.max(1),pts.min(1)
        h=(hi+lo)*.5
        advance=h[:,a]
        span=np.ptp(advance)
        if span<.2:return None
        b,d=(a+1)%3,(a+2)%3
        diam=(hi-lo).max(0)
        rel=(hi-lo)[:,b]/max(1e-7,diam[b])
        if min(diam[b],diam[d])<=.01:return None
        z=(advance-advance.min())/span
        q=np.rint(63*np.column_stack([z,rel])).astype(int)
        q[:,1]=np.clip(q[:,1],1,63)
        if q[0,0]>q[-1,0]:return None
        if (np.diff(q,axis=0)==0).all(1).any():return None
        if len(q)>2 and np.sum(np.diff(q[:,0])*(q[1:,1]**2+q[1:,1]*q[:-1,1]+q[:-1,1]**2))<=0:return None
        mid=(h[0]+h[-1])/2
        sl=(h[-1]-h[0])/max(1.e-6,z[-1]-z[0]) if z[-1]>z[0] else np.zeros(3)
        if max(abs(sl[b]),abs(sl[d]))>62:return None
        for e in [b,d]:
            mid[e]=np.mean(h[:,e]-sl[e]*(z-.5))
        mid[a]=.5*(advance.min()+advance.max());diam[a]=span
        low=np.rint(mid-diam/2).clip(0,62).astype(int)
        high=np.maximum(low+1,np.rint(mid+diam/2).clip(1,63).astype(int))
        lean=np.rint(sl[[b,d]]/2).astype(int).clip(-31,31)
        if max(abs(lean))==0:lean=[]
        ret.append((a+3*int(n>4),tuple(q.ravel().tolist()),*low.tolist(),*high.tolist(),*[int(x)+31 for x in lean]))
    return ret

def mirror(p,j):
    t,prof,*xyz=p
    axis=t%3
    if axis==j and (prof!=(0,63,63,63) or len(xyz)>6):return
    xyz[j],xyz[3+j]=63-xyz[3+j],63-xyz[j]
    if len(xyz)>6:
        k=6+(j-axis-1)%3
        xyz[k]=62-xyz[k]
    return t,prof,*xyz

def fold(parts):
    parts=list(parts)
    for axis,flag in [(2,6),(0,12)]:
        dst=[]
        while parts:
            p=parts.pop(0)
            q=mirror(p,axis)
            if q and q!=p and q in parts:
                parts.remove(q)
                p=(p[0]+flag,*p[1:])
            dst.append(p)
        parts=dst
    return parts

def mine():
    print('pid',os.getpid(),time.strftime('%F %T'),flush=True)
    models={t:machine(t) for t in 'abc'}
    traces=[[] for _ in NAMES];counts=Counter();fail=Counter();before=after=0
    for c in range(55):
        for t,m in models.items():
            for s in range(90,98):
                parts=extract(m,c,s)
                if not parts:fail[t]+=1;continue
                before+=len(parts)
                parts=fold(parts);after+=len(parts)
                traces[c].append([t,s,parts])
                counts.update([p[1] for p in parts])
    # Seed the dictionary with frequent normalized profiles. Add representatives with largest residual.
    profiles=[(0,63,63,63)]
    def cost(p,q):
        if len(p)!=len(q):return 1.e5
        return sum((x-y)**2 for x,y in zip(p,q))/len(p)
    best={p:cost(p,profiles[0]) for p in counts}
    while len(profiles)<64:
        x=max(best,key=lambda p:best[p]*counts[p]**.75)
        if best[x]<1:break
        profiles.append(x)
        for p in best:best[p]=min(best[p],cost(p,x))
    idx={p:min(range(len(profiles)),key=lambda j:cost(p,profiles[j])) for p in best}
    for i,items in enumerate(traces):
        seen=set();unique=[]
        for tag,seed,parts in items:
            flat=tuple((p[0]+(24 if len(p)>8 else 0),idx[p[1]],*p[2:]) for p in parts)
            ident=tag,flat
            if ident not in seen:
                unique.append([tag,seed,flat]);seen.add(ident)
        traces[i]=unique
    print('skipped',fail,'templates',sum(map(len,traces)),'minimum',min(map(len,traces)),'parts',before,after,'profiles',len(counts),len(profiles),sum(map(len,profiles)))
    print('donors',Counter(t for row in traces for t,_,_ in row))
    assert all(traces)
    save(OUT/'library.json',json.dumps(dict(profiles=profiles,traces=traces,before=before,after=after,raw_profiles=len(counts),skipped=fail)))
if __name__=='__main__':mine()

from pathlib import Path
from lab import Model
import numpy as np,sys,re
for name in ['b1','b2','b4']:
 p=Path('micro/b')/(name+'.js')
 src=p.read_text()
 ss=re.findall(r'"((?:[^"\\]|\\.)*)"',src)
 print(name,len(src.encode()),[len(t) for t in ss],flush=True)
 js=Model(src)
 rng=np.random.default_rng(1396)
 mx=0
 mn=10
 low=0
 for i in range(55):
  saved=set()
  for s in [*range(16),*rng.integers(-2147483648,2147483647,size=16)]:
   call=f'generate({i},{s})'
   v,f=js.geometry(call)
   if s<3:
    a,b=js.geometry(call)
    assert np.array_equal(v,a) and np.array_equal(f,b)
   assert np.isfinite(v).all() and abs(np.ptp(v,axis=0).max()-1)<1.e-6
   assert np.max(abs(v.min(0)+v.max(0)))<1.e-6
   saved.add(v.tobytes())
   a,b,d=v[f].transpose(1,0,2)
   mn=min(mn,np.linalg.norm(np.cross(b-a,d-a),axis=1).min())
   mx=max(mx,len(v))
   edges=np.stack([f,np.roll(f,-1,1)],-1).reshape(-1,2)
   assert len(np.unique(1000*edges[:,0]+edges[:,1]))==len(edges)
   assert np.array_equal(np.sort(1000*edges[:,0]+edges[:,1]),np.sort(edges[:,0]+1000*edges[:,1]))
   cut=np.flatnonzero(np.maximum.accumulate(f.max(1))[:-1]<np.minimum.accumulate(f.min(1)[::-1])[::-1][1:])+1
   vols=np.add.reduceat((a*np.cross(b,d)).sum(1),np.r_[0,cut])
   assert vols.min()>0,(name,i,s,vols)
  assert len(saved)==32,(name,i)
 print('audited',name,55*32,'mx',mx,'mn',mn,flush=True)

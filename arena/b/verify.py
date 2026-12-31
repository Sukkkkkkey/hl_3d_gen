from lab import Model
import numpy as np,sys
from pathlib import Path
js=Model(Path(sys.argv[1]).read_text())
mx=0
mn=1
n=0
for c in range(55):
 for s in [-2147483648,2147483647,0,-1,*range(200,224)]:
  expr=f'generate({c},{s})'
  v,f=js.geometry(expr)
  if s==-1:
   x,y=js.geometry(expr)
   assert np.array_equal(x,v) and np.array_equal(y,f)
  assert np.allclose(v.min(0)+v.max(0),0,atol=1e-6) and abs(np.ptp(v,0).max()-1)<1e-6
  assert f.min()==0 and f.max()==len(v)-1 and len(v)<=450
  a,b,d=v[f].transpose(1,0,2)
  ar=np.linalg.norm(np.cross(b-a,d-a),axis=-1).min()
  assert ar>1.e-10
  e=np.stack([f,np.roll(f,-1,1)],-1).reshape(-1,2)
  assert len(np.unique(e[:,0]*1000+e[:,1]))==len(e)
  assert np.array_equal(np.sort(e[:,0]*1000+e[:,1]),np.sort(e[:,1]*1000+e[:,0]))
  cut=np.flatnonzero(np.maximum.accumulate(f.max(1))[:-1]<np.minimum.accumulate(f.min(1)[::-1])[::-1][1:])+1
  vols=np.add.reduceat((a*np.cross(b,d)).sum(1),np.r_[0,cut])
  assert vols.min()>0,(c,s,vols)
  mx=max(mx,len(v))
  mn=min(mn,ar)
  n+=1
print('verified',n,'maxV',mx,'minCross',mn)

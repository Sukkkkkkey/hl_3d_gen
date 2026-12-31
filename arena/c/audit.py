from lab import Model
from pathlib import Path
import numpy as np,sys
from collections import Counter
m=Model(Path(sys.argv[1]).read_text())
vmax=0
fmax=0
amin=1
volmin=1
for c in range(55):
 for s in range(200,224):
  v,f=m.geometry(f'generate({c},{s})')
  vmax=max(vmax,len(v));fmax=max(fmax,len(f))
  assert np.isfinite(v).all() and np.isclose(np.abs(v).max(),.5)
  assert np.allclose(v.min(0),-v.max(0))
  assert f.min()==0 and f.max()==len(v)-1
  e=Counter((int(i),int(j)) for a,b,d in f for i,j in ((a,b),(b,d),(d,a)))
  assert all(e[j,i]==count==1 for (i,j),count in e.items()),(c,s)
  w=v[f]
  area=np.linalg.norm(np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]),axis=1)
  amin=min(amin,area.min());assert area.min()>1e-10,(c,s)
  vols=np.linalg.det(w)
  a=0
  for b in np.flatnonzero(np.minimum.accumulate(f.min(axis=1)[::-1])[::-1][1:]>np.maximum.accumulate(f.max(axis=1))[:-1])+1:
   q=vols[a:b].sum()/6;assert q>0,(c,s,a,b,q)
   volmin=min(q,volmin);a=b
  q=vols[a:].sum()/6;assert q>0,(c,s,a,q)
  volmin=min(q,volmin)
  if s==200:
   v1,f1=m.geometry(f'generate({c},{s})')
   assert np.array_equal(v,v1) and np.array_equal(f,f1)
print('1320 checks ok, max vertices',vmax,'max faces',fmax,'least double area',amin,'least signed component volume',volmin)

from lab import Model,data,NAMES
from pathlib import Path
import numpy as np,sys
m=Model(Path(sys.argv[1]).read_text())
a,y=data()
def draw(i,s):
 v,f=m.geometry(f'generate({i},{s})')
 w=v[f]
 area=np.linalg.norm(np.cross(w[:,1]-w[:,0],w[:,2]-w[:,0]),axis=1)
 assert area.min()>1e-10,(i,s,area.min())
 assert np.linalg.det(w).sum()>0,(i,s)
 rng=np.random.default_rng(2026)
 return (w[rng.choice(len(f),2048,p=area/area.sum())]*rng.dirichlet((1,)*3,2048)[:,:,None]).sum(axis=1)
def stats(x):
 d=np.ptp(x,axis=1)
 n=x/d[:,None,:]
 return np.hstack([d,n.mean(axis=1),n.std(axis=1),np.stack([(n[:,:,0]*n[:,:,1]).mean(axis=1)*3],1)])
def fmt(x):
 return ' '.join('%3d'%round(100*k) for k in x)
for i,name in enumerate(NAMES):
 t=stats(a[y==i])
 p=stats(np.array([draw(i,j) for j in range(200,224)]))
 print('%2d %-10s'%(i,name),fmt(t.mean(0)),':',fmt(p.mean(0)),':',fmt(t.std(0)[3:6]),fmt(p.std(0)[3:6]))

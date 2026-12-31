from lab import *
r=np.random.default_rng(17)
a,y=data()
src=Path('arena/a/entry.js').read_text()
m=Model(src)
for i,n in enumerate(NAMES):
 target=signature(a[y==i][:350]);tt=distance(target,target)
 samples=[]
 for s in range(64):
  v,f=m.geometry(f'generate({i},{s})')
  u,w,t=v[f].transpose(1,0,2)
  assert np.all(np.linalg.norm(np.cross(w-u,t-u),axis=1)>1.e-10),(i,s)
  samples.append(surface(v,f,2048,r))
 pred=signature(np.stack(samples));pp=distance(pred,pred);pt=distance(pred,target)
 vals=[float(k(pp).mean()+k(tt).mean()-2*k(pt).mean()),float(pt.min(0).mean()),float(pt.min(1).mean()),float(off_diagonal(pp)),float(off_diagonal(tt))]
 print(i,n,np.round(vals,4),flush=True)

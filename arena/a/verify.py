from lab import *
src=Path('arena/a/entry.js').read_bytes()
assert len(src)<=8800
js=Model(src.decode())
m=0
worst=1
cnt=0
for i in range(55):
 for s in [*range(200,224),-2**31,-1,0,1,2**31-1]:
  expr=f'generate({i},{s})'
  v,f=js.geometry(expr)
  if s<2:
   v0,f0=js.geometry(expr)
   assert np.array_equal(v,v0) and np.array_equal(f,f0)
  assert f.min()==0 and f.max()==len(v)-1
  assert np.isfinite(v).all() and np.abs(v.min(0)+v.max(0)).max()<1e-6 and abs(np.abs(v).max()-.5)<1e-6
  m=max(m,len(v))
  a,b,c=v[f].transpose(1,0,2)
  d=np.linalg.norm(np.cross(b-a,c-a),axis=1).min()
  assert d>1e-10,(i,s,d)
  worst=min(worst,d)
  e=(f*len(v)+np.roll(f,1,axis=1)).flatten()
  assert len(np.unique(e))==len(e) and np.array_equal(np.sort(e),np.sort(e%len(v)*len(v)+e//len(v)))
  # Every component has a contiguous vertex range, with no split inside
  ranges=np.zeros(len(v),dtype=int)
  np.maximum.at(ranges,f.min(1),f.max(1))
  cut=np.where(np.maximum.accumulate(ranges)==np.arange(len(v)))[0]
  vol=np.bincount(np.searchsorted(cut,f[:,0]),weights=(a*np.cross(b,c)).sum(1))
  assert vol.min()>0,(i,s,vol)
  cnt+=1
print('checked',cnt,'maxV',m,'min2area',worst,'bytes',len(src),'sha',hashlib.sha256(src).hexdigest())

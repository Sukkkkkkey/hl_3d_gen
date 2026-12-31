from lab import *
from preview import check
for n in sys.argv[1:]:
 src=Path('micro/a/a'+n+'.js').read_text()
 js=Model(src)
 assert len(src.encode())<=1000*int(n)
 globals=js.ctx.eval("Object.getOwnPropertyNames(globalThis).sort().join()")
 verts=0
 for i in range(55):
  seen=set()
  seeds=[0,1,2,3,-1,-2147483648,2147483647,*range(200,224)]
  for s in seeds:
   v,f=js.geometry(f'generate({i},{s})')
   verts=max(verts,len(v))
   assert np.isclose(np.ptp(v,axis=0).max(),1)
   assert np.allclose(v.min(0),-v.max(0))
   seen.add(v.tobytes())
   if s==0:
    v0,f0=js.geometry(f'generate({i},{s})')
    assert np.array_equal(v,v0) and np.array_equal(f,f0)
   check('\n'.join('v %g %g %g'%tuple(pt) for pt in v)+'\n'+'\n'.join('f %d %d %d'%tuple(tr+1) for tr in f))
  assert len(seen)==len(seeds),(i,n)
 assert js.ctx.eval("Object.getOwnPropertyNames(globalThis).sort().join()")==globals
 print(n,verts,len(src.encode()),hashlib.sha256(src.encode()).hexdigest(),flush=True)

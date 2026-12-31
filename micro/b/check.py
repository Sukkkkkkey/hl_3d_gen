from lab import Model,NAMES,evaluate
from preview import check
from pathlib import Path
import numpy as np,sys
for name in sys.argv[1:]:
 p=Path('micro/b')/(name+'.js')
 js=Model(p.read_text())
 mx=0
 n=0
 for i in range(55):
  cache=set()
  for s in [-1,0,1,-2147483648,2147483647,77,200,201,398]:
   v,f=js.geometry(f"generate({i},{s})")
   assert np.allclose(v.min(0)+v.max(0),0,atol=1e-6) and abs(np.ptp(v,axis=0).max()-1)<1e-6
   obj='\n'.join('v '+ ' '.join(map(str,x)) for x in v)+'\n'+'\n'.join('f '+ ' '.join(map(str,x+1)) for x in f)
   check(obj)
   cache.add(v.tobytes())
   mx=max(mx,len(v))
   n+=1
  assert len(cache)==9,(name,i)
 print('checked',n,mx,flush=True)
 m=np.mean(list(evaluate(str(p)).values()),0)
 print('score',m@[1,.15,.55,0,0])

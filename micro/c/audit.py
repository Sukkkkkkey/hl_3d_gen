from pathlib import Path
from lab import Model
from preview import check
import numpy as np,sys
for name in sys.argv[1:]:
 src=Path(name).read_text()
 model=Model(src)
 mx=0
 for i in range(55):
  previous=set()
  for s in range(200,224):
   v,f=model.geometry(f'generate({i},{s})')
   mx=max(mx,len(v))
   assert np.isclose(abs(v).max(),.5) and np.allclose(v.max(0),-v.min(0)),(i,s)
   assert v.tobytes() not in previous,(i,s)
   previous.add(v.tobytes())
   lines=['v %.8f %.8f %.8f'%tuple(a) for a in v]+['f %d %d %d'%tuple(a+1) for a in f]
   check('\n'.join(lines))
 print(name,len(src.encode()),mx,'OK')

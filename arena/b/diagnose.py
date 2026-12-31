from lab import data,NAMES,Model,surface,signature,distance,k
import numpy as np
import sys
from pathlib import Path
p,y=data('train')
ss=signature(p[:2])
print(type(ss))
if hasattr(ss,'shape'):print(ss.shape,ss[0])
else:print(str(ss)[:800])
js=Model(Path(sys.argv[1]).read_text())
def desc(p):
 d=np.ptp(p,axis=1)
 x=p/d[:,None]
 return np.concatenate([x.mean(1),x.std(1)],axis=1)
def col(a):
 return ''.join(str(int(round(i*100))).rjust(4) for i in a)
r=np.random.default_rng(6871)
for i,n in enumerate(NAMES):
 a=p[y==i][:200]
 s1=signature(a)
 b=np.stack([surface(*js.geometry(f'generate({i},{s})'),2048,np.random.default_rng(2026)) for s in r.integers(-2**31,2**31,36)])
 s2=signature(b)
 rr=desc(a);gg=desc(b)
 aa=distance(s1,s1);ab=distance(s1,s2);bb=distance(s2,s2)
 m=(k(aa).mean()+k(bb).mean()-2*k(ab).mean())
 print(f"{i:2d} {n:9} {m:5.3f} {np.mean(aa):5.3f} {np.mean(bb):5.3f} C {col(rr.mean(0))} {col(gg.mean(0))} D {col(rr.std(0))} {col(gg.std(0))}")

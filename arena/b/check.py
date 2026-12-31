import numpy as np
from lab import data,NAMES,Model,surface
from pathlib import Path
import sys
a,y=data('train')
js=Model(Path(sys.argv[1]).read_text())
def desc(p):
 d=np.ptp(p,axis=1)
 x=p/d[:,None]
 return np.concatenate([d,p.mean(1),p.std(1),x.mean(1),x.std(1)],axis=1)
def col(a):
 return ''.join(str(int(round(i*100))).rjust(4) for i in a)
for i,n in enumerate(NAMES):
 rr=desc(a[y==i])
 gg=desc(np.stack([surface(*js.geometry(f'generate({i},{s})'),2048,np.random.default_rng(2026)) for s in range(64)]))
 print(f"{i:2d} {n:9} S {col(rr.mean(0)[:3])} {col(gg.mean(0)[:3])} D {col(rr.std(0)[:3])} {col(gg.std(0)[:3])} C {col(rr.mean(0)[9:])} {col(gg.mean(0)[9:])}")

"""Compare generated surface centroids and RMS radii to training, per category."""
from lab import data,Model,NAMES,surface
from pathlib import Path
import numpy as np,sys
def stats(x):
    x=(x-x.min(1,keepdims=True))/np.ptp(x,axis=1,keepdims=True)-.5
    return np.column_stack([x.mean(1)[:,:2]*100,x.std(1)*300])
def fmt(x):return ' '.join('%3d'%round(z) for z in x)
js=Model(Path(sys.argv[1]).read_text())
X,Y=data()
for i,n in enumerate(NAMES):
    s=stats(X[Y==i])
    a=np.array([surface(*js.geometry(f'generate({i},{j})'),2048,np.random.default_rng(j)) for j in range(32)])
    p=stats(a)
    print(f'{i:2} {n:10} {fmt(s.mean(0))} {fmt(p.mean(0))} | {fmt(s.std(0))} {fmt(p.std(0))}')

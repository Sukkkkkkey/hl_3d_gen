import numpy as np
from lab import data,NAMES
a,y=data()
print(a.shape,y.shape)
for i,n in enumerate(NAMES):
    x=a[y==i]
    dims=np.ptp(x,axis=1)
    dims/=dims.max(1,keepdims=True)
    s=x.std(axis=1)*3/dims
    fmt=lambda v:' '.join('%3d'%round(j*100) for j in v)
    print('%2d %-12s %4d'%(i,n,len(x)),fmt(dims.mean(0)),fmt(dims.std(0)),'d10',fmt(np.percentile(dims,10,axis=0)),'d90',fmt(np.percentile(dims,90,axis=0)),'ctr',fmt(x.mean((0,1))),'spread',fmt(s.mean(0)),flush=True)

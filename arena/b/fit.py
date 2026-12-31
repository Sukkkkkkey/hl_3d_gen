from lab import data,NAMES
import numpy as np
p,y=data('train')
codes=[]
for i,n in enumerate(NAMES):
 a=p[y==i]
 d=np.ptp(a,axis=1)
 r=np.random.default_rng(2026)
 # select six equal weight medoids using recursive bisection
 def go(ids,k):
  if k==1:
   return [d[ids][np.linalg.norm(d[ids]-d[ids].mean(0),axis=1).argmin()]]
  q=d[ids]; order=np.argsort((q-q.mean(0))@np.linalg.eigh(np.cov(q.T))[1][:,-1]); m=len(ids)*(k//2)//k
  return go(ids[order[:m]],k//2)+go(ids[order[m:]],k-k//2)
 dims=np.stack(go(np.arange(len(d)),6))
 codes.append(''.join(chr(max(1,round(v*60))+34) for v in dims.flat))
 print(i,n,codes[-1])
open('arena/b/dims.txt','w').write(''.join(codes))

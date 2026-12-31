from lab import data,NAMES,Model,surface,signature,distance,k
import numpy as np
import sys
from pathlib import Path
p,y=data('train')
r=np.random.default_rng(412780)
path=Path(sys.argv[1])
js=Model(path.read_text())
S=''.join(chr(i) for i in range(35,126) if i!=92)
def enc(x):
 i=x.argmax()
 j,m=np.rint(np.roll(x,2-i)[:2]*50).astype(int).clip(1,50)
 h=(i*50+j-1)*50+m-1
 return S[h//90]+S[h%90]
codes=[]
for i,n in enumerate(NAMES):
 a=p[y==i]
 d=np.ptp(a,axis=1)
 e=np.quantile(d,[.06,.94],axis=0)
 d=d[r.choice(len(d),size=42)]
 d=np.r_[d,d.mean(0)[None]*r.uniform(.81,1.19,(25,3)),d[:25]*r.uniform(.73,1.2,(25,3))]
 d=d.clip(*e)
 d/=d.max(1,keepdims=True)
 d=np.unique(np.maximum(1,np.rint(d*50)),axis=0)/50
 T=signature(a[r.choice(len(a),size=min(240,len(a)),replace=False)])
 Q=[]
 for s in r.integers(-2**31,2**31,size=7):
  v,f=js.geometry(f'generate({i},{s})')
  v/=np.ptp(v,axis=0)
  u=v[None]*d[:,None]*r.uniform(.957,1.043,(len(d),1,3))
  u/=np.ptp(u,axis=1).max(1)[:,None,None]
  Q.append(signature(np.stack([surface(x,f,2048,np.random.default_rng(789)) for x in u])))
 Q=np.concatenate(Q)
 B=k(distance(Q,Q)).reshape(7,len(d),7,len(d)).mean((0,2))
 L=k(distance(Q,T)).reshape(7,len(d),-1).mean((0,2))
 selected=[]
 for j in range(8):selected.append((.5*np.diag(B)+B[:,selected].sum(1)-(j+1)*L).argmin())
 for _ in range(10):
  for j in range(8):selected[j]=(.5*np.diag(B)+B[:,selected[:j]+selected[j+1:]].sum(1)-8*L).argmin()
 if i in (14,21,35,54,46,16,11):
  u=d[selected]*.84+.16*np.median(np.ptp(a,axis=1),axis=0)
  d[selected]=u/u.max(1,keepdims=True)
 codes.append(''.join(map(enc,d[selected])))
 print(n,codes[-1],flush=True)
Path(sys.argv[2]).write_text(''.join(codes))

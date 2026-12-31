from lab import *
r=np.random.default_rng(69)
a,y=data()
s=''
for i,n in enumerate(NAMES):
 b=np.ptp(a[y==i],axis=1)
 b=b[r.permutation(len(b))[:800]]
 # kernel herding
 u=np.log(.1+b)
 t=((u[:,None]-u)**2).sum(2)
 k=np.exp(-t*10)+np.exp(-t*100)+np.exp(-t)
 d=5*k.mean(1); p=[]
 for _ in range(5):
  j=d.argmax()
  d-=k[j]
  p.append(b[j])
 q=np.rint(np.sqrt(p)*88).astype(int)
 print(i,n,np.rint(np.array(p)*100).astype(int).tolist())
 s+=''.join(chr(v+35) for v in q.flatten())
print(s)
Path(os.environ['T']+'/sizes').write_text(s.replace('\\','~'))

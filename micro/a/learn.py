from lab import *
a,y=data()
rng=np.random.default_rng(369)
result=[]
for i in range(55):
 b=a[y==i]
 b=b[rng.permutation(len(b))[:512]]
 e=np.ptp(b,axis=1)
 u=np.log(e+.14)
 g=((u[:,None]-u)**2).sum(-1)
 h=1.4*k(distance(signature(b),signature(b)))+np.exp(-g*17)+.5*np.exp(-g*4)
 target=h.mean(1)
 ids=[]
 for _ in range(24):
  if len(ids)==6:ids.pop(0)
  ids.append(((len(ids)+1)*target-h[ids].sum(0)-.5*h.diagonal()).argmax())
 result.append(e[ids]/e[ids].max(1,keepdims=True))
np.save(os.environ['T']+'/dims',result)

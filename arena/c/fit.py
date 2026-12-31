from lab import data,NAMES
import numpy as np,os
a,y=data()
table=''
for i,name in enumerate(NAMES):
 d=np.ptp(a[y==i],axis=1)
 d/=d.max(1,keepdims=True)
 def split(u,k):
  w,v=np.linalg.eigh(np.cov(np.log(u).T));r=v[:,-1];r*=np.sign(r[np.argmax(abs(r))])
  u=u[np.argsort(np.log(u)@r)]
  return [np.median(x,axis=0) for x in np.array_split(u,3)] if k==3 else sum([split(x,3) for x in np.array_split(u,2)],[])
 p=np.array(split(d,6))
 p/=p.max(1,keepdims=True)
 table+=''.join(chr(35+max(1,int(round(x*55)))) for x in p.ravel())
print(table)
open(os.environ['T']+'/d','w').write(table)

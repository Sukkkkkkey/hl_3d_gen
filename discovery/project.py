from lab import data,NAMES
import numpy as np
a,y=data()
for i,n in enumerate(NAMES):
    x=a[y==i]
    x=(x-x.min(1,keepdims=True))/np.ptp(x,axis=1,keepdims=True)
    print(i,n)
    im=[]
    for l,r in [(0,1),(2,1),(0,2)]:
        h=np.histogram2d(x[:,:,r].flatten(),x[:,:,l].flatten(),(11,17))[0]
        im.append([''.join(" .:,-=+*oxX#@"[min(12,int(u))] for u in row) for row in (h[::-1]/h.mean())**.6*6])
    for row in zip(*im): print('   '.join(row))

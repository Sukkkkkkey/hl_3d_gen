from lab import *
a,y=data()
for i in [15,27,36,37,40,44,52,42,16,23]:
 print(i,NAMES[i])
 for l in [(0,1),(0,2)]:
  p=a[y==i]
  p=p/np.ptp(p,axis=1)[:,None]
  def show(x):
   H=np.histogram2d(*x.reshape(-1,3)[:,l].T,bins=(22,12),range=[[-.5,.5]]*2)[0].T[::-1]
   return [''.join(' .:=+*#%@'[v] for v in row) for row in np.minimum(8,(H/H.max())**.42*9).astype(int)]
  for row in zip(*[show(x) for x in [p,*p[:3]]]):print('|'.join(row))

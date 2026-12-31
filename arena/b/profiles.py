from lab import data,NAMES
import numpy as np
p,y=data('train')
for i,n in enumerate(NAMES):
 a=p[y==i]
 d=np.ptp(a,axis=1)
 def report(x):return ' '.join(''.join(f'{v:02d}' for v in t) for t in (np.percentile(x,[13,50,87],axis=0)*99).round().astype(int))
 print(i,n,len(a),report(d),report(np.mean(a,axis=1)),report(np.std(a,axis=1)))

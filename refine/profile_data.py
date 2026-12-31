"""Summarize center, spread, tail and axis coupling using the train split only."""
from base55 import *
a,y=dataset('train')
dev=json.loads((Path(os.environ['VOUT'])/'dev3.json').read_text())['by_class']
for i,name in enumerate(NAMES):
    x=a[y==i]
    dims=np.ptp(x,axis=1)
    ratios=np.log(np.maximum(.005,dims[:,[0,1,1]]/dims[:,[2,2,0]]))
    q=np.percentile(ratios,[10,90],axis=0)
    base=dev[name]['hl3']
    arr=lambda v:','.join(str(int(t)) for t in np.rint(v*100))
    print('%2d %-11s'% (i,name),arr(np.median(dims,0)),arr(np.asarray(base[5:])), 'r',arr((q[1]-q[0])/2.56),'mid',arr(np.median(x.mean(1),0)),'d',arr(np.asarray([dev[name]['ref'][0],base[3],base[0],base[2]])))

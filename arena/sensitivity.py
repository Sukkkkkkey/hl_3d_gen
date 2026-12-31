"""Paired category resampling. This is a sensitivity check, not an independent reproduction."""
from rank import *
import csv
d={}
for row in csv.DictReader((O/'classes.csv').read_text().splitlines()):
    d.setdefault(row['entry'],[]).append(float(row['test_mmd2']))
for key in d:assert len(d[key])==55
ix=np.random.default_rng(398).integers(0,55,(10000,55))
out={}
for l,r in [('a3','b2'),('a3','a0'),('b2','b0'),('c3','c0'),('ref2','ref0'),('b2','shuffle')]:
    delta=np.array(d[l])-d[r]
    q=np.quantile(delta[ix].mean(1),[.025,.975])
    out[l+'-'+r]=[float(delta.mean()),*map(float,q),int((delta<0).sum())]
    print(l,r,out[l+'-'+r])
save(O/'sensitivity.json',json.dumps(out,indent=2))

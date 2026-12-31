"""Aggregate by category, then across matched seed cohorts. Write portable class metrics."""
from corpus import DST
from base55 import *
import csv
def load(name):
    return json.loads((DST/(name+'.json')).read_text())
allvals={}
for scope,paths in [('test',('held','discovery','intervention','corrected')),('all',('coverage','coverage-agent','coverage-detail'))]:
    means={}
    for path in paths:
        d=load(path)
        for v,digest in d['sha256'].items():
            tag='hl3' if v=='v3' else v
            js={'hl3':'full55/hl3.js','candidate':'discovery/candidate.js'}.get(tag,f'refine/{tag}.js')
            assert hashlib.sha256(Path(js).read_bytes()).hexdigest()==digest
            groups=list(d['by_class'].values()) if scope=='test' else [d['by_class']]
            mat=np.array([[row[k][v] for k in NAMES] for row in groups])
            means[tag]=mat.mean(0)
            print(scope,tag,means[tag].mean(0).round(7), 'runs',mat[:,:,0].mean(1).round(6))
    for a,b in [('hl3','plus'),('hl3','candidate'),('plus','candidate'),('candidate','detail')]:
        base=means[a]
        delta=means[b]-base
        print(a,b,'lower',(delta<0).sum(0),'change%',(100*delta.mean(0)/base.mean(0)).round(2))
        print('biggest changes',[(NAMES[i],round(float(delta[i,0]),4)) for i in np.argsort(delta[:,0])[[0,1,2,-3,-2,-1]]])
    allvals[scope]=means
with (DST/'metrics.csv').open('x') as stream:
    out=csv.writer(stream)
    out.writerow(['split','generator','id','synset','class','MMD2','real_to_gen','gen_to_real','div_gen','div_real','chamfer_real_to_gen','chamfer_gen_to_real'])
    for scope,means in allvals.items():
        for key,values in means.items():
            for i,row in enumerate(values):
                out.writerow([scope,key,i,SYN[i],NAMES[i],*row.round(9),*(['',''] if len(row)==5 else [])])
print('by class written')

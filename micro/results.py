"""Paired comparison using the previous round's test arrays after hash/seed checks."""
from pages import *
import io,csv
def summarize():
    lock=load('freeze')
    ver=[*lock['test'],'guard','parts']
    hashes={};by={};repeats={};sizes={}
    for name in ver:
        prev=name in ('guard','parts')
        data=json.loads((O.parent/'struct31'/(name+'-test.json')).read_text()) if prev else load(name+'-test')
        assert data['split']=='test' and data['seeds']==[1200,2200,3200] and data['n']==64
        columns=['mmd2','r2g','g2r','div','real_div','cd_r2g','cd_g2r']
        assert data['columns']==columns
        hashes[name]=sha(paths[name].read_text())
        assert hashes[name]==data['sha256'][name]
        if not prev:assert lock['sha256'][name]==hashes[name]
        sizes[name]=len(raw(name).encode())
        A=np.array([[data['by_class'][str(s)][c][name] for c in NAMES] for s in data['seeds']])
        assert A.shape==(3,55,7) and np.isfinite(A).all()
        repeats[name]=A.mean(1).tolist()
        by[name]=A.mean(0)
    macros={v:a.mean(0).tolist() for v,a in by.items()}
    for v in ver:print(v,sizes[v],np.round(macros[v],6))
    pairs={}
    idx=np.random.default_rng(398).integers(0,55,(10000,55))
    for t,b in [('j1','a1'),('j1','q1'),('j1','r1'),('j2','j1'),('j2','b2'),('j4','j2'),('b4','j2'),('b4','b2'),('j4','b4'),('b4','guard'),('j4','parts')]:
        d=by[t]-by[b]
        ci=np.quantile(d[idx].mean(1),[.025,.975],axis=0).T
        order=np.argsort(d[:,0])
        pairs[t+'-'+b]=dict(diff=d.mean(0).tolist(),lower=(d<0).sum(0).tolist(),ci=ci.tolist(),order=[NAMES[i] for i in order])
        print(t,b,'MMD',np.round([d[:,0].mean(),*ci[0]],6),int((d[:,0]<0).sum()),'CD',np.round(d[:,5:].mean(0),6))
        if (t,b) in [('j1','a1'),('b4','guard'),('j4','b4')]:
            print([(NAMES[i],round(float(d[i,0]),4)) for i in [*order[:4],*order[-4:]]])
    report=dict(score={v:score(row) for v,row in macros.items()},sha256=hashes,js=sizes,columns=columns,macro=macros,repeats=repeats,pairs=pairs)
    buf=io.StringIO()
    w=csv.writer(buf,lineterminator='\n')
    w.writerow(['class','program','bytes',*columns])
    for i,name in enumerate(NAMES):
        for v in ver:w.writerow([name,v,sizes[v],*[format(x,'.9f') for x in by[v][i]]])
    save(O/'per-class.csv',buf.getvalue())
    save(O/'results.json',json.dumps(report,indent=2))
if __name__=='__main__':summarize()

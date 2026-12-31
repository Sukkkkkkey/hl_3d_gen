"""Merge the frozen and paired results, preserving class identity."""
from rank import *
import csv
def collect():
    lock=load('freeze')
    res=[];runs={};rows={};sizes={};mmd={}
    for t,names in lock['paired_tests'].items():
        d=load(t+'-test')
        assert d['seeds']==[1200,2200,3200] and d['n']==64 and d['split']=='test'
        print('lane',t,flush=True)
        for x in names:
            assert d['sha256'][x]==lock['sha256'][x]==sha((D/(x+'.js')).read_text())
            ar=np.array([[group[k][x] for k in NAMES] for group in d['by_class'].values()])
            assert ar.shape==(3,55,7)
            runs[x]=ar.mean(1)
            rows[x]=ar.mean(0)
            mmd[x]=ar.mean((0,1))
            sizes[x]=size((D/(x+'.js')).read_text())
            print(x,sizes[x],mmd[x].round(6),runs[x][:,0].round(5))
    def compare(x,y):
        left,right=rows[x],rows[y]
        delta=right-left
        wins=(delta<0).sum(0)
        pct=delta.mean(0)/left.mean(0)*100
        idx=np.argsort(delta[:,0])
        print(x,'to',y,'lower',wins,'pct',pct.round(2),'top',[NAMES[i] for i in idx[:3]],'bottom',[NAMES[i] for i in idx[-3:]])
        return dict(before=x,after=y,lower=wins.tolist(),pct=pct.tolist())
    effects=[compare(*q) for q in lock['paired_tests'].values() if len(q)==2]
    win=lock['winner']
    effects.extend([compare('shuffle',lock['shuffle_of']),compare('ref0',win),compare(lock['incumbent'],win)])
    with (O/'classes.csv').open('x') as f:
        w=csv.writer(f)
        w.writerow(['id','class','entry','test_mmd2','r2g','g2r','gen_div','real_div','cd_r2g','cd_g2r'])
        for k in rows:
            for i,name in enumerate(NAMES):
                w.writerow([i,name,k,*rows[k][i].round(9)])
    save(O/'results.json',json.dumps(dict(test={k:r.tolist() for k,r in mmd.items()},
        runs={k:r.tolist() for k,r in runs.items()},effects=effects,sizes=sizes),indent=2))
    print('dev ranking [objective,MMD2,real to gen,gen to real,div,real div,raw,wrapped,gzip]')
    for key,r in lock['ranking'].items():print(key,np.round(r[:5],5),r[-3:])
if __name__=='__main__':collect()

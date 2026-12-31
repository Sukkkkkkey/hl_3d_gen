"""All rows vs all saved synthetic meshes within class. Descriptive, not held out."""
from base55 import *
from common import signature,surface
from evaluate import distance,k
from corpus import DST,model
from synthetic import counts,get,audit
import time,sys,multiprocessing as mp

def within(a):
    ka=da=0.
    for j in range(0,len(a),384):
        d=distance(a[j:j+384],a)
        ka+=k(d).sum(dtype='d')
        da+=d.sum(dtype='d')-d.trace(offset=j,dtype='d')
    return ka/len(a)**2,da/(len(a)*(len(a)-1))

def cross(a,b):
    ka=da=0.
    best=np.ones(len(b))
    for j in range(0,len(a),384):
        d=distance(a[j:j+384],b)
        ka+=k(d).sum(dtype='d')
        da+=d.min(1).sum(dtype='d')
        best=np.minimum(best,d.min(0))
    return ka/(len(a)*len(b)),da/len(a),best.mean()

def score(i):
    t=signature(points[labels==i])
    n=len(t)
    tt,real_div=within(t)
    rows={}
    for ver,(folder,m) in folders.items():
        r=m['shards'][i]
        data=(folder/(SYN[i]+'.npz')).read_bytes()
        assert r['synset']==SYN[i] and r['n']==n and hashlib.sha256(data).hexdigest()==r['sha256']
        q=audit(data,n,0)
        assert np.all(q['seeds']==10000*(i+1)+np.arange(n))
        parts=[]
        for lo in range(0,n,128):
            clouds=[surface(v.astype('d'),f,2048,np.random.default_rng(2026))
                    for v,f in (get(q,j) for j in range(lo,min(lo+128,n)))]
            parts.append(signature(np.stack(clouds)))
        p=np.concatenate(parts)
        pp,gen_div=within(p)
        pt,rec,prec=cross(t,p)
        rows[ver]=[float(tt+pp-2*pt),float(rec),float(prec),float(gen_div),float(real_div)]
        assert np.isfinite(rows[ver]).all()
    return NAMES[i],n,rows

if __name__=='__main__':
    print('pid',os.getpid(),time.strftime('%F %T'),flush=True)
    tag,*vers=sys.argv[1:]
    if not vers:
        lock=json.loads((DST/'freeze.json').read_text())
        vers=[lock['winner'],lock['incumbent']]
    dest=DST/(tag+'.json')
    assert not dest.exists()
    folders={}
    for v in vers:
        folder=(DST.parent if v=='v3' else DST)/('corpus-'+v)
        m=json.loads((folder/'manifest.json').read_text())
        assert m['sha256']==model(v)[1]
        folders[v]=(folder,m)
    parts=[dataset(p) for p in ('train','dev','test')]
    points,labels=(np.concatenate(q) for q in zip(*parts))
    del parts
    assert len(points)==52472 and np.bincount(labels).tolist()==counts()
    rows={}
    ns={}
    with mp.get_context('fork').Pool(4) as pool:
        for name,n,row in pool.imap_unordered(score,np.argsort(-np.bincount(labels))):
            rows[name]=row
            ns[name]=n
            print(name,n,round(time.time(),2),flush=True)
    assert len(rows)==55 and sum(ns.values())==52472
    ans={'split':'all descriptive','counts':ns,'by_class':rows,'sha256':{v:m['sha256'] for v,(_,m) in folders.items()},
         'columns':['mmd2','r2g','g2r','div','real_div'],'macro':{},'weighted':{}}
    for v in vers:
        a=np.array([rows[k][v] for k in NAMES])
        ans['macro'][v]=a.mean(0).tolist()
        ans['weighted'][v]=np.average(a,axis=0,weights=counts()).tolist()
    with dest.open('x') as stream:json.dump(ans,stream,indent=2)
    print(ans['macro'],ans['weighted'],time.strftime('%F %T'),flush=True)

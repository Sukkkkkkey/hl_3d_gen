"""Post-freeze geometric diagnostics on reopened mesh shards, independent of the JS encoding."""
from corpus import *
from functools import lru_cache
from itertools import product
categories={1,3,4,10,37,41}
grid=np.array(list(product(np.linspace(-.18,.18,5),repeat=2)))
def depressed(v,f):
    # Orthographic downward rays through the central 36% by 36% of the XZ bounds.
    v=(v-v.min(0))/np.ptp(v,axis=0)-.5
    a,b,c=v[f].transpose(1,0,2)
    b-=a;c-=a
    det=b[:,0]*c[:,2]-b[:,2]*c[:,0]
    good=abs(det)>1.e-10
    a,b,c,det=(x[good] for x in (a,b,c,det))
    x=grid[:,0,None]-a[:,0]
    z=grid[:,1,None]-a[:,2]
    r=(x*c[:,2]-z*c[:,0])/det
    s=(z*b[:,0]-x*b[:,2])/det
    hit=(r>=-1.e-7)&(s>=-1.e-7)&(r+s<=1+1.e-7)
    top=np.where(hit,a[:,1]+b[:,1]*r+c[:,1]*s,-np.inf).max(1)
    return int((np.isfinite(top)&(top<=.25)).sum())>=13
@lru_cache(maxsize=1024)
def topology(key,n):
    f=np.frombuffer(key,dtype='<u2').reshape(-1,3).astype(int)
    x=f.flatten()
    y=f[:,[1,2,0]].flatten()
    directed=x*n+y
    assert len(np.unique(directed))==len(directed)
    assert np.array_equal(np.sort(directed),np.sort(y*n+x))
    parent=list(range(n))
    def find(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]
            i=parent[i]
        return i
    for i,j in zip(x,y):
        p,q=find(i),find(j)
        if p!=q:parent[max(p,q)]=min(p,q)
    roots=np.asarray([find(i) for i in range(n)])
    starts=np.flatnonzero(np.r_[True,np.diff(roots)!=0])
    assert len(set(x))==n
    ix=np.argsort(roots,kind='stable')
    return np.flatnonzero(np.r_[True,np.diff(roots[ix])!=0]),ix
def analyze_shard(task):
    tag,i,r=task
    blob=(O/('corpus-'+tag)/(r['synset']+'.npz')).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==r['sha256']
    q=check_shard(blob,r['n'],0)
    gaps=deep=0
    for j in range(r['n']):
        v,f=get(q,j)
        starts,ix=topology(f.tobytes(),len(v))
        lo=np.minimum.reduceat(v[ix],starts,axis=0)
        hi=np.maximum.reduceat(v[ix],starts,axis=0)
        if len(starts)>1:
            d=lo[:,None,:]-hi[None,:,:]
            adj=(np.maximum(np.maximum(d,d.transpose(1,0,2)),0)**2).sum(-1)<=.01**2
            active=adj[0]
            while not active.all():
                reach=adj[active].any(0)
                if reach.sum()==active.sum():
                    gaps+=1
                    break
                active=reach
        if i in categories:deep+=int(depressed(v.astype(float),f))
    return tag,NAMES[i],dict(n=r['n'],separated=gaps,depressed=deep if i in categories else None)
if __name__=='__main__':
    print('pid',os.getpid(),time.strftime('%F %T'),flush=True)
    tasks=[]
    vers=sys.argv[1:] or showcase()
    result={v:{} for v in vers}
    for tag in vers:
        m=json.loads((O/('corpus-'+tag)/'manifest.json').read_text())
        assert m['sha256']==model(tag)[1]
        tasks.extend((tag,i,r) for i,r in enumerate(m['shards']))
    with mp.get_context('fork').Pool(4) as workers:
        for tag,name,record in workers.imap(analyze_shard,sorted(tasks,key=lambda t:-t[-1]['n'])):result[tag][name]=record
    for tag,table in result.items():
        assert len(table)==55 and sum(r['n'] for r in table.values())==52472
        print(tag,sum(r['separated'] for r in table.values()),sorted(((v['separated'],k) for k,v in table.items()),reverse=True)[:5])
        print({k:(v['depressed'],v['n']) for k,v in table.items() if v['depressed'] is not None})
    save(O/('diagnostic'+('' if not sys.argv[1:] else '-'+'-'.join(vers))+'.json'),json.dumps(result,indent=2))
    print(time.strftime('%F %T'),flush=True)

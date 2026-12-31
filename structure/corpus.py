"""Compute independent shards from the frozen JS, retaining the full55 format and audit."""
from assembler import *
from pages import load
O=OUT
D=S
from synthetic import counts,get,audit as check_shard
import audit,sys,io,time,multiprocessing as mp
from base55 import SYN
DST=O
def model(tag):
    body=(D/(tag+'.js')).read_text()
    h=sha(body)
    if tag=='snap':
        assert h==load('snap')['sha256'] and load('snap')['parent']==load('freeze')['sha256']['guard']
    else:assert h==load('freeze')['sha256'][tag]
    return Model(body),h

def make_shard(args):
    i,n,src,path=args
    m=Model(src)
    vs=[];fs=[]
    seeds=np.arange(10000*(i+1),10000*(i+1)+n,dtype='<i4')
    for s in seeds:
        v,f=m.geometry(f'generate({i},{s})')
        assert len(v)<65536 and f.min()>=0 and f.max()<len(v)
        vs.append(v.astype('<f4'));fs.append(f.astype('<u2'))
    q=dict(vertices=np.vstack(vs),faces=np.vstack(fs),seeds=seeds,
        voff=np.cumsum([0]+list(map(len,vs))),foff=np.cumsum([0]+list(map(len,fs))),label=np.full(n,i,dtype=np.uint8))
    buf=io.BytesIO()
    np.savez_compressed(buf,**q)
    filename=path/(SYN[i]+'.npz')
    data=buf.getvalue()
    if not filename.exists():
        with filename.open('xb') as f:f.write(data)
    for attempt in range(5):
        if filename.read_bytes()==data:break
        time.sleep(.25)
    else:raise RuntimeError(str(filename))
    out=check_shard(data,n,0)
    for j in (0,n-1):
        v,f=get(out,j)
        assert np.array_equal(v,vs[j]) and np.array_equal(f,fs[j])
    return dict(label=i,name=NAMES[i],synset=SYN[i],n=n,bytes=len(data),sha256=hashlib.sha256(data).hexdigest())

def main(tag,make,nworker):
    path=O/('corpus-'+tag)
    start=time.monotonic()
    print('start',tag,os.getpid(),time.strftime('%F %T'),flush=True)
    audit.model=model
    if make:
        _,digest=model(tag)
        src=(D/(tag+'.js')).read_text()
        assert sha(src)==digest
        path.mkdir(exist_ok=True)
        ns=counts()
        jobs=[(i,ns[i],src,path) for i in sorted(range(55),key=lambda i:-ns[i])]
        rows=[]
        with mp.get_context('fork').Pool(nworker) as pool:
            for row in pool.imap_unordered(make_shard,jobs):
                print(tag,row['name'],row['n'],round(time.monotonic()-start,1),flush=True)
                rows.append(row)
        info=dict(version=tag,sha256=digest,faces='local zero-based',axis='+Y up',first_seed=10000,
                  stride=10000,points=0,shards=sorted(rows,key=lambda r:r['label']))
        save(path/'manifest.json',json.dumps(info,indent=2))
        print('bytes',sum(r['bytes'] for r in rows),flush=True)
    audit.analyze(path)
    print('verified',tag,os.getpid(),round(time.monotonic()-start,1),time.strftime('%F %T'),flush=True)

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser()
    p.add_argument('tags',nargs='*')
    p.add_argument('--audit',action='store_true')
    p.add_argument('--workers',type=int,default=5)
    args=p.parse_args()
    tags=args.tags or [load('freeze')[k] for k in ['winner','incumbent']]
    for tag in tags:main(tag,not args.audit,args.workers)

"""Read the official archive over HTTPS, caching only needed byte ranges.
The token stays on the HF origin. No proxy is used for archive payloads.
"""
import concurrent.futures as cf
import os, io, time, zipfile, re
from pathlib import Path
import urllib.request as u
import urllib.parse as p
from collections import Counter
import threading
ROOT=Path(os.environ['CORE'])
SIZE=26793802707
REV='6305b350216d5d5aa6572d1e59e39ea97c4ea4bf'
SHA='10ea5262bdb2a1402c1dd8e7d7a1e8c3ea73ce47b4a1f55b3c2ce4fcc946180d'
BLOCK=16*1024**2

class NoRedirect(u.HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None

def signed():
    op=u.build_opener(u.ProxyHandler(),NoRedirect)
    origin=f'https://huggingface.co/datasets/ShapeNet/ShapeNetCore-archive/resolve/{REV}/ShapeNetCore.v2.zip'
    r=u.Request(origin,method='HEAD')
    token = os.getenv('HF_TOKEN', '').strip()
    if not token and Path('.hf_token').is_file():
        token = Path('.hf_token').read_text().strip()
    if not token:
        raise RuntimeError('ShapeNetCore access requires HF_TOKEN or a local .hf_token file')
    r.add_unredirected_header('Authorization','Bearer '+token)
    try:
        op.open(r,timeout=18)
    except u.HTTPError as e:
        assert e.code==302 and int(e.headers['x-linked-size'])==SIZE
        assert e.headers['x-linked-etag'].strip('"')==SHA
        link=e.headers['Location']
        site=p.urlsplit(link)
        assert site.scheme=='https' and site.hostname.endswith(('.hf.co','.huggingface.co'))
        return link
    raise RuntimeError('HF did not issue CDN redirect')

class Archive(io.RawIOBase):
    def __init__(self):
        self.pos=0
        self.link=None
        self.lock=threading.Lock()
        self.op=u.build_opener(u.ProxyHandler({}),NoRedirect)
        self.cache=ROOT/'blocks'
        self.cache.mkdir(parents=True,exist_ok=True)
        self.start=time.perf_counter()
        self.last=(-1,None)

    def block(self,i):
        file=self.cache/f'{i:05d}.bin'
        a=i*BLOCK
        b=min(SIZE,a+BLOCK)
        if file.exists():
            buf=file.read_bytes()
            assert len(buf)==b-a,file
            return buf
        for attempt in range(4):
            try:
                with self.lock:
                    if self.link is None: self.link=signed()
                r=u.Request(self.link,headers={'Range':f'bytes={a}-{b-1}'})
                with self.op.open(r,timeout=55) as f:
                    assert f.status==206 and f.headers['Content-Range']==f'bytes {a}-{b-1}/{SIZE}'
                    data=f.read(b-a+1)
                    assert len(data)==b-a
                break
            except Exception as exc:
                print('retry',i,type(exc).__name__,getattr(exc,'code',''),flush=True)
                if attempt==3: raise RuntimeError(f'read block {i} failed') from None
                if getattr(exc,'code',0)==403: self.link=None
                time.sleep(2**attempt)
        with file.open('xb') as out: out.write(data)
        print('block',i,b-a,round(time.perf_counter()-self.start,2),flush=True)
        return data

    def seek(self,off,whence=0):
        self.pos=[0,self.pos,SIZE][whence]+off
        return self.pos

    def seekable(self):return True
    def tell(self):return self.pos
    def read(self,n=-1):
        end=min(SIZE,self.pos+n) if n>=0 else SIZE
        pieces=[]
        while self.pos<end:
            i,offset=divmod(self.pos,BLOCK)
            if self.last[0]!=i: self.last=(i,self.block(i))
            data=self.last[1][offset:offset+end-self.pos]
            pieces.append(data)
            self.pos+=len(data)
        return b''.join(pieces)

    def fetch(self,ids):
        with cf.ThreadPoolExecutor(6) as ex:
            for _ in ex.map(self.block,sorted(set(ids))):pass

def key(f):
    return f.filename.split('/')[-1].split('model_normalized.')[-1] if '/models/model_normalized.' in f.filename else f.filename.rsplit('.',1)[-1] if f.filename.endswith(('.json','.csv')) else 'other'

if __name__=='__main__':
    a=Archive()
    a.fetch(range((SIZE-106000000)//BLOCK,(SIZE-1)//BLOCK+1))
    z=zipfile.ZipFile(a)
    groups={}
    for f in z.infolist():
        groups.setdefault(key(f),[]).append(f)
    for label,files in groups.items():
        print(label,len(files),sum(f.compress_size for f in files),min(f.header_offset for f in files),max(f.header_offset for f in files),files[0].filename)
        if label.endswith('binvox'):
            print('categories',sorted(Counter(f.filename.split('/')[1] for f in files).items()))
    print([f.filename for f in z.infolist() if f.filename.endswith(('.csv','taxonomy.json'))][:80])

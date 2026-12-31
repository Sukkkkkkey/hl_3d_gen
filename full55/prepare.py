"""Extract a deterministic per-model surface cloud and freeze split IDs."""
from catalog import catalog,ROOT
import ctypes as C
import numpy as np
import hashlib,sys,os,json,time,zlib
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

def unpack(path,rle):
    pts=np.zeros((2048,3),np.uint8)
    seed=zlib.crc32(path.encode(),398)
    count=decode(rle,len(rle),pts.ctypes.data_as(C.c_void_p),len(pts),seed)
    return count,pts

if __name__=='__main__':
    print('PID',os.getpid(),flush=True)
    decode=C.CDLL('./.deps/surface.so').surface
    decode.argtypes=[C.c_char_p,C.c_int,C.c_void_p,C.c_int,C.c_uint32]
    z,files,ids=catalog()
    synsets=sorted({s.split('/')[0] for s in ids})
    labels=np.asarray([synsets.index(s.split('/')[0]) for s in ids])
    split=np.array([int(hashlib.sha256(('mini55:'+s.split('/')[1]).encode()).hexdigest()[:8],16)%10 for s in ids])
    print('IDs',len(ids),len({s.split('/')[1] for s in ids}),len(synsets),flush=True)
    raw=np.zeros((len(ids),2048,3),np.uint8)
    counts=np.zeros(len(ids),np.int32)
    start=time.perf_counter()
    def process(row):
        i,packed=row
        assert packed.startswith(b'#binvox 1\ndim 256 256 256\n')
        counts[i],raw[i]=unpack(ids[i],packed.split(b'\ndata\n',1)[1])
        if counts[i]<=0:print('empty/error',i,ids[i],counts[i],flush=True)
    with ThreadPoolExecutor(2) as pool:
        for a in range(0,len(ids),256):
            batch=[(i,z.read(files[i])) for i in range(a,min(a+256,len(ids)))]
            list(pool.map(process,batch))
            if a%4096==0:print('progress',a,round(time.perf_counter()-start,1),flush=True)
    for name,values in [('cloud',raw),('counts',counts),('label',labels),('split',split)]:
        with (ROOT/(name+'.npy')).open('xb') as f:np.save(f,values)
    with (ROOT/'ids.json').open('x') as f: json.dump(dict(ids=ids,synsets=synsets),f)
    print('complete',len(ids),'min med max',min(counts),np.median(counts),max(counts),'failed',sum(counts<=0))
    print('split',np.bincount(split))
    for v in [split<8,split==8,split==9]:
        print(sum(v),np.bincount(labels[v],minlength=55).tolist())
    print('elapsed',time.perf_counter()-start)

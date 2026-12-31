"""Generate class shards with ragged meshes, or use the same seeds to export OBJ.
indices in a face shard are local to each object. No original mesh is embedded.
"""
from pathlib import Path
import argparse,hashlib,io,json,os,time
import numpy as np
from base55 import HERE,NAMES,SYN,ROOT,Model
from common import surface

def model(version):
    data=(HERE/('v2.js' if version=='v2' else 'hl3.js')).read_bytes()
    return Model(data.decode()),hashlib.sha256(data).hexdigest()

def counts():
    return np.bincount(np.load(ROOT/'label.npy')).tolist()

def get(z,j):
    v,f=z['voff'],z['foff']
    return z['vertices'][v[j]:v[j+1]],z['faces'][f[j]:f[j+1]]

def audit(data,n,points):
    with np.load(io.BytesIO(data),allow_pickle=False) as z:
        q={k:z[k] for k in z.files}
    v=q['vertices']; f=q['faces']; nv=np.diff(q['voff']); nf=np.diff(q['foff'])
    assert len(nv)==len(nf)==len(q['seeds'])==n and nv.sum()==len(v) and nf.sum()==len(f)
    assert np.isfinite(v).all() and np.max(abs(v))<=.50001 and min(nv)>0 and min(nf)>0
    assert np.all(f.max(1)<np.repeat(nv,nf))
    if points:assert np.isfinite(q['data']).all() and q['data'].shape==(n,points,3)
    # Rebase within the packed array for a vectorized non-degeneracy check.
    a,b,c=v[f+np.repeat(q['voff'][:-1],nf)[:,None]].transpose(1,0,2)
    cross=np.cross(b-a,c-a)
    assert (np.einsum('ij,ij->i',cross,cross)>0).all()
    return q

def main(args, *, generator=None, frequencies=None):
    dst=args.output
    js,digest=generator if generator is not None else model(args.version)
    populations=[args.count]*55 if args.count else (frequencies if frequencies is not None else counts())
    assert len(populations)==55 and min(populations)>0 and args.points>=0
    dirinfo={'version':args.version,'sha256':digest,'faces':'local zero-based','axis':'+Y up',
             'first_seed':args.seed,'stride':args.stride,'points':args.points,'shards':[]}
    dst.mkdir(parents=True,exist_ok=False)
    start=time.monotonic()
    print('pid',os.getpid(),args.version,flush=True)
    for i,(syn,name,total) in enumerate(zip(SYN,NAMES,populations)):
        vertices,faces,clouds=[],[],[]
        first=args.seed+i*args.stride
        assert 0<=first<=first+total-1<2**31
        seeds=np.arange(first,first+total,dtype=np.int32)
        for seed in seeds:
            v,f=js.geometry(f'generate({i},{seed})')
            if args.points:
                clouds.append(surface(v,f,args.points,np.random.default_rng([i,int(seed),398])))
            vertices.append(v.astype('<f4'))
            faces.append(f.astype('<u2'))
        out=dict(vertices=np.vstack(vertices),faces=np.vstack(faces),seeds=seeds,
                 voff=np.cumsum([0]+list(map(len,vertices))),foff=np.cumsum([0]+list(map(len,faces))),
                 label=np.full(total,i,dtype=np.uint8))
        if args.points: out['data']=np.asarray(clouds,dtype='<f4')
        buf=io.BytesIO()
        np.savez_compressed(buf,**out)
        path=dst/(syn+'.npz')
        with path.open('xb') as f:f.write(buf.getbuffer())
        data=path.read_bytes()
        assert data==buf.getvalue()
        q=audit(data,total,args.points)
        for j in [0,total-1]:
            v,f=get(q,j)
            assert np.array_equal(v,vertices[j]) and np.array_equal(f,faces[j])
        dirinfo['shards'].append(dict(synset=syn,label=i,name=name,n=total,bytes=len(data),
                                        sha256=hashlib.sha256(data).hexdigest()))
        print(i,name,total,round(time.monotonic()-start,1),flush=True)
    with (dst/'manifest.json').open('x') as stream:json.dump(dirinfo,stream,indent=2)
    print('done',sum(populations),sum(i['bytes'] for i in dirinfo['shards']))

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('version',choices=['v2','v3'])
    p.add_argument('output',type=Path)
    p.add_argument('--count',type=int,help='override per-class count')
    p.add_argument('--points',type=int,default=0,help='also sample this many triangle-area points')
    p.add_argument('--seed',type=int,default=10000)
    p.add_argument('--stride',type=int,default=10000,help='independent seed range per class, zero reproduces pilot')
    main(p.parse_args())

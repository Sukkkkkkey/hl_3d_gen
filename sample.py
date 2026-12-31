"""Generate a balanced dataset directly from the standalone JS artifact."""
import argparse,hashlib,io,json
from pathlib import Path
import numpy as np
from common import Model,surface


def sample(dst,count,seed,npoints,objects):
    assert count>0 and npoints>=1 and 0<=seed<=seed+count-1<2**31
    model=Model()
    classes=model.call('classes')
    dst.mkdir(parents=True,exist_ok=False)
    digest=hashlib.sha256(Path('mini3d.js').read_bytes()).hexdigest()
    records=[]
    for c,name in enumerate(classes):
        points=[]
        for s in range(seed,seed+count):
            expr=f'generate({c},{s})'
            v,f=model.geometry(expr)
            rng=np.random.default_rng([c,s,398])
            points.append(surface(v,f,npoints,rng).astype('<f4'))
            if objects:
                path=dst/f'{name.lower()}-{s}.obj'
                path.write_text(model.ctx.eval(f'obj({expr})'))
        record=dict(label=c,name=name,shard=name.lower()+'.npz',count=count)
        # ZIP finalization seeks backwards. OSS supports sequential writes.
        buf=io.BytesIO()
        np.savez_compressed(buf,data=np.stack(points),label=np.full(count,c,dtype=np.int32),
                                seed=np.arange(seed,seed+count,dtype=np.int32))
        with (dst/record['shard']).open('xb') as out:
            out.write(buf.getbuffer())
        records.append(record)
    info=dict(model=digest,seeds=[seed,seed+count-1],npoints=npoints,axis='Y up',obj=objects,
              classes=records,sampling='triangle area, including internal overlapping surfaces')
    (dst/'manifest.json').write_text(json.dumps(info,indent=2)+'\n')
    print(len(records)*count,'shapes,',npoints,'points each at',dst)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    p.add_argument('--count',type=int,default=64,help='draws per class')
    p.add_argument('--seed',type=int,default=398)
    p.add_argument('--npoints',type=int,default=2048)
    p.add_argument('--obj',action='store_true')
    a=p.parse_args()
    sample(a.output,a.count,a.seed,a.npoints,a.obj)


if __name__=='__main__':
    main()

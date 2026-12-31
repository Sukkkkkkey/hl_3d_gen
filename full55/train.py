"""Fit two diagonal Gaussians per class. Budget 55 * 18 literal bytes."""
from base55 import *
from common import surface,signature
from fit import warp


def clusters(v):
    # Deterministic bisecting Lloyd, choose the lower distortion of two restarts.
    best=None
    for axis in np.argsort(-v.var(0))[:2]:
        first=v[:,axis] <= np.median(v[:,axis])
        if first.all(): first=np.arange(len(v))%2==0
        for _ in range(25):
            a,b=v[first].mean(0),v[~first].mean(0)
            closer=((v-a)**2).sum(1) < ((v-b)**2).sum(1)
            if np.array_equal(closer,first) or closer.all() or not closer.any(): break
            first=closer
        error=np.sum((v-np.where(first[:,None],a,b))**2)
        if best is None or error<best[0]: best=error,first
    return (~best[1]).astype(int)


def encode(v,groups,branches):
    q=[]
    residual=np.empty_like(v)
    for k in range(2):
        mask=groups==k
        mean=v[mask].mean(0)
        bins=np.rint(7+mean/.32).clip(0,15).astype(int)
        residual[mask]=v[mask]-(bins-7)*.32
        num=sum(int(b)*16**j for j,b in enumerate(bins))+branches[k]*16**10
        q.extend((num>>(6*i))&63 for i in range(7))
    for axis in (residual[:,:4],residual[:,4:8],residual[:,8:]):
        q.append(int(np.clip(np.rint(np.sqrt(np.mean(axis**2)+.01)*40),1,63)))
    q.append(int(np.clip(np.rint(64*(groups==0).mean()),1,63)))
    assert len(q)==18
    return ''.join(ABC[n] for n in q)


def train(baseline=False):
    from fit import quantize
    restart_rng=np.random.default_rng(711)
    a,y=dataset('train')
    js=Model(make_v2(''))
    rng=np.random.default_rng(398)
    packed=''
    for i,name in enumerate(NAMES):
        points=a[y==i]
        refs=[surface(*js.geometry(f'mesh({i},Array(10).fill(0).concat({k}))'),32768,rng)
              for k in range(1+(i in TWO))]
        if i in TWO:
            g=(signature(points)@signature(np.stack(refs)).T).argmax(1)
        else:
            g=np.zeros(len(points),int)
        v=np.empty((len(points),10))
        for k,template in enumerate(refs):
            if np.any(g==k): v[g==k]=warp(points[g==k],template)
        assert np.isfinite(v).all()
        if baseline:
            packed+=quantize(np.c_[v,1.75*(2*g-1)],restart_rng)
            continue
        if g.min()==g.max():
            branch=[int(g[0])]*2
            g=clusters(v)
        else:
            branch=[0,1]
        print(i,name,len(points),np.bincount(g),branch,flush=True)
        packed+=encode(v,g,branch)
    if baseline:
        import build
        assert len(packed)==10120
        build.GEOMETRY=geometry()
        build.NAMES=NAMES
        return build.bundle(packed)
    assert len(packed.encode())==990
    return make_v2(packed)


if __name__=='__main__':
    print('pid',os.getpid(),flush=True)
    import sys
    if '--baseline' in sys.argv:
        out=Path(os.environ['VT'])/'gmm8.js'
        data=train(True).encode()
        print('gmm8',len(data),hashlib.sha256(data).hexdigest())
        with out.open('xb') as f: f.write(data)
    else:write_js('v2',train())

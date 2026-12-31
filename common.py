"""Data access and a tiny host for the exact same JS used by the browser."""
import os,json
from pathlib import Path
import numpy as np
import quickjs


def data(split):
    import h5py
    points, labels = [], []
    for path in sorted(Path(os.environ['D']).glob(split+'*.h5')):
        with h5py.File(path,'r') as f:
            points.append(f['data'][:])
            labels.append(f['label'][:].ravel())
    a,y = np.concatenate(points),np.concatenate(labels)
    assert a.shape == ({'train':12137,'test':2874}[split],2048,3)
    a -= (a.max(1,keepdims=True)+a.min(1,keepdims=True))*.5
    a /= np.ptp(a,axis=1).max(1)[:,None,None]
    assert np.isfinite(a).all() and set(y)==set(range(16))
    return a,y


class Model:
    def __init__(self,src=None):
        self.ctx=quickjs.Context()
        self.ctx.eval(src if src else Path('mini3d.js').read_text())

    def call(self,expr):
        return json.loads(self.ctx.eval('JSON.stringify('+expr+')'))

    def geometry(self,expr):
        v,f=self.call(expr)
        return np.asarray(v),np.asarray(f,dtype=int)


def surface(v,f,n,rng):
    a,b,c=v[f].transpose(1,0,2)
    area=np.linalg.norm(np.cross(b-a,c-a),axis=1)
    idx=rng.choice(len(f),n,p=area/area.sum())
    u,t=rng.random((2,n,1))
    u=np.sqrt(u)
    return a[idx]*(1-u)+u*(t*b[idx]+(1-t)*c[idx])


def signature(points,res=10):
    # Trilinear splat, square root histogram. No labels or part IDs.
    out=[]
    for i in range(0,len(points),128):
        pts=points[i:i+128]
        v=np.clip((pts+.5)*(res-1),0,res-1.00001)
        low=v.astype(np.int32)
        off=v-low
        base=low@np.array([1,res,res*res],dtype=np.int32)
        base+=np.arange(len(pts),dtype=np.int32)[:,None]*res**3
        a=np.zeros(len(pts)*res**3)
        for dx,dy,dz in np.ndindex(2,2,2):
            w=((off[:,:,0] if dx else 1-off[:,:,0])*
               (off[:,:,1] if dy else 1-off[:,:,1])*
               (off[:,:,2] if dz else 1-off[:,:,2]))
            idx=base+dx+dy*res+dz*res*res
            a+=np.bincount(idx.ravel(),weights=w.ravel(),minlength=len(a))
        out.append(np.sqrt(a.reshape(len(pts),-1)/pts.shape[1]).astype('f'))
    return np.concatenate(out)

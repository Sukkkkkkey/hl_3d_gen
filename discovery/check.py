"""Validate winding, non-degeneracy, normalization and deterministic QuickJS behavior."""
from pathlib import Path
import numpy as np
from lab import Model
import sys
js=Model(Path(sys.argv[1]).read_text())
N=0
nv=nf=0
mmin=10
for i in range(55):
    meshes=set()
    for s in [-1,2**31,2**32-1,*range(48)]:
        v,f=js.geometry(f'generate({i},{s})')
        if s==0:
            v2,f2=js.geometry(f'generate({i},{s})')
            assert np.array_equal(v,v2) and np.array_equal(f,f2)
        assert np.isfinite(v).all() and np.abs(v).max()<=.5 and abs(np.ptp(v,0).max()-1)<1e-10 and np.max(abs(v.min(0)+v.max(0)))<1e-9
        assert f.min()>=0 and f.max()<len(v)
        A,B,C=v[f].transpose(1,0,2)
        normals=np.cross(B-A,C-A)
        area=np.linalg.norm(normals,axis=1).min()
        assert area>1.e-10,(i,s,area)
        assert (A*normals).sum()>0
        n=len(v)
        a=(f*n+np.roll(f,-1,axis=1)).flatten()
        b=(np.roll(f,-1,axis=1)*n+f).flatten()
        assert len(np.unique(a))==len(a) and np.array_equal(np.sort(a),np.sort(b)),(i,s)
        meshes.add(v.tobytes())
        N+=1
        nv=max(nv,len(v));nf=max(nf,len(f));mmin=min(mmin,area)
    assert len(meshes)>=50,(i,len(meshes))
print(N,nv,nf,mmin)

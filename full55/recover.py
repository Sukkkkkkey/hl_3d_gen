"""Use only the original OBJ when the corresponding 256^3 grid is empty."""
from catalog import ROOT,catalog
from common import surface
import numpy as np,io,json,zlib

def readobj(buf):
    v=[]; f=[]
    for line in buf.splitlines():
        if line.startswith(b'v '): v.append(list(map(float,line.split()[1:4])))
        elif line.startswith(b'f '):
            face=[int(i.split(b'/')[0]) for i in line.split()[1:]]
            face=[n-1 if n>0 else len(v)+n for n in face]
            for j in range(2,len(face)): f.append([face[0],face[j-1],face[j]])
    return np.array(v),np.array(f)

if __name__=='__main__':
    z,vol,ids=catalog()
    counts=np.load(ROOT/'counts.npy')
    raw=np.load(ROOT/'cloud.npy')
    originals={}
    for i in np.where((counts<=0)|(np.ptp(raw,axis=1).min(1)==0))[0]:
        obj=z.getinfo('ShapeNetCore.v2/'+ids[i]+'/models/model_normalized.obj')
        v,f=readobj(z.read(obj))
        print('fallback',i,ids[i],obj.file_size,v.shape,f.shape,flush=True)
        if not len(v) or not len(f) or not np.isfinite(v).all(): continue
        a,b,c=v[f].transpose(1,0,2)
        if np.linalg.norm(np.cross(b-a,c-a),axis=1).sum()==0: continue
        pts=surface(v,f,2048,np.random.default_rng(zlib.crc32(ids[i].encode(),398)))
        pts=(pts-pts.min(0))/np.ptp(pts,0).max()
        print('XYZ extents',np.ptp(pts,0))
        originals[str(i)]=np.rint(pts*255).astype(np.uint8)
    buf=io.BytesIO()
    np.savez(buf,**originals)
    with (ROOT/'repairs.npz').open('xb') as out:out.write(buf.getvalue())
    print(len(originals),'recovered')

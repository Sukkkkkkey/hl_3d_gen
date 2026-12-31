"""Check written NPZ shards against manifests, compare exact meshes and verify class counts."""
from synthetic import model,counts,get,audit,NAMES,SYN,Path,np,os,hashlib,json
import sys


def analyze(folder):
    man=json.loads((folder/'manifest.json').read_text())
    js,digest=model(man['version'])
    assert man['sha256']==digest and len(man['shards'])==55
    assert [r['n'] for r in man['shards']]==counts()
    seen={}; collisions={}; total=0
    for i,r in enumerate(man['shards']):
        assert r['name']==NAMES[i] and r['synset']==SYN[i]
        data=(folder/(r['synset']+'.npz')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==r['sha256']
        q=audit(data,r['n'],man['points'])
        assert np.all(q['label']==i)
        first=man['first_seed']+i*man.get('stride',0)
        assert np.array_equal(q['seeds'],np.arange(first,first+r['n']))
        for j,s in enumerate(q['seeds']):
            v,f=get(q,j)
            if not j:
                a,b=js.geometry(f'generate({i},{s})')
                assert np.array_equal(v,a.astype('f')) and np.array_equal(f,b)
            h=hashlib.sha256(v.tobytes()+f.tobytes()).digest()
            if h in seen:
                pair=seen[h],i
                collisions[pair]=collisions.get(pair,0)+1
            seen[h]=i
            total+=1
    print(folder.name,total,len(seen),collisions,flush=True)
    if man.get('stride'): assert not collisions


if __name__=='__main__':
    print('pid',os.getpid(),flush=True)
    for arg in sys.argv[1:]: analyze(Path(arg))

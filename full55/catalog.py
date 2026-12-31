"""All models of the pinned ShapeNetCore v2 release."""
from archive import *
import json,hashlib

def catalog(fetch=False):
    a=Archive()
    if fetch:
        a.fetch(range(26259143753//BLOCK,(SIZE-1)//BLOCK+1))
    z=zipfile.ZipFile(a)
    vol=[f for f in z.infolist() if key(f)=='256.solid.binvox']
    meshes={f.filename.split('/')[1]+'/'+f.filename.split('/')[2] for f in z.infolist() if key(f)=='obj'}
    ids=[f.filename.split('/')[1]+'/'+f.filename.split('/')[2] for f in vol]
    assert len(ids)==len(meshes)==52472 and set(ids)==meshes
    return z,vol,ids

if __name__=='__main__':
    print('pid',os.getpid(),flush=True)
    z,vol,ids=catalog(True)
    print('matched',len(ids))
    for f in vol[:3]:
        b=z.read(f)
        print(f.filename,len(b),b[:98])
    item=z.getinfo('ShapeNetCore.v2/taxonomy.json')
    print('taxonomy',item.header_offset,item.file_size)
    tax=json.loads(z.read(item))
    classes={v.split('/')[0] for v in ids}
    print(sorted((v['synsetId'],v['name']) for v in tax if v['synsetId'] in classes))
    print('taxonomy',len(tax),len(classes))
    if not (ROOT/'taxonomy.json').exists(): (ROOT/'taxonomy.json').write_text(json.dumps(tax))

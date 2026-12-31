"""Check corpus metadata, diagnostic counts and rendered deliverables."""
from pages import *
from PIL import Image
from synthetic import counts
from preview import check
from diagnostic import categories
def verify():
    print('verify',os.getpid())
    root=OUT/'preview'
    n=counts()
    assert sum(n)==52472 and len(n)==55
    for k in ['all','snap-all']:
        all_=load(k)
        assert all_['split']=='all descriptive'
        for name,hash_ in all_['sha256'].items():
            assert hash_==sha(paths[name].read_text())
            v=np.array([all_['by_class'][c][name] for c in NAMES])
            assert [all_['counts'][c] for c in NAMES]==n and np.isfinite(v).all()
            np.testing.assert_allclose(v.mean(0),all_['macro'][name],atol=1e-10)
            np.testing.assert_allclose(np.average(v,weights=n,axis=0),all_['weighted'][name],atol=1e-10)
            info=load('diagnostic-snap' if name=='snap' else 'diagnostic')[name]
            assert [info[c]['n'] for c in NAMES]==n
            print(name,round(v[:,0].mean(),7),sum(d['separated'] for d in info.values()),sum(info[NAMES[i]]['depressed'] for i in categories))
    for name in ['b2','pool','parts','guard','snap']:
        m=Model(bundle(name))
        for i,syn in enumerate(SYN):
            path=root/f'{name}-{syn}-399.obj'
            assert check(path.read_text())==m.call(f'generate({i},399)')
        Image.open(root/(name+'.png')).verify()
    Image.open(root/'structure.png').verify()
    print('checked',len(list(root.glob('*.obj'))),'OBJ')
    for name in [*tags(),'snap','compare']:
        b=(S/(name+'.html')).read_bytes()
        assert b'@PAINT@' not in b and b'@PROGRAMS@' not in b
        print(name,len(b),hashlib.sha256(b).hexdigest())
if __name__=='__main__':verify()

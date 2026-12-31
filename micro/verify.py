"""Cross-check release against the frozen programs and all reopened artifacts."""
from pages import *
from synthetic import counts
from PIL import Image
from collections import Counter
import csv
def verify(expect_probe=True):
    print(stamp(),flush=True)
    lock=load('freeze')
    result=load('results')
    assert sha(Path('arena/measure.py').read_text())==lock['metric']
    assert len(lock['test'])==16 and len(result['sha256'])==18
    for n in lock['test']:
        spec=lock['stats'][n]
        assert sizes(n).items()<=spec.items() and spec['raw']<=1000*int(n[-1])
        assert sha(raw(n))==result['sha256'][n]==load(n+'-dev')['sha256'][n]==load(n+'-test')['sha256'][n]
    table=list(csv.DictReader((O/'per-class.csv').read_text().splitlines()))
    assert len(table)==990
    for n in result['macro']:
        cols=np.array([[float(row[c]) for c in result['columns']] for row in table if row['program']==n])
        np.testing.assert_allclose(cols.mean(0),result['macro'][n],atol=1.e-8)
    for f in ['all','all-b1']:
        x=load(f)
        sizes_=counts()
        assert len(sizes_)==55 and sum(sizes_)==52472
        diag=load('diagnostic'+f[3:])
        for n in x['sha256']:
            assert x['sha256'][n]==sha(raw(n))
            rows=np.array([x['by_class'][name][n] for name in NAMES])
            np.testing.assert_allclose(rows.mean(0),x['macro'][n])
            np.testing.assert_allclose(np.average(rows,axis=0,weights=sizes_),x['weighted'][n])
            assert [x['counts'][k] for k in NAMES]==sizes_==[diag[n][k]['n'] for k in NAMES]
            print(n,'all',round(rows.mean(0)[0],6),sum(v['separated'] for v in diag[n].values()),sum(v['depressed'] or 0 for v in diag[n].values()))
    for folder,vers in [('preview',[*showcase(),'guard']),('series',['b1','b2','b4'])]:
        directory=O/folder
        for name in vers:
            Image.open(directory/(name+'.png')).verify()
            m=Model(raw(name))
            for i,syn in enumerate(SYN):
                obj=(directory/f'{name}-{syn}-399.obj').read_text()
                assert check(obj)==m.call(f'generate({i},399)')
        print('checked',folder,len(vers)*55,'OBJ files')
    if expect_probe:
        for tag in ['probe','probe-b1']:
            p=load(tag)
            for name,v in p['macro'].items():
                rows=np.array(p['by_class'][name])
                np.testing.assert_allclose(v[:3],result['macro'][name][:3],atol=1.e-7)
                np.testing.assert_allclose(rows.mean(0),v)
                print(name,'vs box',np.round(np.array(v)[[0,3,6,7]],6),'wins',sum(rows[:,0]<rows[:,3]))
    print(stamp(),'PASS')
if __name__=='__main__':verify('--early' not in sys.argv)

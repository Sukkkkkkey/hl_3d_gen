"""Shared classes, split-safe data loading, and JS source construction."""
from pathlib import Path
import hashlib, json, os, gzip
import numpy as np
from common import Model
from shapes import ABC
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ['CORE'])
NAMES='Airplane Bin Bag Basket Bathtub Bed Bench Birdhouse Bookshelf Bottle Bowl Bus Cabinet Camera Can Cap Car Cellphone Chair Clock Keyboard Dishwasher Display Headphones Faucet Files Guitar Helmet Jar Knife Lamp Laptop Speaker Mailbox Microphone Microwave Motorbike Mug Piano Pillow Pistol PlantPot Printer Remote Rifle Rocket Skateboard Sofa Stove Table Telephone Tower Train Boat Washer'.split()
SYN='02691156 02747177 02773838 02801938 02808440 02818832 02828884 02843684 02871439 02876657 02880940 02924116 02933112 02942699 02946921 02954340 02958343 02992529 03001627 03046257 03085013 03207941 03211117 03261776 03325088 03337140 03467517 03513137 03593526 03624134 03636649 03642806 03691459 03710193 03759954 03761084 03790512 03797390 03928116 03938244 03948459 03991062 04004475 04074963 04090263 04099429 04225987 04256520 04330267 04379243 04401088 04460130 04468005 04530566 04554684'.split()
TWO={0,16,18,30,49}


def dataset(part):
    info=json.loads((ROOT/'ids.json').read_text())
    assert info['synsets']==SYN
    a,y,fold=[np.load(ROOT/f'{k}.npy') for k in ['cloud','label','split']]
    with np.load(ROOT/'repairs.npz') as fixes:
        for k in fixes.files: a[int(k)]=fixes[k][:,[0,2,1]]  # OBJ is Y-up
    keep={'train':fold<8,'dev':fold==8,'test':fold==9}[part]
    assert len(set(y[keep]))==55
    pts=a[keep].astype('f')[:,:,[1,2,0]]
    pts*=[-1,1,-1]
    pts-=(pts.min(1,keepdims=True)+pts.max(1,keepdims=True))*.5
    extent=np.ptp(pts,axis=1).max(1)
    assert np.all(extent>0)
    return pts/extent[:,None,None],y[keep]


def geometry():
    js=Model((HERE/'recipe.js').read_text())
    classes=[]
    for i in range(len(NAMES)):
        choices=[]
        for v in range(1+(i in TWO)):
            rows=js.call(f'recipe({i},{v})')
            assert rows and all((len(a)-1)%5==0 and len(a)>10 for a in rows), i
            assert all(-32<=k<=31 for row in rows for k in row[1:]),i
            choices.append('.'.join(ABC[row[0]]+''.join(ABC[k+32] for k in row[1:]) for row in rows))
        classes.append(':'.join(choices))
    return '|'.join(classes)


def strip(src):
    return '\n'.join(line.split('//')[0].strip() for line in src.splitlines() if line.split('//')[0].strip())+'\n'


def header():
    return "const classes='"+' '.join(NAMES)+"'.split(' ');\n"


def make_v2(weights):
    src=(HERE/'gmm.js').read_text()
    mesh=Path('kernel.js').read_text().split('function mesh(')[1]
    return strip(header()+src+'\nfunction mesh('+mesh).replace('@W@',weights).replace('@G@',geometry()).replace('@A@',ABC)


def write_js(name,src):
    body=src.encode()
    print(name,len(body),'gzip9',len(gzip.compress(body,9,mtime=0)),hashlib.sha256(body).hexdigest(),flush=True)
    (HERE/f'{name}.js').write_bytes(body)

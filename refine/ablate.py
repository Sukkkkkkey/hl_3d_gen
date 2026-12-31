"""Intervention by the parent after freeze. Same shape program and RNG, manual aspect families."""
from base55 import *
import re
def frozen(path,text):
    if path.exists():assert path.read_text()==text
    else:
        with path.open('x') as f:f.write(text)
D=Path(__file__).resolve().parent
body=Path('discovery/candidate.js').read_text()
assert hashlib.sha256(body.encode()).hexdigest()=='f245aa9dddffb94fb70d6c887b7f370ddfa1b4c0a4e0dea832c2a815cbaa3996'
# No measured cells. One aspect family per object. Consume the original cell draw for seed alignment.
manual="""
D=(...a)=>a.includes(c),i=(s=Math.imul(s^s>>>16,1597334677),s^=s>>>15,R()),
v=D(0)?[4,1,4]:D(1,7,14,21,28,54)?[2,3,2]:D(2,8,12,23,32)?[1,3,3]:
D(3,13,42,48)?[3,3,4]:D(4,6,39,47,49)?[2,1.5,5]:D(5,27,37)?[5,4,4]:
D(9,33,34,51)?[1,3,1]:D(10,15)?[5,2,5]:D(11,45,52,53)?[5,1,1]:
D(16,36)?[5,2,2]:D(17,50)?[1,10,5]:D(18,25,30)?[2,4,2]:
D(19)?[1,6,6]:D(20)?[5,1,14]:D(22)?[1,3,4]:D(24)?[2,3,1]:
D(26,43)?[1,12,4]:D(29)?[3,16,1]:D(31,35,38)?[4,3,5]:
D(40)?[8,5,1]:D(44,46)?[10,2,1]:[1,1,1],j=0,
""".replace('\n','')
# The independent code only uses j and v for dimension decoding at this point.
body=body[:body.index('D=[],d=')]+manual+body[body.index('h,w,l,t,'):]
body=body[:body.index('D[j]=1;')]+'D=v;'+body[body.index('[X,Y,Z]=D=D.map'):]
assert 'charCodeAt' not in body and 'DATA' not in body
m=Model(body)
for c in range(55):
    v,f=m.geometry(f'generate({c},399)')
    assert np.isfinite(v).all() and f.min()>=0 and f.max()<len(v)
print('manual',len(body),len(gzip.compress(body.encode(),9,mtime=0)),hashlib.sha256(body.encode()).hexdigest())
frozen(D/'manual.js',body)

"""One training mean per class with the same quantizer and RNG sequence as candidate.js."""
from base55 import *
def frozen(path,text):
    if path.exists():assert path.read_text()==text
    else:
        with path.open('x') as f:f.write(text)
D=Path(__file__).resolve().parent
body=Path('discovery/candidate.js').read_text()
assert hashlib.sha256(body.encode()).hexdigest()=='f245aa9dddffb94fb70d6c887b7f370ddfa1b4c0a4e0dea832c2a815cbaa3996'
a,y=dataset('train')
dims=np.ptp(a,axis=1)
dims/=dims.max(1,keepdims=True)
def pack(d):
    m=d.mean(0)
    j=m.argmax()
    x,z=np.rint(np.sqrt(m[[(j+1)%3,(j+2)%3]]/m[j])*31).astype(int)
    v=j*1024+x*32+z
    return chr(32+v//64)+chr(32+v%64)
data=''.join(pack(dims[y==i]) for i in range(55))
assert len(data)==110
enc=json.dumps(data)
print('cells',len(data),'escaped',len(enc)-2)
body=body[:body.index('d="')+2]+enc+body[body.index(',i=(s=Math.imul'):]
assert '16*c+2*(8*R()|0)' in body and 'U(.9,1.1)' in body
body=body.replace('16*c+2*(8*R()|0)','R(),2*c')
for tag,src in [('mean',body),('spread',body.replace('U(.9,1.1)','U(.65,1.35)'))]:
    Model(src)
    print(tag,len(src.encode()),len(gzip.compress(src.encode(),9,mtime=0)),hashlib.sha256(src.encode()).hexdigest())
    frozen(D/(tag+'.js'),src)

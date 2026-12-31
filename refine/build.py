"""Losslessly encode constant loft instructions. Do not use a data file at build time."""
from base55 import *
from compile3 import make_v3
import re,sys
from shapes import ABC
D=Path(__file__).resolve().parent
def build(policy,recipe=None):
    raw=(HERE/'recipe.js').read_text()
    recipe=strip(recipe or raw)
    body=make_v3(policy).replace(strip(raw),recipe)
    assert recipe in body
    def fold(m):
        nums=list(map(int,re.findall(r'-?\d+',m.group())))
        axis,kind,mirror=nums[:3]
        out=[axis+3*kind+9*mirror]
        for j in range(3,len(nums),5):
            a,x,z,w,d=nums[j:j+5]
            out.extend([a,z,x,d,w] if axis==1 else [a,x,z,w,d])
        assert min(out)>=-32 and max(out)<=31
        return "L('"+''.join(ABC[v+32] for v in out)+"')"
    body=re.sub(r'p\(\d,\d,\d(?:,\[-?\d+(?:,-?\d+){4}\]){2,}\)',fold,body)
    body=body.replace('let parts=[]',"let parts=[],L=s=>parts.push([...s].map(v=>'"+ABC+"'.indexOf(v)-32))")
    for old,new in zip("parts axis kind mirror recipe randomStream pieces angle coord base radius widths scales face sign scale panel wheel legs shell rigid".split(),'PAKMXGECJBHWDIUSQZNYT'):
        body=re.sub(r'\b'+old+r'\b',new,body)
    body=re.sub(r'\s*([=,{}<>+*;]) *',lambda m:m[0].strip() if '\n' not in m[0] else m[0],body)
    body=body.replace('break\ncase','break;case')
    return body

def save(tag,policy,recipe=None,final=False):
    body=build(policy,recipe).encode()
    path=(D if final else Path(os.environ['T']))/(tag+'.js')
    print(tag,len(body),len(gzip.compress(body,9,mtime=0)),hashlib.sha256(body).hexdigest())
    m=Model(body.decode())
    for i in range(55):
        v,f=m.geometry(f'generate({i},1)')
        assert len(v)>0 and f.max()<len(v)
    if path.exists():assert path.read_bytes()==body
    else:
        with path.open('xb') as stream:stream.write(body)
if __name__=='__main__':
    for tag in sys.argv[1:]:
        p=(D/(tag+'.rules')).read_text()
        r=D/(tag+'.recipe')
        save(tag,p,r.read_text() if r.exists() else None,tag=='plus')

"""Standalone JS generator assembly. Profile operands and programs are completely inlined."""
from mining import *
from genetics import add_adapter,sha
import gzip,re
def template(profiles,code='',strength=1.0):
    B=Path("arena/b2.js").read_text()
    table=next(x for x in B.splitlines() if x.startswith('let m=0,C=i=>')).replace('let m=0,C','let C')
    warp=B.split("g=i=>'")[1].split("'.charCodeAt(c*2+i)")[0]
    js=(S/'runtime.js').read_text()
    return js.replace('@PROF@','.'.join(enc(p) for p in profiles)).replace('@ALPHA@',ABC).replace('@OPS@',warp).replace('@SCALE@',table).replace('@CODE@',code).replace('@W@',str(strength))
def layout(parts):return ''.join(enc(p) for p in parts)
def bytes_of(src):
    raw=add_adapter(src).encode()
    return len(raw),len(gzip.compress(raw,9,mtime=0))
def mesh_ok(v,f):
    a,b,c=v[f].transpose(1,0,2)
    return bool(np.isfinite(v).all() and np.linalg.norm(np.cross(b-a,c-a),axis=1).min()>1.e-9 and np.sum(a*np.cross(b,c))>0)
def library():return json.loads((OUT/'library.json').read_text())
if __name__=='__main__':
    lib=library()
    src=template(lib['profiles'])
    print('fixed bytes',bytes_of(src))
    m=Model(src)
    bad=[];sizes=[]
    for i,options in enumerate(lib['traces']):
        for t,s,p in options:
            code=layout(p)
            v,f=m.geometry(f"loft('{code}')")
            if not mesh_ok(v,f):bad.append((i,t,s))
            sizes.append(len(code))
    print('failed layouts',len(bad),bad[:12],'mean',np.mean(sizes),'total',sum(sizes))
    print(m.call('scale(0,399)'),m.call('scale(22,129)'))

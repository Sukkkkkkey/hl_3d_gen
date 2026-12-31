"""Shared evaluation and packaging. Byte limits apply to raw stand-alone UTF-8 generate(c,s)."""
from base55 import *
from preview import check
from genetics import sha,add_adapter
import sys,time,os,re,gzip
D=Path(__file__).resolve().parent
O=Path(os.environ['O']);T=Path(os.environ['T'])
levels=[1,2,4]
agents='abc'
entries=[f'{a}{k}' for k in levels for a in agents]
sources={n:D/n[0]/(n+'.js') for n in entries}
sources.update({f'r{k}':D/f'r{k}.js' for k in levels})
sources.update({f'j{k}':D/f'j{k}.js' for k in levels})
sources.update(q1=D/'q1.js',guard=Path('structure/guard.js'),parts=Path('structure/parts.js'),snap=Path('structure/snap.js'))
def load(name):
    # A just-closed object can be briefly empty on the mounted store.
    for i in range(12):
        try:return json.loads((O/(name+'.json')).read_text())
        except (OSError,json.JSONDecodeError):
            if i==11:raise
            time.sleep(.5)
def save(path,body):
    if isinstance(body,str):body=body.encode()
    if not path.exists():
        with path.open('xb') as f:f.write(body)
    for i in range(12):
        try:
            if path.read_bytes()==body:return
        except OSError:pass
        time.sleep(.5)
    raise AssertionError(path)
def log(name,obj):save(O/(name+'.json'),json.dumps(obj,indent=2))
def raw(name):return sources[name].read_bytes().decode()
def bundle(name):return add_adapter(raw(name))
def winners():return load('freeze')['winners']
def stamp():return f"{os.getpid()} {time.strftime('%F %T')}"
def mean(d,n):return np.mean([row[n] for row in d['macro'].values()],axis=0)
def score(v):return v[0]+.15*v[1]+.55*v[2]
def sizes(n):
    src=raw(n)
    return dict(raw=len(src.encode()),gzip=len(gzip.compress(src.encode(),9,mtime=0)),adapter=len(bundle(n).encode()),sha256=sha(src))
def inspect(n):
    info=sizes(n)
    assert info['raw']<=1000*int(n[-1])
    src=raw(n)
    assert not re.search(r'</?script|fetch\(|XMLHttpRequest|Math\.random|eval\(',src,re.I)
    m=Model(src)
    b=Model(bundle(n))
    num=0;nv=0
    for i in range(55):
        for s in (0,1,398,399,542,99991):
            arg=f'generate({i},{s})'
            mesh=m.call(arg)
            assert mesh==check(b.ctx.eval(f'obj({arg})'))==m.call(arg),(n,i,s)
            v=np.array(mesh[0])
            assert abs(np.abs(v).max()-.5)<1.e-6 and np.max(abs(v.min(0)+v.max(0)))<1.e-5,(n,i,s)
            nv=max(len(v),nv)
            num+=1
    info.update(ncheck=num,maxvertices=nv)
    return info
def showcase():return list(dict.fromkeys([*load('freeze')['overall'],*winners(),'j1','j2','j4','r1']))

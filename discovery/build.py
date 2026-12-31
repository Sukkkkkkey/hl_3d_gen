"""Learn eight equal-mass aspect-ratio cells per category from Train. Compile a plain JS program."""
from pathlib import Path
from lab import NAMES,data
import numpy as np, os, re
p=Path(__file__).parent
cache=Path(os.environ['T'])/'ratios.txt'
def cells(d,n):
    if n>1:
        a,b=np.array_split(d[np.argsort(d[:,d.std(0).argmax()])],2)
        return cells(a,n//2)+cells(b,n//2)
    m=d.mean(0)
    j=m.argmax()
    x,z=np.rint(np.sqrt(m[[(j+1)%3,(j+2)%3]]/m[j])*31).astype(int)
    v=j*1024+x*32+z
    return chr(32+v//64)+chr(32+v%64)
if not cache.exists():
    a,y=data()
    d=np.ptp(a,axis=1)
    d/=d.max(1,keepdims=True)
    cache.write_text(''.join(cells(d[y==i],8) for i in range(55)))
src=(p/'shape.js').read_text()
s=re.sub(r'\s+','',re.sub('//.*','',src)).replace('functiongenerate','function generate').replace('letV','let V').replace('leto','let o').replace('elseif','else if').replace('elseB','else B').replace('elseS','else S').replace('for(let','for(let ').replace('return[','return [').replace("DATA",cache.read_text().replace('\\','\\\\').replace('"','\\"'))
out=p/'candidate.js'
out.write_text(s)
print(len(s.encode()))

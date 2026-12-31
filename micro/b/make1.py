from lab import data,NAMES
import numpy as np
from pathlib import Path
P=Path('micro/b')
parts="""08 03 35,35 12 08,02 38 35,13 23 26
08 08 08
08 05 08,35 58 23,35 58 56,35 78 26
08 01 08,01 18 08,78 18 08,17 18 01,17 18 78
08 01 08,01 18 08,78 18 08,17 18 01,17 18 78
08 15 08,01 08 08
08 45 08,01 48 08,17 04 12,17 04 67
08 06 08,17 68 17
08 08 08
08 05 08,26 58 26
08 08 08
08 18 08,13 02 08,57 02 08
08 08 08
05 08 08,58 27 26
08 08 08
18 08 08,03 01 17
08 15 08,26 58 17,13 02 08,57 02 08
08 08 08
08 34 08,01 48 08,12 03 12,12 03 67,67 03 12,67 03 67
08 08 08
08 08 08
08 08 08
26 28 08,35 02 35,08 01 26
08 04 02,08 04 68,35 48 12,35 48 67,35 78 17
02 08 08,28 67 26
08 08 08
08 04 08,26 48 35
08 08 08
08 08 08
17 03 08,08 38 35
08 01 08,35 16 35,08 58 08
08 01 08,01 18 08
08 08 08
08 48 08,35 04 35
08 58 08,35 05 35
08 08 08
03 05 35,58 05 35,26 26 26,57 58 08
06 08 08,68 26 35
04 08 08,48 45 08
08 08 08
08 58 08,13 05 08
08 08 08
08 05 08,16 58 08
08 08 08
05 47 08,58 56 35,23 04 17,24 78 35
08 08 08
08 56 08,12 05 17,67 05 17,01 68 08,78 68 08
08 04 08,02 48 08,28 46 01,28 46 78
08 07 08,12 78 12,12 78 67,67 78 12,67 78 67
08 78 08,12 07 12,12 07 67,67 07 12,67 07 67
08 08 08
08 06 08,17 68 17
08 18 08,17 01 17
08 04 08,26 47 26,35 78 35
08 08 08""".splitlines()
def pack(parts):
 out=[]
 for i,line in enumerate(parts):
  a=np.array([list(map(int,x.replace(" ",""))) for x in line.split(',')]).reshape(-1,3,2)
  assert np.all(a[:,:,0]<a[:,:,1]) and not a[:,:,0].min(0).any() and (a[:,:,1].max(0)==8).all(),(i,line)
  out.append(''.join(chr(35+h*9+k) for h,k in a.reshape(-1,2)))
 return "~".join(out)
if __name__=="__main__":
 p,y=data("train")
 d=np.stack([np.median(np.ptp(p[y==i],axis=1),axis=0) for i in range(55)])
 dims=''.join(chr(35+round(50*x)) for x in d.flat)
 src='''function generate(c,s){let v=[],f=[],a=[0,1,2].map(i=>("DIMS".charCodeAt(3*c+i)-35)*(1+.24*Math.sin(s*(i+2)+1))),m=Math.max(...a);for(let p of"PART".split("~")[c].match(/.../g)){for(let i=0;i<8;i++)v.push(a.map((x,k)=>{let h=p.charCodeAt(k)-35;return((i>>k&1?h%9:h/9|0)-4)*x/8/m}));for(let t of"021123456657014415263367042246135537".match(/.../g))f.push([...t].map(i=>+i+v.length-8))}return[v,f]}'''.replace('DIMS',dims).replace('PART',pack(parts))
 print('b1',len(src))
 assert len(src.encode())<=1000
 (P/'b1.js').write_text(src)

from make1 import parts,pack,P
from pathlib import Path
from lab import Model,data,signature,distance,k,surface
import numpy as np,json,sys
spec="""080435x 352304T 352348t 013835a 021226 362325
080808O
080508r 355823 355856 357826
080808H
080808J
081508 010808 134613r 134657r
083408 014808 170312 170367
080608 086808a 682435x
010808 180801 180878 180108 182308 184508 187808
080408c 084608a 266826c
080808O
081808 130202z 130268z 570202z 570268z
080808
050808 582726x
080808c
180808a 030117r
081508 165808a 130202z 130268z 570202z 570268z
080808
083408 014808 120312 120367 670312 670367
080808x
080808
070808 786717
262808 350235 080126
080402z 080468z 354812 354867 357817
020808c 286726x 675826c
080808
080408c 264835
080508c 085808a
080808a
170308 083835a
080108c 351635c 085808a
080108 011808
080808 784617x 781317x
084808 350435
085808c 350535c
070808 781767
030535z 580535z 262626r 572735 457808 155626 253517
060808O 682335 685635 782635
040808 484508
080808r
085817 130508 244517
080808O
080508 165808
080808
054708 585635x 230417 247835
070808x 780808X
085608 120517 670517 016808 786808
080408 024808 284601 284678
080708 127812c 127867c 677812c 677867c
087808 120712 120767 670712 670767
080808
080608a 176817a
081808 170117
080408b 264726 357835
070808 781626x""".splitlines()
flags={'':0,'c':2,'r':1,'x':18,'z':34,'X':22,'a':5,'b':8,'O':15,'H':12,'J':13,'T':41,'t':37}
def payload(spec):
 lines=pack([','.join(w[:6] for w in x.split()) for x in spec]).split('~')
 return '~'.join(''.join(s[i*3:i*3+3]+chr(35+flags[p[6:]]) for i,p in enumerate(line.split())) for s,line in zip(lines,spec))
js='''function generate(c,s){
let v=[],f=[],r=Math.sin,q=Math.cos,h=c*8+(s&3)*2,b=i=>"DIMS".charCodeAt(h+i)-35,d=90*b(0)+b(1),x=[0,1,2].map(i=>{let j=(i+2-(d/2500|0))%3;return(j==2?50:1+(j?d%50:(d/50|0)%50))*(1+.10*r(i*9+s*(i+2)))}),m=16*Math.max(...x)
for(let p of"PART".split("~")[c].match(/..../g)){
let a=i=>p.charCodeAt(i)-35,e=a(3),n=4+4*(e%4),l=v.length,P=e>>2&3,H=P==3?3:1
for(let i=0;i<(H+1)*n;i++){
let j=i/n|0,t=(2*i+1)*Math.PI/n,u=(P==3?[.72,1,.91,.65][j]:P==2-j?.69+.15*r(s):1)/q(Math.PI/n)
v.push(x.map((y,k)=>{let w=a(k),A=t=>t+t*(8-t)*(k==2?(t-4)*.025:.071)*r((5+k)*s+1),g=A(w/9|0),z=A(w%9);return(g+z-8+(z-g)*[q(t)*u,[-1,1,1,-.86][j],r(t)*u][(k+(e>>4))%3])*y/m}))
if(j<H){
let o=l+i,w=l+j*n+(i+1)%n
f.push([o,o+n,w],[w,o+n,w+n])
if(!j&&i&&i<n-1)f.push([l,o,w],[l+H*n,w+H*n,o+H*n])
}
}
}
return[v,f]
}'''.replace('PART',payload(spec))
def code(d):
 i=d.argmax()
 a,b=np.clip(np.rint(np.roll(d,2-i)[:2]*50),1,50).astype(int)
 j=(i*50+a-1)*50+b-1
 return chr(35+j//90)+chr(35+j%90)
def train(src,M,name,scale=.13):
 def build(d):
  return src.replace('DIMS',json.dumps(d)[1:-1])
 model=Model(build('K'*55*2*M))
 p,y=data('train')
 rng=np.random.default_rng(413)
 codes=''
 for i in range(55):
  a=p[y==i]
  d=np.ptp(a,axis=1)
  g=np.quantile(d,[.055,.945],axis=0)
  d=np.r_[d[rng.choice(len(a),size=45)],np.median(d,axis=0)*rng.uniform(.72,1.25,(21,3))].clip(*g)
  d/=d.max(1,keepdims=True)
  d=np.unique(np.maximum(1,np.rint(d*50)),axis=0)/50
  x=signature(a[rng.choice(len(a),size=min(120,len(a)),replace=False)])
  m=5
  feats=[]
  for s in rng.integers(-2147483648,2147483647,size=m):
   v,f=model.geometry(f"generate({i},{s})")
   v/=np.ptp(v,axis=0)
   points=surface(v,f,2048,rng)
   u=points[None]*d[:,None]*(1+scale*np.sin(rng.uniform(0,6.283,(len(d),1,3))))
   u/=np.ptp(u,axis=1).max(1)[:,None,None]
   feats.append(signature(u))
  z=np.concatenate(feats)
  dz=distance(z,x)
  h=k(distance(z,z)).reshape(m,len(d),m,len(d)).mean((0,2))
  near=np.partition(dz,min(2,len(x)-1),axis=1)[:,:3].mean(1).reshape(m,len(d)).mean(0)
  b=k(dz).reshape(m,len(d),-1).mean((0,2))-.21*near
  selected=[]
  for j in range(M):selected.append((.5*h.diagonal()+h[:,selected].sum(1)-(j+1)*b).argmin())
  for _ in range(6):
   for j in range(M):
    others=selected[:j]+selected[j+1:]
    selected[j]=(.5*h.diagonal()+h[:,others].sum(1)-M*b).argmin()
  codes+=''.join(code(v) for v in d[selected])
 out=build(codes)
 print(name,len(out),flush=True)
 (P/(name+'.js')).write_text(out)
if __name__=='__main__':
 print('nominal',len(js)-4+440,flush=True)
 train(js,4,'b2')

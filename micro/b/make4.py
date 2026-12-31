from make2 import *
spec="""080335x 252304R8 252348t0 013835t3 021226 341223X44 341256X44 340135B41
080808J41 080808C42
080508S 355823 355856 357826 021417S43
080808J42 080508J41 355801B41 355878B41 357808B41
080808J
081508 010808B41 134613S 134657S 120212 120267 670212 670267
083408 014808B44 170312 170367
070608 086808A 672435X 080108B43
010808B43 180801 180878 180108 182308 184508 187808
080508C 085608T 266826C
080808O
081808 130202Z 130268Z 570202Z 570268Z
070808 782326 785626
050808 482726X 135826B41
080808C
180808g 030117S
081508 165808t3 130202Z 130268Z 570202Z 570268Z 172617B46
080808 781717B45
083408 014808B3 120312B41 120367B41 670312B41 670367B41 350335C42 080108C42 174501B43 174578B43
080808X41 080808B42
080808 086717B43
070808 786717
262808B5 350335 080126
080403Z 080458Z 354712 354767 357817
020808C 286726X 675826C 120208B43
070808 782326 785626
080408o 264835 673426S 362313S43
080808g 042417S41 572626X43
080808o
170308 083835t3
080108C 351635C 085808T
080108 011808B2
080808 784617X 781317X
084808S 350435
085808o 350535C 080108C41
070808 781767
030535Z 580535Z 262626S 572735B2 457808 155626 253517
060808U 582335 585635 782635
040808 484508 670417
080808r
085817 130508B5 244517 344535
080808O
080508 165808 452626B45
080808 781717B45
054708 585635X 230417 247835X43
070808X 780808V
175608 120517 670517 016808B2 786808B6
080408 024808 284601 284678
080708 127812C 127867C 677812C 677867C
087808 120712B41 120767B41 670712B41 670767B41 350735C42 170117C42
080808 781717B45
080608A 176817A 080108
081808 170117
080408R 264726 357835B43 357835B44 354835B45
070808 781626X""".splitlines()
flags={'B':0,'S':1,'C':2,'X':6,'Z':10,'t':12,'A':13,'T':14,'V':18,'R':24,'H':36,'J':37,'O':39,'o':51,'x':54,'r':49,'g':63,'U':75}
def payload4(spec):
 lines=pack([','.join(w[:6] for w in x.split()) for x in spec]).split('~')
 out=[]
 for s,line in zip(lines,spec):
  pieces=[]
  for i,p in enumerate(line.split()):
   mode,shift,flag=int((p[8:] or '0')),int(p[7:8] or '4'),p[6:7] or 'B'
   pieces.append(s[3*i:3*i+3]+chr(35+flags[flag])+chr(35+9*mode+shift))
  out.append(''.join(pieces))
 return json.dumps('~'.join(out))[1:-1]
js4='''function generate(c,s){
let v=[],f=[],r=Math.sin,h=c*24+(s&7)*3,b=i=>"DIMS".charCodeAt(h+i)-35,d=90*b(0)+b(1),T=b(2),t=(T%9-4)/4,q=((T/9|0)-4)/4,x=[0,1,2].map(i=>{let j=(i+2-(d/2500|0))%3;return(j==2?50:1+(j?d%50:(d/50|0)%50))*(1+.063*r(i*9+s*(i+2)))})
for(let p of"PART".split("~")[c].match(/...../g)){
let a=i=>p.charCodeAt(i)-35,e=a(3),n=4+4*(e%4),l=v.length,P=e/12|0,B=e>>2,B0=B%3,E=a(4),M=E/9|0,L=(E%9-4)*.65
if([0,t<0,t>=0,q<0,q>=0,t<.5,q<.5][M])continue
let A="0999 0995 0599 06999815 06197996 0839689383552717 09999817".split(" ")[P],H=A.length/2-1
for(let i=0;i<(H+1)*n;i++){
let j=i/n|0,w=(2*i+1)*Math.PI/n,o=A[2*j]*2/9-1,u=A[2*j+1]/9
u=u*(1+.3*(1-u)*q)/Math.cos(Math.PI/n)
v.push(x.map((y,k)=>{let g=a(k),C=z=>z+z*(8-z)*(k==2?(z-4)*.026*q:k?.083*t:.063*q),m=C(g/9|0),z=C(g%9)
return m+z-8+(z-m)*[Math.cos(w)*u,o,r(w)*u][(k+B0)%3]+(k==(B0==1)?o*L:0)}))
if(j<H){
let o=l+i,w=l+j*n+(i+1)%n
f.push([o,o+n,w],[w,o+n,w+n])
if(!j&&i&&i<n-1)f.push([l,o,w],[l+H*n,w+H*n,o+H*n])
}
}
}
x.map((z,k)=>{let a=v.map(p=>p[k]),m=Math.min(...a),w=Math.max(...a)
v.map(p=>p[k]=(p[k]-(m+w)/2)*z/(w-m)/Math.max(...x))})
return[v,f]
}'''.replace('PART',payload4(spec))
def build(codes):
 return js4.replace('DIMS',json.dumps(codes)[1:-1])
if __name__=='__main__':
 T=[0,4,8,37,43,72,76,80]
 tags=[chr(35+n) for n in T]
 model=Model(build(''.join('QQ'+a for a in tags)*55))
 print('expected bytes',len(js4)-4+1320,flush=True)
 p,y=data('train')
 rng=np.random.default_rng(415)
 codes=''
 for i in range(55):
  a=p[y==i]
  d=np.ptp(a,axis=1)
  g=np.quantile(d,[.05,.95],axis=0)
  d=np.r_[d[rng.choice(len(a),size=29)],np.median(d,axis=0)*rng.uniform(.81,1.19,(13,3))].clip(*g)
  d/=d.max(1,keepdims=True)
  d=np.unique(np.maximum(1,np.rint(d*50)),axis=0)/50
  x=signature(a[rng.choice(len(a),size=min(144,len(a)),replace=False)])
  feats=[]
  dec=[]
  for j,tag in enumerate(tags):
   v,f=model.geometry(f'generate({i},{j})')
   v/=np.ptp(v,axis=0)
   points=surface(v,f,2048,rng)
   u=points[None]*d[:,None]
   feats.append(signature(u))
   dec.extend(code(w)+tag for w in d)
  z=np.concatenate(feats)
  dz=distance(z,x)
  h=k(distance(z,z))
  near=np.partition(dz,2,axis=1)[:,:3].mean(1)
  b=k(dz).mean(1)-.24*near
  selected=[]
  M=8
  for j in range(M):selected.append((.5*h.diagonal()+h[:,selected].sum(1)-(j+1)*b).argmin())
  for _ in range(6):
   for j in range(M):
    others=selected[:j]+selected[j+1:]
    selected[j]=(.5*h.diagonal()+h[:,others].sum(1)-M*b).argmin()
  codes+=''.join(dec[v] for v in selected)
 out=build(codes)
 print('b4',len(out),flush=True)
 assert len(out.encode())<=4000
 (P/'b4.js').write_text(out)

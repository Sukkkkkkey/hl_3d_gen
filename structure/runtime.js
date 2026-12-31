function loft(s){
let V=[],F=[],D=s=>[...s].map(q=>'@ALPHA@'.indexOf(q)),P='@PROF@'.split('.'),d=D(s),m=Math
for(let k=0;k<d.length;){
let [e,j,...b]=d.slice(k,k+10),a=e%3,n=e/3&1?12:4,H=D(P[j]),z=e>=24,f=i=>i%3
k+=z?10:8
for(let X of e/6&2?[1,-1]:[1])for(let Z of e/6&1?[1,-1]:[1]){
for(let q=0;q<H.length;q+=2){
let h=H[q]/63-.5,r=H[q+1]/126/m.cos(m.PI/n),o=V.length
for(let i=0;i<n;i++){
let t=2*m.PI*(i+.5)*X*Z/n,p=[]
for(let l=0;l<3;l++){
let u=f(a+l)
p[u]=(b[u]+b[u+3])/2+(b[u+3]-b[u])*(l?r*(l==1?m.cos(t):m.sin(t)):h)+(z&&l?2*h*(b[5+l]-31):0)-31.5
}
p[0]*=X;p[2]*=Z;V.push(p)
let A=o+i,B=o+(i+1)%n
if(q)F.push([A-n,B-n,B],[A-n,B,A])
if(i>1&&(!q||q+2==H.length))F.push(q?[o,A-1,A]:[o,A,A-1])
}
}
}
}
for(let j=0;j<3;j++){
let x=V.map(p=>p[j]),a=m.min(...x),b=m.max(...x)
for(let p of V)p[j]=(p[j]-a)/(b-a)-.5
}
return [V,F]
}
function scale(c,s){
let m=Math,r=()=>((s=m.imul(s^s>>>16,1597334677)>>>0)/2147483648-1),g=i=>'@OPS@'.charCodeAt(c*2+i)-48,j=(s&7)*2+c*16
@SCALE@
let a=[],b=[]
for(let i=0;i<3;i++){
let k=y=>g(y)>>2*i&3,l=(i+2-(X/2500|0))%3
a[i]=[1,.87,1.15,m.exp(.37*r()*@W@)][k(0)]*(l==2?50:1+(l?X%50:(X/50|0)%50))
b[i]=[0,-.22,.22,.55*r()*@W@][k(1)]
}
for(let i=0;i<3;i++)a[i]*=1+.053*r()
return [a,b,(r()+1)/2]
}
function generate(c,s){
let [a,b,u]=scale(c,s),L='@CODE@'.split('|')[c].split('.'),[V,F]=loft(L[u*L.length|0])
return [V.map(p=>p.map((x,j)=>a[j]/Math.max(...a)*(x+b[j]*(.5-Math.abs(x))*(j==2?2*x:1)))),F]
}

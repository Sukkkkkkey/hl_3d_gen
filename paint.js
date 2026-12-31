function paint(g,N,[V,F],a,b){
let I=g.createImageData(N,N),Z=new Float32Array(N*N).fill(-1e6),d=N*.72
let P=V.map(([x,y,z])=>{
let r=x*sin(a)+z*cos(a)
return [N/2+d*(x*cos(a)-z*sin(a)),N/2+d*(r*sin(b)-y*cos(b)),d*(y*sin(b)+r*cos(b))]
})
for(let [i,j,k]of F){
let [x,y,z]=P[i],[u,v,w]=P[j],[l,m,n]=P[k]
u-=x;v-=y;w-=z;l-=x;m-=y;n-=z
let D=u*m-v*l
if(D>=0)continue
let A=(w*m-v*n)/D,B=(u*n-w*l)/D,H=(.55*A+.8*B+.52)/Math.hypot(A,B,1)*.48+.51
for(let Y=max(0,y+min(0,v,m)|0);Y<=min(N-1,y+max(0,v,m));Y++)
for(let X=max(0,x+min(0,u,l)|0);X<=min(N-1,x+max(0,u,l));X++){
let p=X-x,q=Y-y,U=(p*m-q*l)/D,W=(u*q-v*p)/D,t=Y*N+X,h=z+p*A+q*B
if(U>=0&&W>=0&&U+W<=1&&h>Z[t]){
Z[t]=h
I.data.set([15+H*160,38+H*184,64+H*181,255],4*t)
}
}
}
g.putImageData(I,0,0)
}

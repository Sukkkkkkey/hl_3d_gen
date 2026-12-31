// Each component holds ten four-bit means and a structural bit in seven characters.
// The pair shares three within-mode axis deviations and a mixing probability.
const atlas='@G@'.split('|')
const density='@W@'
const unpack=s=>[...s].map(x=>'@A@'.indexOf(x))
const {cos,sin,sqrt,PI,log,exp,min,max,abs}=Math
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function randomStream(seed){
 let r=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)+.5)/4294967296
 for(let i=0;i<9;i++)r()
 return r
}
function diffuse(c,seed,steps=9){
 let r=randomStream(seed),x=seq(11,()=>8*sqrt(-2*log(r()))*cos(2*PI*r()))
 let q=unpack(density.slice(18*c,18*c+18))
 let m=seq(2,k=>{
  let v=q.slice(k*7,k*7+7).reduceRight((a,b)=>64*a+b,0)
  return seq(10,j=>((v/16**j%16|0)-7)*.32).concat(v>=16**10?1.75:-1.75)
 })
 for(let t=0;t<steps;t++){
  let s=64/4**t,p=q[17]/64,l=log(p/(1-p))
  let h=x.map((v,j)=>{
   let d=s+(j==10?.12:q[14+(j>>2)]/40)**2
   l+=((v-m[1][j])**2-(v-m[0][j])**2)/(2*d)
   return d
  })
  p=1/(1+exp(-l))
  x=x.map((v,j)=>v-(t==8?1:.5)*s/h[j]*(v-p*m[0][j]-(1-p)*m[1][j]))
 }
 return x
}

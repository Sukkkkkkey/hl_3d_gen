// Rule 1. Give each axis a shared stretch to change the aspect ratio, then vary local intervals.
function generate(c,seed=1){
 let V=[],F=[],r=randomStream(seed),x=[]
 for(let n of [4,4,2]){
  let t=2.7*(r()-r())
  while(n--)x.push(t+1.15*(r()-.5))
 }
 let pieces=recipe(c,r()<.25)

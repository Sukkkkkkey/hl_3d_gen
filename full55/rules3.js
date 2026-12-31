// HL3. Vary ratios jointly, preserve round cross-sections, and limit distortion in rigid families.
function generate(c,seed=1){
 let V=[],F=[],r=randomStream(seed),x=[]
 let rigid=[14,17,21,26,35,43,46,50,54].includes(c)
 for(let n of [4,4,2]){
  let t=2.7*(r()-r())
  while(n--)x.push((t+1.15*(r()-.5))*(rigid?.49:1))
 }
 function scale(i,f){
  for(let j=4*i;j<min(10,4*i+4);j++)x[j]+=3.5*log(f)
 }
 if([9,10,14].includes(c)){
  x[8]=x[2]=x[1];x[9]=x[3]=x[0]
 }
 if([17,50].includes(c))scale(0,.7)
 if(c==14){scale(0,1.12);scale(2,1.12)}
 if(c==3||c==46)scale(1,.66)
 if(c==45||c==52){scale(1,.58);scale(2,.6)}
 if(c==33)scale(0,.61)
 if(c==24||c==32)scale(2,1.5)
 if(c==11||c==53)scale(1,.8)
 if(c==51)scale(2,.8)
 let pieces=recipe(c,r()<.25)
 // Open baskets and backless benches are different constructions, not stretches.
 if(c==3&&r()<.6)pieces.length=1
 if(c==6&&r()<.5)pieces.pop()
 if(c==6)scale(0,.84)
 if(c==30)scale(2,.8)
 if(c==18&&pieces.length==5&&pieces[4][0]==0&&pieces[4][2]==6&&r()<.5)pieces.pop()
 if(c==2)scale(0,.8)
 if([0,16,36].includes(c))scale(1,.88)

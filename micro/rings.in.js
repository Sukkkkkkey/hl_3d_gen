function generate(c,s){let V=[],F=[],M=Math,q=c*(3*K+1),r=()=>M.exp(g(3*K)*(s=M.imul(s^s>>>16,1597334677))/2.15e11),t=3*((s>>>0)%K),g=i=>"@".charCodeAt(q+i)-35,a=g(t)*57+g(t+1),h=g(t+2),n=4+4*(h%2),d=[0,a&31,a>>5&31].map(x=>M.exp(-.114*x)*r())
for(let j=0;j<3;j++)for(let i=0;i<n;i++){
let t=(i+.5)*(2*M.PI)/n,o=j*n+i,k=o-i+(i+1)%n,l=(1-.44*([h/6,0,h/18][j]%3|0))/2/M.cos(M.PI/n),p=[j/2-.5,l*M.cos(t),l*M.sin(t)]
V.push(d.map((_,u)=>p[(u+(h/2|0))%3]*d[(u+(a>>10))%3]/M.max(...d)))
if(j)F.push([o-n,k-n,k],[o-n,k,o])
if(i>1&&j!=1)F.push(j?[o-i,o-1,o]:[0,o,o-1])}
return[V,F]}

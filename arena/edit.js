function generate(c,s){let [v,f]=_G(c,s),m=Math,r=()=>((s=m.imul(s^s>>>16,1597334677)>>>0)/2147483648-1),g=i=>'@'.charCodeAt(c*2+i)-48,n=0
for(let j=0;j<3;j++){
let k=i=>g(i)>>2*j&3,h=m.max(...v.map(p=>p[j])),a=[1,.87,1.15,m.exp(.37*r())][k(0)],b=[0,-.22,.22,.55*r()][k(1)]
n=m.max(n,a*h)
for(let p of v){let x=p[j];p[j]=a*(x+b*(h-m.abs(x))*(j==2?x/h:1))}
}
return [v.map(p=>p.map(x=>x/n/2)),f]}

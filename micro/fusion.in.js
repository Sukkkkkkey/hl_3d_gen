function generate(c,s){let v=[],f=[],r=()=>Math.exp((s=Math.imul(s^s>>>16,1597334677))/6e9),g=i=>"@CODE@".charCodeAt(c*@S@+s0+i)-35,s0=((s>>>0)%@N@)*3,a=g(0)*57+g(1),b="@PARTS@".split("~")[g(2)],d=[0,a&31,a>>5&31].map(x=>Math.exp(-.114*x)*r())
for(let p of b.match(/.../g)){for(let i=0;i<8;i++)v.push(d.map((_,k)=>{let x=p.charCodeAt(k)-35;return((i>>k&1?x%9:x/9|0)-4)*d[(k+(a>>10))%3]/8/Math.max(...d)}))
for(let t of"021123456657014415263367042246135537".match(/.../g))f.push([...t].map(i=>+i+v.length-8))}return[v,f]}

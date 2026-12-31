function generate(c,s){let V=[],F=[],M=Math,q=c*(7),r=()=>M.exp(g(6)*(s=M.imul(s^s>>>16,1597334677))/2.15e11),t=3*((s>>>0)%2),g=i=>"%?V#RL3J9(H((/O7K5J%;4Z%8Y#;9D%=<%:&:'#N$>='39''7IP'J<9;NR'6X%BM4LJ[:4#..7/.6)7#+I%17Y'K>'C7;%72G@J:(HI(/$RL6+:2'*:'+Q/R0&R1'@H(%J[645W'MM%QC*$@4QDI0'H(%/7A/5N%D5I:N4G:HRH&<-IM.'H(%BV3LVSA6$+@$.M/I1(LM&6PPLPZ&NIS9OG%F6)%73K7I0#72#CIR&O@3=P.'J[.B70'7S#1+CU+CL/GCG$+M/6QG$38H<6?#,?6-Q4,E(5#%(J:(>:(%#&%:Q0'R3&?0H4-9HA,SH.#'9*F3'QF9;/%;TK7I0%5%#I:+36K':R0&R0'BL+%OFK@-8L+G#9,PL'NGBIO%H('1".charCodeAt(q+i)-35,a=g(t)*57+g(t+1),h=g(t+2),n=4+4*(h%2),d=[0,a&31,a>>5&31].map(x=>M.exp(-.114*x)*r())
for(let j=0;j<3;j++)for(let i=0;i<n;i++){
let t=(i+.5)*(2*M.PI)/n,o=j*n+i,k=o-i+(i+1)%n,l=(1-.44*([h/6,0,h/18][j]%3|0))/2/M.cos(M.PI/n),p=[j/2-.5,l*M.cos(t),l*M.sin(t)]
V.push(d.map((_,u)=>p[(u+(h/2|0))%3]*d[(u+(a>>10))%3]/M.max(...d)))
if(j)F.push([o-n,k-n,k],[o-n,k,o])
if(i>1&&j!=1)F.push(j?[o-i,o-1,o]:[0,o,o-1])}
return[V,F]}
function generate(c,s){
let V=[],F=[],r=(a=1,b=0)=>b+(a-b)*((s=Math.imul(s^s>>>15,2246822519)+12345|0)>>>0)/4294967296,S=[-1,1],A=s=>S.forEach(s),i,j,h=r(72,39),m=r(),g=r(),k=r(),n=16,q=m<.5,t=g<.5,
D=[0,1,2].map((_,i)=>{let f='{Qv{Tw{MrsM{{Kii{jq{qf{fv{vb{bU{xY{rI{w^i{P{gxx{ql{r{tj~{{m{bU{gU{^Q{yU{``{{sd{_n{tnyT{{n]W]{RW{Zc{OO{bk{n{jt{sf{d{osV{OM{oI{cNv{Ef{]{pS{SZ{ZO{Od{dV{V{[{{T{{b{{j{{N{{QM{SP{OK{WT{GEV{mVh{f{nP{_Io{tk{~h{{pxSg{{kcf{fj{jc{cn{nY{Y{[o{Zp{Wm{Uz{bz{S~{U]{QZ{Y^{P_<{b@{c8{bG{`2{ci{gn{mc{`w{x~{[@{z8{{T{qL{T`w{X9{X5{[<{_8{S3{n{mp{mj{mr{rm{bVr{]t{Ik{<g{ku{[{yY{tb{sSy{Q{an{T{sakl{h{IJ{Lf{hS{fs{rV{UTw{8{V5{U<{W7{Q@{Y{ur{yr{pnzr{v{mg{gq{q_{_{xzV{VJ{8E{4N{<Q{0<{<b{aV{Uo{mM{M{vUul{oi{zq{yg{he{f{pbm{~{`]]{x{x]{]J{aa{bM{ZP{jW{Wb{bK{Jm{mP{Ppf{je{vj{dd{{pz{aS{^P{dV{_L{`Z{rm{wo{mnx{k{fp^n{{lmUh{{[pnx{kR{zW{hL{y_{zN{{gC{`B{mE{[?{m@zw{p{p{nzd{d{~z{ewuZ{uj{jV{{kj?{T:{RK{V?{^={H{O:{J8{V<{NE{G4{GG{DD{NN{??{IJ{DQ{EV{AN{HQ{8O_Z{[V{d_{kR{UQ{j{mo{w]{ecj{V{Vd~{mh{_V{{v{zZ{<{b8{bA{b3{cJ{bX{XM{Me{eJ{Js{s{KE{PH{E>{UM{_V{MN{JE{VV{GV{qQn{nq{oh{my{wal{'.charCodeAt(c*15+3*(k*5|0)+i);return(f==126?57:f-35)**2}),[X,Y,Z]=D,
B=(x,y,z,w,l,d,N=4,a=0,p=[0,1,1,1],u=0,v=0)=>{
let b=V.length;
for(let e=0;e<p.length;e+=2){
let h=p[e],r=p[e+1],o=V.length
for(let i=0;i<N;i++){
let f=6.28318530718*(i+(N==4?.5:0))/N,R=r*(N==4?.70710678:.5),P=[R*Math.cos(f),h-.5,R*Math.sin(f)]
V.push([x+w*P[(3-a)%3]+u*h,y+l*P[(4-a)%3],z+d*P[(5-a)%3]+v*h])
let j=o+i,k=o+(i+1)%N
if(e)F.push([j-N,j,k],[j-N,k,k-N])
if(i>1){if(!e)F.push([o,j-1,j]);if(e+2==p.length)F.push([o,j,j-1])}
}
}
},
C=(x,y,z,w,l,d=w,p)=>B(x,y,z,w,l,d,n,0,p),
L=(h,w=7)=>A(i=>A(j=>B(i*(46-w/2),h/2,j*(47-w/2),w,h,w))),
W=(x,y,w,l,z=44)=>A(i=>B(x,y,z*i,w,l,15,n,1)),
P=[0,.7,.15,.94,.5,1,.85,.94,1,.7],E=[0,.32,.2,.84,.5,1,.8,.84,1,.32],
H=(w=100,l=100,p=.78)=>C(0,l/2,0,w,l,100,[0,p,.9,1,1,1,1,.93,.9,.93,.08,p*.89])
switch(c){
case 0:
B(0,38,0,100,35,11,n,2,[0,.3,.22,.95,.83,1,.96,.73,1,.2])
A(i=>{B(-11,31,i*26,17,7,49,4,1,undefined,-23*i);B(-42,43,i*10,10,6,18)})
B(-37,68,0,11,64,2,4,0,undefined,-8)
break
case 1:case 3:case 4:case 10:case 41:
if(c==4&&q||c==3&&t||c==1&&g<.3)n=4
if(c==10){C(0,50,0,100,100,100,[0,.45,.18,.69,.56,.9,1,1,1,.93,.6,.83,.15,.45]);break}
if(c==1&&q)C(0,50,0,100,100)
else H(100,100,r(.98,.52))
break
case 2:
B(0,35,0,100,70,100,8,0,P)
A(i=>B(0,81,i*29,11,38,5))
B(0,99,0,11,4,61)
break
case 5:
B(0,31,0,100,42,100)
B(-47,50,0,6,100,100);L(15)
B(-30,56,0,25,14,86,8,0,P)
break
case 7:
B(0,42,0,86,84,86)
B(0,89,0,100,22,100,q?4:8,0,[0,1,1,.1])
break
case 8:case 12:case 25:
A(i=>B(0,50,i*48,100,100,4))
for(i=0,j=2+(m*5|0);i<=j;i++)B(0,i*100/j,0,100,4,100)
if(t||c!=8)B(-46,50,0,6,100,100)
if(c!=8)B(48,50,0,5,98,98)
break
case 9:case 14:case 28:
h=c==14?95:r(80,43)
i=c==9?r(.55,.19):c==14?.97:r(.96,.5)
C(0,50,0,100,100,100,[0,.9,.03,1,h/100,1,.3+.7*h/100,i,1,i])
break
case 11:case 52:case 16:case 36:
if(c==36){
A(i=>B(34*i,30,0,32,60,36,n,1))
C(-4,53,0,51,55,65, E)
B(-20,76,0,43,10,55)
B(33,65,0,6,70,16,4,0,undefined,-12)
B(20,99,0,6,5,100)
break}
A(i=>W(32*i,21,16,42))
if(c==16){
B(0,38,0,100,46,100,8,0,P)
B(-4,68,0,63,64,89,8,0,[0,1,.5,.88,1,.54])
}else B(0,57,0,100,86,97)
break
case 13:
B(-22,50,0,56,100,100)
B(16,50,0,72,77,51,n,2)
break
case 15:case 27:
C(-13,50,0,78,100,100,[0,.93,.37,1,.7,.9,.95,.56,1,.25])
if(c==15)C(25,4,0,60,8,90)
break
case 6:case 18:case 47:
i=c==47||c==18&&Z>6000
h=c==6&&Y<970?94:r(55,36)
B(0,h,0,100,i?31:10,100)
if(h<90)B(-42,(100+h)/2,0,i?25:11,100-h,100,4,0,undefined,-9)
if(i||c==18&&q)A(j=>B(0,h+9,43*j,96,i?47:21,14))
if(i)B(0,23,0,96,34,96)
else L(h)
break
case 19:
B(0,50,0,100,100,100,Z>5800&&g<.78?n:4,2)
break
case 22:
B(18,60,0,X<300?90:31,80,100)
if(X>180){B(0,20,0,19,40,11);C(0,3,0,100,6,39)}
break
case 23:
A(i=>{B(0,29,44*i,100,47,23,n,1)
B(0,57,46*i,30,49,5)
B(0,89,46*i,30,25,5,4,0,undefined,0,-20*i)})
B(0,100,0,30,6,60)
break
case 24:
C(-38,48,0,25,96,55)
B(0,89,0,100,19,39,n,2)
C(42,80,0,15,25,35)
B(-38,33,0,15,10,100,n,1)
break
case 26:
C(0,20,0,100,40,100,[0,.4,.1,.82,.32,1,.63,.68,.77,.86,1,.36])
B(21,67,0,40,66,15)
break
case 29:
B(0,22,0,39,44,100,8,0,P)
B(22,71,0,75,58,31,4,0,[0,1,.7,.89,1,.05],-14)
break
case 30:case 34:case 51:
i=c==51
C(0,4,0,94,8)
C(0,42,0,i?74:18,84,i?74:18,[0,1,1,i?.42:1])
C(0,82,0,100,36,100,c==30?[0,1,1,r(1,.4)]:E)
break
case 31:
B(0,4,0,87,8,100)
B(-42,50,0,5,100,100,4,0,undefined,-13)
break
case 33:
B(0,35,0,18,70,14)
B(0,82,0,100,36,100,8,2)
break
case 37:
H(74,100,r(1,.68))
B(46,55,0,8,46,12)
A(i=>B(34,55+i*23,0,31,8,12))
break
case 38:
B(-12,73,0,80,54,100)
B(32,49,0,37,11,100)
L(48)
break
case 39:
B(0,50,0,100,100,100,8,0,E)
break
case 40:case 44:
B(-37,36,0,18,72,88,4,0,undefined,10)
B(-10,78,0,80,35,100)
B(18,82,0,72,20,44,n,2)
if(c==44)B(-66,68,0,42,52,70)
break
case 45:
B(0,50,0,100,57,57,n,2,[0,.83,.1,1,.72,1,1,.05])
B(-38,50,0,16,100,9)
B(-38,50,0,16,9,100)
break
case 46:
C(0,72,0,100,18,100)
A(i=>W(i*31,27,8,54,34))
break
case 49:
B(0,96,0,100,8,100,q&&X>6500?n:4)
if(g<.24){C(0,48,0,15,96);C(0,3,0,62,6)}
else L(95,r(11,4))
break
case 53:
B(0,31,0,100,62,100,8,0,[0,.58,1,1])
B(-9,78,0,40,42,69)
break
default:B(0,50,0,100,100,100)
}
V=V.map(p=>p.map((v,i)=>{let a=V.map(p=>p[i]),b=Math.min(...a),l=Math.max(...a)-b;return ((v-b)/l-.5)*D[i]/Math.max(...D)}))
return [V,F]}

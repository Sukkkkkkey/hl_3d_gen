const classes='Airplane Bin Bag Basket Bathtub Bed Bench Birdhouse Bookshelf Bottle Bowl Bus Cabinet Camera Can Cap Car Cellphone Chair Clock Keyboard Dishwasher Display Headphones Faucet Files Guitar Helmet Jar Knife Lamp Laptop Speaker Mailbox Microphone Microwave Motorbike Mug Piano Pillow Pistol PlantPot Printer Remote Rifle Rocket Skateboard Sofa Stove Table Telephone Tower Train Boat Washer'.split(' ');
const{cos,sin,sqrt,PI,log,exp,min,max,abs}=Math
const seq=(n,f)=>Array.from({length:n},(_,i)=>f(i))
function G(seed){
let r=()=>((seed=Math.imul(1664525,seed)+1013904223>>>0)+.5)/4294967296
for(let i=0;i<9;i++)r()
return r
}
function X(c,alt){
let P=[],L=s=>P.push([...s].map(v=>'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_'.indexOf(v)-32))
function p(A,K,M,...rows){
let h=A+K*3+M*9
if(A==1)rows=rows.map(([a,x,z,w,d])=>[a,z,x,d,w])
P.push([h,...rows.flat()])
}
let b=(x,y,z,w,h,d,m=0)=>p(0,0,m,[x-w,y,z,h,d],[x+w,y,z,h,d])
let y=(...r)=>p(1,1,0,...r.map(([j,w,d=w])=>[j,0,0,w,d]))
let x=(a,e,j,z,h,d=h,m=0)=>p(0,1,m,[a,j,z,h,d],[e,j,z,h,d])
let Z=(a,j,z,r,d,m=1)=>p(2,1,m,[z-d,a,j,r,r],[z+d,a,j,r,r])
let N=(w,h,d,t=2)=>{for(let s of [-1,1])b(w*s,-h,d,t,h,t,1)}
let Y=(u,l,h,t=2)=>y([-h,l],[-h+3,l+1],[h,u],[h,u-t],[-h+4,l-t])
let Q=(a,j,w,h)=>b(a,j,0,1,h,w)
let phone=()=>{L('NcGGUJ-GGUJ');Q(3,1,12,23);x(3,5,-26,0,1)}
switch(c){
case 0:
if(alt){
L('JdGGJLyGGKLUGGJJ-GGHH')
L('RHDGYH1qGKH')
L('KHGRIOLGQHL')
L('QHJlHNQLgHJ')
}else{
L('JcHGHHrEGJJYEGKK6EGJJ-DGHH')
L('RHHDPH8xGJH')
L('HFGjHMQGeHI');x(0,9,-5,11,2,2,1)
}
L('RGkGLHRgHIH')
break;case 1:Y(20,16,28);y([24,22],[28,22],[28,19],[24,19]);break;case 2:
L('NcGG5PkGG7QRGG6OVGG4M')
L('QSTGII4RGII9MGII')
b(0,28,0,2,2,7);b(9,-9,0,2,11,17);break;case 3:if(alt==2){L('NiGG304GG634GG41lGG1Y');break}if(alt)L('NnGG2WUGG93UGG71qGG1V')
else y([-19,18,22],[14,25,29],[14,23,27],[-16,16,21])
L('QS7GII52GII-QGKI')
b(0,29,0,2,2,12);break;case 4:L('NwGG4SOGG-WQGG-WQGG8UzGG1Q');break;case 5:b(0,-6,0,29,6,21);b(-28,2,0,2,16,22);b(-15,1,10,6,3,9,1);N(25,9,17);if(!alt)b(28,-5,0,2,10,22);break;case 6:b(0,1,0,11,2,30);N(8,7,25);b(-10,9,0,1,8,30);break;case 7:if(alt){y([-25,16],[11,16]);y([10,22],[29,2]);x(15,17,1,0,6);break}b(0,-5,0,16,18,18);L('HRGG308GGH0');x(16,18,3,0,6);x(16,26,-8,0,1);break;case 8:b(-6,0,0,1,30,23);b(0,0,23,6,30,1,1);for(let i=-28;i<=28;i+=14)b(0,i,0,6,1,23);break;case 9:if(alt){y([-30,11],[-26,12],[13,12],[19,6],[26,6],[27,7],[30,7]);break}y([-30,9],[-26,10],[6,10],[15,4],[26,4],[27,5],[30,5]);break;case 10:y([-12,12],[-6,22],[4,28],[12,30],[12,27],[3,25],[-8,12]);break;case 11:case 52:
L('McHGON5HGON-GGNN')
for(let i of [-20,20])Z(i,-6,6,4,2)
b(0,4,7,24,3,1,1)
if(c==52)b(0,11,0,10,2,4)
break;case 12:b(0,0,0,10,30,25);b(11,0,12,1,28,11,1);b(13,1,3,1,4,1,1);break;case 13:b(-6,0,0,alt?9:15,18,29);x(3,alt?26:16,0,1,14);b(-6,18,1,6,3,9);break;case 14:y([-30,16],[-27,18],[26,18],[30,16],[30,14],[29,14]);break;case 15:if(alt){y([-10,22],[2,21],[10,10],[11,4]);y([-11,31],[-10,30],[-10,19],[-11,19]);break}L('KuGz23GGz12OGzWWSGzJJRGzJJNGzVVFGz01vGz12');L('KtGUZWvGUZW');break;case 16:
L('McFGJRfFGLTZFGLT9EGKS-EGJQ')
p(1,2,0,[2,-3,0,22,12],[alt?13:9,alt?-9:-5,0,alt?18:13,10])
for(let i of [-19,19])Z(i,-5,11,5,3)
b(29,-1,8,1,1,3,1);break;case 17:case 50:phone();if(c==50&&alt)b(-3,-15,0,2,13,14);break;case 18:
if(alt==2){b(1,-2,0,17,2,17);y([-22,3],[0,2]);b(0,-23,0,14,1,2);b(0,-23,0,2,1,14);b(-14,11,0,2,13,16);break}
if(alt){b(1,-2,0,18,3,18);b(-15,12,0,3,15,18);b(0,5,17,16,5,2,1);N(14,14,14)}
else{
b(1,-2,0,17,2,17)
L('QcVrIIDUtII9UoII')
L('QcVWIIDUUII')
L('HRGqUI-GoWI')
b(-15,6,0,1,8,2)
}
break;case 19:if(alt){b(0,0,0,8,15,25);Q(8,0,22,12);break}x(-5,4,0,0,30);x(4,5,0,0,26);b(6,9,0,1,10,1);b(6,0,7,1,1,8);break;case 20:b(0,-1,0,11,1,30);for(let i=-8;i<=7;i+=5)b(i,1,0,2,1,28);break;case 21:case 54:b(0,0,0,20,28,20);if(c==54&&!alt)x(20,22,-3,0,13);b(20,19,0,1,2,13);break;case 22:b(-2,6,0,2,17,30);Q(0,6,28,15);b(-4,-13,0,2,9,4);b(0,-21,0,9,1,15);break;case 23:if(alt){Z(0,12,13,8,6);b(0,-5,15,3,17,3,1);break}
L('QA6GILV5GIL5WGJL8PGJL')
b(0,28,0,5,2,11)
L('UVGtQT1GtRU8GtMO-GtMO')
break;case 24:L('KcGsNNhGsLLWGsJJ5GxJK');x(-12,18,24,0,4);L('KSGYKK5GYKK');break;case 25:b(0,0,0,14,30,18);for(let j of [-20,0,20]){Q(14,j,17,9);b(16,j+4,0,2,1,5)}break;case 26:
L('NcGGLIeGGPIjGGRInGGQIsGGMIwGGOIAGGOIDGGKI')
L('HuGIIH4GIHH');b(1,26,0,1,4,2);b(2,-21,0,1,1,4);break;case 27:if(alt==2){y([-13,22,19],[-14,25,22],[2,25,22],[12,17,16],[16,5],[13,5],[9,14,13],[0,22,19],[-12,22,19]);break}y([-6,27,24],[8,27,24],[20,19,18],[26,4],[23,4],[17,16,15],[6,24,21],[-5,24,22]);L('WkVALVIVANY');if(!alt)b(15,-17,0,7,4,17);break;case 28:y([-30,15],[-25,19],[16,19],[23,14],[25,16],[30,16]);break;case 29:L('NcGGIJxGGIIAGGIJ');b(0,-6,0,5,1,2);L('HBGGHKWGGHK4GFHJ-GDHH');break;case 30:if(alt==2){y([-22,9],[-21,17],[-8,14],[3,5],[4,2],[29,1]);y([28,7],[30,7]);break}
if(alt){
L('KcGLVVgGLUU')
L('HdGLIIIGnIILGnII6GSIJ')
L('KPGXSS3GUMM9GSJJ');Z(-18,3,0,4,4,0)
}else{
y([-30,12],[-28,12],[-26,6]);y([-28,2],[15,1]);y([8,18],[28,10]);b(0,29,0,1,1,1)
}
break;case 31:b(4,-18,0,22,2,30);L('HoGp-H0Ge-H');b(-1,-16,0,13,1,26);b(18,-16,0,4,1,8);break;case 32:b(0,0,0,14,29,17);x(13,17,-11,0,12);x(13,16,14,0,7);break;case 33:if(alt){b(0,0,0,9,21,15);b(8,10,0,2,2,14);break}b(0,-7,0,4,22,4);L('MoWGSQYWGSQ');b(0,3,0,17,2,11);break;case 34:if(alt){y([-30,15],[-27,15]);y([-27,2],[16,2]);x(-14,12,19,0,6);x(10,19,19,0,8);break}y([-30,5],[6,4],[10,8],[16,11],[24,10],[30,4]);break;case 35:b(-2,0,0,20,17,30);b(19,0,-6,1,14,21);x(18,22,7,22,4);x(18,22,-7,22,4);break;case 36:
for(let j of [-20,20])Z(j,-7,0,10,3,0)
L('MhMGIKxKGJLGLGKMQNGMNWOGIJ')
L('NuGGLOLGIMR')
L('QxJ1HIWJSHI');b(12,16,0,1,1,10)
L('PkzJIHBBJJH');x(12,19,11,0,3);break;case 37:L('KiGAXXnGA004GA004GAXXnGAXX')
L('HrGSJJuG0JLAG5JJPG5JJUG0JMXGSJJ');break;case 38:if(alt){L('NGGG18NGG18');b(23,1,0,7,1,21);N(19,11,15);break}b(-8,0,0,8,20,30);b(7,1,0,9,2,30);N(12,10,27);b(8,4,0,7,1,26);break;case 39:L('NxGG0SCGG9ZIGG-0OGG1T');break;case 40:b(0,12,0,30,6,4);L('NnGlKNOGsKN');b(-3,4,0,2,5,1);b(-10,0,0,8,1,1);break;case 41:if(alt==2){L('NiGGWW0GG660GG33mGGTT');break}if(alt)Y(28,21,23,3);else y([-23,18],[16,28],[19,30],[23,30],[23,26],[-19,16]);break;case 42:b(-5,-2,0,19,14,28);b(-6,13,0,19,2,27);b(17,-12,0,alt?14:6,1,19);Q(14,-2,20,3);break;case 43:L('NcGGOIhGGPJ5GGPJ-GGOI');for(let i=-20;i<=20;i+=8)x(3,4,i,4,2,2,1);break;case 44:L('McIGLIsKGIIRKGJI');x(8,30,5,0,1);b(-7,-3,0,2,5,1);b(2,-2,0,3,4,1);break;case 45:L('JdGGJJgGGKKXGGKK5GGJJ_GGHH')
L('RInGNHOhGIH');L('HyGhHIDGnHN');L('HJGnHNOGhHI');break;case 46:L('GcLGHKgJGHOmHGHO0HGHO6JGHO-LGHK')
for(let i of [-19,19]){b(i,-1,0,2,2,6);Z(i,-3,6,2,2)}break;case 47:b(1,-4,0,14,5,29);b(-11,4,0,4,10,29);b(1,2,26,14,5,4,1);N(10,6,25);break;case 48:b(0,-2,0,18,25,24);b(-16,26,0,2,4,24);Q(19,-7,20,14);b(21,8,0,2,2,16);for(let i of [-8,8])p(1,1,1,[23,i,12,6,6],[25,i,12,6,6]);break;case 49:if(alt==2){b(0,0,0,19,2,30);b(0,-14,25,17,13,2,1);break}if(alt){y([15,29],[19,29]);y([-18,5],[-11,3],[16,3]);y([-21,17],[-19,17],[-17,9])}
else{b(0,2,0,18,2,30);N(15,14,27)}break;case 51:L('NcGGUUoGGPPWGGOO0GGSS9GGHH');break;case 53:L('NyGDJZHGGO9JGGO-');b(-5,6,0,12,3,6);b(-7,11,0,7,2,4);break
}
return P
}
function generate(c,seed=1){
let V=[],F=[],r=G(Math.imul(seed,seed*2+1)^c*7919),x=[],is=(...l)=>l.includes(c)
let g=()=>2.45*(r()-r()),a=g(),b=g(),d=g()
let f=is(21)?.058:is(14,16,31,35,54)?.126:is(11,26,36,39,40,43,46)?.194:is(2,5,7,8,12,13,24,25,30,32,38,48,53)?.403:.307
if(is(9,10,14,28,1,18,41,51,34)){
d=a+(is(9,10,14,28)?0:g()*.15/f)
b*=is(9,10,28,41,51,34)?1.35:1
}
if(is(17,19,22,26,43,50)){a*=2.05;b*=.55;d*=.5}
if(is(29,44))d*=2.4
if(is(45,52)){d*=1.5;b=d+.65*b;a*=1.4}
if(is(20,39,46))b*=1.6
if(is(5,7,15,23,27,30,33,34,38,41,51))b*=1.48
for(let [n,t] of [[4,a],[4,b],[2,d]])while(n--)x.push(3.5*(1.05*Math.tanh(t*f)+(r()-.5)*min(.54,f*2)))
function S(i,f){
for(let j=4*i;j<min(10,4*i+4);j++)x[j]+=3.5*log(f)
}
if(is(9,10,14,28)){
x[8]=x[2]=x[1];x[9]=x[3]=x[0]
}
if(is(17,50)){S(0,.63);S(2,1.1)}
if(c==3)S(1,1.04)
if(c==46)S(1,.69)
if(c==45||c==52){S(1,c==45?.64:.53);S(2,c==45?.64:.52)}
if(c==33){S(0,.54);S(2,1.18)}
if(c==24||c==32)S(2,1.8)
if(c==11||c==53)S(1,c==11?.81:.66)
if(c==51)S(2,.8)
if(c==16)S(2,.9)
if(c==41)S(1,1.28)
if(c==36||c==40)S(1,.81)
if(c==37)S(1,.9)
if(c==22)S(0,1.18)
if(c==23)S(0,1.31)
if(c==31)S(1,1.13)
if(c==26)S(0,.75)
if(c==18)S(0,1.1)
if(c==47)S(1,.82)
if(c==29)S(0,1.19)
if(c==34)S(0,1.19)
let E=X(c,is(3,18,27,30,41,49)&&r()<.22?2:r()<.29)
if(c==3&&r()<.61)E.length=1
if(c==6&&r()<.5)E.pop()
if(c==6)S(0,.94)
if(c==30)S(2,.86)
if(c==18&&E.length==5&&E[4][0]==0&&E[4][2]==6&&r()<.5)E.pop()
if(c==16)S(1,.86)
if(c==22&&r()<.38)E.length=2
for(let [h,...a] of E){let A=h%3,K=(h/3|0)%3;
let n=[4,16,8][K];
for(let U of h<9?[1]:[1,-1]){
let I=(i,j,k)=>F.push(U>0?[i,j,k]:[i,k,j]);
for(let q=0;q<a.length;q+=5){
let [p,u,v,r,s]=a.slice(q,q+5),B=V.length;
for(let i=0;i<n;i++){
let C=2*PI*(i+(K==1?0:.5))/n;
let J=t=>K==1?t:max(-1,min(1,1.9*t));
let pt=[];
pt[A]=p;
pt[(A+1)%3]=u+r*J(cos(C));
pt[(A+2)%3]=v+s*J(sin(C));
pt[2]*=U;
V.push(pt);
let b=B+i,d=B+(i+1)%n;
if(q){
I(b-n,d-n,d);
I(b-n,d,b)
}
if(i>0 && i<n-1){
if(!q)I(B,b+1,b);
if(q+5==a.length)I(B,b,b+1)
}
}
}
}
}
let D=[];
for(let j=0;j<3;j++){
let hi=max(...V.map(p=>p[j])),lo=min(...V.map(p=>p[j])),H=(hi-lo)/2;
let W=seq(j==2?2:4,i=>exp(max(-1.5,min(1.5,x[4*j+i]/3.5))));
let sum=W.reduce((a,b)=>a+b);
D.push(H*sum/(j==2?1:2));
for(let p of V){
let a=p[j]-(lo+hi)/2,d=(j==2?abs(a):a+H)*2/H;
p[j]=H/2*(W.reduce((v,w,i)=>v+w*max(0,min(1,d-i)),0)-(j==2?0:sum/2))*(j==2&&a<0?-1:1)
}
}
let size=max(...D);
return [V.map(p=>p.map(a=>a/size)),F]
}
function obj([V,F]){
return V.map(p=>'v '+p.join(' ')).concat(F.map(p=>'f '+p.map(i=>i+1).join(' '))).join('\n')+'\n'
}

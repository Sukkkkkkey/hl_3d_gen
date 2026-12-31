const classes='Airplane Bin Bag Basket Bathtub Bed Bench Birdhouse Bookshelf Bottle Bowl Bus Cabinet Camera Can Cap Car Cellphone Chair Clock Keyboard Dishwasher Display Headphones Faucet Files Guitar Helmet Jar Knife Lamp Laptop Speaker Mailbox Microphone Microwave Motorbike Mug Piano Pillow Pistol PlantPot Printer Remote Rifle Rocket Skateboard Sofa Stove Table Telephone Tower Train Boat Washer'.split(' ');
const atlas='dcHGHHnEGJJWEGKK5EGJJ-DGHH.lHFDPH8vGJH.bFGjHMQGeHI.mEBRIILBRII.lGkGLHRgHIH:ddGGJLyGGKLUGGJJ-GGHH.lHDGYH1qGKH.eHGRIOLGQHL.kHJlHNQLgHJ.lGkGLHRgHIH|eeGGWWhGGXX8GG008GGYYiGGUU.e4GG228GG228GGZZ4GGZZ|hcGG5PkGG7QRGG6OVGG4M.kSTGII4RGII9MGII.aE8GINI8GIN.aNxGRXRxGRX|ekGG1WLGG-3LGG70nGGZU.kJ7GIIX2GII5QGKI.aE5GISI5GIS|hwGG4SOGG-WQGG-WQGG8UzGG1Q|adzGM19zGM1.acIGW2gIGW2.jlHQJPxHQJP.jfxXPIjxXPI.j3xXPI7xXPI|avHGI-RHGI-.jwz5NIAz5NI.jMz5NIQz5NI.avPGO-xPGO-|aqBGYYWBGYY.bRGG308GGH0.dWJGMMYJGMM.dWyGHH6yGHH|azGG-3BGG-3.jAG3-HMG3-H.aAeGH3MeGH3.aAsGH3MsGH3.aAGGH3MGGH3.aAUGH3MUGH3.aA8GH3M8GH3|ecGGPPgGGQQMGGQQVGGKK6GGKK7GGLL-GGLL|euGGSSAGG22KGG88SGG--SGG77JGG55yGGSS|gcHGON5HGON-GGNN.oKmAKKOmAKK.oK0AKKO0AKK.jiKNJH4KNJH|awGG-5QGG-5.jQGS8RSGS8R.jSHJKHUHJKH|apGGW9LGGW9.dKGITTVGITT.dVGIQQ4GIQQ.auYIJPGYIJP|ecGGVVfGGYY6GGYY-GGVV.e9GGWW_GGWW|euGz23GGz12NGzXXRGzOOSGzHH.etGUZWvGUZW|gcFGJRfFGLTZFGLT9EGKS-EGJQ.hIGDS2PGBQT.oOnBLLUnBLL.oOZBLLUZBLL.j8FOHJ-FOHJ:gcFGJRfFGLTZFGLT9EGKS-EGJQ.hIGDS2TGxQY.oOnBLLUnBLL.oOZBLLUZBLL.j8FOHJ-FOHJ|hcGGUJ-GGUJ.aIHG3SKHG3S.dJgGHHLgGHH|aqEGIXYEGIX.kcVrIIDUtII9UoII.kcVWIIDUUII.bRGqUI-GoWI.aqMGOIsMGOI:apEGJYZEGJY.aoSGVYuSGVY.jqLXLIWLXLI.jqsUUIusUUI.jSsUUIWsUUI|dBGG--KGG--.dKGG66LGG66.aLPGQHNPGQH.aLGNHONGNHO|avFGH-RFGH-.awHGH8AHGH8.aBHGH8FHGH8.aGHGH8KHGH8.aLHGH8PHGH8|alGG-11GG-1.a1DG4Z3DG4Z.a2XGIS6XGIS|aCMGX-GMGX-.aFMGV8HMGV8.aAtGPKEtGPK.axlGHVPlGHV|kA6GILV5GIL5WGJL8PGJL.aB8GIRL8GIR.oVGtQT1GtRU8GtMO-GtMO|ecGsNNhGsLLWGsJJ5GxJK.du4GKKY4GKK.eSGYKK5GYKK|asGG-YUGG-Y.aTmGPXVmGPX.aUqGHLYqGHL.aTGGPXVGGPX.aUKGHLYKGHL.aT0GPXV0GPX.aU4GHLY4GHL|hcGGLIeGGPIjGGRInGGQIsGGMIwGGOIAGGOIDGGKI.buGIIH4GIHH.aG6GKII6GKI.aHlGHKJlGHK|eEGG48QGG261GGVW6GGKK.qjUCLVHWBNY.aSqGKW4qGKW|ecGGWWkGGZZWGGZZ2GGTT9GGUU.e6GGWW_GGWW|hcGGIJxGGIIAGGIJ.aBAGHILAGHI.bBGGHKWGGHK4GFHJ-GDHH|ecGGSSeGGSSgGGMM.eeGGIIVGGHH.eOGGYY8GGQQ.aF9GHHH9GHH:ecGLVVgGLUU.bdGLIIIGnIILGnII6GSIJ.ePGXSS3GUMM9GSJJ.fCoJKKKoJKK|aooGI-6oGI-.boGp-H0Ge-H.asqGH6SqGH6.aUqGHO2qGHO|asGG9XUGG9X.dTvGSSXvGSS.dTUGNNWUGNN|aDzG2JJzG2J.goWGSQYWGSQ.aYVGPP0VGPP|ecGGLLMGGKKQGGOOWGGRR4GGQQ-GGKK|akGGX-YGGX-.aYGAU10GAU1.dYN2KK2N2KK.dYz2KK2z2KK|fDmzQQJmzQQ.fD0zQQJ0zQQ.ghMGIKxKGJLGLGKMQNGMNWOGIJ.huGGLOLGIMR.kxJ1HIWJSHI.aRWGHQTWGHQ.jkzJIHBBJJH.dSRGJJZRGJJ|eiGAXXnGA004GA004GAXXnGAXX.brGSJJuG0JLAG5JJPG5JJUG0JMXGSJJ|aqGG0-GGG0-.aEHGI-WHGI-.jsw7QIww7QI.jQw7QIUw7QI.aHKGH6VKGH6|hxGG0SCGG9ZIGG-0OGG1T|acSGLK-SGLK.hnGiKMOGrKN.aBKGLHFKGLH.aoGGHHEGGHH|ejGGWWmGGXX3GG883GG44nGGSS.eWGG--4GG--4GG55WGG55|agDGS8WDGS8.agRGJ7URGJ7.aKvGHZ-vGHZ.aVGGJ0XGGJ0|hcGGPJ-GGPJ.mJmKIILmKII.mJuKIILuKII.mJCKIILCKII.mJKKIILKKII.mJSKIILSKII.mJ0KIIL0KII|gcIGLIsKGIIRKGJI.dOLGHH-LGHH.axDGLHBDGLH.aFEGKHLEGKH|ddGGJJgGGKKXGGKK5GGJJ_GGHH.lInGPHQgGJH.bwGgHJDGnHP.bJGnHPQGgHJ|acLGHKgJGHOmHGHO0HGHO6JGHO-LGHK.alFGIMpFGIM.oKnDIIOnDII.aXFGIM1FGIM.oKZDIIOZDII|atCGL9VCGL9.arKGQ9zKGQ9.jtI6LKVI6LK.juA5MIyA5MI.jOA5MISA5MI|aoEG54YEG54.ao6GK4s6GK4.aYzGU00zGU0.aZOGIW3OGIW.n3SyMM5SyMM.n3SOMM5SOMM|aoIGI-YIGI-.jps7UIts7UI.jTs7UIXs7UI:eVGG99ZGG99.eoGGLLvGGJJWGGJJ.elGGXXnGGXXpGGPP|hcGGUJ-GGUJ.aIHG3SKHG3S.dJgGHHLgGHH|hcGGUUoGGPPWGGOO0GGSS9GGHH|gcHGON5HGON-GGNN.oKmAKKOmAKK.oK0AKKO0AKK.jiKNJH4KNJH.awRGIKQRGIK|hyGDJZHGGO9JGGO-.apMGJMNMGJM.asRGIKGRGIK|aoGG60YGG60.dWEGVV2EGVV.d1EGRR3EGRR.aX0GK010GK0'.split('|')
const density='PvtDMzhAvZzuHxESFTdrJugteiIOq2IixEyILLmDeHgciMuwEgPQAH0HLmYCgwM2UtCeSPDC4DyD1yhQQ6YBEgTYsWAnJmICiTja3grfELQCRernsyi9DgIPDhJPpQMDxiiwgriIvyfbGPEKjjsvLvg8QQzwzhPLWPvv1D3vgmZ8HhXmDxHNOvyiZvi3D3UjEhuVqG3DxiNng3Dxz7AkkFDSaqyvfzgvT-z2CeFNWOXeXDNHeQQMDiAdKVKBvv1y2wfzMPyNMjzuzFMLModHiUfqiREiBWDH3DwijAfhEMuQDwpDwFaGHD3Hi45RD3HhKmF0inMzwsi8D3yyDBOMIMamJDNzfy29CxvcPFOK4DwiLChzMyUCEhLPiHXy7DyHgLHDD4Sjtsu1YaWyNHgmJ2GPEhSKtziMOufxgtzMxYecTDKZImOiuBffvSeH2n0LLvaixz2DgLPUzwPgCG5HaqYHNzfuP3D3DfKwzMMzNIvuh2DwDMzhGJCRKi0qeleBM7q0MlGJHD0icDxAiBMBDhsgNB_Beruj4re0C1ifAu559OrH3EfDh5DLveDgCElVsierdLj5HBzvTkOR2EqrealVgaabDzLkHBYFdvurwsdR29iMQkRX0FczAHyHgLHmQAEfCAsLvHPmLnfMHOv3vjszEI4DMqvDiMD3HNzhwDvycnKz2yiUViswjfL4xH3z3iJDhAM6MjFhJJiF5v2mZqf5vMDAEhwCRz2DMi1AfsecrMhcBRMRezveKAgMHbEABeNNEQIuWD3DhQ63D3PiNjRP2LLm0rf4H0LjRlzR0DSndebiaAvvHyDeBDLXOzifqyiOzxIYGkmNDBwnZyKujAIALNviLVnJgzjveHhbe0q1kcKSHRxvynIviJzdt0LsV6yWaCHD3Hij6SD3LiLpIZrebs1fcRQRr0LlIXSN3Dha0acMDOvRElpHCZwAgibrffANHkJkxO3Rqq4C3DfdD8G4LfxzHC'
const unpack=s=>[...s].map(x=>'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_'.indexOf(x))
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
function mesh(c,x) {
let V=[],F=[], parts=atlas[c].split(':');
let draw=parts[+(x[10]>0)]||parts[0];
for(let item of draw.split('.')) {
let [h,...a]=unpack(item), axis=h%3, kind=(h/3|0)%3;
let n=[4,16,8][kind];
for(let sign of h<9?[1]:[1,-1]){
let face=(i,j,k)=>F.push(sign>0?[i,j,k]:[i,k,j]);
for(let q=0;q<a.length;q+=5){
let [p,u,v,r,s]=a.slice(q,q+5).map(k=>k-32), base=V.length;
for(let i=0;i<n;i++){
let angle=2*PI*(i+(kind==1?0:.5))/n;
let coord=t=>kind==1?t:max(-1,min(1,1.9*t));
let pt=[];
pt[axis]=p;
pt[(axis+1)%3]=u+r*coord(cos(angle));
pt[(axis+2)%3]=v+s*coord(sin(angle));
pt[2]*=sign;
V.push(pt);
let b=base+i, d=base+(i+1)%n;
if(q){
face(b-n,d-n,d);
face(b-n,d,b)
}
if(i>0 && i<n-1){
if(!q)face(base,b+1,b);
if(q+5==a.length)face(base,b,b+1)
}
}
}
}
}
let scales=[];
for(let j=0;j<3;j++){
let hi=max(...V.map(p=>p[j])), lo=min(...V.map(p=>p[j])), radius=(hi-lo)/2;
let widths=seq(j==2?2:4,i=>exp(max(-1.5,min(1.5,x[4*j+i]/3.5))));
let sum=widths.reduce((a,b)=>a+b);
scales.push(radius*sum/(j==2?1:2));
for(let p of V){
let a=p[j]-(lo+hi)/2, d=(j==2?abs(a):a+radius)*2/radius;
p[j]=radius/2*(widths.reduce((v,w,i)=>v+w*max(0,min(1,d-i)),0)-(j==2?0:sum/2))*(j==2&&a<0?-1:1)
}
}
let size=max(...scales);
return [V.map(p=>p.map(a=>a/size)),F]
}
function generate(c,seed=1,step=9){
if(!classes[c]||!Number.isInteger(c)||!Number.isInteger(seed)||!Number.isInteger(step)||step<0||step>9)throw RangeError();
return mesh(c,diffuse(c,seed,step))
}
function obj([V,F]){
return V.map(p=>'v '+p.join(' ')).concat(F.map(p=>'f '+p.map(i=>i+1).join(' '))).join('\n')+'\n'
}

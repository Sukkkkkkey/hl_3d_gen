const classes = 'Airplane Bag Cap Car Chair Headphones Guitar Knife Lamp Laptop Motorbike Mug Pistol Rocket Skateboard Table'.split(' ');
const atlas = 'dcHGHHnEGJJWEGKK5EGJJ-DGHH.lHFDPH8vGJH.bFGjHMQGeHI.lGkGLHRgHIH.mEBRIILBRIIMBRHH:ddGGJLyGGKLUGGJJ-GGHH.lHDGYH1qGKH.eHGRIOLGQHL.kHJlHNQLgHJ.lHkGMHSgGJH|hcGG5PkGG7QRGG6OVGG4M.kSTGII4RGII9MGII.aE8GINI8GIN.aNxGRXRxGRX|euGz23GGz12NGzXXRGzOOSGzHH.etGUZWvGUZW|gcFGJRfFGLTZFGLT9EGKS-EGJQ.hIGDS2PGBQTQGAPQ.oOnBLLUnBLL.oOZBLLUZBLL.j8FOHJ-FOHJ:gcFGJRfFGLTZFGLT9EGKS-EGJQ.hHGAS3TGxRYUGwQW.oOnAMMUnAMM.oOZAMMUZAMM.j8FOHJ-FOHJ|aqEGIXYEGIX.kcVrIIDUtII9UoII.kcVWIIDUUII.bRGqUI-GoWI.aqMGOIsMGOI:hkGG71sGG82AGG82.hxGr8NZGo8N3Go7L.qu5IL0O5ILZ.joh2KJuh2KJ.jSh2KJYh2KJ|kA6GILV5GIL5WGJL8PGJL.aB8GIRL8GIR.oVGtQT1GtRU8GtQT-GtMO|hcGGLIeGGPIjGGRInGGQIsGGMIwGGOIAGGOIDGGKI.buGIIH4GIHH.aG6GKII6GKI.aHlGHKJlGHK.jG4IHHI4IHH.jG8IHHI8IHH|hcGGIJxGGIIAGGIJ.aBAGHILAGHI.bBGGHKWGGHK4GFHJ-GDHH|ecGGSSeGGSSgGGMM.eeGGIIVGGHH.eOGGYY8GGQQ.aF9GHHH9GHH:ecGLVVgGLUU.bdGLIIIGnIILGnII6GSIJ.ePGXSS3GUMM9GSJJ.fCoJKKKoJKK|aooGI-6oGI-.boGp-H0Ge-H.asqGH6SqGH6.aUqGHO2qGHO|fDmzQQJmzQQ.fD0zQQJ0zQQ.ghMGIKxKGJLGLGKMQNGMNWOGIJ.huGGLOLGIMR.kxJ1HIWJSHI.aRWGHQTWGHQ.jkzJIHBBJJH.dSRGJKZRGJK|eiGAXXnGA004GA004GAXXnGAXX.brGSJJuG0JLAG5JJPG5JJUG0JMXGSJJ|acSGLK-SGLK.hnGiKMOGrKN.aBKGLHFKGLH.aoGGHHEGGHH|ddGGJJgGGKKXGGKK5GGJJ_GGHH.lInGPHQgGJH.bwGgHJDGnHP.bJGnHPQGgHJ|acLGHKgJGHOmHGHO0HGHO6JGHO-LGHK.alFGIMpFGIM.aXFGIM1FGIM.oKnDIIOnDII.oKZDIIOZDII|alVGI-1VGI-.jmF7WIqF7WI.jWF7WI0F7WI:eVGG99ZGG99.eoGGLLvGGJJWGGJJ.elGGXXnGGXXpGGPP'.split('|');
const density = 'zQFErrwuAzG1RBMU8U1_8_fiTFAtuEFHzJlvrvvFBxuCBfuUAokLNyuFJlHHRJ0VU0ECfsNIIstKtinIlzryAUMHBKAfyIplilmkmJGm_ZYMZWQVHDFx0gfdRGnqTU1OHrj__4_FzflRHztDOPPALlytwvJzvwCvfBPFEuNJJPDG1zByL_OV4PSfswwF4hqgeNHlNPKWsNtjlmfqtxGPIMxlMElVR__StHFCDfATX99PNBlJslrNffthnQ3HfvhenlkofiNHlLi8TEBmXggfsmjELxIDMtflYvDySxl9QxflfdmAkyCXJFlzhRVMBALsEfnGxE2kDEXKAlLR3JFFrDsCfvNMT8iyqpRClIAyoCVVYwIfyFJJA2wgdMClhhfljigfiffsuDPJ9uqpCrliglsfzDxsEfmzCMK4qkfIElmphrywztnpfDzDMIYNOHIzlfffffffffffvDyMKpmzGHKlmrgpXDWJrEfjEJJC7zldKDlkhikkhkfjjfsJELzUwzpLMlmpimSWuVDKfvLDKyNhddPRllyqJQDffuDfoKDDHzoIExAlrqnxHxuAvzfnIFEFmqOMCDltsqwAyuAvBfqFJICxtNCHulxqpvJwxzvDfoGGGGCvSMEDlztsCJttBvyfAzHGKdexInJlGsuoflxFzDfqEFGHlqGADElCqwsDzwyzEfwGIHColGlohlyBxKXWWMGCfxKIFAzDMAGG1zwuIUMA5EKfLnokkqmoiyN1_6PS81XYsofuKQJJMILDvF18HK3_SK_KKfsWsoPsNAOtZlWEDWVKDCJDfpQymnEGrPwClZIGNVWRVNOfoyvxHJAGGuIl0SKTSKGSKLfsZHAJnCCRDNl5IL6WZRUW1fmYFxGSyyDDTlQFI0IOLROMfponosvGGNqwlUQJW0FGMKMmwvAyxGJBMyFl1vxu_zXzoXfmOLNPvyD0vGlAqHOXtGAZQfoOLLOlroXPulNpqQFAKWmufuswyAkrBZqFlhnOLDyLQ_6foGDFHiqw8ImlVQAFnzVoRKfr0132rEw3CvlUuDT9zMv_WfuuU0W9ujjdil__T_fHiifOfsgffgYvureflDvuC_9_1jrfsdfpGEHCJByliwTOLDDVLVfqedigHLBDyylrkGzCwvIWWfuDquhEHDIxBlNLKEKytPQTftBU7IyDsXOxl_Sx5IoAJKGfulsGWzCBTFAlOTZZwpxBFEfmefojBDBQHAluwSHzpvzEJfrhAPqBCxTJxlFZXUBrDCBDfpKELyGGCICDl7GROCwsMFGfpQDCMxHHJggl_XK_TFzVNzfp3VX2GIDDgllTV112LE_F2fsLEISyHHKtKl3PQXTwAF1QfsHByxqDGRP1l1RKV7GC2_3fs2ONVvBDRU4lXNR7_WTY_Jfs5VV7szJSxPlKVSvTTGP_7fqgeegrDJPZ4lJtsFYGyR_PfptonmtGHNgql_QQ31JC0I_fuJHRNggj56WWWPFQqqPTHP_uijqliho9Mq1HO7SplSk_-xsONNMWrylNMn7429_15L6_SogfggjhPVgglEzEIQI_-PHqnkkkkSAImjjnYSV0_Z_VZVYsonQHqwSxsq1_2________frBELqRsmknj1___9__V0_TfsHIIJtoSNFFl31XZ_0R78_vreBTQ1OEEGElpIAxMuswjlforBRM1JywHElFwssGsuxjkfudiByQynmGGlgxACBvADonfpemKIZGvuHFlrFxxAtvChhfphxFCIEwyGFlGzBzLwBCkjfqFHLHQIABFDlJqstQswAorfvOGGzAtnqDBlQvCFSKOXBDfsIFNHRymnEClAttqzuvuvwfqECIJGDIJqWluuxAApvODxflEEIIECIBzJlxpwvstnDCAfrCGLFyALOyFlxywyyCwxxIfsyxHRjpALsGlvBwxExyYzHfmDBGNvtwxqHlyuAsHyGKDNfuvxPMABOWDVlDAxuAxwCDTfAyCJNuuwskilmsHFOXNsSyfAvvNMwvxCXWlADCBvjxN_VfoEDHIHFuoCHlvqiHCPNMzrfHOLHdKPKATOllinf_LHrhqflDFHJtAABGElmlipJqptonfwzAEIWKCuCClJQwuwsxOQMfzEBGInIFXDJlBvnGTrKPKvfqHEGEiopoFIlTouYEBsQJJfqyCFNGIFICAluvpxzyyDvtfpGHHDBIHJJGlmmhxymvvqofvEGCIpnplhqlPSzSECQOsMfoJHDEyFRQCwlwppALzCGGYflOIzAEJRPMTlCwDGSzEGHMfsPABEErjksIlLQyWNHzGGGftBBHNkuRVzFlDCtDwBBM01fvKICDAFLHnilxwpEJwHKMFfsQJxwHECAyFlIzEJSxBHNUfsNxzLuvAyERlDCxBVKCBNPfnRBwHdmldndlBpwrivxhAhfF5Dmm999999lfffffffffffwRsCJttvzSzlHgzA9__RNFfp3GoidnmdAmltyEufzAfK3fw3mrxkjkkmplEjH_EzAGoIfoUGvutABtCpl7DWWD--D_Nfk3BsodfgehdlqpyEftspxffFVwIt8U1ClglfffffffffffyGFHFyvNWDOlAsysU8A7D9fpIEFHNLjiQWlsosqzZPMxDfALCEFYZYJKTlyDIrxXZ_IOfAJDDJhfyzHOlinqrPvyRCxfnIFGFEJiezJlsqlBDGLrvCfoIDEJDmfiCJlkljkyFwLJTfpLCBJgdegCKlloimEfszGFfnIEFHIIpxELlkjnqEFGJwFfuVIJXnmvOzLl3QQX-3__TInuxGGyJDJ4JwP7VT5___SR4_nzsszREmiBKlPNNOZY8UspftZKL0NAkiwNlMHFG__3UIxfnsjjtulgfALlYJKY_QJByttxfoof6AxANi1A11AR24__PqqzKKy7upnMv1RHEPA4VRM5fpvklxjkuPEHl4OP6UW__IHw';
const unpack = s => [...s].map(x => 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-_'.indexOf(x));
const {cos,sin,sqrt,PI,log,exp,min,max,abs} = Math;
const seq = (n,f) => Array.from({length:n},(_,i)=>f(i));
function diffuse(c,seed,steps=9) {
let random = () => ((seed=Math.imul(1664525,seed)+1013904223>>>0)+.5)/4294967296;
for(let i=0;i<9;i++) random();
let x=seq(11,()=>8*sqrt(-2*log(random()))*cos(2*PI*random()));
let codes=unpack(density.slice(184*c,184*c+184));
for(let t=0;t<steps;t++) {
let s=64/4**t;
let mixture=seq(8,k=>{
let a=23*k, l=-codes[a]/8;
let mean=x.map((v,j)=>{
let d=v-(codes[a+1+j]-32)/12, h=s+((codes[a+12+j]+1)/64)**2;
l-=(log(h)+d*d/h)/2;
return v-s*d/h
});
return [l,mean]
});
let peak=max(...mixture.map(m=>m[0]));
let w=mixture.map(m=>exp(m[0]-peak)), z=w.reduce((a,b)=>a+b);
x=x.map((v,j)=>{
let clean=w.reduce((a,b,k)=>a+b*mixture[k][1][j],0)/z;
return t==8?clean:(v+clean)/2
})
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

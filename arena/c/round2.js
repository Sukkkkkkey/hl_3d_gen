function generate(c,s){
let V=[],F=[],M=Math,r=(a=1,b=0)=>b+(a-b)*((s=Math.imul(1664525,s)+1013904223>>>0)/4294967296),u=(r(),r(),r()),v=r(),i,j,n,d,g,h,t,
P=(w,a,b,x=0,y=0,z=0,m=4,p=0,k=0,l=0,q=0)=>{
let o=V.length
p=p||"0999"
for(let j=0;j<p.length;j+=2){
let Y=p[j]/9-.5,R=p[j+1]/(m==4?12.728:18)
for(let i=0;i<m;i++){
let f=(i+.5)*6.2831853/m,X=R*M.cos(f),Z=R*M.sin(f),e=k==1?[Y,Z,X]:k?[Z,X,Y]:[X,Y,Z]
V.push([x+w*e[0]+l*Y,y+a*e[1]+q*Y,z+b*e[2]])
let A=o+j/2*m+i,B=A+(i+1==m?1-m:1)
if(j)F.push([A-m,A,B],[A-m,B,B-m])
if(i>1&&(!j||j+2==p.length))F.push(j?[A-i,A,A-1]:[A-i,A-1,A])
}
}
},B=(a,b,d,x,y,z,l,q)=>P(a,b,d,x,y,z,4,0,0,l,q),
C=(a,b,d,x,y,z,p,k,l,q)=>P(a,b,d,x,y,z,16,p,k,l,q),
S=f=>[-1,1].map(f),
A=(y=-2,w=4,z=4,a=r(.6,1.6))=>S(i=>S(j=>B(a,5+y,a,w*i,(y-5)/2,z*j))),
L=()=>C(1,8,1),D=(a,b,d,x,y,z)=>C(a,b,d,x,y,z,"03297993"),
H=(x,y,z,w,h,a,b,k=0)=>{
let o=V.length
P(a,3,b,0,0,0,8,"09192939495969798999")
for(i=o;i<V.length;i++){
let [X,Y,Z]=V[i],p=M.sin(Y),q=M.cos(Y)
V[i]=k?[x+(w+X)*q,y+(h+X)*p,z+Z]:[x+X,y+(h-Z)*q,z+(w-Z)*p]
}},
W=(x=3,y=-3,w=3,z=4)=>S(i=>S(j=>C(w,w,2,x*i,y,z*j,0,2)))
let I=18*c+3*(6*r()|0),U=[0,1,2].map(i=>("U+ZZ/RZ1QZ3QZ3VW4Z?Z?DZDGZGLZLQZRZZY*ZY0ZU3ZV:FZ>ZZ7ZOI1ZL=ZNJZFZNUXZZXZZ/ZA1Z=4Z>6ZC8ZODZZ5@Z7NW>ZZL<ZSAZTO//Z23Z48Z6;Z9>ZAGZ3Z1CZ?JZEZKYZYSOZN+@Z-ZZ,Z?/Z;3ZL7UZ0Z02Z24Z48Z7=Z=HZIZ.ZZ3ZZ8ZZ;ZZ@ZZIZZ-,Z1/Z10Z31Z52Z;55@Z1MZ.ZF6Z8BZHAQZ4CZ:EZDNZZL=ZJTVHZ9Z:@Z@BZBEZEIZIPZRZ2YZ6LZ8KZ9LZ:MZKYZ17Z39Z3;Z4;Z6;Z:=%Z@&Z?'Z?(Z@*Z?.Z?;Z:AZ?FZCTQZPZPMZH&ZZ(ZZ+ZU1Z63ZR=UZ6%Z7%Z:&Z>(Z7'Z9*ZGZCHZIKZINZJNZMZSZ'DZ,GZ2MZ6OZ;RZGRZ2Z<5ZP6ZZ9ZX<ZWIZV2Z/JZ1ZZ4ZX?ZSXBBZ5Z44ZC1SZLZ>QZGHTZ%Z5%Z6&Z4&Z5'Z6)Z7ZFRZMMZQOTZJZWNZVS5Z4=Z=CZBJZJRZRZSZ,Z$.Z%1Z&'Z*,Z(0Z(-Z,4Z3<Z7HZ:GZDWZVFEZLFZQCZZEWWKZXPZ5Z6;ZH4<ZA>ZEYZMZN,Z8/Z;1ZG<Z7=Z?CZF.Z.3Z4BZ,;Z7AZAYZXF>ZDBZDFZPBZPEZXLZZ</Z<1Z<2ZB4ZA5Z=7ZCNZJJZNKUZGZSJZTM6)ZS:Z;FZ<OZVRZZHGB+ZG/ZI2ZF6ZV6ZZ:ZZB'Z@)Z:*ZJ*ZG,ZD-;Z8EZDPZRZ:ZZLZZYZA9ZR8ZZ7PZGHZHVPHZ%Z4'Z4(Z0)Z5-Z9/Z4Z,%Z/&Z4&Z0-Z3)Z8(Z((Z+*Z,,Z--Z.1Z75Z'1Z)1Z*2Z,1Z,6Z.766Z:5ZA1ZH7Z><ZBEZD.ZDSZOZT6Z6<ZEGZI8=Z>8ZD4ZZ>ZSJZDWZ%Z@&Z?'Z?(Z@*Z?3ZA-Z-0Z04Z69Z;BZBYWZZ*(Z-*Z/+Z1,Z4/Z=6Z.*Z-,Z,2Z18Z63ZR2EZCIZI?SZKZKOZLYZV".charCodeAt(I+i)-35)*r(1.07,.93))
if(!c){
h=r(1,2)
C(10,h*1.7,h,0,-2,0,"0128688191",1)
g=r(0,2)
S(i=>{P(r(2,3),.6,5,.5,-2,i*2.5,4,i>0?"0993":"0399",2,-g*i,u*i)
if(v<.7)C(1.7,2,1,1,-3,i*2,0,1)})
B(2,.5,4,-4,-1);B(1,5,.3,-4,1,0,-1)
if(u<.35)B(1,3,.4,1,-4)
}
else if([1,3,4,10,37,41].includes(c)){
d=c==37;g=c==10
h=(c==3&&u<.35||c==41&&u<.45)
P(10,10,10,0,0,0,c<5&&v<.5?4:20,g?u<.5?"0326699998582512":"0418699998581713":v<.5?"06999815":"08999817")
if(d)H(4,v,0,r(2.5,4),3,.9,1,1)
if(h)H(0,4,0,4,6,.5,.5)
}
else if(c==2){P(10,7,10,0,0,0,v<.6?4:10,"091997");H(0,3,0,r(2,4),r(3,7),.6,.7)}
else if([5,6,18,38,47,49].includes(c)){
let a=c==49,b=c==47,f=c==5,m=c==38,e=c==6&&u<.3
d=a||e?4:f?r(-3,0):r(-1,.4)
if(a&&u<.3)C(10,1,10,0,d)
else B(10,b||f?3:r(.6,1.6),10,0,d)
if(a&&v<.3){L();C(6,1,6,0,-4)}
else A(d,b?3:4,4,b?.7:r(.6,1.3))
if(!a&&!e){
h=r(4,7)
B(b||m?4:1,m?10:h,10,b?-3:-4,m?0:h/2+d,0,-u)
if(b||v<.35&&!f)S(i=>B(b?9:7,2,1,0,d+1,i*4))
if(f){B(3,1,8,-2,d+2);if(u<.35)B(10,2,10,0,4)}
}}
else if(c==7){B(10,9,10);P(12,r(1,5),12,0,5,0,4,u<.5?"0991":"0996");C(2,2,2,5,2,0,0,1);B(r(2,6),.4,.5,6,0)}
else if(c==8){S(i=>B(10,10,.5,0,0,i*4));for(i=-5;i<=5;i+=2)B(10,.25,11,0,i);if(u<.7)B(.5,10,11,-4)}
else if(c==9||c==28||c==14){
C(10,10,10,0,0,0,c==14?"09188999":c==9?u<.5?"081949637393":"09798494":v<.5?"0429698798":"0529697495")
}
else if([11,16,52,46].includes(c)){
g=c==46;d=c==16
if(g){
B(14,.8,10);S(i=>B(2,.8,10,i*7,.6,0))
W(4,-1.6,2.2)
}
else{
P(14,d?5:9,12,0,d?-1:1,0,d?10:4,d?"07198998":"0999")
if(d)P(r(7,10),r(3,5),11,-v,2,0,4,"0996")
W(4,-3,d?4:2,5)
}}
else if(c==13){B(r(4,9),9,10,-2);C(r(3,7),r(4,8),5,2,0,0,0,1);B(3,r(1,4),3,-2,5)}
else if(c==15||c==27){
if(c==15){C(10,9,10,0,0,0,"827648080949788491");C(r(7,10),.5,9,5,-4)}
else C(10,10,10,0,0,0,u<.5?"0328698793":"8257180949688792")
}
else if([17,20,43,50].includes(c)){
B(10,10,10)
if(c==20)B(9,3,9,0,4)
else B(1,1,3,5,-3)
}
else if(c==19)P(10,10,10,0,0,0,u<.2?4:16,"0999",1)
else if(c==22||c==31){
d=c==31
B(d?.6:r(1,6),10,10,d?-4:1,0,0,-u*(d?5:1))
B(d?10:6,.7,d?10:6,0,d?-5:-7)
if(!d)B(2,4,2,0,-5)
}
else if(c==23){H(0,-2,0,4,7,r(2,5),.7);S(i=>C(10,r(3,5),r(2,4),0,-3,4*i,"05297995",2))}
else if(c==24){
C(2,7,4,-4,-2);C(7,1.4,2,-1,3,0,0,1,0,3)
C(1.4,4,2,2,3)
C(2,2,10,-4,-3,0,0,2)
}
else if(c==26){
D(10,3,10,0,-4);D(10,3,8,0,-2);B(5,7,2,0,1);B(6,1,3,0,5)
}
else if(c==29){P(10,r(5,8),4,0,-2,0,4,"01498999");C(5,4,10,0,3)}
else if(c==30||c==34){
L();C(r(5,10),1,8,0,-4)
if(c==30)C(10,r(2,6),10,0,3,0,"0996")
else D(7,r(1,5),7,0,3)
}
else if(c==32&&u<.6)C(10,10,10,0,0,0,"04597999",1)
else if(c==33){B(10,r(4,10),10,0,3);B(3,8,3,0,-3)}
else if(c==36){
S(i=>C(4,4,3,3*i,-3,0,0,2))
B(6,4,6,-.5,-1);B(2,6,2,2,0,0,-2);B(1,1,14,1,3)
D(4,3,8,0,1);B(4,1,6,-3,1)
}
else if(c==39)C(10,10,10,0,0,0,"02177992")
else if(c==40||c==44){
d=c==40;B(14,3,7,0,3);B(3,r(5,8),10,-3,-1,0,1)
if(!d){B(5,4,7,-4,2);B(2,5,10,0,0)}
else B(4,1,2,-1,0)
}
else if(c==45){C(10,r(6,9),8,0,0,0,"087891",1);B(2,12,1,-4);B(2,1,12,-4)}
else if(c==51)P(10,10,10,0,0,0,u<.4?4:12,"092667798991")
else if(c==53){
P(12,4,10,0,-2,0,6,"0599");B(6,3,6,-1,1)
if(u<.4)B(.3,10,.3,0,5)
}
else{
B(10,10,10)
if(c==54||c==32)C(1,6,6,5,0,0,0,1)
else{n=c==12||c==25?2+(4*u|0):1;for(i=0;i<n;i++)B(1,1,4,5,8*((i+.5)/n-.5))}
}
let a=U.map((_,i)=>M.min(...V.map(v=>v[i]))),b=a.map((x,i)=>M.max(...V.map(v=>v[i]))-x)
return[V.map(v=>v.map((x,i)=>((x-a[i])/b[i]-.5)*U[i]/M.max(...U))),F]
}

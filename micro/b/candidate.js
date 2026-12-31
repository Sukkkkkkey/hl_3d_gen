function generate(c,s){
let v=[],f=[],r=Math.sin,q=Math.cos,h=c*8+(s&3)*2,b=i=>"mQ&^o9,7LFXoNYTtZ6]YOWeLq<Poj<95i3mpepok7MM4o;-A_6j|`gb`Ja7yE+PFSz^6ILTZHHF1MQF/,z8,'|uN(_)l)4/BRGb#Hu^ln?aW3Hg%MQN]S3IT-E6|*50-)?*L+Q,+HmQ.H8L5J1YtNTOnU)Dy[MHHbHbBfkbBW3RYR\\S7W?](Z;a#UdQ@dzM[LOCQh-;)O7F1Qq:(EMEMIDEL6kQ&u'4^Lx9.T9F0>m>pC:@[HzA\\=^MWs{p-5<nDO2d5F`jUG>OkMsF\\EW<LBgIYq)l*tKjz-^39-^.r8O2MRe9.hH(tcjd(hY),ly-S/;7^+v4;SfJ-6|-dp#-EkFQWENK[CjE#(%(X/<&B%;,[%=(Y%A'U$o(efIfAtNe=T?MOj3k-h10@c%VOJPTOGcKWHw<TBfI^&{-e%l(Z&N+S&xC2W2gcRZS0".charCodeAt(h+i)-35,d=90*b(0)+b(1),x=[0,1,2].map(i=>{let j=(i+2-(d/2500|0))%3;return(j==2?50:1+(j?d%50:(d/50|0)%50))*(1+.10*r(i*9+s*(i+2)))}),m=16*Math.max(...x)
for(let p of"+'C5C8'LC8OH$FC(%.;#D8:#~+++2~+(+$CX8#CXV#Cj;#~+++/~+++0~+1+#$++#/M/$/MW$~+B+#$O+#3&.#3&`#~+)+#+a+(a9C5~$++#4+$#4+j#4$+#48+#4L+#4j+#~+'+%+M+(;a;%~+++2~+4+#/%%E/%aEW%%EW%aE~+++#~(++#X<;5~+++%~4++(&$3$~+1+#2X+(/%%E/%aEW%%EW%aE~+++#~+B+#$O+#.&.#.&`#`&.#`&`#~+++5~+++#~*++#j`3#~;=+#C%C#+$;#~+'%E+'aECO.#CO`#Cj3#~%++%=`;5`X;%~+++#~+'+%;OC#~+(+%+X+(~+++(~3&+#+FC(~+$+%C2C%+X+(~+$+#$4+#~+++#jM35j/35~+O+#C'C#~+X+%C(C%~*++#j3`#~&(CEX(CE;;;$W<C#Lj+#1V;#:C3#~)++2a8C#aVC#j;C#~'++#OL+#~+++$~+X3#/(+#9L3#~+++2~+(+#2X+#~+++#~(N+#XVC58'3#9jC#~*++5j++9~+V+#.(3#`(3#$a+#ja+#~+'+#%O+#=M$#=Mj#~+*+#.j.%.j`%`j.%`j`%~+j+#.*.#.*`#`*.#`*`#~+++#~+)+(3a3(~+4+#3$3#~+'++;N;#CjC#~*++#j2;5".split("~")[c].match(/..../g)){
let a=i=>p.charCodeAt(i)-35,e=a(3),n=4+4*(e%4),l=v.length,P=e>>2&3,H=P==3?3:1
for(let i=0;i<(H+1)*n;i++){
let j=i/n|0,t=(2*i+1)*Math.PI/n,u=(P==3?[.72,1,.91,.65][j]:P==2-j?.69+.15*r(s):1)/q(Math.PI/n)
v.push(x.map((y,k)=>{let w=a(k),A=t=>t+t*(8-t)*(k==2?(t-4)*.025:.071)*r((5+k)*s+1),g=A(w/9|0),z=A(w%9);return(g+z-8+(z-g)*[q(t)*u,[-1,1,1,-.86][j],r(t)*u][(k+(e>>4))%3])*y/m}))
if(j<H){
let o=l+i,w=l+j*n+(i+1)%n
f.push([o,o+n,w],[w,o+n,w+n])
if(!j&&i&&i<n-1)f.push([l,o,w],[l+H*n,w+H*n,o+H*n])
}
}
}
return[v,f]
}
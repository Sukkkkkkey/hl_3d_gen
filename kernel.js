// Mini3D. One self-contained model, XYZ in [-.5,.5], Y up.
// The builder replaces the three tokens with printable six-bit strings.
const classes = '@NAMES@'.split(' ');
const atlas = '@GEOMETRY@'.split('|');
const density = '@MIXTURE@';
const unpack = s => [...s].map(x => '@ABC@'.indexOf(x));
const {cos,sin,sqrt,PI,log,exp,min,max,abs} = Math;
const seq = (n,f) => Array.from({length:n},(_,i)=>f(i));

// VE diffusion with an analytic diagonal Gaussian mixture posterior.
// The last coordinate is a continuous style variable; its sign switches lofts.
function diffuse(c,seed,steps=9) {
  let random = () => ((seed=Math.imul(1664525,seed)+1013904223>>>0)+.5)/4294967296;
  // Mix the integer seed so that adjacent IDs explore the whole distribution.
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

// Piecewise-affine, monotone coordinate maps. One reflected half-axis for Z.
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

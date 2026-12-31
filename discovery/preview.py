"""Orthographic previews of generated objects."""
from lab import Model,NAMES
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,sys,os
m=Model(Path(sys.argv[1]).read_text())
a=np.array([.55,.4,.76])
a/=np.linalg.norm(a)
u=np.cross([0,1,0],a)
u/=np.linalg.norm(u)
v=np.cross(u,a)
canvas=Image.new('RGB',(1650,990),'#fffcf7')
draw=ImageDraw.Draw(canvas)
for i,n in enumerate(NAMES):
    x,y=(i%11)*150,(i//11)*198
    V,F=m.geometry(f'generate({i},{sys.argv[2]})')
    w=V@np.stack([u,v,a]).T
    w[:,:2]=w[:,:2]*(130/np.ptp(w[:,:2],axis=0).max())+[x+75,y+95]
    P,Q,R=V[F].transpose(1,0,2)
    norm=np.cross(Q-P,R-P)
    norm/=np.linalg.norm(norm,axis=1,keepdims=True)
    shade=np.clip(.6+norm@[.1,.34,.19],.1,1)
    for f in np.argsort(w[F,2].mean(1)):
        if norm[f]@a<0:continue
        draw.polygon(list(map(tuple,w[F[f],:2])),fill=tuple((np.array([165,201,235])*shade[f]).astype(int)))
    draw.text((x+35,y+175),f'{i} {n}',fill='#102039')
canvas.save(Path(os.environ['T'])/'preview.png')

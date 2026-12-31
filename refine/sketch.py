"""Diagnostic projections of the mean feature, training split only."""
from base55 import *
from common import signature,surface
from PIL import Image,ImageDraw,ImageFont
import sys
a,y=dataset('train')
m=Model((HERE/'hl3.js').read_text())
sheet=Image.new("RGB",(1320,13*98),'#e7e8ea')
draw=ImageDraw.Draw(sheet)
for j,i in enumerate([0,2,3,5,7,9,10,11,13,14,15,16,18,19,21,22,23,24,27,28,29,30,31,33,34,36,37,38,40,41,42,44,45,47,48,51,52,53,54]):
    left=j//13*440
    top=j%13*98
    draw.text((left+4,top+3),NAMES[i],fill='#052532',font=ImageFont.load_default(15))
    for row in range(2):
        pts=a[y==i][:256] if not row else np.stack([surface(*m.geometry(f'generate({i},{s})'),2048,np.random.default_rng(2026)) for s in range(200,264)])
        dims=np.ptp(pts,axis=1)
        t=lambda x:' '.join(map(str,np.rint(x*100).astype(int)))
        draw.text((left+4,top+22+row*37),t(np.median(dims,0))+'\n'+t(np.median(pts.mean(1),0)),fill=['#115548','#993718'][row],font=ImageFont.load_default(12))
        for q,(u,v) in enumerate([(0,1),(2,1),(0,2)]):
            pts2=pts.reshape(-1,3)
            hist=np.histogram2d(pts2[:,v],pts2[:,u],bins=32,range=((-0.5,0.5),(-0.5,0.5)))[0][::-1]
            im=Image.fromarray((255*np.clip((hist*128/hist.sum())**.6,0,1)).astype('uint8'))
            im=im.resize((54,54))
            sheet.paste(im,(left+89+row*173+q*56,top+19))
sheet.save(Path(os.environ["T"])/'sketch.png')

"""Export and reopen OBJ before rendering via the browser's rasterizer."""
import os,json,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from common import Model
from shapes import NAMES


def check(text):
    v,f=[],[]
    for line in text.splitlines():
        kind,*coords=line.split()
        if kind=='v':
            v.append(list(map(float,coords)))
        elif kind=='f':
            f.append([int(i)-1 for i in coords])
        else:
            raise ValueError(line)
    v,f=np.array(v),np.array(f)
    assert v.shape[1]==f.shape[1]==3 and np.isfinite(v).all()
    assert f.min()==0 and f.max()==len(v)-1 and np.abs(v).max()<=.500001
    a,b,c=v[f].transpose(1,0,2)
    assert np.linalg.norm(np.cross(b-a,c-a),axis=1).min()>1e-10
    edges=[(i,j) for t in f for i,j in zip(t,np.roll(t,-1))]
    assert len(set(edges))==len(edges) and set(edges)=={(j,i) for i,j in edges}
    assert np.sum(a*np.cross(b,c))>0
    return [v.tolist(),f.tolist()]


def main(folder):
    folder.mkdir(parents=True,exist_ok=False)
    core=Model()
    core.ctx.eval(Path('paint.js').read_text())
    core.ctx.eval("""function raster(mesh,N,a,b){
        let bits,hex=Array.from({length:256},(_,k)=>k.toString(16).padStart(2,'0'));
        paint({createImageData(){return {data:new Uint8ClampedArray(N*N*4)}},
            putImageData(I){bits=I.data}},N,mesh,a,b);
        return Array.from(bits,v=>hex[v]).join('')
    }""")
    def draw(c,seed,angle,elev,n=320,step=9):
        path=folder/f'{NAMES[c].lower()}-{seed}-{step}.obj'
        text=core.ctx.eval(f'obj(generate({c},{seed},{step}))')
        if not path.exists():
            path.write_text(text)
        mesh=check(path.read_text())
        assert mesh==core.call(f'generate({c},{seed},{step})')
        buf=bytes.fromhex(core.ctx.eval(f'raster({json.dumps(mesh)},{n},{angle},{elev})'))
        assert np.frombuffer(buf,np.uint8)[3::4].sum()>n*n
        return Image.frombytes('RGBA',(n,n),buf).resize((n//2,n//2),Image.Resampling.LANCZOS)
    def page(idx, seeds, name):
        W,H=190*len(seeds),192*len(idx)
        sheet=Image.new('RGB',(W+48,H+88),'#f2f2ec')
        g=ImageDraw.Draw(sheet)
        ink='#193349'
        font=lambda n: ImageFont.load_default(n)
        g.text((31,21),'Mini3D',fill=ink,font=font(30))
        g.text((W+16,37),'SHAPENETPART    /    9 STEPS    /    SEED 398' if name=='grid' else 'SHAPENETPART    /    9 STEPS    /    SEEDS 398-402',fill=ink,font=font(13),anchor='rm')
        for i,row in enumerate(idx):
            for j,c in enumerate(row):
                seed=seeds[j]
                x,y=24+190*j,67+192*i
                pic=draw(c,seed,1.15 if c==6 else .64,.39 if c!=0 else .67)
                sheet.paste(pic,(x+15,y),pic)
                g.line((x+8,y+161,x+182,y+161),'#ced4d0')
                g.text((x+9,y+167),NAMES[c],fill=ink,font=font(15))
                g.text((x+181,y+168),str(seed),fill='#5d777d',font=font(13),anchor='ra')
        sheet.save(folder/(name+'.png'))
    page(np.arange(16).reshape(4,4),[398]*4,'grid')
    page([[c]*5 for c in (0,3,4,8,15)],list(range(398,403)),'series')
    # Keep the camera fixed over the nine denoising steps, then orbit the result.
    frames=[]
    for i in range(46):
        step=min(9,i)
        view=.64+2*np.pi*max(0,i-9)/36
        frame=Image.new('RGB',(776,346),'#f2f2ec')
        g=ImageDraw.Draw(frame)
        font=lambda size: ImageFont.load_default(size)
        ink='#193349'
        g.text((28,17),'Mini3D',fill=ink,font=font(29))
        g.text((147,28),f"{Path('mini3d.html').stat().st_size:,} B   /   ShapeNetPart",fill=ink,font=font(15))
        g.text((746,28),f'DDIM   {step:02d} / 09',anchor='ra',font=font(15),fill=ink)
        for j in range(9):
            g.rectangle((30+j*80,59,105+j*80,62),fill='#e34b24' if step>j else '#d3d9d5')
        for k,c in enumerate((0,4,8)):
            pic=draw(c,399,view,.55 if c==0 else .36,440,step)
            x=38+240*k
            frame.paste(pic,(x,72),pic)
            g.line((x,293,x+218,293),'#ced4d0')
            g.text((x,304),NAMES[c],fill=ink,font=font(16))
            g.text((x+216,306),'#399',anchor='ra',fill='#567078',font=font(13))
        frames.append(frame.quantize(96,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE))
    frames[0].save(folder/'steps.gif',save_all=True,append_images=frames[1:],loop=0,
                   duration=[500]+[240]*8+[650]+[70]*35+[850])
    for t in (0,9,19):
        frames[t].save(folder/f'key-{t}.png')
    print(len(list(folder.glob('*.obj'))),'OBJ checked',flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))

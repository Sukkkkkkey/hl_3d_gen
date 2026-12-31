from base55 import *
from preview import check
from PIL import Image,ImageDraw,ImageFont
import sys,time
from bundle import bundle,names
from rank import load
lock=load('freeze')
TOP=lock['winner']
TAGS=[k['mutant'] for k in lock['entries'].values()]
PICKS=[TOP[:-1]+'0',TOP,lock['incumbent']]
TAGS+=PICKS

def gallery(dst,extra=False):
    dst.mkdir(parents=True,exist_ok=False)
    print('pid',os.getpid())
    render=Model('const {sin,cos,max,min}=Math;'+Path('paint.js').read_text())
    render.ctx.eval("""function raster(mesh,N,a,b){
      let bits,hex=Array.from({length:256},(_,k)=>k.toString(16).padStart(2,'0'));
      paint({createImageData(){return {data:new Uint8ClampedArray(N*N*4)}},
          putImageData(I){bits=I.data}},N,mesh,a,b);
      return Array.from(bits,v=>hex[v]).join('')
    }""")
    models=[Model(bundle(v)) for v in TAGS]
    def pic(j,c,seed,n=144):
        text=models[j].ctx.eval(f'obj(generate({c},{seed}))')
        path=dst/f'{TAGS[j]}-{SYN[c]}-{seed}.obj'
        if not path.exists():path.write_text(text)
        for attempt in range(10):
            payload=path.read_text()
            if payload==text:break
            time.sleep(.25)
        assert text==payload,(path,len(text),len(payload))
        mesh=check(payload)
        assert mesh==models[j].call(f'generate({c},{seed})')
        a=1.16 if c in [5,6,8,12,13,17,19,20,21,22,23,25,26,31,32,35,38,42,43,47,48,50,54] else .65
        b=.64 if c in [0,3,4,10,20,46,49] else .33
        rgba=bytes.fromhex(render.ctx.eval(f'raster({json.dumps(mesh)},{n*2},{a},{b})'))
        im=Image.frombytes('RGBA',(2*n,2*n),rgba).resize((n,n),Image.Resampling.LANCZOS)
        assert im.getbbox()
        return im
    paper='#f2f2ec'
    ink='#18364b'
    gray='#526d78'
    rule='#c4cdce'
    accent='#d64928'
    font=lambda n:ImageFont.load_default(n)
    for j in ((0,2) if extra else (5,6)):
        sheet=Image.new('RGB',(1400,1320),paper)
        g=ImageDraw.Draw(sheet)
        tag=TAGS[j]
        g.text((36,24),f'Mini3D   /   {names[tag]}',font=font(34),fill=ink)
        g.text((1362,38),('CHALLENGER' if extra else 'WINNER' if j==5 else 'REFERENCE')+'     /     SHAPENETCORE     /     55 CLASSES     /     SEED 399',anchor='ra',font=font(16),fill=gray)
        for c,name in enumerate(NAMES):
            left,top=34+(c%8)*167,83+c//8*174
            im=pic(j,c,399)
            sheet.paste(im,(left+6,top),im)
            g.line((left,top+141,left+151,top+141),fill=rule)
            g.text((left,top+147),name,font=font(15),fill=ink)
            g.text((left+151,top+148),str(c).zfill(2),font=font(13),fill=gray,anchor='ra')
        g.text((left+168,top+80),'55',fill=accent,font=font(53))
        g.text((left+168,top+148),'Y UP    /    OBJ',fill=ink,font=font(12))
        sheet.save(dst/(tag+'.png' if extra else 'winner.png' if j==5 else 'reference.png'))
        print(tag,'gallery ready',flush=True)
    if extra:
        print(len(list(dst.glob('*.obj'))),'saved/reopened',flush=True)
        return
    def board(idx,labels,filename):
        sheet=Image.new('RGB',(1300,130+len(idx)*181),paper)
        g=ImageDraw.Draw(sheet)
        g.text((30,22),'Mini3D   /   Arena',font=font(31),fill=ink)
        g.text((1266,36),'SHAPENETCORE    /    SAME VIEW    /    SEED 399',anchor='ra',font=font(15),fill=gray)
        classes=[0,13,16,18,30,37,49]
        for k,c in enumerate(classes):
            left=137+k*162
            g.text((left+77,82),NAMES[c],font=font(17),anchor='ma',fill=ink)
        for z,j in enumerate(idx):
            top=114+z*181
            g.line((28,top,1270,top),fill=rule)
            g.text((30,top+64),names[TAGS[j]],font=font(22),fill=accent)
            g.text((30,top+99),labels[z],font=font(14),fill=gray)
            for k,c in enumerate(classes):
                im=pic(j,c,399,154)
                sheet.paste(im,(137+162*k,top+12),im)
        sheet.save(dst/filename)
    board([0,1,2,3],['Challenger']*3+['Reference'],'arena.png')
    board([4,5,6],['Original','Selected','Reference'],'before.png')
    print(len(list(dst.glob('*.obj'))),'saved/reopened',flush=True)
if __name__=='__main__':gallery(Path(sys.argv[1]),'--extra' in sys.argv)

"""Offline demos. The exact same frozen JS files go into the pages."""
from base55 import *
import base64,re,sys
D=Path(__file__).resolve().parent
from assembler import add_adapter,S,OUT,sha,save
def load(tag):return json.loads((OUT/(tag+'.json')).read_text())
def tags():return load('freeze')['pages']
paths={name:S/(name+'.js') for name in ['pool','mono','first','parts','tight','equal','guard','safe','joint','snap']}
paths.update({name:Path('arena')/(name+'.js') for name in ['a3','b2','c3']})
names={name:name.capitalize() for name in paths}
names.update(a3='A3',b2='B2',c3='C3')
def painter():
    raw=(HERE.parent/'paint.js').read_text()
    assert 'd=N*.72' in raw
    return raw.replace('d=N*.72','d=N*.45/max(...V.map(p=>Math.hypot(...p)))')
def bundle(name):return add_adapter(paths[name].read_text())
def page(name):
    script=bundle(name)
    assert len(script.encode())<10000
    src=(HERE.parent/'tiny.in.html').read_text()
    label=names[name]
    src=src.replace('<title>Mini3D','<title>Mini3D '+label).replace('ShapeNetPart',label+' &middot; ShapeNetCore')
    src=src.replace('>Mini3D</b>', '>Mini3D / 55</b>').replace('id=S onchange','id=S title=Class aria-label=Class onchange')
    src=src.replace('width:67px','width:62px').replace('padding:9px','padding:8px').replace('font:14px','font:13px')
    src=src.replace('title=Seed','title=Seed aria-label=Seed').replace('value=398','value=399')
    src=src.replace('T.value=9;','').replace(',+T.value','').replace("'Step '+T.value+'/9  /  '+","").replace("+'-'+T.value","")
    footer='55 classes'
    gz=len(gzip.compress(script.encode(),9,mtime=0))
    src=src[:src.index('<p>Noise')]+f"""<p><button id=spin onclick="turn()">Orbit</button>
<p id=R></p><small>Procedural JS &middot; {footer} &middot; {gz:,} B gzip with OBJ</small>
"""+src[src.index('<script>'):]
    src=src[:src.index('function play()')]+"""function turn(){
 if(timer){clearInterval(timer);timer=null;spin.textContent='Orbit'}
 else{timer=setInterval(()=>{a+=.025;draw()},40);spin.textContent='Stop'}
}
"""+src[src.index('classes.forEach'):]
    src=src.replace('C.onpointerdown=e=>C.setPointerCapture(e.pointerId)','C.onpointerdown=e=>{if(timer)turn();C.setPointerCapture(e.pointerId)}')
    src=src.replace('@KERNEL@',script).replace('@PAINT@',painter())
    start,js=src.split('<script>')
    code=js.split('</script>')[0]
    encoded=base64.b64encode(gzip.compress(code.encode(),9,mtime=0)).decode()
    src=start+"""<script>
(async()=>{
 try{
 let bytes=Uint8Array.from(atob('"""+encoded+"""'),c=>c.charCodeAt(0))
 let s=document.createElement('script')
 s.textContent=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text()
 document.body.append(s)
 }catch(e){R.textContent='Open with a current browser supporting gzip DecompressionStream.'}
})()
</script>
"""
    size=len(src.replace('@SIZE@','').encode())+4
    body=src.replace('@SIZE@',str(size)).encode()
    print(name,'bare',len(paths[name].read_bytes()),'gzip',len(gzip.compress(paths[name].read_bytes(),9,mtime=0)),'with OBJ',len(script.encode()),gz,'html',len(body),hashlib.sha256(body).hexdigest(),flush=True)
    assert len(body)==size<10000
    return body
if __name__=='__main__':
    for tag in sys.argv[1:] or tags():
        save(D/(tag+'.html'),page(tag).decode())

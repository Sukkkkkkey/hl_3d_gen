"""Standalone browser builds. The two JS kernels are also independently runnable."""
from base55 import HERE,write_js,strip
import gzip,base64,hashlib,re

def page(name):
    v2=name=='v2'
    script=(HERE/('v2.js' if v2 else 'hl3.js')).read_text()
    assert len(script.encode())<10000
    src=(HERE.parent/'tiny.in.html').read_text()
    src=src.replace('<title>Mini3D','<title>Mini3D '+name.upper()).replace('ShapeNetPart',('V2 &middot; DDIM' if v2 else 'V3 &middot; Rules'))
    src=src.replace('>Mini3D</b>', '>Mini3D / 55</b>').replace('id=S onchange','id=S title=Class onchange')
    src=src.replace('width:67px','width:62px').replace('padding:9px','padding:8px').replace('font:14px','font:13px')
    src=src.replace('title=Seed','title=Seed aria-label=Seed')
    src=src.replace('value=398','value=399')
    if v2:
        src=src.replace('<a onclick="play()">','<a title="Denoise" onclick="play()">')
        src=src.replace('<p id=R></p>','<p id=R></p><small>990 B prior &middot; 3,185 B geometry</small>')
    else:
        src=src.replace('T.value=9;','').replace(',+T.value','')
        src=src.replace("'Step '+T.value+'/9  /  '+","").replace("+'-'+T.value","")
        src=src[:src.index('<p>Noise')]+"""<p><button id=spin onclick="turn()">Orbit</button>
<p id=R></p><small>Procedural JS &middot; 0 B weight file &middot; 4,107 B gzip kernel</small>
"""+src[src.index('<script>'):]
        src=src[:src.index('function play()')]+"""function turn(){
 if(timer){clearInterval(timer);timer=null;spin.textContent='Orbit'}
 else{timer=setInterval(()=>{a+=.025;draw()},40);spin.textContent='Stop'}
}
"""+src[src.index('classes.forEach'):]
        src=src.replace('C.onpointerdown=e=>C.setPointerCapture(e.pointerId)','C.onpointerdown=e=>{if(timer)turn();C.setPointerCapture(e.pointerId)}')
        src=src.replace('4,107',format(len(gzip.compress(script.encode(),9,mtime=0)),','))
    src=src.replace('@KERNEL@',script).replace('@PAINT@',(HERE.parent/'paint.js').read_text())
    if not v2:
        start,js=src.split('<script>')
        code=js.split('</script>')[0]
        encoded=base64.b64encode(gzip.compress(code.encode(),9,mtime=0)).decode()
        # Inline original JS from our own compressed bytes, no network or storage access.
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
    print(name,'html',len(body),hashlib.sha256(body).hexdigest(),flush=True)
    assert len(body)==size<10000
    (HERE/f'{name}.html').write_bytes(body)
    return body

if __name__=='__main__':
    page('v2')
    page('v3')

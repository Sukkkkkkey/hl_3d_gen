"""Offline distribution. No compression or runtime imports needed by the HTML files."""
from mini import *
paths=sources
names={n:(n.upper() if len(n)==2 else n.capitalize()) for n in paths}
def tags():return showcase()
def painter():
    raw=(HERE.parent/'paint.js').read_text()
    assert 'd=N*.72' in raw
    return raw.replace('d=N*.72','d=N*.45/max(...V.map(p=>Math.hypot(...p)))')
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
<p id=R></p><small>Procedural JS &middot; {footer} &middot; {len(raw(name).encode())} B model</small>
"""+src[src.index('<script>'):]
    src=src[:src.index('function play()')]+"""function turn(){
 if(timer){clearInterval(timer);timer=null;spin.textContent='Orbit'}
 else{timer=setInterval(()=>{a+=.025;draw()},40);spin.textContent='Stop'}
}
"""+src[src.index('classes.forEach'):]
    src=src.replace('C.onpointerdown=e=>C.setPointerCapture(e.pointerId)','C.onpointerdown=e=>{if(timer)turn();C.setPointerCapture(e.pointerId)}')
    src=src.replace('seed=+Q.value|0','seed=Q.value>>>0')
    src=src.replace('@KERNEL@',script).replace('@PAINT@',painter())
    return finish(name,src)
def finish(tag,src):
    size=len(src.replace('@SIZE@','').encode())+4
    data=src.replace('@SIZE@',str(size)).encode()
    print(tag,len(data),hashlib.sha256(data).hexdigest(),flush=True)
    assert 1000<=len(data)==size<10000
    assert b'http:' not in data and b'https:' not in data
    return data
def trio(tag='trio'):
    items=[]
    for k,n in zip(levels,load('freeze')['overall'] if tag=='trio' else ['b1','b2','b4']):
        label=f"{names[n]} / {k} KB &middot; {len(raw(n).encode())} B"
        items.append("[(()=>{"+raw(n)+"\nreturn generate})(),'"+label+"']")
    html=(D/'trio.in.html').read_text().replace('@KERNEL@',add_adapter('')).replace('@PAINT@',painter()).replace('@GROUPS@',',\n'.join(items))
    return finish(tag,html)
if __name__=='__main__':
    for name in tags():save(D/(name+'.html'),page(name))
    save(D/'trio.html',trio())
    save(D/'series.html',trio('series'))

"""Offline inspection only. Contains 8 independent engines so does not enter the size ranking."""
from bundle import *
from genetics import save
from rank import load
import quickjs
from preview import check

def assemble(lock):
    groups=[]
    for tag,label in [('a','A'),('b','B'),('c','C'),('ref','Ref')]:
        items=[]
        for name in (tag+'0',lock['entries'][tag]['mutant']):
            js=paths[name].read_text()
            assert not re.search('</?script',js,re.I)
            score=lock['ranking'][name][1]
            items.append('['+str(name[-1])+','+str(len(bundle(name).encode()))+','+repr(score)+',(()=>{\n'+js+'\nreturn generate})()]')
        winner=lock['winner'][:-1]==tag
        groups.append('["'+label+'",'+str(winner).lower()+',['+','.join(items)+']]')
    obj='function obj('+Path('kernel.js').read_text().split('function obj(')[1]
    text=(D/'compare.in.html').read_text().replace('@PAINT@',Path('paint.js').read_text()).replace('@HEADER@',header()).replace('@OBJ@',obj).replace('@PROGRAMS@',',\n'.join(groups))
    return text

def verify(html):
    ctx=quickjs.Context()
    ctx.eval("""
      let items=[],fields={},pixels=0,cb;
      const Option=function(s){this.value=s},document={
        createElement(){return {innerHTML:'',child:{},append(){},querySelector(s){return this.child[s]??(this.child[s]={getContext(){return {
          createImageData(n){return {data:new Uint8ClampedArray(n*n*4)}},
          putImageData(img){if(img.data.some(v=>v>0))pixels++}
        }},setPointerCapture(){},hasPointerCapture(){return true}})}}},
        getElementById(id){return fields[id]??(fields[id]={append(){},selectedIndex:0,value:399,add(x){items.push(x)},stepUp(){this.value++}})}
      }
      function setInterval(f){cb=f;return 1}
      function clearInterval(){cb=null}
      function requestAnimationFrame(fn){fn();return 0}
    """)
    ctx.eval(html.split('<script>')[1].split('</script>')[0])
    assert ctx.eval('tiles.length===8&&items.length===55&&pixels===8')
    ctx.eval("$('sample').onclick();$('forward').onclick();$('orbit').onclick();cb();tiles[0].canvas.onpointerdown({pointerId:1});tiles[0].canvas.onpointermove({pointerId:1,movementX:4,movementY:5});$('reset').onclick()")
    assert ctx.eval("Q.value==400 && C.selectedIndex===19 && !timer && pixels===48")
    for j in range(8):
        obj=ctx.eval(f"decodeURIComponent(tiles[{j}].link.href.split(',')[1])")
        assert check(obj)==json.loads(ctx.eval(f"JSON.stringify(tiles[{j}].mesh)"))
    print('comparison checks ok',len(html.encode()),flush=True)

if __name__=='__main__':
    import sys
    if 'probe' in sys.argv:
        for t in 'abc':
            paths[t+'0']=paths['ref0']
            paths[t+'2']=paths['ref2']
        text=assemble(dict(entries={t:{'mutant':t+'2'} for t in ['a','b','c','ref']},winner='a2',ranking={k:[0,.15] for k in paths}))
    else:
        text=assemble(load('freeze'))
        save(D/'compare.html',text)
    verify(text)

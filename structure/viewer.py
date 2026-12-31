"""Inspection-only comparison. Its four complete generators are budgeted separately."""
from pages import *
import quickjs
from preview import check
def assemble(lock):
    groups=[]
    for i,name in enumerate(['b2','pool','parts',lock['winner']]):
        js=paths[name].read_text()
        assert not re.search('</?script',js,re.I)
        results=load('results')
        assert sha(js)==results['sha256'][name]
        score=results['macro'][name][0]
        item='['+str(i)+','+str(len(bundle(name).encode()))+','+repr(score)+',(()=>{\n'+js+'\nreturn generate})()]'
        groups.append('["'+names[name]+'",'+str(name==lock['winner']).lower()+',['+item+']]')
    obj='function obj('+Path('kernel.js').read_text().split('function obj(')[1]
    text=(D/'compare.in.html').read_text().replace('@PAINT@',painter()).replace('@HEADER@',header()).replace('@OBJ@',obj).replace('@PROGRAMS@',',\n'.join(groups))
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
    assert ctx.eval('tiles.length===4&&items.length===55&&pixels===4')
    ctx.eval("$('sample').onclick();$('forward').onclick();$('orbit').onclick();cb();tiles[0].canvas.onpointerdown({pointerId:1});tiles[0].canvas.onpointermove({pointerId:1,movementX:4,movementY:5});$('reset').onclick()")
    assert ctx.eval("Q.value==400 && C.selectedIndex===4 && !timer && pixels===24")
    for j in range(4):
        obj=ctx.eval(f"decodeURIComponent(tiles[{j}].link.href.split(',')[1])")
        assert check(obj)==json.loads(ctx.eval(f"JSON.stringify(tiles[{j}].mesh)"))
    print('comparison checks ok',len(html.encode()),flush=True)

if __name__=='__main__':
    html=assemble(load('freeze'))
    verify(html)
    save(S/'compare.html',html)

"""Comparison file with all competing engines, source and mesh downloads."""
from pages import *
import quickjs
def assemble(lock):
    results=load('results')
    groups=[]
    labels={'a':'Agent A','b':'Agent B','c':'Agent C','q':'长方体','r':'三圈截面','j':'混合布局','guard':'结构约束','parts':'自由变异'}
    for n in [*lock['test'],'guard','parts']:
        js=raw(n)
        assert not re.search('</?script',js,re.I) and sha(js)==results['sha256'][n]
        score=results['macro'][n][0]
        values=[int(n[1]) if len(n)==2 else 0,labels[n[0] if len(n)==2 else n],len(js.encode()),score]
        groups.append(names[n]+':'+json.dumps(values,ensure_ascii=False)[:-1]+',(()=>{\n'+js+'\nreturn generate})(),'+json.dumps(js)+']')
    obj='function obj('+Path('kernel.js').read_text().split('function obj(')[1]
    starts=json.dumps([names[n] for n in [*lock['overall'],'guard']])
    return (D/'compare.in.html').read_text().replace('@PAINT@',painter()).replace('@HEADER@',header()).replace('@OBJ@',obj).replace('@STARTS@',starts).replace('@PROGRAMS@',',\n'.join(groups))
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
    assert ctx.eval("Q.value==400 && C.selectedIndex===19 && !timer && pixels===24")
    for j in range(4):
        obj=ctx.eval(f"decodeURIComponent(tiles[{j}].link.href.split(',')[1])")
        assert check(obj)==json.loads(ctx.eval(f"JSON.stringify(tiles[{j}].mesh)"))
    for n in [*load('freeze')['test'],'guard','parts']:
        i={1:0,2:1,4:2}[int(n[-1])] if len(n)==2 else 3
        expr=f"tiles[{i}]"
        ctx.eval(f"{expr}.selector.value='{names[n]}';{expr}.selector.onchange()")
        obj=ctx.eval(f"decodeURIComponent({expr}.link.href.split(',')[1])")
        assert check(obj)==Model(raw(n)).call("generate(19,400)")
        assert ctx.eval(f"programs.{names[n]}[5]")==raw(n)
    print('comparison checks ok',len(html.encode()),flush=True)

if __name__=='__main__':
    html=assemble(load('freeze'))
    verify(html)
    save(D/'compare.html',html)

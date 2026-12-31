"""Run JS, DOM doubles, source reproducibility, OBJ roundtrip and validation."""
from bundle import *
from common import Model
from preview import check
import quickjs,unittest
TAGS=tags()
class TestArena(unittest.TestCase):
    def test_sources(self):
        from genetics import emit,source,sha
        for tag in TAGS:
            src=paths[tag].read_text()
            self.assertEqual(sha(src),load('freeze')['sha256'][tag])
            self.assertEqual(src,emit(source(tag[:-1]),np.asarray(load(tag[:-1]+'-search')['models'][tag]['instructions'])))
    def test_page(self):
        for ver in TAGS:
            m=Model(paths[ver].read_text())
            html=(D/(ver+'.html')).read_text()
            self.assertEqual(html.encode(),page(ver))
            self.assertIn(f'{len(html.encode())} B',html)
            self.assertNotIn('https:',html)
            boot=html.split('<script>')[1].split('</script>')[0]
            quickjs.Context().eval('function bootstrap(){'+boot+'}')
            js=gzip.decompress(base64.b64decode(re.search(r"atob\('([^']+)'",boot)[1])).decode()
            self.assertIn(paths[ver].read_text(),js)
            ctx=quickjs.Context()
            ctx.eval("""
              let pixels,cb,items=[],Option=function(s){this.value=s},S={selectedIndex:0,
                add(o){items.push(o.value)},get value(){return items[this.selectedIndex]}},
                R={},L={},spin={},Q={value:399,stepUp(){this.value++}},
                C={getContext(){return {createImageData(n){return {data:new Uint8ClampedArray(n*n*4)}},
                putImageData(img){pixels=img.data}}},hasPointerCapture(){return true},setPointerCapture(){}}
              function clearInterval(){cb=null}
              function setInterval(f){cb=f;return 1}
            """)
            ctx.eval(js)
            self.assertEqual(ctx.eval('items.length'),55)
            ctx.eval(re.search(r'<button onclick="([^"]+)"',html)[1])
            self.assertIn('Airplane-400',ctx.eval('L.download'))
            ctx.eval('S.selectedIndex=54;run()')
            self.assertTrue(ctx.eval('pixels.some(v=>v>0)'))
            self.assertIn('faces',ctx.eval('R.textContent'))
            ctx.eval('turn();cb();C.onpointerdown({pointerId:2});C.onpointermove({pointerId:2,movementX:10,movementY:10});C.ondblclick()')
            self.assertEqual(ctx.eval('spin.textContent'),'Orbit')
            self.assertEqual(check(ctx.eval("decodeURIComponent(L.href.split(',')[1])")),m.call('generate(54,400)'))
    def test_meshes(self):
        for tag in TAGS:
            m=Model(bundle(tag))
            for i in range(55):
                for s in (0,398,399,1200,2200,3200):
                    with self.subTest(tag=tag,i=i,s=s):
                        self.assertEqual(check(m.ctx.eval(f'obj(generate({i},{s}))')),m.call(f'generate({i},{s})'))
if __name__=='__main__':unittest.main()

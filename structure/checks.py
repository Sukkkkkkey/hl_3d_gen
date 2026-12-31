"""Run JS, DOM doubles, source reproducibility, OBJ roundtrip and validation."""
from pages import *
from common import Model
from preview import check
import quickjs,unittest
TAGS=tags()+(['snap'] if (OUT/'snap.json').exists() else [])
class TestStructure(unittest.TestCase):
    def test_sources(self):
        from freeze import decide
        from mix import scores,library,layout,template
        lock=load('freeze')
        self.assertEqual(lock,decide())
        rows=scores()
        for tag in lock['sha256']:
            src=paths[tag].read_text()
            self.assertEqual(sha(src),lock['sha256'][tag])
            choices=load(tag)['choices']
            self.assertEqual(len(choices),55)
            code='|'.join('.'.join(layout(row['items'][j]['parts']) for j in ids) for row,ids in zip(rows,choices))
            expected=template(library()['profiles'],code)
            if tag=='joint':expected=expected.replace('L[u*L.length|0]','L[((s&7)+u)*L.length/8|0]')
            self.assertEqual(src,expected)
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

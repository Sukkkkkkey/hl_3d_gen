from pages import *
import quickjs,unittest
TAGS=tags()
class Tests(unittest.TestCase):
    def test_trio(self):
        self.check_trio('trio',load('freeze')['overall'])
        self.check_trio('series',['b1','b2','b4'])
    def check_trio(self,tag,models):
        html=(D/(tag+'.html')).read_text()
        self.assertEqual(trio(tag),html.encode())
        ctx=quickjs.Context()
        ctx.eval("""
        let items=[],pixels=0,Option=function(s){this.value=s},S={selectedIndex:0,
            add(o){items.push(o.value)},get value(){return items[this.selectedIndex]}},
            Q={value:399,stepUp(){this.value++}},cards=[],G={append(x){cards.push(x)}},
            document={createElement(){return {children:[{
               getContext(){return {createImageData(n){return {data:new Uint8ClampedArray(n*n*4)}},
                 putImageData(img){if(img.data.some(v=>v>0))pixels++}}},
               hasPointerCapture(){return true},setPointerCapture(){}},{}]}}}
        """)
        ctx.eval(html.split('<script>')[1].split('</script>')[0])
        self.assertEqual(ctx.eval('pixels'),3)
        self.assertEqual(ctx.eval('items.length'),55)
        self.assertEqual(ctx.eval('S.value'),'Chair')
        ctx.eval("Q.stepUp();S.selectedIndex=49;run();let c=cards[0].children[0];c.onpointerdown({pointerId:1});c.onpointermove({pointerId:1,movementX:4,movementY:3});c.ondblclick()")
        self.assertEqual(ctx.eval('pixels'),12)
        for i,n in enumerate(models):
            text=ctx.eval(f"decodeURIComponent(cards[{i}].children[1].href.split(',')[1])")
            self.assertEqual(check(text),Model(raw(n)).call('generate(49,400)'))
            self.assertIn(raw(n),html)
    def test_page(self):
        for ver in TAGS:
            m=Model(raw(ver))
            html=(D/(ver+'.html')).read_text()
            self.assertEqual(html.encode(),page(ver))
            self.assertIn(f'{len(html.encode())} B',html)
            js=html.split('<script>')[1].split('</script>')[0]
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
if __name__=='__main__':unittest.main()

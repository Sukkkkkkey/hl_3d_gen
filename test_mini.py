import json,re,unittest,hashlib,sys
from pathlib import Path
import numpy as np
import quickjs
from preview import check
from common import Model,surface
from build import bundle


class TestModel(unittest.TestCase):
    def test_artifact(self):
        js=Path('mini3d.js').read_text()
        model=Model(js)
        self.assertEqual(bundle(model.ctx.eval('density')),js)
        html=Path('mini3d.html').read_bytes()
        self.assertIn(js.encode(),html)
        self.assertLess(len(html),10000)
        self.assertIn(f'{len(html)} B'.encode(),html)
        self.assertNotIn(b'http',html)
        self.assertEqual(len(model.call('classes')),16)

    def test_geometry(self):
        m=Model()
        for c in range(16):
            for seed in (398,399,401):
                text=m.ctx.eval(f'obj(generate({c},{seed}))')
                self.assertEqual(check(text),m.call(f'generate({c},{seed},9)'))
                self.assertNotEqual(text,m.ctx.eval(f'obj(generate({c},{seed+1}))'))
            for s in [-1,1]:
                check(m.ctx.eval(f'obj(mesh({c},Array(10).fill(0).concat({s})))'))
        for invalid in ['-1','16','1.5','0,NaN','0,1,10','0,1,-1']:
            with self.assertRaises(quickjs.JSException):
                m.ctx.eval('generate('+invalid+')')

    def test_posterior(self):
        m=Model()
        q=np.asarray(m.call('unpack(density)')).reshape(16,8,23)
        for c,k in enumerate(q):
            x=np.asarray(m.call(f'diffuse({c},398,0)'))
            for i in range(9):
                noise=64./4**i
                means=(k[:,1:12]-32)/12
                h=((k[:,12:]+1)/64)**2+noise
                l=-k[:,0]/8-.5*(np.log(h)+(x-means)**2/h).sum(1)
                w=np.exp(l-l.max())
                pred=means+(x-means)*(h-noise)/h
                clean=np.average(pred,axis=0,weights=w)
                x=clean if i==8 else (x+clean)/2
                np.testing.assert_allclose(x,m.call(f'diffuse({c},398,{i+1})'),atol=1e-10)

    def test_embedded_script(self):
        # DOM/canvas test doubles. Exercises the full inline JS, not a browser.
        html=Path('mini3d.html').read_text()
        ctx=quickjs.Context()
        ctx.eval("""
        let pixels,cb,items=[],Option=function(s){this.value=s},S={selectedIndex:0,
          add(o){items.push(o.value)},get value(){return items[this.selectedIndex]}},
          R={},L={},Q={value:398,stepUp(){this.value++}},T={value:9,stepUp(){this.value++}},
          C={getContext(){return {createImageData(n){return {data:new Uint8ClampedArray(n*n*4)}},
            putImageData(img){pixels=img.data}}},hasPointerCapture(){return true}};
        function clearInterval(){cb=null}
        function setInterval(f){cb=f}
        """)
        ctx.eval(html.split('<script>')[1].split('</script>')[0])
        self.assertEqual(ctx.eval('items.length'),16)
        self.assertEqual(ctx.eval('L.download'),'Airplane-398-9.obj')
        self.assertTrue(ctx.eval('pixels.some(v=>v>0)'))
        ctx.eval(re.search(r'<button onclick="([^"]+)"',html).group(1))
        self.assertEqual(ctx.eval('L.download'),'Airplane-399-9.obj')
        self.assertTrue(ctx.eval('let old=pixels; C.onpointermove({movementX:44,movementY:30}); pixels.some((v,i)=>v!=old[i])'))
        ctx.eval('S.selectedIndex=8;play()')
        for i in range(10):
            if i: ctx.eval('cb()')
            self.assertEqual(ctx.eval('L.download'),f'Lamp-399-{i}.obj')
            self.assertTrue(ctx.eval('pixels.some(v=>v>0)'))
        self.assertTrue(ctx.eval('cb===null'))
        self.assertEqual(check(ctx.eval("decodeURIComponent(L.href.split(',')[1])")),
                         json.loads(ctx.eval("JSON.stringify(generate(8,399,9))")))


def verify_dataset(folder):
    m=Model()
    manifest=json.loads((folder/'manifest.json').read_text())
    assert manifest['model']==hashlib.sha256(Path('mini3d.js').read_bytes()).hexdigest()
    names=m.call('classes')
    assert [r['name'] for r in manifest['classes']]==names
    count=0
    for c,item in enumerate(manifest['classes']):
        with np.load(folder/item['shard'],allow_pickle=False) as shard:
            x,y,s=(shard[k] for k in ('data','label','seed'))
            assert x.shape==(item['count'],manifest['npoints'],3)
            assert np.all(y==c) and np.isfinite(x).all() and abs(x).max()<=.500001
            assert np.array_equal(s,np.arange(manifest['seeds'][0],manifest['seeds'][1]+1))
            v,f=m.geometry(f'generate({c},{s[0]})')
            ref=surface(v,f,len(x[0]),np.random.default_rng([c,int(s[0]),398])).astype('f')
            assert np.array_equal(ref,x[0])
            if manifest['obj']:
                for seed in s:
                    check((folder/f'{names[c].lower()}-{seed}.obj').read_text())
            count+=len(x)
    print('reopened and checked',len(names),'shards and',count,'point clouds')


if __name__=='__main__':
    if len(sys.argv)==2:
        verify_dataset(Path(sys.argv[1]))
    else:
        unittest.main()

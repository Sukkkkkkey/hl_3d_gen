"""Artifact and data checks. Run from the repository root with full55 on PYTHONPATH."""
from base55 import *
import base64,gzip,re,unittest,quickjs
from preview import check
from compile3 import make_v3
from synthetic import model,counts
from common import Model

class TestFull(unittest.TestCase):
    def test_source(self):
        w=model('v2')[0].ctx.eval('density')
        self.assertEqual(len(w.encode()),990)
        self.assertEqual(make_v2(w),(HERE/'v2.js').read_text())
        for j in range(4):
            js=make_v3((HERE/f'rules{j}.js').read_text())
            self.assertEqual(js,(HERE/f'hl{j}.js').read_text())
            self.assertFalse(any(s in js for s in ['density','diffuse(','atlas=','@W@','eval(']))
        self.assertEqual(len(geometry()),3185)

    def test_ids(self):
        info=json.loads((ROOT/'ids.json').read_text())
        self.assertEqual(info['synsets'],SYN)
        a=[s.split('/')[1] for s in info['ids']]
        f=np.load(ROOT/'split.npy')
        self.assertEqual([len(a),len(set(a))],[52472,51209])
        parts=[set(np.asarray(a)[t]) for t in [f<8,f==8,f==9]]
        self.assertEqual(sum(map(len,parts)),len(set(a)))
        for s in ['train','dev','test']:
            x,y=dataset(s)
            self.assertTrue(np.isfinite(x).all() and np.ptp(x,axis=1).min()>0 and len(set(y))==55)

    def test_posterior(self):
        m=model('v2')[0]
        q=np.asarray(m.call('unpack(density)')).reshape(55,18)
        for c,row in enumerate(q):
            means=[]
            for t in [row[:7],row[7:14]]:
                k=sum(int(byte)<<(6*j) for j,byte in enumerate(t))
                means.append([.32*(((k>>(4*i))&15)-7) for i in range(10)]+[1.75 if (k>>40)&1 else -1.75])
            mu=np.array(means)
            prob=np.array([row[17]/64,1-row[17]/64])
            sd=np.r_[np.repeat(row[14:17],[4,4,2])/40,.12]
            x=np.array(m.call(f'diffuse({c},399,0)'))
            for t in range(9):
                s=64/4**t
                ll=np.log(prob)-.5*((x-mu)**2/(s+sd**2)).sum(1)
                pred=np.average(mu+(x-mu)*sd**2/(sd**2+s),axis=0,weights=np.exp(ll-ll.max()))
                x=pred if t==8 else .5*(x+pred)
                np.testing.assert_allclose(m.call(f'diffuse({c},399,{t+1})'),x,atol=1e-9)

    def test_page(self):
        for ver in ['v2','v3']:
            m,_=model(ver)
            html=(HERE/(ver+'.html')).read_text()
            self.assertLess(len(html.encode()),10000)
            self.assertIn(f'{len(html.encode())} B',html)
            self.assertNotIn('https:',html)
            js=html.split('<script>')[1].split('</script>')[0]
            if ver=='v3':
                quickjs.Context().eval('function bootstrap(){'+js+'}')
                js=gzip.decompress(base64.b64decode(re.search(r"atob\('([^']+)'",js)[1])).decode()
            self.assertIn((HERE/('v2.js' if ver=='v2' else 'hl3.js')).read_text(),js)
            ctx=quickjs.Context()
            # DOM doubles. Gzip round trip above is independent of browser stream APIs.
            ctx.eval("""
              let pixels,cb,items=[],Option=function(s){this.value=s},S={selectedIndex:0,
                add(o){items.push(o.value)},get value(){return items[this.selectedIndex]}},
                R={},L={},spin={},Q={value:399,stepUp(){this.value++}},T={value:9,stepUp(){this.value++}},
                C={getContext(){return {createImageData(n){return {data:new Uint8ClampedArray(n*n*4)}},
                putImageData(img){pixels=img.data}}},hasPointerCapture(){return true}}
              function clearInterval(){cb=null}
              function setInterval(f){cb=f;return 1}
            """)
            ctx.eval(js)
            self.assertEqual(ctx.eval('items.length'),55)
            ctx.eval(re.search(r'<button onclick="([^"]+)"',html)[1])
            self.assertIn('Airplane-400',ctx.eval('L.download'))
            ctx.eval('S.selectedIndex=54;run()')
            self.assertTrue(ctx.eval('pixels.some(v=>v>0)'))
            if ver=='v2':
                ctx.eval('play(); for(let i=0;i<9;i++)cb()')
            else:
                ctx.eval('turn();cb();turn()')
            self.assertEqual(check(ctx.eval("decodeURIComponent(L.href.split(',')[1])")),m.call('generate(54,400)'))

    def test_meshes(self):
        for v in ('v2','v3'):
            m,_=model(v)
            for i in range(55):
                for s in (398,399,1200):
                    self.assertEqual(check(m.ctx.eval(f'obj(generate({i},{s}))')),m.call(f'generate({i},{s})'))

if __name__=='__main__':
    unittest.main()

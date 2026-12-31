"""Secondary readout at the frozen test seeds. Symmetric squared Chamfer at 512 points."""
from base55 import *
from synthetic import model
from common import surface
import torch

def measure(ref,gen,device):
    a=torch.from_numpy(ref).to(device=device,dtype=torch.float32)
    b=torch.from_numpy(gen).to(device=device,dtype=torch.float32)
    d=torch.empty((len(a),len(b)),device=device)
    with torch.no_grad():
        for i in range(0,len(a),4):
            sub=a[i:i+4]
            pairs=torch.cdist(sub[:,None],b[None],p=2)
            d[i:i+4]=(pairs.amin(-1).square().mean(-1)+pairs.amin(-2).square().mean(-1))/2
    return [d.amin(1).mean().item(),d.amin(0).mean().item()]

if __name__=='__main__':
    device='cuda' if torch.cuda.is_available() else 'cpu'
    print(os.getpid(),device,torch.__version__,flush=True)
    torch.backends.cuda.matmul.allow_tf32=False
    out=Path(os.environ['VOUT'])
    original=json.loads((out/'test01.json').read_text())
    a,y=dataset('test')
    js={}
    for kind in ('v2','v3'):
        engine,sha=model(kind)
        assert sha==original['sha256']['v2' if kind=='v2' else 'hl3']
        js[kind]=engine
    rows={}
    for i,name in enumerate(NAMES):
        row={}
        for ver,m in js.items():
            pts=np.stack([surface(*m.geometry(f'generate({i},{s})'),2048,np.random.default_rng(2026))[:512]
                          for s in range(1200,1264)])
            row[ver]=measure(a[y==i,:512].copy(),pts,device)
        rows[name]=row
        print(i,name,row,flush=True)
    macro={v:np.asarray([r[v] for r in rows.values()]).mean(0).tolist() for v in js}
    print('macro',macro,'peak bytes',torch.cuda.max_memory_allocated())
    with (out/'chamfer.json').open('x') as f:json.dump(dict(by_class=rows,macro=macro),f,indent=2)

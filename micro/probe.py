"""Out-of-objective checks. Replace each output with its own bounding box, then re-evaluate."""
from mini import *
from common import signature,surface
from evaluate import distance,k
from evolve import torch,dist,kernel,tensor
def train():
    x,y=dataset('train')
    ids=[]
    for c in range(55):
        a=np.flatnonzero(y==c)
        ids.extend(np.random.default_rng([398,c]).choice(a,min(len(a),192),replace=False))
    x=tensor(signature(x[ids]).astype('f'))
    w=np.eye(55,dtype='f')[y[ids]]
    W=tensor(w/w.sum(0))
    b=torch.cat([kernel(dist(z,x))@W for z in x.split(384)])
    norms=(W*b).sum(0)
    def predict(q):
        return torch.cat([(2*kernel(dist(z,x))@W-norms).argmax(1) for z in tensor(q.astype('f')).split(512)]).cpu().numpy()
    print('train refs',len(ids),flush=True)
    return predict
def compare(x,t):
    d=distance(x,t)
    return [float(k(distance(x,x)).mean()+k(distance(t,t)).mean()-2*k(d).mean()),float(d.min(0).mean()),float(d.min(1).mean())]
def run():
    predict=train()
    test,y=dataset('test')
    targets=signature(test)
    del test
    gt=predict(targets)
    result={'real':[float((gt[y==i]==i).mean()) for i in range(55)],'by_class':{},'macro':{}}
    print('real macro top1',np.mean(result['real']),flush=True)
    corners=np.array([[i>>a&1 for a in range(3)] for i in range(8)])-.5
    faces=Model(raw('q1')).geometry('generate(0,399)')[1]
    lock=load('freeze')
    for n in dict.fromkeys(sys.argv[1:] or [*showcase(),'r2','r4','guard']):
        model=Model(raw(n))
        original=load(n+'-test') if n!='guard' else json.loads((O.parent/'struct31/guard-test.json').read_text())
        assert original['sha256'][n]==sha(raw(n))
        rows=[]
        for c,name in enumerate(NAMES):
            seeds=[]
            for seed in (1200,2200,3200):
                meshes=[model.geometry(f'generate({c},{s})') for s in range(seed,seed+64)]
                pts=[];flat=[]
                for v,f in meshes:
                    pts.append(surface(v,f,2048,np.random.default_rng(2026)))
                    flat.append(surface(corners*np.ptp(v,axis=0)+(v.max(0)+v.min(0))/2,faces,2048,np.random.default_rng(2026)))
                a,b=signature(np.stack(pts)),signature(np.stack(flat))
                orig=compare(a,targets[y==c]);box=compare(b,targets[y==c])
                np.testing.assert_allclose(orig,original['by_class'][str(seed)][name][n][:3],atol=1e-7)
                pred=predict(np.vstack([a,b])).reshape(2,-1)
                seeds.append([*orig,*box,*(pred==c).mean(1)])
            rows.append(np.mean(seeds,axis=0).tolist())
        result['by_class'][n]=rows
        result['macro'][n]=np.mean(rows,axis=0).tolist()
        print(stamp(),n,np.round(result['macro'][n],6),flush=True)
    result['columns']=['mmd','r2g','g2r','box_mmd','box_r2g','box_g2r','acc','box_acc']
    log('probe'+('-'+'-'.join(sys.argv[1:]) if sys.argv[1:] else ''),result)
if __name__=='__main__':
    print(stamp(),flush=True)
    run()

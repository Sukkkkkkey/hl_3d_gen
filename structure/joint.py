"""Learn correspondence between size clusters and layouts by reordering existing programs."""
from guard import *
from search import Judge,signature,data,torch,kernel,dist
from itertools import permutations
if __name__=='__main__':
    print(os.getpid(),time.strftime('%F %T'))
    lib=library()
    rows=guard(scores())
    info=load('guard')
    a,y=data('train')
    layouts=[]
    ranks=[];diff=0
    guards=[load(name)['choices'] for name in ['guard','safe']]
    for c,choices in enumerate(info['choices']):
        ids=np.flatnonzero(y==c)
        subset=np.random.default_rng([398,c]).choice(ids,min(192,len(ids)),replace=False)
        j=Judge(lib,c,signature(a[subset]),ns=80)
        for guard_ids in guards:
            assert not np.any(np.asarray(rows[c]['pen'])[guard_ids[c]]>1),c
        selected=[rows[c]['items'][i] for i in choices]
        assert j.plus(selected,lib)==selected
        G=torch.cat(j.gen)
        order=np.asarray(list(permutations(range(len(choices)))))
        u=np.array(j.js.call('['+','.join(f'scale({c},{s})[2]' for s in j.seeds)+']'))
        slot=(((j.seeds&7)+u)*len(choices)/8).astype(int)
        assert len(np.unique(slot))==len(choices)
        A=G[torch.as_tensor(order[:,slot],device='cuda'),torch.arange(len(slot),device='cuda')]
        d=dist(A,j.target[None].expand(len(A),-1,-1))
        loss=kernel(dist(A,A)).mean((1,2))+j.self_score-2*kernel(d).mean((1,2))+.15*d.amin(1).mean(1)+.55*d.amin(2).mean(1)
        best=order[int(loss.argmin())]
        ranks.append([len(order),float(loss[0]),float(loss.min())])
        diff+=int(not np.array_equal(order[0],best))
        info['choices'][c]=[choices[i] for i in best]
        layouts.append('.'.join(selected[i]['code'] for i in best))
    src=template(lib['profiles'],'|'.join(layouts)).replace('L[u*L.length|0]','L[((s&7)+u)*L.length/8|0]')
    assert '((s&7)+u)' in src
    size,gz=bytes_of(src)
    info['guard_train']=info.pop('train')
    info.update(js=size,gz=gz,sha256=sha(src),orders=ranks,reordered=diff,cap=9999)
    print(size,gz,diff,np.asarray(ranks).sum(0),time.strftime('%F %T'))
    save(S/'joint.js',src)
    save(OUT/'joint.json',json.dumps(info,indent=2))

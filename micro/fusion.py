"""Mine reusable cuboid assemblies from all three independent entries, then learn a program dictionary."""
from rings import *
from collections import Counter
def extract():
    d={}
    for name in ('a1','b1','c1'):
        model=Model(raw(name))
        for i in range(55):
            v,f=model.geometry(f'generate({i},399)')
            v=v.reshape(-1,8,3)
            a=np.rint((v.min(1)/np.ptp(v,axis=(0,1))+.5)*8).astype(int).clip(0,7)
            b=np.rint((v.max(1)/np.ptp(v,axis=(0,1))+.5)*8).astype(int).clip(1,8)
            b=np.maximum(a+1,b)
            code=''.join(sorted(set(''.join(chr(35+9*l+u) for l,u in zip(x,y)) for x,y in zip(a,b))))
            d.setdefault(code,[]).append([name,i])
    return d
def pack(codes,patterns,n):
    return (D/'fusion.in.js').read_text().strip().replace('@N@',str(n)).replace('@S@',str(n*3)).replace('@PARTS@',json.dumps('~'.join(patterns))[1:-1]).replace('@CODE@',codes)
def solids(patterns):
    faces=Model(raw('q1')).geometry('generate(0,399)')[1]
    corners=np.array([[j>>k&1 for k in range(3)] for j in range(8)])
    m=max(map(len,patterns))//3
    vs=[];fs=[]
    for row in patterns:
        x=np.array([ord(a)-35 for a in row]).reshape(-1,3)
        v=(np.where(corners,x[:,None]%9,x[:,None]//9)-4)/8
        assert np.all(v.max((0,1))==.5) and np.all(v.min((0,1))==-.5)
        vs.append(np.pad(v.reshape(-1,3),((0,(m-len(x))*8),(0,0))))
        fs.append(np.pad((faces+np.arange(len(x))[:,None,None]*8).reshape(-1,3),((0,(m-len(x))*12),(0,0))))
    return tensor(np.array(vs)),tensor(np.array(fs))
def sample(v,f,x,y,c,Num):
    ids=np.flatnonzero(y==c)
    ref=np.random.default_rng([398,c]).choice(ids,min(len(ids),192),replace=False)
    items,_=initialize(-np.log(np.ptp(x[ids],axis=1).clip(.01,1)),c)
    items=list(product(dict.fromkeys(a for a,h in items),range(len(v))))
    g=features(v,f,items,2.15e11/6e9,num=Num)
    return items,g,tensor(signature(x[ref]).astype('f'))
if __name__=='__main__':
    print(stamp(),flush=True)
    bank=extract(); pats=list(bank)
    print('unique templates',len(pats),flush=True)
    V,F=solids(pats)
    x,y=dataset('train')
    use=Counter()
    for c in range(55):
        items,g,real=sample(V,F,x,y,c,3)
        sel=pick(g,real,[6])[0]
        use.update(items[i][1] for i in sel)
    priority=sorted(range(len(pats)),key=lambda j:-(use[j]+.2*len(bank[pats[j]]))/(1+len(pats[j]))**.54)
    lengths=(2,6,18)
    dicts=[]
    for k,n in zip(levels,lengths):
        keys=[]
        for j in priority:
            if len(keys)<57 and len(pack('x'*165*n,[pats[h] for h in keys+[j]],n))<=k*1000:keys.append(j)
        dicts.append(keys)
        print(k,len(keys),[use[j] for j in keys],flush=True)
    chosen=list(dict.fromkeys(j for keys in dicts for j in keys))
    V,F=solids([pats[j] for j in chosen])
    programs=['']*3
    for c in range(55):
        items,g,real=sample(V,F,x,y,c,6)
        for l,(n,keys) in enumerate(zip(lengths,dicts)):
            ids=[i for i,(a,h) in enumerate(items) if chosen[h] in keys]
            sel=pick(g[ids],real,[n])[0]
            for i in sel:
                a,h=items[ids[i]]
                programs[l]+=word(a,keys.index(chosen[h]))
    models={}
    for k,n,keys,code in zip(levels,lengths,dicts,programs):
        name=f'j{k}'
        patterns=[pats[i] for i in keys]
        body=pack(code,patterns,n)
        assert len(body.encode())<=k*1000
        save(D/(name+'.js'),body)
        models[name]=dict(patterns=patterns,classes=code,profile_count=len(set(code[2::3])),bytes=len(body.encode()))
        print(name,len(body.encode()),len(keys),len(set(code[2::3])),flush=True)
    log('fusion',dict(bank=bank,models=models))
    print(stamp(),torch.cuda.max_memory_allocated(),flush=True)

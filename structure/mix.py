"""Equal-weight layout mixtures with a whole-program knapsack across 55 classes."""
from assembler import *
import sys
def scores():
    return json.loads(gzip.decompress((OUT/'search.json.gz').read_bytes()))
def frontier(row,gen,weight=.55,only=None):
    items=row['items']
    ids=np.array([i for i,x in enumerate(items) if x['generation']<=gen and (not only or x['tag']==only)])
    if len(ids)==0:return frontier(row,gen,weight)
    K=np.array(row['K'])
    single=-2*np.array(row['cross'])+weight*np.array(row['prec'])+np.array(row['pen'])+.15*np.mean(row['rec'],axis=1)
    sizes=np.array([len(z['code'])+1 for z in items])
    keep={}
    beams=np.empty((1,0),int)
    for n in range(1,6):
        candidate=np.column_stack([beams.repeat(len(ids),axis=0),np.tile(ids,len(beams))])
        candidate.sort(axis=1)
        if n>1:
            candidate=np.unique(candidate[np.all(np.diff(candidate)>0,axis=1)],axis=0)
            if not len(candidate):break
        value=row['rr']+single[candidate].mean(1)+K[candidate[:,:,None],candidate[:,None,:]].mean((1,2))
        lengths=sizes[candidate].sum(1)
        order=np.argsort(value,kind='stable')
        pick=[]
        for t in order:
            l=int(lengths[t])
            if l not in keep or value[t]<keep[l][0]:keep[l]=float(value[t]),candidate[t].tolist()
            if len(pick)<10:pick.append(t)
        for rate in (.00005,.0002,.0006,.001):
            pick.extend(np.argsort(value+rate*lengths,kind='stable')[:3])
        beams=candidate[np.unique(pick)]
    ans=[];last=float('inf')
    for length,(v,codes) in sorted(keep.items()):
        if v<last-1.e-8:
            ans.append((length,v,codes));last=v
    return ans
def pack(rows,limit,gen,weight,only=None):
    lib=library()
    base=bytes_of(template(lib['profiles']))[0]-1
    space=limit-base
    dp=np.full(space+1,np.inf);dp[0]=0
    memo=[]
    for row in rows:
        options=frontier(row,gen,weight,only)
        nextdp=np.full_like(dp,np.inf)
        best=np.full(len(dp),-1,int)
        for i,(l,v,_) in enumerate(options):
            cost=dp[:-l]+v
            ok=cost<nextdp[l:]
            nextdp[l:][ok]=cost[ok]
            best[l:][ok]=i
        memo.append((options,best));dp=nextdp
    assert np.isfinite(dp).any()
    return lib,dp,memo
def assemble(rows,plan,limit):
    lib,dp,memo=plan
    base=bytes_of(template(lib['profiles']))[0]-1
    k=int(dp[:limit-base+1].argmin())
    score=float(dp[k]/55)
    assert np.isfinite(score)
    selected=[]
    for options,best in reversed(memo):
        idx=best[k]
        assert idx>=0
        l,v,ids=options[idx]
        selected.append(ids)
        k-=l
    assert not k
    selected.reverse()
    layouts=[];profiles=Counter();families=Counter();types=Counter();transfers=Counter()
    changed=set();from_many=0;reused=Counter();symmetric=0
    sequence=[]
    for c,ids in enumerate(selected):
        items=rows[c]['items']
        designs=[items[i] for i in ids]
        codes=[]
        if len({x['tag'] for x in designs})>1:from_many+=1
        for x in designs:
            families[x['tag']]+=1
            for p in x['parts']:
                profiles[p[1]]+=1
                if p[0]//6&3:symmetric+=1
            y=x
            while y['parent'] is not None:
                changed.add(c)
                types[y['op']]+=1
                if y['donor'] is not None:
                    d=items[y['donor']]['tag']
                    if d!=x['tag']:transfers[d+'>'+x['tag']]+=1
                y=items[y['parent']]
            codes.append(x['code'])
        layouts.append('.'.join(codes))
    src=template(lib['profiles'],'|'.join(layouts))
    size,gz=bytes_of(src)
    assert size<=limit
    info=dict(choices=selected,train=score,templates=sum(families.values()),origins=families,ops=types,mixed=from_many,
              transfers=transfers,changed=sorted(changed),profiles=profiles,symmetric=symmetric,js=size,gz=gz,sha256=sha(src))
    return src,info
def compile_version(rows,name,gen,w,only=None):
    plan=pack(rows,9998,gen,w,only)
    for cap in range(9998,6600,-80):
        src,info=assemble(rows,plan,cap)
        # Reserve space for the single-file renderer and controls with compressed kernel.
        if info['gz']<=5370:break
    print(name,cap,{k:v for k,v in info.items() if k not in ['choices','profiles','changed']},len(info['changed']),flush=True)
    save(S/(name+'.js'),src)
    info.update(gen=gen,w=w,cap=cap)
    save(OUT/(name+'.json'),json.dumps(info,indent=2))
if __name__=='__main__':
    rows=scores()
    print('pid',os.getpid(),time.strftime('%F %T'),Counter(x['op'] for row in rows for x in row['items']),flush=True)
    for name in sys.argv[1:]:
        gen,w,only={'pool':(0,.55,None),'parts':(2,.55,None),'tight':(2,1.35,None),'first':(1,.55,None),'mono':(0,.55,'b')}[name]
        compile_version(rows,name,gen,w,only)

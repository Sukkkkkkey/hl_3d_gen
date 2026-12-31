from lab import *
a,y=data()
js=Model(Path('arena/a/entry.js').read_text())
def vals(p):
 b=np.ptp(p,axis=1)
 pos=(p-p.max(1)[:,None])/b[:,None]+.5
 ds=np.concatenate((b,pos.mean(1),pos.std(1),np.abs(pos).mean(1),(np.abs(pos)>.45).mean(1)),axis=1)
 return np.round(100*np.median(ds,axis=0)).astype(int)
for i,n in enumerate(NAMES):
 g=np.array([surface(*js.geometry(f'generate({i},{s})'),2048,np.random.default_rng(2026)) for s in range(200,224)])
 print(i,n,vals(a[y==i]),vals(g),flush=True)

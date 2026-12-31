from lab import *
r=np.random.default_rng(437)
a,y=data()
p=Path('arena/a')
src=(p/'fitbase.js').read_text().replace("'@'","'"+Path(os.environ['T']+'/sizes').read_text()+"'")
js=Model(src)
out=''
def grid(arr):return np.round(np.sqrt(np.minimum(arr,1))*88).astype(int)
for i,n in enumerate(NAMES):
 b=a[y==i]
 b=b[r.permutation(len(b))[:400]]
 orig=np.ptp(b,axis=1)
 Q=np.concatenate((orig[:100],orig[:50]*r.uniform(.85,1.15,(min(50,len(orig)),3))))
 Q=np.unique(grid(Q/Q.max(1,keepdims=True)),axis=0)
 m=len(Q)
 h=12
 target=signature(b)
 clouds=[]
 for seed in range(15):
  v,f=js.geometry(f'generate({i},{seed})')
  clouds.append(surface(v,f,2048,r)/np.ptp(v,axis=0))
 D=Q[:,None]**2*r.uniform(.92,1.08,(m,h,3))
 D=D/D.max(-1,keepdims=True)
 pp=signature((np.array(clouds)[r.integers(0,15,(m,h))]*D[:,:,None]).reshape(-1,2048,3).astype('f'))
 val=k(distance(pp,target)).reshape(m,h,-1).mean((1,2))
 cross=k(distance(pp,pp)).reshape(m,h,m,h).mean((1,3))
 ref=((np.log(Q[:,None]**2/7744+.1)-np.log(orig+.1))**2).sum(2)
 val+=.14*np.exp(-10*ref).mean(1)
 cross+=.14*np.exp(-10*((np.log(Q[:,None]**2/7744+.1)-np.log(Q**2/7744+.1))**2).sum(2))
 ids=[]
 for j in range(25):
  if j>=5:ids.pop(0)
  score=val*(len(ids)+1)-cross[ids].sum(0)-.5*cross.diagonal()
  ids.append(score.argmax())
 out+=''.join(chr(v+35) for v in Q[ids].flatten())
 print(i,n,Q[ids].tolist(),flush=True)
Path(os.environ['T']+'/fit').write_text(out.replace('\\','~'))

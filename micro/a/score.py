from lab import *
t=Path(os.environ['T'])
for n in '124':
 p=Path(f'micro/a/a{n}.js')
 assert len(p.read_bytes())<=int(n)*1000
 a=evaluate(p)
 s=np.mean(list(a.values()),axis=0)
 print('score',n,s[0]+.15*s[1]+.55*s[2],flush=True)

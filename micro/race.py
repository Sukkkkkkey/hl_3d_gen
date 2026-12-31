"""Use original Arena metric with no edits, rank only on dev, run test once frozen."""
from mini import *
from concurrent.futures import ThreadPoolExecutor
import subprocess
metric=Path('arena/measure.py')
def run(item):
    n,split=item
    tag=n+'-'+split
    path=O/(tag+'.json')
    if not path.exists():
        with (O/(tag+'.log')).open('x') as f:
            subprocess.run([sys.executable,'-u',str(metric),tag,split,str(sources[n])],stdout=f,stderr=subprocess.STDOUT,check=True)
    data=load(tag)
    assert data['sha256'][n]==sha(raw(n)) and data['split']==split and data['seeds']==([512,816] if split=='dev' else [1200,2200,3200])
    print(stamp(),tag,np.round(mean(data,n),6),flush=True)
def batch(vers,split):
    with ThreadPoolExecutor(max_workers=5) as workers:
        list(workers.map(run,[(n,split) for n in vers]))
def decide():
    stats={}
    for n in [*entries,'q1','r1','r2','r4','j1','j2','j4']:
        meta=inspect(n)
        data=load(n+'-dev')
        assert data['sha256'][n]==meta['sha256'] and data['n']==32 and data['split']=='dev' and data['seeds']==[512,816]
        v=mean(data,n)
        stats[n]=dict(**meta,dev=v.tolist(),score=score(v))
        print(n,meta['raw'],meta['gzip'],np.round(v,6),round(score(v),6),flush=True)
    def best(versions):return min(versions,key=lambda n:(stats[n]['score'],stats[n]['raw'],n))
    champions=[best([a+str(k) for a in agents]) for k in levels]
    frontier=[best([n for n in entries if stats[n]['raw']<=1000*k]) for k in levels]
    print('winners',champions,'best at most',frontier,flush=True)
    overall=[best([a+str(k) for a in agents+'rj']) for k in levels]
    print('including controls and fusion',overall)
    return dict(overall=overall,winners=champions,frontier=frontier,metric=sha(metric.read_text()),stats=stats,
        test=[*entries,'q1','r1','r2','r4','j1','j2','j4'],sha256={n:row['sha256'] for n,row in stats.items()})
if __name__=='__main__':
    print(stamp(),sys.argv,flush=True)
    action=sys.argv[1]
    if action=='dev':
        batch(sys.argv[2:] or [*entries,'q1','r1','r2','r4','j1','j2','j4'],'dev')
    if action=='freeze':
        log('freeze',decide())
    if action=='test':
        lock=load('freeze')
        assert all(sha(raw(n))==h for n,h in lock['sha256'].items())
        batch(lock['test'],'test')
    print(stamp(),'done')

"""Use development data only. Prioritize semantic integrity, then the declared loss."""
from pages import *
from assembler import bytes_of
import time
models=['mono','pool','first','parts','tight','equal','guard','safe','joint']
eligible=['guard','safe','joint']
def decide():
    losses={}
    results={}
    files={}
    for name in models:
        info=load(name)
        data=load(name+'-dev')
        src=paths[name].read_text()
        assert data['split']=='dev' and data['n']==32 and data['seeds']==[512,816]
        files[name]=sha(src)
        assert info['sha256']==files[name]==data['sha256'][name]
        assert bytes_of(src)==(info['js'],info['gz']) and info['js']<10000
        results[name]=np.mean([d[name] for d in data['macro'].values()],0).tolist()
        m,r,p,*_=results[name]
        losses[name]=m+.15*r+.55*p
    winner=min(eligible,key=losses.get)
    assert load('equal')['js']==load('pool')['js']
    return dict(winner=winner,incumbent='pool',pages=[winner,'parts','pool','equal'],test=['mono','pool','equal','parts',*eligible],
        eligible=eligible,criterion='mmd2 + 0.15*r2g + 0.55*g2r',losses=losses,dev=results,sha256=files)
if __name__=='__main__':
    lock=decide()
    print('freeze',os.getpid(),time.strftime('%F %T'),lock['winner'],lock['losses'])
    for name in lock['pages']:save(S/(name+'.html'),page(name).decode())
    save(OUT/'freeze.json',json.dumps(lock,indent=2))

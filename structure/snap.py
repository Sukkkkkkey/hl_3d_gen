"""After the benchmark, repair small inter-part gaps without increasing program length."""
from mix import *
from pages import load
from diagnostic import topology
def snap():
    lib=library()
    js=Model(template(lib['profiles']))
    def gap(parts):
        v,f=js.geometry("loft('"+layout(parts)+"')")
        starts=topology(f.astype('<u2').tobytes(),len(v))
        lo=np.minimum.reduceat(v,starts,axis=0)
        hi=np.maximum.reduceat(v,starts,axis=0)
        d=lo[:,None,:]-hi[None,:,:]
        d=np.linalg.norm(np.maximum(np.maximum(d,d.transpose(1,0,2)),0),axis=-1)
        on=np.zeros(len(lo),bool);on[0]=1
        val=0.
        for _ in range(1,len(lo)):
            g=np.where(on[:,None]&~on[None,:],d,np.inf)
            i,j=np.unravel_index(g.argmin(),g.shape)
            on[j]=True
            val+=g[i,j]
        return float(val)
    rows=scores()
    base=load('guard')
    assert base['sha256']==load('freeze')['sha256']['guard']
    edits=[];program=[]
    for c,ids in enumerate(base['choices']):
        group=[]
        for j in ids:
            parts=rows[c]['items'][j]['parts']
            before=g=gap(parts)
            changes=[]
            for _ in range(10):
                if g<1.e-9:break
                options=[]
                for i,p in enumerate(parts):
                    for k in range(2,8):
                        inc=1 if k>=5 else -1
                        if not 0<=p[k]+inc<=63:continue
                        p[k]+=inc
                        h=gap(parts)
                        p[k]-=inc
                        dims=np.subtract(p[5:8],p[2:5])
                        options.append((round(h,10),int(np.prod(np.delete(dims,(k-2)%3))),i,k,inc))
                h,_,i,k,inc=min(options)
                if h>=g-1.e-9:break
                parts[i][k]+=inc
                changes.append([i,k,inc])
                g=gap(parts)
            group.append(layout(parts))
            if changes or before>1.e-9:edits.append([NAMES[c],j,before,g,changes])
        program.append('.'.join(group))
    src=template(lib['profiles'],'|'.join(program))
    size,gz=bytes_of(src)
    assert size==base['js']
    print('pid',os.getpid(),time.strftime('%F %T'),size,gz,edits)
    save(S/'snap.js',src)
    save(OUT/'snap.json',json.dumps(dict(parent=base['sha256'],sha256=sha(src),js=size,gz=gz,edits=edits),indent=2))
if __name__=='__main__':snap()

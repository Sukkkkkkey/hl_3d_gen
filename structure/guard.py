"""Declared, manual type checks for open vessels and recognizable multipart objects."""
from mix import *
from mutations import boxes
from pages import load
def guard(rows):
    pr=library()['profiles']
    for c,row in enumerate(rows):
        items=row['items']
        native={p[1] for x in items if x['generation']==0 for p in x['parts']}
        def allow(x):
            parts=x['parts']
            root=max(parts,key=lambda p:np.prod(np.subtract(p[5:8],p[2:5])))
            b,src=boxes(parts)
            dims=b[:,1]-b[:,0]
            n=len(parts)
            if c in (1,3,4,10,37,41):
                curve=pr[root[1]]
                # Require a vertical return wall and a low interior floor.
                if root[0]%3!=1 or curve[0]>2 or curve[-2]>23 or max(curve[::2])<60 or len(curve)<8:return False
                if c==37 and n<4:return False
                if c!=3 and c!=37 and n>1:return False
            if c in (9,14,28) and (root[0]//3%2!=1 or root[0]%3!=1 or root[1]==0):return False
            if c in (8,18,26,30,48) and n<3:return False
            if c in (13,17,21,22,23,25,32,35,43,50,54) and n<2:return False
            if c in (21,25,35,43,48,54) and root[0]//3%2:return False
            if c in (32,54) and not any(p[0]%3==0 and p[0]//3%2==1 for p in parts):return False
            if c in (11,16,36,46,52) and not any(p[0]%3==2 and p[0]//3%2==1 for p in parts):return False
            if c in (16,36) and len(b)<5:return False
            if c in (18,49,6) and len(b)<4:return False
            if c==26 and n<4:return False
            if c in (12,17,19,21,25,32,35,43,48,50,54) and root[1] not in native:return False
            if c in (0,5,18,30,31,38,47) and x['op']=='drop':return False
            return True
        valid=np.array([allow(x) for x in items])
        if not valid.any():
            print('no match for',c,NAMES[c])
            continue
        for i in np.flatnonzero(~valid):row['pen'][i]+=100
        if c in (3,):
            for i,x in enumerate(items):
                if valid[i] and len(x['parts'])<3:row['pen'][i]+=.006
    return rows
if __name__=='__main__':
    print('pid',os.getpid(),time.strftime('%F %T'))
    rows=scores()
    plan=pack(rows,9998,2,.55)
    cap=load('pool')['js']
    src,info=assemble(rows,plan,cap)
    save(S/'equal.js',src)
    save(OUT/'equal.json',json.dumps(info,indent=2))
    print('equal',cap,info['js'],info['gz'])
    rows=guard(rows)
    compile_version(rows,'guard',2,.55)
    compile_version(rows,'safe',2,1.35)

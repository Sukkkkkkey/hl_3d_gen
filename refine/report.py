from base55 import *
import sys
def data(tag):
    file=Path(os.environ['T'])/(tag+'.json')
    d=json.loads(file.read_text())
    return {v:np.array([[r[v] for r in rows.values()] for rows in d["by_class"].values()]).mean(0) for v in d["sha256"]}
if __name__=='__main__':
    m={}
    for tag in sys.argv[1:]:m.update(data(tag))
    for k,v in m.items():print(k,v.mean(0))
    a,b=list(m.values())[0],list(m.values())[-1]
    print('improved', (b<a).sum(0))
    print('class  before | after | R2G G2R Gen Real (*1000)')
    for i in np.argsort(-b[:,0]):
        print('%2d %-11s'%(i,NAMES[i]),*(np.round(np.r_[a[i,0],b[i]]*1000).astype(int)))

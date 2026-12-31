"""Control that spends its full learned payload on class-conditional bounding boxes."""
from mini import *
def leaves(x,n):
    if n==1:return [np.median(x,axis=0)]
    # Balanced recursive splitting on the broadest log-axis.
    x=x[np.argsort(x[:,x.var(0).argmax()],kind='stable')]
    j=n//2
    k=round(len(x)*j/n)
    return leaves(x[:k],j)+leaves(x[k:],n-j)
def fit():
    p,y=dataset('train')
    x=np.log(np.ptp(p,axis=1).clip(.01,1))
    chars=''
    for i in range(55):
        for shape in leaves(x[y==i],5):
            axis=shape.argmax()
            u,v=np.rint((shape[axis]-shape[[(axis+1)%3,(axis+2)%3]])/.12).clip(0,31).astype(int)
            n=1024*((3-axis)%3)+32*v+u
            chars+=chr(35+n//57)+chr(35+n%57)
    assert len(chars)==550
    return 'function generate(c,s){s+=97;let t=i=>"@".charCodeAt(c*10+(s>>>0)%5*2+i)-35,n=t(0)*57+t(1),a=[0,1,2].map(i=>Math.exp((s=Math.imul(s^s>>>16,1597334677))*.0000000001-.12*([0,n&31,n>>5&31][(i+(n>>10))%3])));return[Array.from({length:8},(_,j)=>a.map((x,i)=>x*((j>>i&1)-.5)/Math.max(...a))),[[0,2,1],[1,2,3],[4,5,6],[5,7,6],[0,4,2],[2,4,6],[1,3,5],[5,3,7],[0,1,4],[4,1,5],[2,6,3],[3,6,7]]]}'.replace('@',chars)
if __name__=='__main__':
    print(stamp())
    save(sources['q1'],fit())
    print(inspect('q1'))

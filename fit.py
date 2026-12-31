"""Fit a class-conditional prior on template deformations, using train only."""
import numpy as np
from build import build,bundle
from common import Model,data,surface,signature
from shapes import ABC,SHAPES,NAMES


def warp(points,template):
    """Regularized 1D optimal transport along each axis in a fixed knot basis."""
    values=[]
    for j,n in enumerate([4,4,2]):
        ref=template[:,j]
        cur=points[:,:,j]
        if j==2:
            ref,cur=abs(ref),abs(cur)
        base=abs(ref).max()
        pos=np.quantile(ref,(np.arange(128)+.5)/128)
        dest=np.sort(cur,axis=1)[:,8::16]
        # Solve for n positive interval lengths relative to the reference grid.
        start=0 if j==2 else .5
        A=np.clip((pos[:,None]/base*.5+start)*4-np.arange(n),0,1)-start
        global_scale=np.max(abs(cur),axis=1,keepdims=True)/base
        rhs=dest*2/base
        ridge=6
        z=(rhs@A+ridge*global_scale)@np.linalg.inv(A.T@A+ridge*np.eye(n))
        z=np.clip(z,.47*global_scale,1.9*global_scale)
        z*=global_scale/z.mean(axis=1,keepdims=True)
        values.append(3.5*np.log(z.clip(.5,2)))
    return np.hstack(values)


def quantize(x,rng):
    """K-means initialization and diagonal moments, encoded in 23 characters."""
    best=None
    for _ in range(6):
        centers=x[rng.choice(len(x),8,replace=False)]
        for epoch in range(35):
            d=((centers[:,None]-x)**2).sum(2)
            label=d.argmin(0)
            if epoch and np.array_equal(label,previous):
                break
            previous=label
            centers=np.stack([x[label==k].mean(0) if np.any(label==k)
                              else x[d.min(0).argmax()] for k in range(8)])
        cost=d.min(0).sum()
        if best is None or cost<best[0]:
            best=cost,label
    assert len(set(best[1]))==8
    codes=[]
    for i in range(8):
        group=x[best[1]==i]
        sd=np.sqrt(.10**2+group.var(0))
        row=np.r_[-8*np.log(len(group)/len(x)),32+12*group.mean(0),64*sd-1]
        codes.extend(ABC[v] for v in np.rint(row).clip(0,63).astype(int))
    return ''.join(codes)


def main():
    points,labels=data('train')
    core=Model(bundle(''))
    rng=np.random.default_rng(398)
    density=''
    for c,name in enumerate(NAMES):
        train=points[labels==c]
        refs=[surface(*core.geometry(f'mesh({c},Array(10).fill(0).concat({s}))'),32768,rng)
              for s in range(len(SHAPES[c]))]
        if len(refs)>1:
            scores=signature(train)@signature(np.stack(refs)).T
            style=scores.argmax(1)
        else:
            style=np.zeros(len(train),int)
        groups=[]
        for i,ref in enumerate(refs):
            part=train[style==i]
            if len(part):
                groups.append(np.c_[warp(part,ref),np.full(len(part),1.75*(2*i-1))])
        print(name,len(train),np.bincount(style).tolist(),flush=True)
        density+=quantize(np.vstack(groups),rng)
    build(density)


if __name__=='__main__':
    main()

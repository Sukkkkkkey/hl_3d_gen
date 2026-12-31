"""Dataset interface and development metrics for the independent program experiment."""
from pathlib import Path
import hashlib, json, sys, os, gzip
import numpy as np
from base55 import NAMES, SYN, Model, dataset
from common import signature, surface
from evaluate import distance, k, off_diagonal

def data(which='train'):
    assert which in ('train','dev')
    return dataset(which)

def evaluate(path,subset=range(55),n=24,seed=200):
    src=Path(path).read_bytes()
    print('pid',os.getpid(),'raw',len(src),'gz',len(gzip.compress(src,9,mtime=0)),flush=True)
    js=Model(src.decode())
    a,y=data('dev')
    result={}
    for i in subset:
        target=signature(a[y==i])
        tt=distance(target,target)
        samples=[]
        for s in range(seed,seed+n):
            v,f=js.geometry(f'generate({i},{s})')
            assert np.isfinite(v).all() and abs(v).max()<.501 and f.min()>=0 and f.max()<len(v)
            assert v.shape[1]==f.shape[1]==3
            u,w,t=v[f].transpose(1,0,2)
            assert np.all(np.linalg.norm(np.cross(w-u,t-u),axis=1)>1.e-10),(i,s)
            samples.append(surface(v,f,2048,np.random.default_rng(2026)))
        pred=signature(np.stack(samples))
        pp=distance(pred,pred)
        pt=distance(pred,target)
        result[NAMES[i]]=[float(k(pp).mean()+k(tt).mean()-2*k(pt).mean()),float(pt.min(0).mean()),float(pt.min(1).mean()),float(off_diagonal(pp)),float(off_diagonal(tt))]
        print(i,NAMES[i],np.round(result[NAMES[i]],4),flush=True)
    print('macro',np.mean(list(result.values()),0),flush=True)
    return result

if __name__=='__main__':
    evaluate(sys.argv[1],list(map(int,sys.argv[2:])) or range(55))

"""Enumerate edits to a compact JS deformation program and export the surviving source."""
from pathlib import Path
import re,hashlib,os,json,gzip
import numpy as np
from base55 import Model,header,NAMES
D=Path(__file__).resolve().parent
O=Path(os.environ['O'])
T=Path(os.environ['T'])
def sha(src):return hashlib.sha256(src.encode()).hexdigest()
def source(tag):
    return (Path('discovery/candidate.js') if tag=='ref' else D/tag/'entry.js').read_text()

def add_adapter(src):
    return header()+'const {cos,sin,min,max}=Math\n'+src+'\nfunction obj('+Path('kernel.js').read_text().split('function obj(')[1]

def emit(src,dna):
    # Two 6-bit instruction words per class. Slot j+3*i holds a choice of 4 statements.
    assert np.shape(dna)==(55,6) and np.min(dna)>=0 and np.max(dna)<4
    chars=''.join(chr(48+int(x)) for x in np.asarray(dna).reshape(-1,3)@[1,4,16])
    raw,n=re.subn(r'function\s+generate\s*\(', 'function _G(',src,count=1)
    assert n==1
    return raw+'\n'+(D/'edit.js').read_text().replace('@',chars.replace('\\','\\\\'))

def save(path,src):
    if path.exists():assert path.read_bytes()==src.encode(),path
    else:
        with path.open('xb') as f:f.write(src.encode())
    return sha(src)
def size(src):
    code=add_adapter(src).encode()
    assert len(code)<=10000,len(code)
    return [len(src.encode()),len(code),len(gzip.compress(code,9,mtime=0))]
def mutate(parent,alternate,rng):
    # Coordinate neighbourhood plus a fresh set of random joint edits.
    x=np.repeat(parent[None,:],19,axis=0)
    for j in range(6):
        x[1+3*j:4+3*j,j]=(parent[j]+np.arange(1,4))%4
    shared=np.tile([0,0,0,0,0,0],(4,1))
    shared[0,:3]=3
    shared[1,3:]=3
    shared[2]=3
    shared[3,[0,2]]=3
    extra=np.stack([np.where(rng.integers(0,2,6),parent,alternate) for _ in range(4)])
    rnd=rng.integers(0,4,(4,6))
    return np.vstack([x,shared,extra,rnd])

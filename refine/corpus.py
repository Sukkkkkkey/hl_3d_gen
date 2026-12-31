"""Use the existing shard format and re-open every written file."""
from base55 import *
import synthetic,audit,sys,argparse,time
DST=Path(os.environ['O'])
def model(tag):
    src={'plus':'refine/plus.js','detail':'refine/detail.js','candidate':'discovery/candidate.js','v3':'full55/hl3.js'}[tag]
    body=Path(src).read_bytes()
    return Model(body.decode()),hashlib.sha256(body).hexdigest()
def main(tag,make=True):
    synthetic.model=audit.model=model
    path=(DST/('corpus-'+tag) if tag!='v3' else DST.parent/'corpus-v3')
    begin=time.monotonic()
    if make:
        synthetic.main(argparse.Namespace(version=tag,output=path,count=None,points=0,seed=10000,stride=10000))
    audit.analyze(path)
    print('verified',tag,os.getpid(),round(time.monotonic()-begin,1),flush=True)
if __name__=='__main__':main(sys.argv[1],len(sys.argv)==2)

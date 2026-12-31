"""Materialize the exact 990-byte learned prior and individually gzip-compressed kernels."""
from base55 import *
from synthetic import model

if __name__=='__main__':
    import sys
    dst=Path(sys.argv[1])
    dst.mkdir(parents=True,exist_ok=False)
    w=model('v2')[0].ctx.eval('density').encode()
    assert len(w)==990
    (dst/'v2-prior.txt').write_bytes(w)
    for v,source in [('v2','v2'),('v3','hl3')]:
        b=(HERE/(source+'.js')).read_bytes()
        path=dst/(v+'.js.gz')
        path.write_bytes(gzip.compress(b,compresslevel=9,mtime=0))
        assert gzip.decompress(path.read_bytes())==b
    for f in sorted(dst.iterdir()):
        data=f.read_bytes()
        print(f.name,len(data),hashlib.sha256(data).hexdigest())

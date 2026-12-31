"""Cache the unmodified ShapeNetPart shards. Check revision, sizes and SHA-256."""
import argparse
import concurrent.futures as cf
import hashlib
import json
from pathlib import Path
import urllib.request as url

REV = '005709c8d65118ac332bafcf511a91ff339d57ff'
REPO = 'larryshaw0079/ShapeNetPart'


def fetch(target, host):
    index = f'{host}/api/datasets/{REPO}?blobs=true'
    with url.urlopen(index,timeout=25) as stream:
        meta = json.load(stream)
    assert meta['sha'] == REV
    target.mkdir(parents=True,exist_ok=True)
    def get(f):
        name = f['rfilename']
        if not name.endswith('.h5') or name.startswith('val'):
            return
        assert Path(name).name == name and f['size'] <= 84000000
        file = target / name
        source = f'{host}/datasets/{REPO}/resolve/{REV}/{name}'
        if file.exists():
            body = file.read_bytes()
        else:
            with url.urlopen(source,timeout=100) as request:
                body = request.read(f['size'] + 1)
        digest = hashlib.sha256(body).hexdigest()
        assert len(body) == f['size'] and digest == f['lfs']['sha256'], name
        if not file.exists():
            with file.open('xb') as out:
                out.write(body)
        print(name, len(body), digest, flush=True)
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(get,meta['siblings']))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('target',type=Path)
    p.add_argument('--host',default='https://hf-mirror.com')
    a = p.parse_args()
    fetch(a.target,a.host)

"""Build the literal-only, uncompressed JS deliverable. No JS dependencies."""
from pathlib import Path
from shapes import ABC, NAMES, GEOMETRY


def bundle(mixture):
    src = Path('kernel.js').read_text()
    src = '\n'.join(l.strip() for l in src.splitlines() if l.strip() and not l.strip().startswith('//'))
    return (src.replace('@NAMES@',' '.join(NAMES)).replace('@GEOMETRY@',GEOMETRY)
            .replace('@ABC@',ABC).replace('@MIXTURE@',mixture) + '\n')


def build(mixture):
    assert len(mixture) == 16*184
    src = bundle(mixture)
    print('geometry', len(GEOMETRY), 'mixture',len(mixture),'total',len(src.encode()))
    assert len(src.encode()) < 10000
    Path('mini3d.js').write_bytes(src.encode())
    return src

"""Embed the exact JS kernel and software rasterizer, enforcing the whole-page limit."""
from pathlib import Path


def pack():
    src = Path('tiny.in.html').read_text()
    src = src.replace('@KERNEL@', Path('mini3d.js').read_text())
    src = src.replace('@PAINT@', Path('paint.js').read_text())
    size = len(src.replace('@SIZE@', '').encode()) + 4
    assert 1000 <= size < 10000
    body = src.replace('@SIZE@', str(size)).encode()
    assert len(body) == size
    Path('mini3d.html').write_bytes(body)
    print('mini3d.html', size)


if __name__ == '__main__':
    pack()

"""Post-freeze geometry corrections by the parent. No re-selection on test scores."""
from base55 import *
def frozen(path,text):
    if path.exists():assert path.read_text()==text
    else:
        with path.open('x') as f:f.write(text)
p=Path('discovery/candidate.js')
src=p.read_text()
assert hashlib.sha256(src.encode()).hexdigest()=='f245aa9dddffb94fb70d6c887b7f370ddfa1b4c0a4e0dea832c2a815cbaa3996'
# Four-sided profiles already have square normalization. The superellipse power grows them again.
# Keep the optional ring off the plant pot. Preserve the RNG draw used by later deformation.
for old,new in [('r?4:24,.1)','r?4:24,r?1:.1)'),('if(!b&&!g&&P(.5))','if(!b&&!g&&P(.5)&&c!=41)')]:
    assert src.count(old)==1
    src=src.replace(old,new)
frozen(Path('refine/detail.js'),src)
print(len(src),hashlib.sha256(src.encode()).hexdigest(),flush=True)

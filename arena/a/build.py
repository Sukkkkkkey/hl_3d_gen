from pathlib import Path
import os
p=Path('arena/a')
s=(p/'design.js').read_text().replace("'@'","'"+Path(os.environ['T']+'/fit').read_text()+"'")
(p/'entry.js').write_text(s)

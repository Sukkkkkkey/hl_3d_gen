"""Inspect only development failures, and the change from the previous policy."""
from base55 import *
import sys
d=[json.loads((Path(os.environ['VOUT'])/(tag+'.json')).read_text()) for tag in sys.argv[1:]]
for i,name in enumerate(NAMES):
    row=d[0]['by_class'][name]
    v=[item['by_class'][name][list(item['macro'])[-1]] for item in d]
    print(i,name,' '.join('%.3f'%s[0] for s in v),
          'ext',np.rint(np.asarray(row['size'])*100).astype(int),np.rint(np.array(v[0][-3:])*100).astype(int),
          'div',round(row['ref'][0],2),round(v[-1][3],2))

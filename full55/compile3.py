"""Construct standalone heuristic programs. No trained model, atlas or mixed-in scores."""
from base55 import HERE, header, strip, write_js


def make_v3(policy, additions=''):
    original=(HERE.parent/'kernel.js').read_text()
    # Same polygonization and final bounds as the learned sampler.
    faces='let n=[4,16,8]'+original.split('let n=[4,16,8]')[1].split('function generate(')[0]
    faces=faces.replace('.map(k=>k-32)','')
    rand=(HERE/'gmm.js').read_text().split('const {cos')[1].split('function diffuse')[0]
    return strip(header()+'const {cos'+rand+(HERE/'recipe.js').read_text()+'\n'+additions+'\n'+policy+
        '\nfor(let [h,...a] of pieces){let axis=h%3,kind=(h/3|0)%3;\n'+faces+
        '\nfunction obj('+original.split('function obj(')[1])


if __name__=='__main__':
    import sys
    src=(HERE/sys.argv[1]).read_text()
    write_js(sys.argv[2],make_v3(src))

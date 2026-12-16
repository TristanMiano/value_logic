"""Copy the additive fits exactly, in units of 2^-64. Refuse inexact export."""
import numpy as np
from pathlib import Path
import json
import sys


def integer(v):
    a,b=float(v).as_integer_ratio()
    assert (a<<64)%b==0
    return (a<<64)//b


def dump(folder):
    cases={}
    for i in range(84100,84116):
        with np.load(Path(folder)/'referral'/f'sum.{i}.npz',allow_pickle=False) as a:
            cases[str(i)]={k:[integer(v) for v in a[k].ravel()] for k in a.files
                           if k.startswith(('phi.','post.'))}
    return json.dumps(dict(denominator=2**64,models=cases),sort_keys=True,separators=(',',':'))


if __name__=='__main__':
    txt=dump(sys.argv[1])
    if len(sys.argv)==3:
        with open(sys.argv[2],'x',encoding='ascii',newline='\n') as out:
            out.write(txt+'\n')
    else:
        assert txt==Path(__file__).with_name('odd.json').read_text('ascii').strip()
        print('All 16 additive models matched the archived exact parameters.')

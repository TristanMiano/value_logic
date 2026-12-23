"""P7-C012 · Codex GPT-6. Audit exact net advantages near floating-point ties.
Preserve the original indicators. Charge a joint strict win only if both
the owner's and worker's own expected net improvements exceed 1e-10.
"""
from pathlib import Path
import argparse
import numpy as np
from appointments import write,N


def audit(root,dest):
    d=[]
    for j in range(N):
        with np.load(root/('cash%02d.npz'%j)) as z:d.append(dict(z))
    rows=[]
    for name in ('start','one','short','two','table','same','loose','balance','correct'):
        def col(s):return np.concatenate([r[name+'_'+s] for r in d])
        g=np.minimum(col('buyer_net'),col('seller_net'))
        a=col('buy')
        strict=g>1.e-10
        neutral=np.abs(g)<=1.e-10
        changed=(strict!=col('forecast'))
        assert np.all(neutral[changed])
        rows.append(dict(office=name,sales=a.sum(),strict=strict[a].sum(),
                         indifferent=neutral[a].sum(),negative=(g[a]<-1.e-10).sum(),
                         raw_forecast=col('forecast').sum(),strict_forecast=strict.sum(),
                         strict_errors=(strict!=a).sum(),affected=changed.sum()))
        if name not in ('one','short'):assert not changed.any()
    write(dest/'ties.csv',rows)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--dest',type=Path,default=Path(__file__).parent)
    z=p.parse_args()
    audit(z.root,z.dest)

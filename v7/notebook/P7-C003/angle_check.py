"""Look directly at orientation and matched histories before scoring. P7-C003."""
import numpy as np
from pathlib import Path
from measure import table
from habitat_fit import district
import sys


def go(work):
    rows=[]
    for j in range(9):
        with np.load(work/f'habitat_{j}.npz') as a:
            for obs,y in zip(('u','base','site','traffic'),district(j)):
                assert np.array_equal(a[obs],y)
            u=a['u'][::2].ravel()
            def corr(x):
                v=x.ravel()
                return (u@v)/np.linalg.norm(u)/np.linalg.norm(v)
            p,q=corr(a['site']),corr(a['base'][:,:3])
            if j in (0,1,5,6,7,8):
                assert min(p,q)>.95
            else:
                assert max(abs(p),abs(q))<.30
            same=''
            if j in (7,8):
                with np.load(work/f'habitat_{j-4}.npz') as b:
                    for key in ('u','w','traffic','selection'):
                        assert np.array_equal(a[key],b[key])
                same=j-4
            rows.append(dict(group=j,site=p,old=q,matched=same))
    table(work,'angle_check',rows)


if __name__=='__main__':
    go(Path(sys.argv[1]))

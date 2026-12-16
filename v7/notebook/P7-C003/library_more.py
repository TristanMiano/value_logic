"""Further interventions on matched histories after the main comparison."""
from pathlib import Path
from itertools import product
import sys

import numpy as np
import library_stats as S
from measure import table


def checks(work):
    rows=[]
    for d,b,k in product((3,5),(0,1),('primary','clean','less','small','ternary')):
        u=S.result(work,k,d,2,b,.004)
        base=S.result(work,'primary',d,2,b,.004)
        free=S.result(work,k,d,2,b,0.)
        with np.load(work/f'lib_{k}_{d}_2_{b}.npz') as run:
            p=run['probe']
            # Recompute the pooled binary event and the two directional
            # tests directly with ordinary Python on the individual pairs.
            gross,cost=run['sale'].T
            paid=.9*gross-cost
            alluse=(paid>0)&(.1*cost<.004)
            assert np.mean(alluse)==u['own'].mean()
            flags=[int(all(alluse[i:i+2]) and all(p[i:i+2,4]>.08))
                   for i in range(0,len(p),2)]
            assert np.array_equal(flags,u['buy'])
            flags=[int(all(alluse[i:i+2]) and p[i,1]-p[i,2]>.06 and
                             p[i+1,2]-p[i+1,1]>.06) for i in range(0,len(p),2)]
            assert np.array_equal(flags,u['choose_pair'])
        rows.append(dict(d=d,marked=b,k=k,**{key:z.mean() for key,z in u.items()},
            free_active=free['act'].mean(),free_both=free['buy'].mean(),
            changed=(base['choose_pair']!=u['choose_pair']).mean(),
            delta_transfer=(u['transfer']-base['transfer']).mean()))
    table(work,'library_more',rows)


if __name__=='__main__':
    checks(Path(sys.argv[1]))

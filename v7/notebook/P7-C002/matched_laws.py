"""Model diagnostic only. Compare two worlds with identical personal population prices."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd

from confusions import tables, open_panel, complete, purchase
from school import save


def check(work,source):
    entries=[]
    start=100 if source=='opt' else 200
    for seed in range(start,start+24):
        for w in (2,4,16,64):
            archive,test=tables(work,source,w,seed)
            f=archive+test+.1
            q=complete(*open_panel(f))
            f/=f.sum()
            q/=q.sum()
            assert np.max(abs((f-q).sum(0)))<1e-10
            assert np.max(abs((f-q)+(f-q).T))<1e-10
            # Set the real population to the completion or its observed
            # counterpart. All orientation movement could reflect sample noise.
            for m in (1,10,100):
                for name,p in [('no_cycle',q),('empirical',f)]:
                    rng=np.random.default_rng(seed*122+w+m)
                    for i in range(5):
                        a=rng.multinomial(m*int(archive.sum()),p.ravel()).reshape(p.shape)
                        z=purchase(a,p)
                        buy=z['personal_price']>2.e-5
                        entries.append(dict(source=source,width=w,m=m,law=name,
                          accuracy=p.trace(),direct=z['direct'].mean(),noise=z['noise'].mean(),
                          observed=z['move'].mean(),pooled=z['pooled'].mean(),
                          pay=buy.mean(),net=(buy*(z['personal']-2.e-5)).mean()))
    return pd.DataFrame(entries).groupby(['source','width','m','law']).mean().reset_index()


def run(work,out):
    save(out/'writer_laws.csv',pd.concat([check(work,d) for d in ('opt','pen')]).to_dict('records'))


if __name__=='__main__':
    run(*map(Path,sys.argv[1:]))

"""Check all five paired cohorts for shared draws and physical positions."""
from collections import defaultdict
from pathlib import Path
import sys
import numpy as np
from checkschools import sym,rows
from generate import seed,src
from stone import table


def verify(root):
    allkeys=[i*100+j for i in range(1,6) for j in range(64)]
    draws=[seed(k,q) for k in allkeys+list(range(6))
           for q in (10,11,20,21,30,31,32,33,34)]
    assert len(set(draws))==len(draws)
    pool=defaultdict(list)
    for key in allkeys:
        part=key//100
        tags=[0,1,'pupil','test']
        if part!=4:
            tags.append('bigger')
        if part==1:
            tags.extend(['scattered','new'])
        for tag in tags:
            n=25 if tag=='new' else (19 if tag in ('bigger','scattered') else 13)
            with np.load(src(root,key,tag)) as z:
                for field in (['boards','history'] if tag in (0,1) else ['boards']):
                    pool[n].append(rows(sym(z[field],n)))
        if key%100==63:
            print(key,flush=True)
    ledger=[]
    for n,packed in pool.items():
        entries=np.concatenate(packed)
        distinct=len(np.unique(entries))
        print(n,len(entries),distinct,flush=True)
        ledger.append(dict(side=n,boards=len(entries),unique=distinct))
        assert len(entries)==distinct
    table(root,'splits',ledger)


if __name__=='__main__':
    verify(Path(sys.argv[1]))

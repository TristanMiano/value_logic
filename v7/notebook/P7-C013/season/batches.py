"""Timing sensitivity on the existing noisy histories.
Usage: python batches.py DEST
"""
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import rotate as r
import numpy as np


class EveryRow(r.Lessons):
    updates=0
    def update(self,a,b,c):
        super().update(a,b,c)
        self.updates+=1
        self.propose((self.updates+2)//3)


def one(job):
    k,j=job
    m=1<<k
    cls=r.Lessons
    saved=[]
    def keep(m):
        z=cls(m)
        saved.append(z)
        return z
    r.Lessons=keep
    try:
        batch=r.district(job)[-1]
        r.Lessons=EveryRow
        before=r.district(job)[-1]
    finally:
        r.Lessons=cls
    results=[]
    for z in saved[2:]:
        if not z.first:
            results.extend((0,0))
            continue
        good=all(len({tuple((c>>i)&1 for c in z.first) for i in range(a,a+m)})==m
                 for a in (0,m,2*m))
        results.extend((1,int(good)))
    return [k,j,*results,*batch[10:13],*before[10:13]]


if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows=list(pool.map(one,[(k,j) for k in (4,6) for j in range(512)],chunksize=4))
    r.write(Path(sys.argv[1])/'batches.csv','k district proposed injective rotated rot_injective kept exact net interrupt complete gain'.split(),rows)
    for k in (4,6):
        print(k,np.array([x for x in rows if x[0]==k]).mean(0))

"""Post hoc on the *same* six-use histories. Value every lesson in the
first apparently complete school, and ask how much strict retention costs.
"""
import csv
import numpy as np
from pathlib import Path
import sys
from concurrent.futures import ProcessPoolExecutor
import rotate as r


def district(j):
    fits=[]
    cls=r.Lessons
    def record(m):
        result=cls(m)
        fits.append(result)
        return result
    r.Lessons=record
    try:
        rows=r.district((6,j))
    finally:
        r.Lessons=cls
    names=np.random.default_rng([713574,6,j]).permutation(64)
    a,b=np.indices((64,64))
    c=r.triple(a,b)
    out=[]
    for cyc in [0,1]:
        saved=rows[17+cyc*6]
        assert saved[4]==16 and saved[3]==cyc and saved[2]==.005
        basis=fits[2+cyc].first
        if basis is None:
            assert saved[10]==0
            out.append([cyc,j,0,0,0,0,0,0,0,0])
            continue
        v=[0]
        for h in basis:
            v.extend([n^h for n in v])
        table=np.array([[(item>>i)&1 for i in range(3*64)] for item in v[1:]],
                       dtype=np.int8).reshape(63,3,64)[:,:,names]
        x,y,z=table[:,0],table[:,1],table[:,2]
        pass_a=1-(x[:,a]^y[:,b]^z[:,c]).mean((1,2))
        pass_i=(1+np.prod(1-2*table.mean(2),axis=1))/2
        g=(pass_a-pass_i)/2-r.COST
        exact=(pass_a==1)&(pass_i==.5)
        assert np.isclose(saved[12],g[0]) and saved[11]==exact.all()
        out.append([cyc,j,1,exact.all()*1,exact.sum(),g[0],g.min(),g.mean(),g.max(),(g>0).mean()])
    return out


if __name__=='__main__':
    dest=Path(sys.argv[1])
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows=[x for group in pool.map(district,range(512),chunksize=4) for x in group]
    r.write(dest/'repertoire.csv','cyclic district present entire perfect first worst uniform best positive'.split(),rows)
    for i in (0,1):
        a=np.array(rows)[i::2]
        print(i,a.mean(0),a[a[:,2]>a[:,3]].mean(0))

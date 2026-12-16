"""Reroll job outcomes from the same network and selectively exchange early history."""
from pathlib import Path
import sys
import numpy as np
from transfer7 import trials,N,COUNT,native,location,P
CUTS=(0,8,32,128)


def tapes(off):
    return (np.random.default_rng([34272,off]).random((8,N,COUNT))<P).astype(int)


def path(work,w,off):
    return work/"ends"/f"hist_{w}_{off}.npz"


def fit(work,w,off):
    m,u,_,_,_=trials(off,w)
    with np.load(location(work,w,off)) as r:np.testing.assert_array_equal(r["raw"],u)
    state=m.state()
    records=tapes(off)
    acts=[]
    for i in range(0,len(records),2):
        left,right=records[i:i+2]
        tests=[left]+[np.vstack([left[:k],right[k:]]) for k in CUTS]
        a=np.stack([native(m,state,z,())[0].T for z in tests])
        for j,k in enumerate(CUTS,1):
            np.testing.assert_array_equal(a[0,:,:k+1],a[j,:,:k+1])
        acts.append(a)
    np.savez_compressed(path(work,w,off),a=np.stack(acts))


if __name__=="__main__":
    fit(Path(sys.argv[1]),*map(int,sys.argv[2:]))

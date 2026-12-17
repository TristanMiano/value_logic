"""Every payment remains tied to the placement while physical later use changes."""
import sys
from pathlib import Path
import numpy as np
from courts import *
from seasons import evolve


def check(work):
    # Compare new normal-mode implementation with the pre-intervention runs.
    for h in (0,2):
        f=evolve(h,101)
        with np.load(work/'seasons'/str(h)/'101.npz') as z:
            for k in f:
                assert np.array_equal(f[k],z[k])
        rng=np.random.default_rng([387,h])
        w=rng.normal(size=F)
        v=rng.normal(size=F)
        for i in range(100):
            for flag in (-1.,0.,.5,.75,1.):
                a=simulate(h,i,1,w,v,.15,.5,1.,1.,START,flag)
                b=simulate(h,i,-1,v,w,.5,.15,1.,1.,START,flag)
                assert np.array_equal(a,-b)
                assert np.all(abs(a)<=LENS)
                if flag<0:
                    assert a[h]==0
    print('old histories identical, color and wall invariants hold',flush=True)


if __name__=='__main__':
    check(Path(sys.argv[1]))

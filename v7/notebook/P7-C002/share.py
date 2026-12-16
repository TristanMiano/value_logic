"""Can other buyers help me put a price on my own learning?"""
from pathlib import Path
import sys
import numpy as np
from retainer import records

RATES=[.12,.88,.25,.75]
PAIRS=192
EXAMPLES=64
SEED=5191177


def estimates(cash,first):
    def center(x):
        return x-x.mean(axis=0)
    x=center(cash)
    d=center(first)-x
    mu=x.mean(1,keepdims=True)
    noise=(d*d).mean()
    spread=np.var(x,axis=1,ddof=1).mean()
    shrink=np.clip(1-noise/max(spread,1.e-15),0.,1.)
    return mu,shrink,noise,spread


if __name__=='__main__':
    records(Path(sys.argv[1]),RATES,PAIRS,EXAMPLES,
            int(sys.argv[2]),SEED,'shared',1024)

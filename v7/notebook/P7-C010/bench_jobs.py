"""P7-C010. Fresh cohort, training data only."""
from pathlib import Path
import sys
import numpy as np
from bench_fit import run,LEVELS


KEYS=np.arange(24000,24512)
STEPS=(128,1024)


def train(out):
    scratch=out/'scratch'
    scratch.mkdir(exist_ok=True,parents=True)
    for m in LEVELS:
        p,f=run(KEYS,m,STEPS)
        fn=scratch/f'bench_{m}.npz'
        np.savez(fn,keys=KEYS,p=p,**{f'v{w}_{j}':a for (w,j),a in f.items()})
        print(m,flush=True)


if __name__=='__main__':
    train(Path(sys.argv[1]))

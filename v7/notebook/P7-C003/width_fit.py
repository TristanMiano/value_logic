"""Independent width cohort. P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import sys
from gardens import train

SEED=9134051
PAIRS=128
WIDTHS=(3,4,5,6,7,8,12,24)
TAGS=[(h,f) for h in WIDTHS for f in [0,1]]


def fit(work,tag):
    h,full=TAGS[tag]
    for t,u,m in train(SEED,PAIRS,2,'max',h,0.,1024,full=bool(full)):
        if t in (128,1024):
            np.savez(work/f'width_{h}_{full}_{t}.npz',u=u,w=m.w.detach().numpy())
    print(h,full,flush=True)


if __name__=='__main__':
    for tag in list(map(int,sys.argv[2:])) or range(len(TAGS)):
        fit(Path(sys.argv[1]),tag)

"""Fit a panel independently in every fork. Persist the score tables, not per-use traces."""
from pathlib import Path
import sys
import numpy as np
from reporters import init, scores, update, weights, data

SEEDS = range(22601,22729)
ACCESS = ("surgery","readout","external","ordinary")
WIDTHS = (0,4,16,64)
STEPS = (1,2,4,8,16,32,64,128,256,512,1024,1536)
LABELS = {
    "main":("base","novel",.02),
    "old":("base","familiar",.02),
    "reset":("base","reset",.02),
    "mixed":("base",.5,.02),
    "constant":("base","balanced",.02),
    "unpenalized":("base","novel",0.),
    "hold":("main","novel",0.),
    "except":("main",.5,0.),
    "withdraw":("main","balanced",.02),
    "restore":("withdraw","novel",.02),
}


def location(work, access, width):
    return work/f"report_{access}_{width}.npz"


def run(work, access, width):
    x = data(access)
    models = {"base":init(SEEDS if width else (22601,),width)}
    for _ in range(2048):
        update(models["base"],x,weights("balanced"),0.,.08)
    results = {"base":scores(models["base"],x)[:,None]}
    for name,(begin,task,ridge) in LABELS.items():
        m = tuple(a.copy() for a in models[begin])
        p = weights(task)
        trace = []
        for step in range(1,max(STEPS)+1):
            update(m,x,p,ridge,.08)
            if step in STEPS:
                trace.append(scores(m,x))
        results[name] = np.stack(trace,axis=1)
        if name in ("main","withdraw"):
            models[name] = m
    np.savez(location(work,access,width),**results)
    print(access,width,"done",flush=True)


if __name__ == "__main__":
    work = Path(sys.argv[1])
    for access in sys.argv[2:]:
        for width in WIDTHS:
            run(work,access,width)

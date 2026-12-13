"""One block is one joint draw of a split, initialization and new exams."""
import os
for key in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[key]="1"
from pathlib import Path
from functools import lru_cache
from concurrent.futures import ProcessPoolExecutor,as_completed
from time import perf_counter
import argparse
import numpy as np
from worlds import NAMES

BLOCKS=64
SPLIT=16


@lru_cache(maxsize=2)
def problem(name):
    from solve import Game
    return Game(name)


def location(folder,name,block):
    return Path(folder)/("b%03d.%s.npz"%(block,name))


def write(path,data):
    tmp=path.with_suffix(".tmp")
    with tmp.open('wb') as f:
        np.savez_compressed(f,**data)
    with np.load(tmp,allow_pickle=False) as stored:
        for k in data:
            assert np.array_equal(stored[k],data[k])
    tmp.replace(path)


def compute(folder,name,block):
    from trial import suite
    t=perf_counter()
    g=problem(name)
    data=suite(g,block)
    write(location(folder,name,block),data)
    return round(perf_counter()-t,2)


def submit(proc,folder,workers,jobs,pattern):
    start=perf_counter()
    folder=Path(folder)
    folder.mkdir(parents=True,exist_ok=True)
    todo=[(g,b) for g,b in jobs if not pattern(folder,g,b).exists()]
    print(f"{len(todo)} jobs outstanding",flush=True)
    with ProcessPoolExecutor(max_workers=workers) as ex:
        pending={ex.submit(proc,folder,g,i):(g,i) for g,i in todo}
        for j,f in enumerate(as_completed(pending),1):
            duration=f.result()
            if j<=6 or j%8==0 or j==len(todo):
                wall=perf_counter()-start
                print(f"{j}/{len(todo)} after {wall:.1f}s, {pending[f]} in {duration}s",
                      flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--start",type=int,default=0)
    p.add_argument("--stop",type=int,default=BLOCKS)
    args=p.parse_args()
    jobs=[(g,b) for b in range(args.start,args.stop) for g in NAMES]
    submit(compute,args.folder,args.workers,jobs,location)

"""Independent populations with common-random-number treatments."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import time
import argparse
import numpy as np
from maturation import TASKS,simulate
from support import save_means,stamp


def go(src,dest,key,ns,ids,names,layers,tag,jobs,pilot):
    work = [(src,n,i,key,names,layers,pilot) for i in ids for n in ns]
    t = time.perf_counter()
    rows = []
    genomes = []
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,(r,g) in enumerate(pool.map(simulate,work)):
            rows.extend(r)
            genomes.append(np.stack([g[name] for name in names]))
            if j%8==0 or j==len(work)-1:
                print(j+1,len(work),round(time.perf_counter()-t,3),flush=True)
    stamp(dest,tag,genomes=np.stack(genomes),names=names,
          **{k:[r[k] for r in rows] for k in rows[0]})
    save_means(dest,tag,rows,('size','task','at'))


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--jobs',type=int,default=8)
    p.add_argument('--key',type=int,default=6019)
    q = p.parse_args()
    if q.pilot:
        go(q.root,q.dest,q.key,[12,16],range(6),list(TASKS),('free','license','steep'),'brood0',q.jobs,True)
    else:
        go(q.root,q.dest,q.key,[14,18],range(400,496),list(TASKS),('free','license','steep'),'brood',q.jobs,False)

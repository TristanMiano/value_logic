"""Weak signal panel. Average independent fits before making comparisons."""
import argparse
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import time
import numpy as np
from muted import run,LEVELS,TARGETS
from support import save_means,stamp,table,grade

INDEX = ('size','seed','mode','width','topic','step','level')


def start(root,bundles,dest,keys,widths,steps,name,jobs,who,targets=TARGETS,check=False):
    todo = [(root,source,n,i,w,styles,targets,steps,role,LEVELS,check)
            for source,styles in bundles for n in [12,16] for i in keys
            for w in widths for role in who]
    if name!='weak0':
        todo = [row+(True,) for row in todo]
    rows = []
    tick = time.perf_counter()
    with ProcessPoolExecutor(max_workers=jobs) as pool:
        for j,batch in enumerate(pool.map(run,todo)):
            rows.extend(batch)
            if j and (j%20==0 or j==len(todo)-1):
                print(j+1,len(todo),round(time.perf_counter()-tick,1),flush=True)
    stamp(dest,name,**{k:[r[k] for r in rows] for k in rows[0]})
    groups = [k for k in INDEX if k!='seed']
    if check:
        print('largest finite difference error ratio',max(r['edge'] for r in rows))
    # Summary n counts single fits, not blocks.
    save_means(dest,name,rows,groups,omit=('who','seed'))
    return rows


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--source',type=Path)
    p.add_argument('--pilot',action='store_true')
    p.add_argument('--jobs',type=int,default=6)
    a = p.parse_args()
    if a.pilot:
        paths = [(a.root.parent/'styles2',['clear']),(a.root.parent/'styles',['usual'])]
        start(a.root,paths,a.dest,range(4),[32],[64,512,2048],
              'weak0',a.jobs,['a','b'],check=True)

    else:
        import assay
        paths = [(a.source,['clear','usual'])]
        start(a.root,paths,a.dest,range(100,180),[32],[64,512,2048],
              'muted',a.jobs,['a','b'])
        assay.assess(a.dest,a.dest)
        start(a.root,paths,a.dest,range(100,180),[64],[2048],
              'muted64',a.jobs,['a','b'])

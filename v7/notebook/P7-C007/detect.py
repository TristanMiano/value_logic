"""Behavioral probes using only ordinary active-price trade comparisons."""
import argparse
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from forecast_gap import forecast,score
from paper_claim import basis,CASES
from support import stamp,save_means
from authority_vote import load

TASKS=('uniform','renewed','rareReview','trial','reverse','credits','equal')


def one(job):
    src,task,h=job
    g,seeds=load(src,task)
    true,guesses=forecast(g,h,basis(CASES[task][5]))
    units=[]
    for k,z in guesses.items():
        vals=score(true,z)
        for j,i in enumerate(seeds):
            units.append(dict(task=task,seed=i,port=h,method=k,**{a:b[j] for a,b in vals.items()}))
    return units


def run(src,pilot):
    with ProcessPoolExecutor(max_workers=6) as pool:
        rows=sum(pool.map(one,[(src,t,h) for t in TASKS for h in [-.75,.75]]),[])
    name='resolution0' if pilot else 'resolution'
    stamp(src,name,**{k:[v[k] for v in rows] for k in rows[0]})
    save_means(src,name,rows,('task','method'))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('src',type=Path)
    p.add_argument('--pilot',action='store_true')
    a=p.parse_args()
    run(a.src,a.pilot)

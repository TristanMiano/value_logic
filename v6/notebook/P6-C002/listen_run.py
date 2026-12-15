"""Batch the prespecified reader runs. Run from this folder, use a fresh path."""
from listen import KINDS, fit, measure
from multiprocessing import Pool
import argparse
import csv
import numpy as np


def one(seed):
    p,o=fit(seed)
    rates=measure(p,o)
    ans=[]
    for j,name in enumerate(KINDS+['triangle']):
        ans.append(dict(seed=seed,arm=name,orientation=o,scale=p.scale,
                        offset=p.offset,**{k:float(v[j]) for k,v in rates.items()}))
    # Portable reconstruction on full test coordinates, including half steps.
    policy=p(np.arange(1,256)/256.)
    return ans,policy


def run(filename,workers):
    seeds=range(210501,210565)
    responses=[]
    with open(filename,'x',newline='') as stream,Pool(workers) as pool:
        for i,(answers,q) in enumerate(pool.imap(one,seeds)):
            if i==0:
                out=csv.DictWriter(stream,fieldnames=list(answers[0]),lineterminator='\n')
                out.writeheader()
            out.writerows(answers)
            stream.flush()
            responses.append(q)
            if (i+1)%8==0: print(i+1,flush=True)
    # Larger output for local verification, regenerated on demand.
    with open(filename+'.npy','xb') as table:
        np.save(table,np.array(responses))


if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('out')
    a.add_argument('--workers',type=int,default=4)
    args=a.parse_args()
    run(args.out,args.workers)

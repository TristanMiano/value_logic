"""Frozen operator comparison. Use one process per seed group if desired."""
import os
for var in ("OPENBLAS_NUM_THREADS","OMP_NUM_THREADS","MKL_NUM_THREADS"):
    os.environ[var]="1"
from jobs import Arm, first_order, train
from prices_test import held, recover, exact, depth, edits
from jobs_pilot import pilot
from hedged import train_centered
import csv
import argparse
import numpy as np


def experiments(seed):
    names=("paid","three","four","four_tied","varied")
    arms=[Arm(seed,name.split("_")[0],name.endswith("_tied"),t)
          for name in names for t in (False,True)]
    _,models=next(train_centered(arms,widths=[32],steps=2048,batch=64,activation="relu"))
    _,raw=next(train(arms[4:6],widths=[32],steps=2048,batch=64,activation="relu"))
    for i,f in enumerate(models+raw):
        name=f.arm.name if i<len(models) else "raw"
        a=f.arm
        axes=recover(a) if not a.tied else a.o
        # Raw uses directions from separate exact calibration, as an
        # optimistic diagnostic. No model gets the directions as inputs.
        yield row(seed,a,name,f,axes)
        if name=="four":
            yield row(seed,a,"omit",first_order,axes)
            yield row(seed,a,"spectral",exact(a,axes),axes)


def row(seed,a,name,f,axes):
    r=pilot(f,a,n=1024)
    results=dict(seed=seed,arm=name,twin=int(a.twin),**held(f,a),
                 **edits(f,a,axes),**depth(f,a),single=r[6],bit=r[7],
                 parity=r[8],probe=r[9],soft=r[3],calibration=r[1])
    return {k:format(v,".12g") if isinstance(v,(np.floating,float)) else v
            for k,v in results.items()}


def run(seed):
    rows=list(experiments(seed))
    assert len(rows)==16
    print(seed,"done",flush=True)
    return rows


def main():
    p=argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--workers",type=int,default=1)
    p.add_argument("--first",type=int,default=65001)
    p.add_argument("--n",type=int,default=24)
    a=p.parse_args()
    from multiprocessing import Pool
    seeds=list(range(a.first,a.first+a.n))
    writer=None
    with Pool(a.workers) as pool,open(a.out,"x",newline="") as file:
        for rows in pool.imap(run,seeds):
            if writer is None:
                writer=csv.DictWriter(file,fieldnames=rows[0].keys(),lineterminator="\n")
                writer.writeheader()
            writer.writerows(rows)
            file.flush()


if __name__=="__main__":
    main()

"""Evaluate fitted noisy critics. See sampled_freeze.md for comparisons."""
from pathlib import Path
import csv
import os
import argparse
for var in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[var]="1"

import numpy as np
from market import Fit, Spec, rotation
from sampled import Mode, sample_train, save, variance
from market_tests import discover, market_test, mirror_test, single_change, graft
from market_summary import read, ci

EXPERIMENTS={
    "main":(32,4,("change","cash","unpaired","ask")),
    "short":(32,1,("change","cash")),
    "more":(128,1,("change","cash")),
}
FIRST=63001
N=32
PACK=4


def measures(f):
    J,g=discover(f)
    s=market_test(f,J,g)
    o=market_test(f,J,g,False)
    c=single_change(f,J,g)
    a=graft(f,g)
    m=mirror_test(f,J,g)
    row={**s,"ordinary":o["rms"],"ordinary_job":o["job"],"mse":s["rms"]**2}
    row.update({k:c[k] for k in ("contrast","single_rms","report_only","with_baseline")})
    row.update({k:a[k] for k in ("raw","raw_loss","ref","ref_loss","random","clean",
                               "clean_loss","recipient_loss","price")})
    row.update({k:m[k] for k in ("mirror_job","match_0.005","gap")})
    return row


def one_block(path, run, first, replay=False):
    chunks,epochs,names=EXPERIMENTS[run]
    modes=[Mode(s,name) for name in names for s in range(first,first+PACK)]
    archive=path / f"{run}_{first}.npz"
    if replay:
        with np.load(archive) as pack:
            fits=[Fit(Spec(m.seed,"one"),rotation(m.seed),
                      *(pack[k][i] for k in ("u","b","a","intercept")))
                  for i,m in enumerate(modes)]
    else:
        _,fits=next(sample_train(modes,chunks=chunks,epochs=epochs))
        assert len(fits)==len(modes) and all(np.isfinite(f.u).all() for f in fits)
        save(archive,fits)
    rows=[]
    v={s:variance(s) for s in range(first,first+PACK)}
    for m,f in zip(modes,fits):
        row={"condition":run+"_"+m.signal,"seed":m.seed,
             "label_mse":v[m.seed][m.signal],**measures(f)}
        rows.append(row)
    return rows


def run_exp(path, replay=False):
    path.mkdir(parents=True,exist_ok=True)
    rows=[]
    for group in EXPERIMENTS:
        for first in range(FIRST,FIRST+N,PACK):
            rows.extend(one_block(path,group,first,replay))
            print(group,first,"fits measured",len(rows),flush=True)
    with open(path/"sampled.csv","w",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k:x if k in ("seed","condition") else f"{x:.10g}" for k,x in row.items()})


def show(path):
    groups=read(path)
    cash,change=groups["main_cash"],groups["main_change"]
    print("Paired cash minus signed target")
    for key in ("label_mse","mse","job","report_acc","contrast","ref","ref_loss"):
        print(key,ci(cash[key]-change[key]))
    keys="label_mse rms mse role_fraction report_acc job contrast raw ref ref_loss clean".split()
    print("Condition",*keys)
    for name,d in groups.items():
        print(name,*[f"{d[k].mean():.6g}" for k in keys])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path)
    p.add_argument("--replay",action="store_true")
    args=p.parse_args()
    if args.out:
        run_exp(args.out,args.replay)
    else:
        show(Path(__file__).with_name("sampled.csv"))

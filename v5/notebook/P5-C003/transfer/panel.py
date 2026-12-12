"""Reduce completed blocks, choose only on first sixteen and archive group results.

The summary file contains no model weights, loss curves, individual positions
or per-beneficiary records. It keeps the units of replication for comparisons.
"""
from pathlib import Path
import argparse
import csv
import numpy as np
from run import location, BLOCKS, SPLIT, write
from solve import Game, NAMES
from prizes import teachers, EXAM
from trial import DIAG, CONTROLS


HERE=Path(__file__).resolve().parent
ARCHIVE=HERE/"panel.npz"
CHOICES=HERE/"selected.csv"
C=len(CONTROLS)
M=128
F=len(EXAM)
KEYS=("cash","first","mse","best","random","diag","ctl","fold")
FIELDS=("game","test","id","name")
DEST=("seven","five","all","forecast","alignment","own","control")


def by_family(v):
    assert v.shape[-1]==48*F
    return v.reshape((*v.shape[:-1],F,48)).mean(axis=-1)


def summary(group):
    data={}
    for key in KEYS:
        v=group[key]
        assert np.all(np.isfinite(v))
        if key in ("best","random","cash"):
            v=by_family(v)
        elif key in ("mse","first"):
            v=by_family(v)[:,:-1].mean(axis=-1)
        data[key]=v.astype(np.float32) if key!="fold" else v.astype(np.int16)
    assert data["cash"].shape==(C+M,F)
    assert data["diag"].shape==(M,len(DIAG))
    assert np.min(data["first"])>-1.e-6
    assert np.min(data["best"]-data["random"])>0.
    assert np.max(data["cash"]-data["best"])<1.e-6
    return data


def collect(folder,end):
    result={k:[] for k in KEYS}
    for b in range(end):
        rows=[]
        for g in NAMES:
            with np.load(location(folder,g,b),allow_pickle=False) as f:
                rows.append(summary(f))
        for k in KEYS:
            result[k].append([r[k] for r in rows])
    data={k:np.array(x) for k,x in result.items()}
    data["names"]=np.array([list(CONTROLS)+teachers(Game(g))[1] for g in NAMES])
    data["worlds"]=np.array(NAMES)
    data["families"]=np.array(EXAM)
    data["predictors"]=np.array(DIAG)
    return data


def early(data):
    val=data["cash"][:SPLIT].astype(float).mean(axis=0)
    t=val[:,C:]
    diag=data["diag"][:SPLIT].astype(float).mean(axis=0)
    scores=[t[:,:,:-1].mean(2),t[:,:,:5].mean(2),t.mean(2)]
    scores.extend(diag[:,:,DIAG.index(k)] for k in ("pair","alignment","own"))
    picks=[C+np.argmax(s,axis=1) for s in scores]
    picks.append(np.argmax(val[:,:C,:-1].mean(2),axis=1))
    return dict(zip(DEST,picks))


def rows(data):
    picks=early(data)
    return [dict(game=name,test=k,id=int(ix[i]),name=data["names"][i,ix[i]])
            for i,name in enumerate(NAMES) for k,ix in picks.items()]


def save_picks(data,path=CHOICES):
    with path.open("x",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,FIELDS,lineterminator="\n")
        w.writeheader()
        w.writerows(rows(data))


def check(data,path=CHOICES):
    with path.open("r",encoding="utf-8",newline="") as f:
        locked=list(csv.DictReader(f))
    assert rows(data)==[{**r,"id":int(r["id"])} for r in locked]


def read(path=ARCHIVE):
    with np.load(path,allow_pickle=False) as f:
        data={k:a.astype(float) if a.dtype.kind=="f" else a for k,a in f.items()}
    assert data["cash"].shape==(BLOCKS,len(NAMES),C+M,F)
    assert tuple(data["worlds"])==NAMES and tuple(data["predictors"])==DIAG
    assert tuple(data["families"])==EXAM
    check(data)
    return data


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("folder",type=Path)
    p.add_argument("--select",action="store_true",help="first 16 groups only")
    p.add_argument("--output",type=Path,default=ARCHIVE)
    args=p.parse_args()
    data=collect(args.folder,SPLIT if args.select else BLOCKS)
    if args.select:
        if CHOICES.exists():
            check(data)
        else:
            save_picks(data)
        print("locked",CHOICES)
    else:
        check(data)
        write(args.output,data)
        read(args.output)
        print("verified",args.output,args.output.stat().st_size)

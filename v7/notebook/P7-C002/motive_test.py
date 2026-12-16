"""Frozen coupled finite-history checks. See motive_plan.md."""
from pathlib import Path
import sys
import numpy as np
from motive_paths import one, LABELS
from school import save

COUNT = 2048


def grid():
    for j, e in enumerate((.02,.08)):
        for i,n in enumerate((1,2,4,8,16)):
            yield f"ordinary{j}_{n}",.25,n,e,0.,49301+5*j+i
        yield f"decay{j}",10*(1-.975**(1/8)),1,e,0.,49304+5*j
    for j,s in enumerate((.20,.56)):
        for step in (.25,.40,.455):
            yield f"replay{j}_{int(step*1000)}",step,1,.002,s,49311+j


def fresh():
    all_runs = {}
    for name,rate,n,e,s,seed in grid():
        tmax = 32768//n
        series = one(rate,n,.15,e,s,tmax,COUNT,seed)
        avg = series.mean(0)
        err = series.std(0,ddof=1)/np.sqrt(COUNT)
        for i in range(len(LABELS)):
            if np.isin(series[:,i],[0.,1.]).all():
                p = (avg[i]*COUNT+1)/(COUNT+2)
                err[i] = max(err[i],np.sqrt(p*(1-p)/COUNT))
        assert np.isclose(avg[1]-avg[0],avg[2])
        all_runs[name] = series
        yield dict(name=name,rate=rate,batch=n,fee=.15,e=e,s=s,T=tmax,reps=COUNT,seed=seed,
                   **dict(zip(LABELS,avg)),**dict(zip([k+"_se" for k in LABELS],err)))
    for i in range(2):
        for a,b in [(f"replay{i}_455", f"replay{i}_250"),
                    (f"decay{i}",f"ordinary{i}_8")]:
            diff = all_runs[a]-all_runs[b]
            yield dict(name=a+" less "+b,rate="",batch="",fee=.15,e="",s="",T="",reps=COUNT,seed="",
                       **dict(zip(LABELS,diff.mean(0))),
                       **dict(zip([k+"_se" for k in LABELS],diff.std(0,ddof=1)/np.sqrt(COUNT))))


def tests(rows):
    d = {p["name"]:p for p in rows}
    spec = [
        ("1","ordinary0_1","high_b", -1,.03),
        ("2","ordinary0_8","gap",1,.90),
        ("3","ordinary1_8","gap",-1,.05),
        ("4","decay0","gap",1,.90),
        ("5a","replay0_250","out_of_low",1,.95),
        ("5b","replay0_250","reached_high",-1,.10),
        ("6","replay1_250","low_b",1,.85),
        ("7","replay0_455 less replay0_250","low_b",1,.08),
        ("8","ordinary0_8","high_fee",1,.06),
    ]
    for item,name,label,sign,target in spec:
        value,err = d[name][label],d[name][label+"_se"]
        yield dict(test=item,name=name,label=label,sign=sign,target=target,estimate=value,
                   se=err,margin=sign*(value-target)-3*err,hit=int(sign*(value-target)>3*err))


if __name__ == "__main__":
    out = Path(sys.argv[1])
    rows = list(fresh())
    save(out/"motive_tests.csv",tests(rows))
    save(out/"motive_fresh.csv",rows)

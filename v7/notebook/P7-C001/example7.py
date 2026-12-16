"""Trace one branch of the capacity test with the same later market."""
from pathlib import Path
from itertools import product
import numpy as np
import sys,csv


def rows(work):
    with np.load(work/"varied"/"7407.npz") as d:
        actions=np.array(list(product(range(11),repeat=2)))
        cost=.005*((actions>=3).astype(int)+(actions==7)).sum(1)
        labels=("pass","raw","facts","win","lose","A32","B32","blend","C32","A96","B96")
        for k in ("given32","given96"):
            v=np.where(cost<=.0100001,d[k]-cost,-np.inf)
            for j,goal in enumerate(("more","fewer")):
                plans=v[j,0].round(11).argmax(-1)
                for i in (0,1):
                    for q,p in enumerate(plans):
                        m,t=v[j,:,i,p]
                        yield dict(seed=7407,arm=k,goal=goal,erase=i,plan_for_erase=q,
                               first=labels[actions[p,0]],second=labels[actions[p,1]],
                               market=m,test=t,net=t-i*.04)


def check_contrasts(out):
    with (out/"capacity_units.csv").open() as f:data=list(csv.DictReader(f))
    for tag in ("given32","given96"):
        panel=[r for r in data if r["arm"]==tag]
        assert len(panel)==64
        counts=[]
        for limit in (0,.005,.01,.02,.04):
            results=[0,0]
            for p in panel:
                if all((2*float(p[f"joint{i}"])-1)*(float(p[f"realized{i}"])-.04)>limit
                       for i in (0,1)):
                    results[int(float(p["diverge"]))]+=1
            counts.append(results)
        print(tag,counts)


if __name__=="__main__":
    check_contrasts(Path(sys.argv[2]))
    a=list(rows(Path(sys.argv[1])))
    with (Path(sys.argv[2])/"example.csv").open("w",newline="") as f:
        table=csv.DictWriter(f,fieldnames=a[0],lineterminator="\n")
        table.writeheader()
        table.writerows(a)

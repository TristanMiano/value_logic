"""Enumerate all assignments of short schedules to two instructions or the inherited rule."""
from itertools import product
from pathlib import Path
import csv
import sys
import numpy as np
from policy_cost import conditional,distortion,phi,cdf


def verify():
    rng = np.random.default_rng(446358)
    checked = 0
    for length in range(2,8):
        for v in range(6):
            x,y = rng.integers(0,11,(2,length))/10
            decisions = np.array(list(product(range(3),repeat=length)))
            acts = np.broadcast_to(y,decisions.shape).copy()
            for k in (0,1):
                rows = decisions==k
                menu = np.sum(x[None,:]*rows,1)/np.maximum(1,rows.sum(1))
                acts = np.where(rows,menu[:,None],acts)
            direct = np.min(.5*np.mean((x-acts)**2,1))
            assert abs(direct-conditional(x[None],y[None])[0])<1.e-12
            u = acts[~(decisions==2).any(1)]
            for key in ("flat","low","high"):
                direct = np.min(np.mean(phi(x,key)-phi(u,key)-(x-u)*cdf(u,key),1))
                assert abs(distortion(x[None],key)[0]-direct)<1.e-12
            checked += 1
    print(checked,"assignment problems with and without fallback")


def compare(work):
    def inputs(n):
        with (work/(n+".csv")).open(encoding="utf-8") as f:
            return list(csv.DictReader(f))
    identity = lambda row:(row["site"],row["role"])
    archive = {identity(d):d for n in ("succession","succession_opposed") for d in inputs(n)
               if d["k"]=="2" and d["width"]=="16"}
    for d in inputs("policy_cost"):
        if d["variant"] in ("reference","credit_1.0"):
            asked = "share" if d["variant"]=="reference" else "aware"
            assert abs(float(archive[identity(d)][asked])-float(d["share"]))<1e-9
    for d in inputs("succession_use"):
        if d["k"]=="2" and d["credit"] in ("0","1"):
            asked = "share" if d["credit"]=="0" else "aware"
            assert abs(float(archive[identity(d)][asked])-float(d["share"]))<1e-9


if __name__=="__main__":
    verify()
    compare(Path(sys.argv[1]))

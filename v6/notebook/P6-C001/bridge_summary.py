"""Cluster the two orientations of each training seed."""
import csv
import sys
import numpy as np
from scipy.stats import beta,t


def read(path):
    with open(path) as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==24*2*9
    by={}
    for row in rows:
        i,j=int(row["seed"])-93101,int(row["twin"])
        for k,v in row.items():
            if k in ("seed","rule","twin"):
                continue
            arr=by.setdefault(row["rule"],{}).setdefault(k,np.full((24,2),np.nan))
            assert np.isnan(arr[i,j])
            arr[i,j]=float(v)
    assert all(np.isfinite(v).all() for x in by.values() for v in x.values())
    return by


def report(full):
    r={k:{j:z.mean(1) for j,z in g.items()} for k,g in full.items()}
    a=r["tight_self"]
    for name,delta in [
        ("self pairs",r["tight_localself"]["lost"]-a["lost"]),
        ("paid pairs",r["tight_within"]["lost"]-r["tight_across"]["lost"]),
        ("self vs base",r["tight_base"]["lost"]-a["lost"])]:
        radius=delta.std(ddof=1)*t.ppf(1-.05/6,23)/np.sqrt(24)
        print(name,np.round([delta.mean(),delta.mean()-radius,delta.mean()+radius],6))
    def passed(x):
        return (x["lost"]<.05)&(x["allpass"]>=.80)&(x["downstream"]<.20)
    ok=passed(a)
    n,k=len(ok),int(sum(ok))
    print("passed",k,n,"limits",beta.ppf(.025,k,n+1-k) if k else 0,
           beta.ppf(.975,k+1,n-k) if k<n else 1.)
    for keys in ["primitive previous mismatch correct lost loss margin",
                 "allpass downstream other false gap excursion ends breaks"]:
        print(keys)
        for name,stats in r.items():
            print(name,*[format(stats[k].mean(),".5g") for k in keys.split()],
                  int(passed(stats).sum()))
    for marker,cut in [("excursion",.6),("gap",.25)]:
        for key in ["tight_base","tight_point","tight_self","more_self"]:
            x=full[key]
            print(marker,key,"predicted useful rows",np.bincount(
                (2*(x[marker]<cut)+passed(x)).astype(int).ravel(),minlength=4))


if __name__=="__main__":
    report(read(sys.argv[1]))

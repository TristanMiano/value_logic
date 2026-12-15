"""One row per paired partition, model and initialization."""
import csv
import sys
import numpy as np
from scipy.stats import t


def means(path):
    with open(path) as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==80*3
    data={}
    for r in rows:
        for key,v in r.items():
            if key in ("seed","name"):
                continue
            a=data.setdefault(r["name"],{}).setdefault(key,np.full(80,np.nan))
            i=int(r["seed"])-82101
            assert np.isnan(a[i])
            a[i]=float(v)
    for x in data.values():
        assert all(np.isfinite(v).all() for v in x.values())
        for prefix in ("early_","late_"):
            assert np.max(abs(x[prefix+"rest"]+x[prefix+"separate"]-x[prefix+"natural"]))<1.e-9
    return data


def report(d):
    def diff(a,m=4):
        n=len(a)
        se=a.std(ddof=1)/np.sqrt(n)
        r=t.ppf(1-.05/(2*m),n-1)*se
        print(*np.round([a.mean(),a.std(ddof=1),a.mean()-r,a.mean()+r],5),
              format(min(1.,2*m*t.sf(abs(a.mean()/se),n-1)),".4g") if se else "constant")
    cells=d["cells8"]
    for a,b in [("first","original"),("first","fixed"),("late_partial","late_smallfoil"),
                ("late_separate","late_natural")]:
        print(a,b,end=" ")
        diff(cells[a]-cells[b])
    for group in ["boards original first last other fixed rotate raw small engineered",
                  "first_rank first_outside first_rmse first_ols last_rank last_outside last_rmse last_ols",
                  "early_natural early_separate early_rest early_partial early_smallfoil early_aligned early_altsign",
                  "late_natural late_separate late_rest late_partial late_smallfoil late_aligned late_altsign late_share"]:
        print(group)
        for name,x in d.items():
            print(name,*["%.5g(%.3g)"%(x[k].mean(),x[k].std(ddof=1)) for k in group.split()])
    for k in ("other","rotate","last"):
        print("first minus",k,end=" ")
        diff(cells["first"]-cells[k],1)


if __name__=="__main__":
    report(means(sys.argv[1]))

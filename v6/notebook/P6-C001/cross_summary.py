"""Aggregate within run before any paired comparison."""
import numpy as np
import csv,sys
from scipy.stats import t
from crossover import NAMES

def data(path):
    rows=list(csv.DictReader(open(path)))
    seeds=range(133001,133065)
    n=len(seeds)
    assert len(rows)==n*len(NAMES)
    result={}
    for name in NAMES:
        part=[r for r in rows if r["name"]==name]
        assert [int(r["seed"]) for r in part]==list(seeds)
        result[name]={k:np.array([float(r[k]) for r in part]) for k in part[0] if k not in ("seed","name")}
        assert all(np.isfinite(a).all() for a in result[name].values())
    return result

def contrast(x,k):
    sd=x.std(ddof=1)
    se=sd/np.sqrt(len(x))
    r=t.ppf(1-.05/(2*k),len(x)-1)*se
    print(*np.round([x.mean(),sd,x.mean()-r,x.mean()+r],6),
          "%.4g"%min(1.,2*k*t.sf(abs(x.mean()/se),len(x)-1)) if sd else "constant")

def report(d):
    h,l,t,c=NAMES[:4]
    for field,pairs in (("paid5",[(h,l),(c,t),(h,t),(c,l)]),
                        ("protected5",[(h,l),(c,t)])):
        for i,j in pairs:
            print(field,i,j,end=" ")
            contrast((d[i][field]-d[j][field])*(-1 if field=="paid5" else 1),6)
    for field in ("paid5 half5 acc1 acc2 acc3 acc5 acc9 four5 protected5",
                  "ordinary2 ordinary3 ordinary5 matched5 old_equal5 opposite5 same5 fraction5"):
        print(field)
        for name,r in d.items():
            print(name,*["%.5f"%r[k].mean() for k in field.split()])
    for i,j in ((h,c),(h,"buy_plain"),(c,"direct_plain"),(h,"buy_cal"),(c,"direct_cal"),(h,"add")):
        print("exploratory paid",i,j,end=" ")
        contrast(d[j]["paid5"]-d[i]["paid5"],1)
    for name,r in d.items():
        print(name,"acc <= .55, >= .9 and protected >= .8",
              (r["acc5"]<=.55).sum(),(r["acc5"]>=.90).sum(),(r["protected5"]>=.8).sum())

if __name__=="__main__":
    report(data(sys.argv[1]))

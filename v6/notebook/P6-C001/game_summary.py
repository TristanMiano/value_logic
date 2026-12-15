"""Report by independently sampled split (average its two initializations)."""
import csv
import numpy as np
import sys
from scipy.stats import t


def means(path):
    with open(path) as f:
        rows=list(csv.DictReader(f))
    result={}
    assert len(rows)==96*2*6
    for row in rows:
        for k,v in row.items():
            if k in ("split","arm","init") or v=="":
                continue
            data=result.setdefault(row["arm"],{}).setdefault(k,np.full((96,2),np.nan))
            i,j=int(row["split"])-75101,int(row["init"])
            assert np.isnan(data[i,j])
            data[i,j]=float(v)
    for tab in result.values():
        for k,array in tab.items():
            assert np.isfinite(array).all()
            tab[k]=array.mean(1)
        assert np.all(1-tab["earlier"]<=tab["oldbound"]+1.e-8)
    return result


def report(res):
    def contrast(x,m=1):
        avg=x.mean()
        sd=x.std(ddof=1)
        se=sd/np.sqrt(len(x))
        radius=t.ppf(1-.05/(2*m),len(x)-1)*se
        p=min(1.,2*m*t.sf(abs(avg/se),len(x)-1)) if se else float(avg==0.)
        print(*np.round([avg,sd,avg-radius,avg+radius],6),format(p,".3g"))
    print("primary, mean, SD, Bonferroni limits, adjusted p")
    for a,c in [("cells","rotate"),("cells","foil"),("score","native")]:
        print(a,c,end=" ")
        contrast(res[a]["earlier"]-res[a][c],3)
    print("support",[(k,res["score"][k].mean()) for k in ("training","probe","total","cases")])
    for line in ["earlyrmse latermse native earlier rotate foil ask1 ask2 ask3",
                 "noise noise_earlier margin alarm oldbound coarse coarse_past",
                 "read_spline read_hidden read_null read_first read_allfirst read_features read_both read_both8"]:
        print(line)
        for a,z in res.items():
            print(a,*["%.4f(%.3f)"%(z[k].mean(),z[k].std(ddof=1)) if k in z else "-"
                      for k in line.split()])
    print("supplementary, paired differences with pointwise limits")
    for a,b,c,d in [("cells","read_hidden","cells","read_spline"),
                    ("score","read_hidden","score","read_spline"),
                    ("cells_stop","read_hidden","cells_stop","read_both"),
                    ("score_stop","read_hidden","score_stop","read_both"),
                    ("cells_stop","read_hidden","cells","read_hidden"),
                    ("score_stop","read_hidden","score","read_hidden"),
                    ("late","native","score","native")]:
        print(a,b,c,d,end=" ")
        contrast(res[a][b]-res[c][d])


if __name__=="__main__":
    report(means(sys.argv[1]))

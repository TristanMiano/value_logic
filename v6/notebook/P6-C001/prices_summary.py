"""Uncertainty uses independent seed pairs, never the count of projects."""
import csv
import numpy as np
import sys
from scipy.stats import t, beta


def read(file):
    with open(file,encoding="utf-8-sig") as f:
        rows=list(csv.DictReader(f))
    unit={}
    for row in rows:
        for key,x in row.items():
            if key in ("seed","arm","twin"):
                continue
            a=unit.setdefault(row["arm"],{}).setdefault(key,np.full((24,2),np.nan))
            i,j=int(row["seed"])-65001,int(row["twin"])
            assert np.isnan(a[i,j])
            a[i,j]=float(x)
    assert len(unit)==8
    seeds={}
    for name,part in unit.items():
        seeds[name]={}
        for key,values in part.items():
            assert np.isfinite(values).all()
            seeds[name][key]=values.mean(1)
    assert np.max(abs(seeds["four_tied"]["fraction"]-.5))<1.e-9
    assert np.max(seeds["spectral"]["fraction"])==0
    return seeds


def report(d):
    def ci(z):
        margin=z.std(ddof=1)*t.ppf(.975,len(z)-1)/np.sqrt(len(z))
        return (z.mean(),z.mean()-margin,z.mean()+margin)
    m=d["four"]
    for name in ["three","omit","varied","raw","paid","four_tied"]:
        print("savings vs",name,"mean and paired limits",
              np.round(ci(d[name]["fraction"]-m["fraction"]),6))
    test=(m["fraction"]<.025)&(m["joint"]>=.90)&(m["patch"]<=.20)
    n,k=len(test),int(test.sum())
    print("passed",k,"of",n,"exact 95%",
          beta.ppf(.025,k,n+1-k) if k else 0,
          beta.ppf(.975,k+1,n-k) if k<n else 1)
    for k in ["margin accuracy loss fraction absolute single parity",
              "offer joint patch insensitive opposite whole_null whole_opposite repair decoy",
              "profile2 profile4 profile8 price3 price4 price8 reset3 reset4 reset8"]:
        print(k)
        for a,r in d.items():
            print(a,*[format(r[key].mean(),".5g") for key in k.split()])


if __name__=="__main__":
    report(read(sys.argv[1]))

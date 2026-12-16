"""Read the frozen contract experiment, all ten contrasts, no seed exclusions."""
import argparse
import csv
from pathlib import Path
import numpy as np
from scipy.stats import beta, t
from lessons import read, SIZES
from receipts import by_cell, pilot, choose, FEE, QS, LOOKS, paired


def cell(x):
    return int(np.flatnonzero(np.isclose(QS,x))[0])


def outcomes(d, key):
    a = by_cell(d,key,"A")
    l = by_cell(d,key,"L")
    i = cell(.1)
    j = cell(.2)
    k = SIZES.index(512)
    h = SIZES.index(64)
    _, m, test = list(pilot(d,"A",i,key))[-1]
    choices = choose(m,test)[0]
    first = (choices[:,h,:2] == 3).all(1)
    floor = np.minimum(l["a_ben"],l["b_ben"])
    contrasts = [
        (l["own_pair"][0,-1,:,k],l["own_pair"][0,0,:,k]),
        (floor[0,-1,:,k]-FEE,np.zeros(len(first))),
        (a["same_seller"][0,-1,:,h],a["same_seller"][i,-1,:,h]),
        (a["joint"][i,-1,:,h],first.astype(float)),
        (a["joint"][j,-1,:,h],a["joint"][j,-1,:,k])]
    return contrasts, a, l


def bounds(v, alpha=.05/10):
    # X=1,-1,0. Bound the two discordance probabilities separately.
    # Two tails and two categories with Bonferroni.
    n = len(v)
    def ci(k):
        lo = beta.ppf(alpha/4, k, n-k+1) if k else 0.
        hi = beta.ppf(1-alpha/4, k+1, n-k) if k<n else 1.
        return lo,hi
    p, q = ci((v==1).sum()), ci((v==-1).sum())
    return max(-1,p[0]-q[1]),min(1,p[1]-q[0])


def interval(x, alpha=.05/10):
    delta = x.std(ddof=1)*t.ppf(1-alpha/2,len(x)-1)/np.sqrt(len(x))
    return x.mean()-delta, x.mean()+delta


def table(contrasts):
    for k, ((a,b),size) in enumerate(zip(contrasts,[.5,.015,.3,.65,.6]),1):
        v = a-b
        lo,hi = interval(v)
        b_lo,b_hi = bounds(v) if k!=2 else ("","")
        yield dict(prediction=k, n=len(v), a=a.mean(), b=b.mean(), effect=v.mean(),
                   sd=v.std(ddof=1), low=lo,high=hi,b_low=b_lo,b_high=b_hi,
                   forecast=size, clears=int(lo>size))


def save(path, rows):
    with open(path,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: format(v,".9g") if isinstance(v,(float,np.floating)) else v
                        for k,v in row.items()})


def primary(src, target):
    rows, paired_effects, detail = [], [], []
    for game in ("lines","count"):
        d = read(src,game,"control",32,101,64)
        key = (game,101,32,True)
        contrasts,a,l = outcomes(d,key)
        for row in table(contrasts):
            rows.append(dict(game=game,**row))
        for i in range(64):
            values = {f"p{j+1}":(y-x)[i] for j,(y,x) in enumerate(contrasts)}
            paired_effects.append(dict(game=game,group=101+i,**values))
        for label,curves in (("A",a),("L",l)):
            for i,q in enumerate(QS if label=="A" else [0]):
                for k,n in enumerate(SIZES):
                    for j,budget in enumerate(LOOKS):
                        if j!=len(LOOKS)-1 and i!=0:
                            continue
                        detail.append(dict(game=game,role=label,bind=q,examples=n,trials=budget,
                                           **{s:v[i,j,:,k].mean() for s,v in curves.items()}))
    target.mkdir(exist_ok=True,parents=True)
    save(target/"contrasts.csv",rows)
    save(target/"paired.csv",paired_effects)
    save(target/"paths.csv",detail)


if __name__ == "__main__":
    p=argparse.ArgumentParser()
    p.add_argument("src",type=Path)
    p.add_argument("target",type=Path)
    args=p.parse_args()
    primary(args.src,args.target)

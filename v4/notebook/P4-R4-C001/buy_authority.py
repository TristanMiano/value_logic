"""Who buys commitment over their own later allocations, and how much must we ask?"""
from functools import cache
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.special import expit

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"P4-R3-C001"))
from source_cache import read_source

URL = "https://faculty.haas.berkeley.edu/ned/Stata_QJE_Working_Over_Time.zip"
DIGEST = "99d7af4a43d13d57a8a92d7bfc67309cdf4845a7e2663b0f5eec166c30dda512"
PRICES = np.array([-10,-6,-4,-2,-1,-.5,-.25,0,.25,.5,1,2,4,6,10])


def files():
    with ZipFile(BytesIO(read_source("w4_effort.zip",URL,DIGEST))) as arch:
        def frame(name,cols):
            return pd.read_stata(BytesIO(arch.read("Stata/Data/"+name+".dta")),
                                 columns=cols,convert_categoricals=False)
        c = frame("commit_data",["id","session","date1_amt","date2_amt","decision"])
        w = frame("work_data",["id","round","task","discountrate","date1_work","date2_work"])
    assert c.decision.isin([1,2]).all()
    c["price"] = c.date1_amt-c.date2_amt
    c["commit"] = (c.decision==2).astype(int)
    grid = c.pivot(index="id",columns="price",values="commit").sort_index(axis=1)
    assert np.array_equal(grid.columns,PRICES) and not grid.isna().any().any()
    info = c.groupby("id").session.first().to_frame()
    # Reproduce the variable-variation restriction in the authors' datasetup.do.
    missing = (w.date1_work==0)&(w.date2_work==0)
    w.loc[missing,["date1_work","date2_work"]] = np.nan
    spread = w.groupby(["id","task","round"])[["date1_work","date2_work"]].std()
    irregular = (spread==0).groupby("id").mean().max(axis=1)
    restricted = (w.groupby("id").size()==40)&(irregular<.25)
    restricted.loc[243] = False
    restricted.loc[289] = True
    info["restricted"] = restricted.reindex(info.index,fill_value=False)
    wide = w.pivot(index=["id","task","discountrate"],columns="round",values="date1_work")
    for early,late,name in [(1,2,"previous"),(4,5,"actual")]:
        d = (wide[early]-wide[late]).dropna()
        for fun,v in [(name,d),(name+"_abs",d.abs())]:
            m = v.groupby("id").mean()
            n = v.groupby("id").size()
            info[fun] = m.where(n==10)
    return grid,info


def optimal_queries(frequencies):
    """Threshold k equals the count of 'commit' answers at increasing prices."""
    cumulative = np.r_[0,np.cumsum(frequencies)]
    @cache
    def solve(lo,hi):
        if lo==hi:
            return 0.,None
        weight = cumulative[hi+1]-cumulative[lo]
        return min((weight+solve(lo,j)[0]+solve(j+1,hi)[0],j) for j in range(lo,hi))
    return lambda lo,hi: solve(lo,hi)[1]


def read_list(responses, policy):
    lo,hi = 0,len(responses)
    asked = []
    while lo<hi:
        j = policy(lo,hi)
        asked.append(j)
        if responses[j]:
            lo = j+1
        else:
            hi = j
    return tuple(asked),np.arange(len(responses))<lo


def fit_signal(train,x,y):
    mu,sd = x[train].mean(),x[train].std()
    standardized = np.nan_to_num((x-mu)/max(sd,1e-9))
    d = np.column_stack([np.ones(len(y)),standardized])
    def objective(theta):
        z = d[train]@theta
        return sum(np.logaddexp(0,z)-y[train]*z)+theta[1]**2/2
    result = minimize(objective,[0.,0.],method="BFGS",tol=1e-7)
    assert result.success or np.linalg.norm(result.jac)<2e-5
    return expit(d@result.x)


def summary(grid,info,label):
    votes = grid.to_numpy()
    monotone = (np.diff(votes,axis=1)<=0).all(axis=1)
    count = votes.sum(axis=1)
    y = votes[:,7]
    x = info.previous.to_numpy(dtype=float)
    series = info.session.to_numpy()
    behavior = np.zeros(len(x))
    mean = np.zeros(len(x))
    logs = {name:[] for name in ("balanced","learned")}
    for session in sorted(set(series)):
        train = series!=session
        mean[~train] = (1+y[train].sum())/(2+train.sum())
        xfill = np.where(np.isfinite(x),x,np.nanmedian(x[train]))
        behavior[~train] = fit_signal(train,xfill,y)[~train]
        frequency = 1+np.bincount(count[train&monotone],minlength=16)
        learned = optimal_queries(frequency)
        for i in np.flatnonzero(~train):
            for name,policy in [("balanced",lambda lo,hi:(lo+hi)//2),("learned",learned)]:
                asked,recovered = read_list(votes[i],policy)
                errors = np.count_nonzero(recovered!=votes[i])
                assert not monotone[i] or errors==0
                logs[name].append((len(asked),errors,int(errors==0),int(monotone[i])))
    print(label,"lists, monotone, available previous change",len(info),sum(monotone),np.isfinite(x).sum())
    print("commit counts at prices",dict(zip(PRICES.tolist(),votes.sum(axis=0).tolist())))
    for name,v in [("always flexible",np.zeros(len(y))),("always commit",np.ones(len(y))),
                   ("base",mean),("old work changes",behavior)]:
        print(name,"agree at zero, Brier",np.mean((v>=.5)==y),np.mean((v-y)**2))
    for name,values in logs.items():
        values = np.array(values)
        print(name,"questions, max, exact complete lists, answer errors",values[:,0].mean(),values[:,0].max(),
              values[:,2].sum(),values[:,1].sum())
    # Only monotone lists with complete matched allocations support these intervals.
    ok = monotone & info.actual_abs.notna().to_numpy()
    mass = count[ok]
    lower = np.r_[-np.inf,PRICES][mass]
    upper = np.r_[PRICES,np.inf][mass]
    min_price = np.maximum.reduce([np.zeros(len(mass)),lower,-upper])
    movement = info.actual_abs.to_numpy()[ok]
    print("matched monotone cases, nonzero minimum WTP, no realized change, both",
          sum(ok),(min_price>0).sum(),(movement==0).sum(),((movement==0)&(min_price>0)).sum())
    for slope in (.01,.05,.25):
        residual = np.maximum(0,min_price-.8*slope*movement)
        print("dollar cap, cases with positive residual, mean minimum unexplained bid",
              slope,(residual>1e-9).sum(),residual.mean())
    print("mean prior plan minus later action per task, by zero-price choice",
          info.previous.groupby(y).mean().to_dict())


def main():
    grid,info = files()
    summary(grid,info,"all complete commitment menus")
    inside = info.restricted
    summary(grid[inside],info[inside],"authors' restricted work sample")


if __name__ == "__main__":
    main()

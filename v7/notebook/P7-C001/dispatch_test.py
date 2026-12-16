"""Receipts for held-back levels of authority and independent paid decisions."""
from pathlib import Path
from scipy.stats import t
import csv
import sys
import numpy as np
from dispatcher import file,Pairs,Q,ROLES,SEEDS,WIDTHS,FEE,save


def sample(work,seed):
    cal=Pairs(seed,2,4096)
    offers=[np.load(file(work,seed,w))[-1] for w in WIDTHS]
    rules=[cal.learn(x) for x in offers]
    answers=[]
    for k,q in enumerate(Q):
        market=Pairs(seed,1000+k,8192)
        test=Pairs(seed,2000+k,16384)
        answers.append([(
            market.receipts(x,r,q),test.receipts(x,r,q),
            *test.predict(x,r)
        ) for x,r in zip(offers,rules)])
    # Q W (receipt, realized, free, bound, veto) role
    np.save(work/"dispatch"/f"outcome_{seed}.npy",np.array(answers))


def endpoints(path):
    with path.open() as f:
        rows=list(csv.DictReader(f))
    assert [(int(r["seed"]),int(r["width"]),r["role"]) for r in rows]==[
           (s,w,role) for s in SEEDS for w in WIDTHS for role in ROLES]
    a=np.array([[float(r["free"]),float(r["bound"])] for r in rows])
    return a.reshape(len(SEEDS),1,len(WIDTHS),len(ROLES),2)


def report(work,out):
    raw=np.array([np.load(work/"dispatch"/f"outcome_{s}.npy") for s in SEEDS])
    r,x,f,b,v=raw.transpose(3,0,1,2,4)
    u,z=endpoints(out/"predicted.csv").transpose(4,0,1,2,3)
    q=np.array(Q)[None,:,None,None]
    y=u*(1-q)+z*q
    buys=r>FEE
    fore=y>FEE
    naive=q<.5
    joint=buys[...,:1]&buys[...,1:]
    error=fore!=buys
    edge=(naive!=buys).astype(float)-error
    delta=x-FEE
    j=Q.index(.10)
    k=Q.index(.225)
    priors=[.026,.026,.040,.032,.009,.80,.70,.35]
    mins=[.010,.010,.020,.010,.003,.40,.30,.20]
    effects=[
        ("A",x[:,0,2,0]-x[:,0,0,0]),
        ("locked",x[:,0,2,2]-x[:,0,0,2]),
        ("local",x[:,0,0,1]-x[:,0,2,1]),
        ("conditional",x[:,0,2,1]-v[:,0,2,1]),
        ("worth",delta[:,0,2,1]),
        ("loss10",joint[:,j,0,0]*1.-joint[:,j,2,0]),
        ("gain225",joint[:,k,2,1]*1.-joint[:,k,0,1]),
        ("forecast",edge[...,1:].mean(axis=(1,2,3)))
    ]
    checks=[]
    for i,(name,d) in enumerate(effects):
        m=d.mean()
        h=t.ppf(1-.025/8,len(d)-1)*d.std(ddof=1)/np.sqrt(len(d))
        checks.append(dict(test=name,prior=priors[i],minimum=mins[i],
                     estimate=m,lower=m-h,upper=m+h,passed=int(m-h>mins[i]),
                     favorable=np.sum(d>0),equal=np.sum(d==0),adverse=np.sum(d<0)))
    save(out/"dispatch_checks.csv",checks)
    save(out/"dispatch_pairs.csv",[dict(seed=s,**{k:v[i] for k,v in effects})
                                    for i,s in enumerate(SEEDS)])
    summary=[]
    for m,w in enumerate(WIDTHS):
        for i,role in enumerate(ROLES):
            for a,prob in enumerate(Q):
                sl=(slice(None),a,m,i)
                take=buys[sl]
                jtake=take & buys[:,a,m,0]
                gain=delta[sl]
                regret=gain.clip(min=0)-take*gain
                summary.append(dict(width=w,role=role,q=prob,expected=y[sl].mean(),
                    buy=take.mean(),both=jtake.mean(),benefit=(gain>0).mean(),
                    match=(take & (gain>0)).mean(),pred=fore[sl].mean(),
                    err=error[sl].mean(),toy=(buys[sl]!=(prob<.5)).mean(),
                    paid=(gain*take).mean(),avoidable=regret.mean(),
                    p10=np.quantile(gain,.10),p90=np.quantile(gain,.90),
                    value=x[sl].mean(),mae=abs(x[sl]-y[sl]).mean(),
                    veto=v[sl].mean(),comp=(r[sl]>-.04).mean(),
                    premium=(r[sl]>.04).mean()))
    save(out/"dispatch_market.csv",summary)
    summary=[]
    for m,w in enumerate(WIDTHS):
        for i,role in enumerate(ROLES):
            sl=(slice(None),slice(None),m,i)
            inc=np.any(np.diff(buys[sl].astype(int),axis=1)>0,axis=1)
            aim=buys[sl]==fore[sl]
            summary.append(dict(width=w,role=role,perfect=aim.all(1).mean(),
                nonmonotone=inc.mean(),err=error[sl].mean(),
                toy=(buys[sl]!=(np.array(Q)<.5)).mean(),
                err_assigned=(fore[sl]!=(x[sl]>FEE)).mean(),
                mae=abs(y[sl]-x[sl]).mean(),
                free=u[:,0,m,i].mean(),bound=z[:,0,m,i].mean()))
    save(out/"dispatch_calibration.csv",summary)


if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="sample":
        for s in range(*map(int,sys.argv[3:5])):
            sample(Path(sys.argv[2]),s)
    elif cmd=="report":
        report(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        raise ValueError(cmd)

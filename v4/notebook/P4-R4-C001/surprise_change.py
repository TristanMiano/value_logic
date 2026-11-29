"""Known turnover and an unannounced physical reversal of an old two-standard ruling."""
from math import ceil, log, log1p

import numpy as np

from amendment import step, trial

try:
    from numba import njit
except ImportError:
    def njit(fn):
        return fn


def tables(kind):
    rows=[[0.]*4]
    for m in range(1,96):
        v=trial(kind,m)
        rows.append([v.overturn_wrong,v.overturn_right,v.reads_wrong,v.reads_right])
    return np.asarray(rows)


@njit
def hazards(e,kappa,gamma,table):
    m=max(1,int(ceil((log((1.-e)/e)-log(kappa))/log(3.)-1e-13)))
    a,b,nw,nr=table[m]
    n=e*nw+(1.-e)*nr
    gross=e*a-(1.-e)*b
    changes=e*a+(1.-e)*b
    cutoff=max(0.,min(.10,(gross-.10*changes)/n))
    buy=(cutoff/.10)**gamma
    readfee=buy*cutoff*n*gamma/(1.+gamma)
    return buy*a,buy*b,buy*n,readfee+.10*buy*changes


@njit
def shock(table,kappa,gamma,age,limit):
    e=.5
    survival=valid=0.  # log survival of the wrong and the right standing word
    median=ninetieth=-1
    clipped=0.
    trace=np.zeros((4,5))
    base=0.
    extreme=0.
    beta=1.+log((1.-kappa/3.)/(1.-kappa))/log(3.)
    fractions=(2,10,100,1000)
    for date in range(limit):
        if date==age:
            base=e
        v,u,_,_=hazards(e,kappa,gamma,table)
        change=e*v-(1.-e)*u
        if date>=age:
            clipped+=np.exp(survival)
            survival+=log1p(-v)
            valid+=log1p(-u)
        e-=change
        if date>=age:
            n=date+1
            if survival<=log(.5) and median<0:
                median=n-age
            if survival<=log(.1) and ninetieth<0:
                ninetieth=n-age
            diff=survival-beta*log(e/base)
            extreme=max(extreme,abs(diff))
            for j,factor in enumerate(fractions):
                if n==age*factor:
                    trace[j]=np.array([e,np.exp(survival),1.-np.exp(valid),clipped/age,diff])
    return base,median,ninetieth,clipped/age,extreme,trace


@njit
def ongoing(table,kappa,gamma,nu,dates):
    e=.5
    window=10000
    low,high=1.,0.
    amounts=np.zeros(4)
    for t in range(dates):
        prior=nu+(1.-2.*nu)*e
        v,u,reads,cost=hazards(prior,kappa,gamma,table)
        corrections=prior*v
        false=(1.-prior)*u
        e=prior-corrections+false
        if t+window>=dates:
            low=min(low,e)
            high=max(high,e)
            amounts+=np.array([corrections,false,reads,cost])
    return low,high,amounts/window


def main():
    for kind in ("tally","unanimity"):
        tbl=tables(kind)
        for kappa in (1/3,.6):
            for gamma in (.5,1.,1.5):
                for e in (.5,.25,.13,.02,.001,1e-6):
                    v,u,n,cost=hazards(e,kappa,gamma,tbl)
                    ref=step(e,kind,power=gamma,kappa=kappa)
                    assert abs(e*v-(1.-e)*u-ref.correction)<1e-12
                    assert abs(cost-ref.read_fees-ref.amend_fees)<1e-12
                    assert abs(n-ref.reads)<1e-12
            for gamma in (1.,1.5):
                delta=0 if kind=="tally" else -log(.75)/log(3.)
                power=gamma+(1.+gamma)*delta
                beta=1.+log((1.-kappa/3.)/(1.-kappa))/log(3.)
                age=1000
                e,median,p90,partial,diff,t=shock(tbl,kappa,gamma,age,age*1000)
                print(kind,kappa,gamma,"tail power, old error, first repair 50/90%, "
                      "truncated mean delay / age, bound on log-periodic residual",
                      round(beta/power,5),round(e,7),median,p90,round(partial,4),round(diff,5))
                if gamma==1. and kappa<.5:
                    print("2/10/100/1000 old ages: risk, wrong survival, false alarm, clipped mean / age, residual",
                          np.round(t,6).tolist())
        for nu in (.01,.001,.0001,1e-6,1e-8):
            lo,hi,out=ongoing(tbl,1/3,1.,nu,1000000)
            print(kind,"hazard, last-window risk range, corrections, false changes, reads, fees per date",
                  nu,lo,hi,out)


if __name__=="__main__":
    main()

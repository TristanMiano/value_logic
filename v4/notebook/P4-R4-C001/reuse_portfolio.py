"""Reuse a published policy and its challenging portfolio to price new verification."""
import numpy as np

from bird_challenges import sample
from docket_certificates import replay
from portfolio_judge import free_value


def arrays(votes,seen,gold):
    return votes[~seen].astype(float),(votes[seen]!=gold[seen,None]).sum(axis=0)


def rival_scores(v,miss,p):
    return v.sum(axis=0)+(1.-2.*v).T@p-miss


def for_portfolio(v,miss,w):
    b=v@w
    return np.minimum(b,1.-b).sum()-miss@w


def iterate(v,miss,count):
    h=len(miss)
    n=len(v)+max(1,miss.max())
    # n upper bounds the range across rivals of any one normalized score.
    step=np.sqrt(8.*np.log(h)/count)
    logw=np.zeros(h)
    pbar=np.zeros(len(v))
    wbar=np.zeros(h)
    for _ in range(count):
        weights=np.exp(logw-logw.max())
        weights/=weights.sum()
        support=v@weights
        action=np.where(np.abs(support-.5)<1e-12,.5,support>.5)
        pbar+=action
        wbar+=weights
        logw+=step*rival_scores(v,miss,action)/n
    pbar/=count
    wbar/=count
    hi=rival_scores(v,miss,pbar).max()
    lo=for_portfolio(v,miss,wbar)
    proof=n*(np.log(h)/step+step*count/8.)/count
    assert hi-lo<=proof+1e-7
    return pbar,wbar,lo,hi


def one_step(v,miss,p,w):
    """Signed lower and upper gap from the same independently evaluable pair."""
    score=rival_scores(v,miss,p)
    base_lo=for_portfolio(v,miss,w)
    base_hi=score.max()
    support=v@w
    split=np.minimum(support,1.-support)
    u_new=[]
    l_new=[]
    for y in (False,True):
        mismatches=v!=y
        u_new.append((score[None,:]-np.abs(v-p[:,None])-mismatches).max(axis=1))
        l_new.append(base_lo-split-mismatches@w)
    low=np.maximum(0.,base_lo-np.maximum(*u_new))
    high=np.minimum(1.,base_hi-np.maximum(*l_new))
    assert np.all(low<=high+1e-7)
    return low,high


def solve_queries(votes,k,gold,base):
    out=[]
    for i in np.flatnonzero(~k):
        sk=k.copy()
        sk[i]=True
        branches=[]
        for y in (False,True):
            possible=gold.copy()
            possible[i]=y
            branches.append(free_value(votes,sk,possible)[0])
        out.append(base-max(branches))
    return np.array(out)


def tabulate(low,high,truth):
    assert np.all(low<=truth+1e-7) and np.all(truth<=high+1e-7)
    just=[]
    for price in (.2,.5,.8):
        buy=low>price+1e-7
        decline=high<=price+1e-7
        just.append((int(sum(buy)),int(sum(decline)),int(sum(~buy&~decline))))
    selected=int(low.argmax())
    best=low[selected]
    # Simulate deferred optimization. Branch outcomes refer to the existing
    # array only for reproducing checks; no unsolved result sets its priority.
    calls=0
    for i in np.argsort(-high,kind="stable"):
        if high[i]<=best+1e-7:
            break
        if truth[i]>best:
            best=truth[i]
            selected=int(i)
        calls+=2
    assert abs(best-max(truth))<1e-7
    assert abs(truth[selected]-max(truth))<1e-7
    return just,calls


def main():
    votes,gold=sample()
    gold=gold.astype(bool)
    votes=np.column_stack((votes,votes.mean(axis=1)>.5))
    rng=np.random.default_rng(429566)
    _,order=replay(votes,gold,rng.permutation(len(votes)),"certificate",include_order=True)
    for budget in (0,18,44,54,64):
        seen=np.zeros(len(votes),dtype=bool)
        seen[order[:budget]]=True
        opt,p,w=free_value(votes,seen,gold)
        v,miss=arrays(votes,seen,gold)
        paid=solve_queries(votes,seen,gold,opt)
        lo,hi=one_step(v,miss,p[~seen],w)
        print(budget,"gold, exact positive prices .2/.5/.8",[(paid>x+1e-7).sum() for x in (.2,.5,.8)],
              "reuse (buy, decline, undecided) then solves to select an optimal inquiry",
              tabulate(lo,hi,paid),"vs",2*len(v))
        if budget==18:
            for t in (8,32,128,512,2048,8192):
                approx,prior,lower,upper=iterate(v,miss,t)
                lo,hi=one_step(v,miss,approx,prior)
                print("internal iterations, lower and upper regret, payment classifications",
                      t,round(lower,4),round(upper,4),tabulate(lo,hi,paid)[0])


if __name__=="__main__":
    main()

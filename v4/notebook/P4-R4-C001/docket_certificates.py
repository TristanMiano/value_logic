"""Certify empirical regret over every completion of a fixed, registered docket."""
from itertools import combinations, product

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

from bird_challenges import sample


def disagreement(votes):
    return np.count_nonzero(votes[:,:,None]!=votes[:,None,:],axis=0)


def apply(upper,signs,gold):
    wins=signs==gold
    return upper-2*(wins[:,None]&~wins[None,:])


def direct_bounds(votes,known,labels):
    correct=(votes[known]==labels[known,None]).sum(axis=0)
    return disagreement(votes[~known])+correct[None,:]-correct[:,None]


def finite_checks():
    rng=np.random.default_rng(5533)
    for size in range(2,9):
        for _ in range(5):
            a=rng.integers(0,2,(size,4)).astype(bool)
            y=rng.integers(0,2,size).astype(bool)
            known=rng.random(size)<.45
            b=direct_bounds(a,known,y)
            poss=[]
            for bits in product((0,1),repeat=np.count_nonzero(~known)):
                v=y.copy()
                v[~known]=bits
                scores=(a==v[:,None]).sum(axis=0)
                poss.append(scores[None,:]-scores[:,None])
            assert np.array_equal(np.max(poss,axis=0),b)
            full=(a==y[:,None]).sum(axis=0)
            for delta in (0,2):
                j=int(full.argmax())
                optimum=shortest(a,y,j,delta)
                brute=size+1
                for k in range(size+1):
                    for subset in combinations(range(size),k):
                        keep=np.zeros(size,dtype=bool)
                        keep[list(subset)]=True
                        if direct_bounds(a,keep,y)[j].max()<=delta:
                            brute=k
                            break
                    if brute==k:
                        break
                assert len(optimum)==brute
    print("35 full completion envelopes and 70 integer certificates checked by enumeration")


def shortest(votes,truth,candidate,delta):
    """A clairvoyant publisher seeks the shortest valid certificate for this reader."""
    good=np.flatnonzero(votes[:,candidate]==truth)
    matches=(votes[good]!=votes[good,candidate,None]).T
    target=np.ceil((np.count_nonzero(votes!=votes[:,candidate,None],axis=0)-delta)/2)
    if np.max(target)<=0:
        return np.array([],dtype=int)
    sol=milp(np.ones(len(good)),integrality=np.ones(len(good)),
             bounds=Bounds(0.,1.),constraints=LinearConstraint(matches.astype(float),target,np.inf),
             options={"mip_rel_gap":0.})
    if not sol.success:
        raise RuntimeError(sol.message)
    used=good[np.array(sol.x)>.5]
    read=np.zeros(len(truth),dtype=bool)
    read[used]=True
    assert direct_bounds(votes,read,truth)[candidate].max()<=delta
    assert np.isclose(sol.mip_dual_bound,len(used))
    return used


def replay(votes,truth,perm,method,*,include_order=False):
    """All information for choosing the next label is above its acquisition point."""
    eta=.15
    cases,readers=votes.shape
    original=disagreement(votes)
    upper=original.copy()
    remaining=np.ones(cases,dtype=bool)
    wins=np.zeros(readers,dtype=int)
    full=(votes==truth[:,None]).sum(axis=0)
    trace=[]
    chosen=[]
    for count in range(cases+1):
        logodds=wins*np.log((1.-eta)/eta)
        weight=np.exp(logodds-logodds.max())
        weight/=weight.sum()
        predictive=eta+(1.-2.*eta)*(votes@weight)
        prob_right=np.where(votes,predictive[:,None],1.-predictive[:,None])
        estimated=wins+prob_right[remaining].sum(axis=0)
        regrets=upper.max(axis=1)
        possible=np.flatnonzero(regrets==regrets.min())
        j=possible[np.round(estimated[possible],12).argmax()]
        trace.append((regrets[j],full.max()-full[j]))
        if not remaining.any():
            break
        if method=="uniform":
            priority=np.zeros(cases)
        elif method=="panel":
            support=votes[:,:-1].mean(axis=1)
            priority=np.minimum(support,1.-support)
        elif method=="uncertainty":
            priority=np.minimum(predictive,1.-predictive)
        elif method=="certificate":
            # Exact expected decrease of the exponential sum of rival bounds
            # for the current recommendation, at temperature two errors.
            rival=np.exp((upper[j]-upper[j].max())/2.)
            priority=prob_right[:,j]*((votes!=votes[:,j,None])@rival)
        else:
            raise ValueError(method)
        priority=np.where(remaining,np.round(priority,12),-np.inf)
        idx=perm[priority[perm].argmax()]
        chosen.append(idx)
        label=truth[idx]
        upper=apply(upper,votes[idx],label)
        wins+=votes[idx]==label
        remaining[idx]=False
        if count%15==0:
            assert np.array_equal(upper,direct_bounds(votes,~remaining,truth))
    out=np.array(trace)
    assert np.all(out[:,1]<=out[:,0]) and np.all(np.diff(out[:,0])<=0)
    return (out,np.array(chosen)) if include_order else out


def main():
    finite_checks()
    named,truth=sample()
    truth=truth.astype(bool)
    votes=np.column_stack((named,named.mean(axis=1)>.5))
    full=(votes==truth[:,None]).sum(axis=0)
    print("best score and number tied, majority score",full.max(),sum(full==full.max()),full[-1])
    for delta in (0,2,5):
        choices=[]
        for j in np.flatnonzero(full.max()-full<=delta):
            cert=shortest(votes,truth,j,delta)
            choices.append((len(cert),int(j),int(full[j])))
        print(delta,"shortest hindsight certificate, possible sizes and candidates",min(choices),choices)
    rng=np.random.default_rng(429566)
    perms=np.array([rng.permutation(len(votes)) for _ in range(160)])
    for method in ("uniform","panel","uncertainty","certificate"):
        traces=np.array([replay(votes,truth,p,method) for p in perms])
        cost=np.column_stack([(traces[:,:,0]<=d).argmax(axis=1) for d in (0,2,5)])
        print(method,"purchases to warrant 0/2/5 errors",cost.mean(axis=0),
              "order 5th/95th percentiles",np.quantile(cost,[.05,.95],axis=0))
        print(method,"mean warranted and actual regret at 6/12/18/36/54",
              np.round(traces[:,[6,12,18,36,54]].mean(axis=0),3).tolist())


if __name__=="__main__":
    main()

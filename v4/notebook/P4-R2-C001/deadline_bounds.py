"""Exact checks for a completion claim hidden from paid deadline decisions."""

from fractions import Fraction as F
from itertools import combinations_with_replacement


def least_loss(delta, budget):
    """Minimum lost work at eventual-completion error delta and finite-time moment cap."""
    if not delta:
        return F(0), 0, F(0)
    if not F(0)<delta<=min(1,budget):
        raise ValueError("Infeasible completion gap or moment budget")
    m=max(1,(3*budget/delta-1)//2)
    weight_sum=F(m*(m+1)*(m+2),3)
    multiplier=(delta*(m+1)-budget)/weight_sum
    assert multiplier*m*(m+1)<=delta<=multiplier*(m+1)*(m+2)
    return (multiplier**2*weight_sum+delta**2/(m+1))/2, m, multiplier


def construction(delta,budget):
    result,m,multiplier=least_loss(delta,budget)
    cdf=[F(0)]+[multiplier*k*(k+1) for k in range(1,m+1)]+[delta]
    masses=[b-a for a,b in zip(cdf,cdf[1:])]
    assert min(masses)>=0 and sum(masses)==delta
    assert sum(t*mass for t,mass in enumerate(masses,1))==budget
    exact=sum(cdf[k]**2/F(2*k*(k+1)) for k in range(1,m+1))+delta**2/F(2*(m+1))
    assert result==exact
    return result


def distributions():
    # Last bin denotes never. Each empirical measure has six equally weighted jobs.
    result=[]
    for cells in combinations_with_replacement(range(5),6):
        masses=[F(cells.count(i),6) for i in range(4)]
        cumulative=[sum(masses[:k]) for k in range(1,5)]
        moment=sum(k*p for k,p in enumerate(masses,1))
        result.append((cumulative,moment))
    return result


def pair_checks():
    examples=distributions()
    checked=0
    for i,(p,bp) in enumerate(examples):
        for s,bs in examples[i:]:
            delta=abs(p[-1]-s[-1])
            losses=[(p[k]-s[k])**2/F(2*(k+1)*(k+2)) for k in range(3)]
            # All deadlines 4 and above have the last difference.
            loss=sum(losses)+delta**2/8
            assert least_loss(delta,max(bp,bs))[0]<=loss
            checked+=1
    return checked


def allowed_error(tolerance,budget):
    lo,hi=F(0),min(F(1),budget)
    for _ in range(54):
        mid=(lo+hi)/2
        if least_loss(mid,budget)[0]<=tolerance:
            lo=mid
        else:
            hi=mid
    return float(hi)


def main():
    print("Pairs of small populations satisfying the sharp global lower bound",pair_checks())
    for delta in (F(1,20),F(1,10),F(1,5),F(1)):
        for ratio in (F(1),F(4,3),F(5,3),F(2),F(13,2),F(20)):
            construction(delta,ratio*delta)
    delta,budget=F(1,10),F(20)
    loss,m,scale=least_loss(delta,budget)
    assert construction(delta,budget)==loss
    print("Completion error .1, budget 20: least loss / last pre-saturation deadline / scale",
          loss,float(loss),m,scale)
    for eps in (F(1,1000),F(1,10000),F(1,100000),F(1,1000000)):
        print("Per-offer loss",eps,"maximum completion error",round(allowed_error(eps,budget),7))
    for deadline in (32,256,4096):
        # Physical mix is .4 at 2, .2 at 8, .4 never; replace only the last group.
        loss=F(2,5)**2/(2*deadline)
        print("Deferred claim",deadline,"excess forever forecast",F(2,5),"lost work",loss)


if __name__=="__main__":
    main()

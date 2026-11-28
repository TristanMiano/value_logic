"""Checks on paid repair, delayed returns, and two-step research ladders."""
from fractions import Fraction as Q
from itertools import product
from math import exp, expm1, log1p

DISCOUNT = Q(9,10)


def ladder(gs, prices, probs):
    """Enumerate all stopping levels at each state; compare with Bellman recursion."""
    adjusted, discounts = [], []
    for g,c,p in zip(gs,prices,probs):
        den = 1-DISCOUNT+DISCOUNT*p
        adjusted.append((DISCOUNT*p*g/(1-DISCOUNT)-c)/den)
        discounts.append(DISCOUNT*p/den)
    values = [Q(0)]*(1+len(gs))
    for n in reversed(range(len(gs))):
        values[n] = max(Q(0),adjusted[n]+discounts[n]*values[n+1])
        choices = [Q(0)]
        factor = Q(1)
        for j in range(n,len(gs)):
            choices.append(choices[-1]+factor*adjusted[j])
            factor *= discounts[j]
        assert values[n]==max(choices)
    return values


def stationary():
    for t in (10,100,1000,1000000):
        w = [2.0**-j for j in range(1,101)]
        distinct = sum(-expm1(t*log1p(-p)) for p in w)
        missing = sum(p*exp(t*log1p(-p)) for p in w)
        assert t*2.**-100<1e-18  # tail bound for distinct; missing tail smaller
        print("jobs, expected learned, next-job unknown",t,round(distinct,6),round(missing,8))
    for c,current in ((Q(9,20),True),(Q(9,20),False),(Q(11,20),True)):
        enough = [j for j in range(1,81) if
                  Q(1,2)*(int(current)+DISCOUNT*Q(1,2**j)/(1-DISCOUNT))>c]
        print("price / current use",c,current,"strictly paid sites through 80",len(enough))


def main():
    stationary()
    steps = 0
    for gains in product((Q(0),Q(1,16),Q(1,4)),repeat=4):
        for costs in product((Q(1,20),Q(1,2)),repeat=4):
            ladder(gains,costs,(Q(1),Q(1,2),Q(1,4),Q(3,4)))
            steps += 1
    print("exact four-level ladder comparisons",steps)
    before = ladder((Q(0),Q(1,5)),(Q(1,10),Q(1,10)),(Q(1,2),Q(1,2)))
    assert before==[Q(122,121),Q(16,11),Q(0)]
    print("investment in an enabling level",before)


if __name__ == "__main__":
    main()

"""Exact choices under private tests and selective transmission to a successor."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import comb


def mass(n, k, prob):
    return comb(n, k) * prob**k * (1-prob)**(n-k)


def audit_contract(n, prior, good, bad, threshold):
    """Unconditional decision margins given a positive receipt in two custody modes."""
    differences = [prior*(1-threshold)*mass(n,k,good) - (1-prior)*threshold*mass(n,k,bad)
                   for k in range(n+1)]
    automatic = sum(Q(k,n)*d for k,d in enumerate(differences))
    worst_optional = sum(min(0,d) for d in differences[1:])
    eager = sum(differences[1:])
    # Endpoints realize the worst common raw-file policy across both states.
    if n <= 9:
        assert worst_optional == min(sum(d*w for d,w in zip(differences[1:], bits))
                                     for bits in product((0,1), repeat=n))
    def required(optional):
        if optional >= 0:
            return Q(0)
        return -optional/(automatic-optional) if automatic >= 0 else None
    return automatic, worst_optional, eager, required(worst_optional), required(eager)


def document_purchase(n, needed, prior, good, bad, cost, rent=Q(1)):
    """A sender can stop buying; only publicly warranted adoption earns rent."""
    @cache
    def solve(t,k):
        if k >= needed:
            return rent,Q(1),Q(0)
        if n-t < needed-k:
            return Q(0),Q(0),Q(0)
        positive = prior*good**k*(1-good)**(t-k)
        negative = (1-prior)*bad**k*(1-bad)**(t-k)
        predict = (positive*good+negative*bad)/(positive+negative)
        hit, miss = solve(t+1,k+1), solve(t+1,k)
        adopt = predict*hit[1]+(1-predict)*miss[1]
        reads = 1+predict*hit[2]+(1-predict)*miss[2]
        profit = rent*adopt-cost*reads
        return (profit,adopt,reads) if profit > 0 else (Q(0),Q(0),Q(0))
    return solve(0,0)


def receipt_bounds(n, prior, good, bad, m):
    """All nonempty selection policies on raw counts compatible with m distinct positives."""
    counts = range(m,n+1)
    states = [(prior*mass(n,k,good), (1-prior)*mass(n,k,bad)) for k in counts]
    raw = [a/(a+b) for a,b in states]
    if n <= 8:
        pooled = []
        for bits in product((0,1), repeat=len(states)):
            if any(bits):
                a = sum(x*b for (x,y),b in zip(states,bits))
                b = sum(y*b for (x,y),b in zip(states,bits))
                pooled.append(a/(a+b))
        assert (min(raw),max(raw)) == (min(pooled),max(pooled))
    return min(raw), max(raw)


def main():
    prior,good,bad,target = Q(1,2),Q(3,4),Q(1,4),Q(7,10)
    for n in (1,2,3,5,9,20,50):
        a, lower, eager, robust_share, eager_share = audit_contract(n,prior,good,bad,target)
        needed = next(m for m in range(1,n+1) if receipt_bounds(n,prior,good,bad,m)[0]>=target)
        print("trials",n,"min distinct positives",needed,"required custody (robust, eager)",
              round(float(robust_share),6),round(float(eager_share),6))
    a, lower, eager, robust_share, eager_share = audit_contract(3,prior,good,bad,target)
    assert (a, lower, eager, robust_share, eager_share) == (Q(1,40),-Q(81,640),-Q(7,128),Q(81,97),Q(35,51))
    print("one and two positive tickets, conditional ranges",*(receipt_bounds(3,prior,good,bad,m) for m in (1,2)))
    win = prior*(1-(1-good)**3)+(1-prior)*(1-(1-bad)**3)
    positive = prior*good+(1-prior)*bad
    for h in (Q(0),eager_share,robust_share,Q(1)):
        filings = h*positive+(1-h)*win
        margin = h*a+(1-h)*eager
        posterior = target+margin/filings
        print("custody, eager acceptance opportunity, posterior",h,filings,posterior)
    for fee in [Q(k,100) for k in (0,5,10,15,20,25,30)]:
        print("fee, best profit, adoption, expected paid trials",fee,*document_purchase(3,2,prior,good,bad,fee))


if __name__ == "__main__":
    main()

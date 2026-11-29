"""Independent integer oracles for the optimal policy for judging an unoriented source."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import cosh, log


def full_tree(n, good, bad):
    # Four latent states, two possible next experiments, a binary parity decision.
    # No reflected-walk model is used in this recursion.
    @cache
    def loss(xp, xm, jp, jm):
        if xp+xm+jp+jm == n:
            px = good**xp*bad**xm
            nx = good**xm*bad**xp
            pj = good**jp*bad**jm
            nj = good**jm*bad**jp
            return min(px*pj+nx*nj, px*nj+nx*pj)
        check_x = loss(xp+1,xm,jp,jm) + loss(xp,xm+1,jp,jm)
        check_j = loss(xp,xm,jp+1,jm) + loss(xp,xm,jp,jm+1)
        prescribed = check_x if abs(xp-xm) <= abs(jp-jm) else check_j
        assert prescribed == min(check_x,check_j)
        return min(check_x,check_j)
    error = Q(loss(0,0,0,0), 4*(good+bad)**n)
    loss.cache_clear()
    return error


def reflected(dates, good, bad):
    count = Counter({(0,0):1})
    probability = {}
    for n in range(1,max(dates)+1):
        nxt = Counter()
        for (r,s), multiplicity in count.items():
            for pair in [(abs(r-1),s+1),(r+1,abs(s-1))]:
                nxt[tuple(sorted(pair))] += multiplicity
        count = nxt
        if n in dates:
            assert sum(count.values()) == 2**n
            weights = Counter()
            for (r,s), multiplicity in count.items():
                weights[r] += multiplicity
            err = 0
            for m, paths in weights.items():
                hi,lo = (n+m)//2,(n-m)//2
                err += paths*(good**hi*bad**lo+good**lo*bad**hi)
            probability[n] = Q(err, 4*(good+bad)**n)
    return probability


def main():
    for good,bad in [(3,1),(2,1),(9,1),(7,3)]:
        reference = reflected(set(range(1,17)),good,bad)
        for n,error in reference.items():
            assert full_tree(n,good,bad) == error
    print("four-state exact Bellman equals the reflected oracle for all 64 horizons/rates; all intermediate actions checked")
    for good,bad in ((3,1),(9,1)):
        alpha = log(good/bad)/2
        exponent = log(cosh(alpha)/cosh(alpha/3))
        fixed = log(cosh(alpha))/2
        for n,error in reflected({8,16,32,64,128,256},good,bad).items():
            scale = (cosh(alpha/3)/cosh(alpha))**n
            print(good/(good+bad), n, "error, error/scale, observed exponent, limits (adaptive, fixed)",
                  float(error), round(float(error)/scale,8), round(-log(float(error))/n,7),
                  round(exponent,7),round(fixed,7))


if __name__ == "__main__":
    main()

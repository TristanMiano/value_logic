"""Finite exchangeability, optimal larger rosters, and exact TV certificates."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb

import numpy as np
from scipy.optimize import linprog


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def counts(m, k, t):
    return [Q(choose(k, j) * choose(m-k, t-j), comb(m,t)) for j in range(t+1)]


def mix(a, b, u):
    return [s + u*(t-s) for s,t in zip(a,b)]


def tv(p, q):
    return sum(abs(a-b) for a,b in zip(p,q))/2


def adjacent_solution(m, k, t, M):
    p = counts(m,k,t)
    laws = [counts(M,h,t) for h in range(M+1)]
    best = None
    for h in range(k,k+M-m):
        a,b = laws[h:h+2]
        knots = {Q(0), Q(1)}
        for u,v,w in zip(p,a,b):
            if min(v,w) < u < max(v,w):
                knots.add((u-v)/(w-v))
        for w in sorted(knots):
            q = mix(a,b,w)
            candidate = (tv(p,q),h,w,q)
            if best is None or candidate[:3] < best[:3]:
                best = candidate
    return p, laws, best


def witness(p, q, laws):
    """Exact separating payoff. At most two tied, positive-mass cells need weights."""
    tied = [j for j,(a,b) in enumerate(zip(p,q)) if a==b and a>0]
    assert len(tied) <= 2
    f = [Q(a>b) for a,b in zip(p,q)]
    vertices = [(Q(0),Q(0)),(Q(1),Q(0)),(Q(1),Q(1)),(Q(0),Q(1))]
    for law in laws:
        diff = [a-b for a,b in zip(law,q)]
        fixed = sum(x*y for x,y in zip(f,diff))
        slopes = [diff[j] for j in tied] + [Q(0)]*(2-len(tied))
        def slack(v):
            return -fixed - sum(x*y for x,y in zip(slopes,v))
        kept = []
        for start,end in zip(vertices,vertices[1:]+vertices[:1]):
            s,e = slack(start),slack(end)
            if s*e<0:
                kept.append(tuple(x+s/(s-e)*(y-x) for x,y in zip(start,end)))
            if e>=0:
                kept.append(end)
        vertices = kept
        assert vertices, (p,q,law)
    for j,x in zip(tied,vertices[0]):
        f[j] = x
    value = max(sum(a*b for a,b in zip(f,law)) for law in laws)
    assert sum(a*b for a,b in zip(f,p)) - value == tv(p,q)
    return f


def full_lp(m, k, t, M):
    """Independent solution over all exchangeable *mixtures* of 0..M positives."""
    p = np.array(counts(m,k,t),float)
    mat = np.array([counts(M,h,t) for h in range(M+1)],float).T
    eq = np.r_[np.ones(M+1),np.zeros(t+1)][None,:]
    sol = linprog(np.r_[np.zeros(M+1),np.ones(t+1)/2],
                  A_ub=np.block([[mat,-np.eye(t+1)],[-mat,-np.eye(t+1)]]),
                  b_ub=np.r_[p,-p],A_eq=eq,b_eq=[1])
    assert sol.success
    return sol.fun


def calibrated_full_roster(m, k, M):
    laws = [counts(M,h,m) for h in range(M+1)]
    target = Q(M*k,m)
    costs = {}
    for a,b in combinations(range(M+1),2):
        if a<=target<=b:
            q = mix(laws[a],laws[b],(target-a)/(b-a))
            costs[(a,b)] = (1-q[k], sum(abs(j-k)*v for j,v in enumerate(q)))
    vertices = {Q(0)}
    for (x,y),(v,w) in combinations(costs.values(),2):
        if x != v and (ratio := (y-w)/(v-x)) >= 0:
            vertices.add(ratio)
    future = sorted(vertices)
    probes = set(future) | {(a+b)/2 for a,b in zip(future,future[1:])} | {max(future)+1}
    for fee in sorted(probes):
        win = min(costs, key=lambda z: costs[z][0]*fee+costs[z][1])
        if fee in {0,Q(16,5),max(probes)}:
            print("calibrated fee / best support / (failure, edits)",fee,win,costs[win])
    # The two stated contracts span the whole lower envelope, checked at every
    # possible change of order between lines, each interval, and both ends.
    if (m,k,M)==(5,1,7):
        for fee in probes:
            price = lambda e: fee*costs[e][0]+costs[e][1]
            assert min(price(e) for e in costs)==min(price((1,2)),price((1,7)))


def main():
    checked = 0
    interior = 0
    for m in range(2,13):
        for k in range(1,m):
            for t in range(2,m+1):
                for M in (m+1,m+2,m+5,m+9):
                    p,laws,(v,h,w,q) = adjacent_solution(m,k,t,M)
                    witness(p,q,laws)
                    checked += 1
                    interior += int(0<w<1)
                    if m<=6:
                        assert abs(full_lp(m,k,t,M)-float(v)) < 1e-8
    print("exact feasible payoff/plan pairs",checked,"interior mixing weights",interior)
    for m,k,t,M in ((6,3,2,7),(6,3,4,7),(6,3,6,7),(20,10,2,21),(20,10,20,21),
                    (20,10,20,100),(5,1,5,7),(12,4,5,25),(10,2,4,21)):
        p,laws,(v,h,w,q) = adjacent_solution(m,k,t,M)
        f = witness(p,q,laws)
        print((m,k,t,M),"TV",str(v),f"{float(v):.7f}","global count",h,
              "fraction on next",w,"test",",".join(map(str,f)) if t<9 else "full quota")
    calibrated_full_roster(5,1,7)


if __name__ == "__main__":
    main()

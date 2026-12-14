"""Goals and selection with one or two shared schools. T353–354."""
from itertools import permutations, product
from math import comb
from collections import Counter
from schools_check import lo, hi, F, l2, h5, rhi


def counts(m):
    lab = range(3)
    ps = list(permutations(lab))
    tally = Counter()
    selected = {}
    for plan in product(ps, repeat=m):
        shared = [(i, plan[0][i]) for i in lab if all(t[i] == plan[0][i] for t in plan)]
        tally[len(shared)] += 1
        if len(shared) == 1 and len(set(plan)) == 2 and plan.count(plan[0]) == m//2:
            selected.setdefault(shared[0], []).append(plan)
    print("selection", m, tally)
    assert tally[3] == 6 and tally[1] == 9*(2**m-2) and tally[2] == 0
    assert len(selected) == 9 and all(len(x) == comb(m, m//2) for x in selected.values())
    p = selected[0, 0][0]
    def dist(q):
        return F(sum(int(x[i] != y[i])*2 for x, y in zip(p, q) for i in lab), m*9)
    print("diameters", max(map(dist, selected[0, 0])), max(map(dist, selected[0, 1])))
    assert max(map(dist, selected[0, 0])) == F(4, 9)
    assert max(map(dist, selected[0, 1])) == F(2, 3)
    assert all(all(q[t][0] == 0 for t in range(m)) for q in selected[0, 0])


def bound():
    blo, bhi = 16*lo*lo/9, 16*hi*hi/9
    rho = 4*rhi/l2
    # An outer polygon with rational endpoints. A smaller k is safer for v.
    k = 1/h5
    a = rho-bhi
    d = (rho-1)/(1-k)
    assert 0 < a < 1-k*d < 1 and 0 < d < bhi
    pts = [(F(0), bhi), (a, bhi), (1-k*d, d), (F(1), F(0))]
    top = max((g*g+v*v+x*x+y*y+(g*x+v*y+3*(g*y+v*x))/2)/4
              for (g, v), (x, y) in product(pts, repeat=2))
    bot = (1+F(3, 4)*blo)/2
    print("joint compromise, upper bound squared", float(bot), float(top))
    assert bot > F(".83576") and top < F(".9035")**2


if __name__ == "__main__":
    for m in (2, 4, 6):
        counts(m)
    bound()

"""Exact certificate for the pilot design and the scope of repeated inquiry."""

from collections import Counter
from fractions import Fraction as F
from functools import cache

from funding_a_test import label
from rule_accounts import mirror
from workshop_records import OUTSIDE, files, lamp_counts


@cache
def values(n, total, lit, other):
    """One authentic board group; the other 1% of issued records are uniform."""
    m = F(99*n + 2, 25600)
    b0 = F(total, 256)
    eta = F(1,100)
    b = eta + (1 - 2*eta) * b0
    def forecast(k):
        return eta + (1 - 2*eta) * (99*k + 2*b0) / (99*n + 2)
    a, r = forecast(lit), forecast(other)
    e, v = (a+r)/2, (a-r)/2
    return (m*(e-b)**2/2, m*(e-b)*v, m*v**2/2, m*v**2/(e*(1-e)))


def exact_market():
    roots = files("everyone wins")
    totals = lamp_counts(roots[0].members)
    flip = mirror(9)
    out = {}
    for hidx, h in enumerate(roots):
        groups = [(len(rs), lamp_counts(rs).tolist()) for _, rs in h.boards]
        for x in range(len(OUTSIDE)):
            nx = int(totals[x])
            b = F(1,100) + F(98,100)*F(nx,256)
            base = (b**2 + (1-b)**2)/4
            cells = Counter((n, k[x], k[flip[x]]) for n, k in groups)
            row = [base, F(0), F(0), F(0)]
            for (n, k, r), count in cells.items():
                for i, val in enumerate(values(n, nx, k, r)):
                    row[i] += count * val
            out[hidx,x] = row
    return out


def main():
    rows = exact_market()
    cbar = sum(r[2] for r in rows.values()) * 2 / len(rows)
    blind = max(r[0] for r in rows.values() if r[2] == 0)
    info = {j:r for j, r in rows.items() if r[2] > 0}
    payoff = lambda r,z: r[0] + z*r[1] + z*z*r[2]
    print("physical jobs, informative ones, common odd square", len(rows), len(info), float(cbar))
    for z in (-1,0,1):
        gap = blind-max(payoff(r,z) for r in info.values())
        assert gap > 0
        print("mean sign, gap below most profitable uninformative pilot", z, float(gap))
    thresholds = {j:(blind-r[0]) / (cbar*r[3]/4) for j,r in info.items()}
    first = min(thresholds, key=thresholds.__getitem__)
    crossing = thresholds[first]
    assert 18 < crossing < 19
    print("critical simultaneous future batch at equal prior", float(crossing), label(*first))
    for n in (18,19,20,50,100):
        best = max(rows, key=lambda j:rows[j][0] + n*cbar*rows[j][3]/4)
        s,_,_,i = rows[best]
        print("users, design, pilot, additional future each", n, label(*best), float(s), float(cbar*i/4))
    print("end-point gap and the 18/19 pilot change verified with rational arithmetic")


if __name__ == "__main__":
    main()

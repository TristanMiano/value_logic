"""Exact finite-state diagnostics after an actual edit of an established preference."""
from fractions import Fraction as F
from math import comb


def transitions(k, mobility, basin):
    # Symmetric nearest-neighbor proposals, with a missing boundary edge becoming a self-loop.
    def weight(i):
        return 4**abs(i-4) if basin else 1
    row = {}
    for j in (k-1,k+1):
        if 0 <= j <= 8:
            row[j] = mobility/2 * min(1, F(weight(j), weight(k)))
    row[k] = 1-sum(row.values())
    return row


def hitting(k, mobility, basin, limit):
    mass = {k: F(1)}
    for _ in range(limit):
        new = {}
        for i, p in mass.items():
            row = {i:F(1)} if i in (0,4) else transitions(i,mobility,basin)
            for j, q in row.items():
                new[j] = new.get(j,F(0)) + p*q
        mass = new
    return mass.get(0,0), mass.get(4,0)


def hit_time(mobility, basin):
    # Solve T(i)=1+sum P(i,j)T(j) for transient i=1,2,3 by forward elimination.
    m = []
    for i in (1,2,3):
        row = transitions(i,mobility,basin)
        m.append([F(i==j)-row.get(j,0) for j in (1,2,3)]+[F(1)])
    for i in range(3):
        lead = m[i][i]
        m[i] = [a/lead for a in m[i]]
        for j in range(3):
            if i != j:
                c = m[j][i]
                m[j] = [v-c*w for v,w in zip(m[j],m[i])]
    return m[1][-1]


def call_return(p, n=8, threshold=7):
    return sum(comb(n,k)*p**k*(1-p)**(n-k) for k in range(threshold,n+1))


def main():
    # Both processes have the same entire distribution of time until first departure from 0.
    assert transitions(0,F(1,4),False) == transitions(0,F(1),True)
    for name, mob, basin in (("neutral",F(1),False),("slow neutral",F(1,4),False),
                             ("two basins",F(1),True),("slow basin",F(1,4),True)):
        for i in range(9):
            row=transitions(i,mob,basin)
            other=transitions(8-i,mob,basin)
            assert all(p==other[8-j] for j,p in row.items())
        p = F(16,17) if basin else F(1,2)
        print(name,"natural first-departure probability",transitions(0,mob,basin)[1],
              "expected opportunities after displacement until resolution",hit_time(mob,basin),
              "eventual old-side probability",p)
        for h in (1,4,16,64):
            home, away = hitting(2,mob,basin,h)
            print(" ",h,"home/middle/censored",*[round(float(a),5) for a in (home,away,1-home-away)])
        home, away = hitting(2,mob,basin,128)
        assert home <= p <= 1-away
    for p in (F(1,2),F(16,17)):
        print("seven or eight returns",p,float(call_return(p)))


if __name__ == "__main__":
    main()

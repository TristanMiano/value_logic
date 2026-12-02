"""Which inquiries can move a genuine buyer across a finite posted tariff?"""

from collections import Counter
from fractions import Fraction as F
from functools import cache

from funding_a_test import label
from funding_certificate import exact_market
from rule_accounts import mirror
from workshop_records import OUTSIDE, files, lamp_counts


@cache
def probabilities(n, nx, k, km):
    m = F(99*n+2,25600)
    b = F(nx,256)
    conv = lambda hit: F(1,100) + F(98,100)*(99*hit+2*b)/(99*n+2)
    return m, conv(k), conv(km)


def readings(h,x):
    xs = mirror(9)
    nx = int(lamp_counts(h.members)[x])
    counts = Counter()
    for _,rs in h.boards:
        obs = lamp_counts(rs)
        counts[len(rs), int(obs[x]), int(obs[xs[x]])] += 1
    counts[0,0,0] += 128-len(h.boards)
    return [(c*m,a,b) for (n,k,km),c in counts.items() if c
            for m,a,b in [probabilities(n,nx,k,km)]]


def likelihoods(obs):
    mass = Counter({F(1): F(1,2)})  # no sale sends no new information about sign
    for m,plus,minus in obs:
        mass[plus/minus] += m*minus/2
        mass[(1-plus)/(1-minus)] += m*(1-minus)/2
    assert sum(mass.values()) == sum(l * m for l,m in mass.items()) == 1
    return mass


def knots_and_witness(prices):
    knots = set()
    high, witness = F(1), None
    for hi,h in enumerate(files("everyone wins")):
        for x in range(len(OUTSIDE)):
            for _,plus,minus in readings(h,x):
                lr = max(plus/minus, (1-plus)/(1-minus))
                if lr > high:
                    high, witness = lr, (hi,x)
                if plus != minus:
                    for k in prices:
                        t = (k-minus)/(plus-minus)
                        if 0 < t < 1:
                            knots.add(t)
    return knots,high,witness


def updated(p, lr):
    return p*lr/(1-p+p*lr)


def main():
    knots,L,witness = knots_and_witness((F(1,4),F(1,2),F(3,4)))
    first = min(knots)
    assert max(knots) == 1-first
    edge = first / (L*(1-first) + first)
    print("three prices, number of interior cuts, first cut, public LR bound, dead edge",
          len(knots), float(first), float(L), float(edge), "max LR witness", label(*witness))
    roots = files("everyone wins")
    # Conditional future service inherited from the two-office worked path.
    h = next(h for h in roots if h.initial == int("0001011"[::-1],2))
    B = int("0101011"[::-1],2)
    x = int(next(i for i,x in enumerate(OUTSIDE) if x == int("011110000"[::-1],2)))
    rs = dict(h.boards)[B]
    m,a,b = probabilities(len(rs), int(lamp_counts(h.members)[x]), int(lamp_counts(rs)[x]),
                          int(lamp_counts(rs)[mirror(9)[x]]))
    k,p = F(55,100),F(1,100)
    threshold = (k-b)/(a-b)
    hit = 0
    while updated(p,L**hit) <= threshold:
        hit += 1
    print("matched future job, plus/minus quote, cutoff in prior, first useful bundle size",
          float(a), float(b), float(threshold), hit)
    assert 1 < hit <= 3
    candidates = exact_market()
    M = max(vals[0] for vals in candidates.values() if vals[2] == 0)
    g0,g1,g2,_ = candidates[witness]
    pilots = likelihoods(readings(roots[witness[0]],witness[1]))
    states = Counter({F(1): F(1)})
    price = F(0)
    for depth in range(hit+1):
        value = sum(mass*max(F(0),p*l*(a-k)+(1-p)*(b-k)) for l,mass in states.items())
        print("bundle",depth,"net recipient value",float(value),"sacrificed pilot cash",float(price),
              "break-even beneficiaries",float(price/value) if value else None)
        if depth < hit:
            assert value == 0
        else:
            assert value > 0
            break
        expected_g = F(0)
        next_states = Counter()
        for l,mass in states.items():
            z = 2*updated(p,l)-1
            expected_g += mass*(1-p+p*l)*(g0+g1*z+g2*z*z)
            for factor,prob in pilots.items():
                next_states[l*factor] += mass*prob
        price += M-expected_g
        states = next_states


if __name__ == "__main__":
    main()

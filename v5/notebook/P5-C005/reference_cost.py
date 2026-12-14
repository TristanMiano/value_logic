"""Reference audits, P5-C005. Codex (GPT-6). All inequalities rational."""
from fractions import Fraction as Q
from math import comb
import sys

LOW, HIGH = Q(".0844"), Q(".0845")
GROUPS = ((".0087", ".0089", ".0088", ".026", ".0195", 2100, 30, 391),
          (".0562", ".0566", ".0564", ".16", ".079", 500, 47, 62))


def log_bounds(r):
    # log r = 2 atanh((r-1)/(r+1)).
    t = (r-1)/(r+1)
    n = 120
    center = sum(2*t**(2*j+1)/(2*j+1) for j in range(n))
    error = 2*abs(t)**(2*n+1)/((2*n+1)*(1-t*t))
    return center-error, center+error


def div(p, q, side):
    return p*log_bounds(p/q)[side]+(1-p)*log_bounds((1-p)/(1-q))[side]


def tail(n, k, p):
    a, b = p.numerator, p.denominator
    return 1-Q(sum(comb(n, j)*a**j*(b-a)**(n-j) for j in range(k+1)), b**n)


def power():
    total = Q(0)
    max_info = Q(0)
    target = div(Q(".99"), Q(".05"), 0)
    for lo, hi, r, u, bad, n, k, cap in GROUPS:
        lo, hi, r, u, bad = map(Q, (lo, hi, r, u, bad))
        win, lose = (1-r)/(1-u), r/u
        assert win**(n-k)*lose**k > 20
        failure = tail(n, k, hi)
        total += failure
        drift = (1-hi)*log_bounds(win)[0]+hi*log_bounds(lose)[0]
        assert drift > 0
        bound = log_bounds(20*win)[1]/drift
        assert bound < cap
        info = max(div(x, bad, 1) for x in (lo, hi))
        max_info = max(max_info, info)
        print("expected, failure, divergence", float(bound), float(failure), float(info))
    assert total < Q(".006") and target > 730*max_info
    scans = 391/(1-HIGH)+62/LOW
    assert scans < 1162 and 453+scans*Q(".23") < 730
    print("power, lower bound, scans", float(1-total), float(target/max_info), float(scans))


def contract():
    # Fix the disagreement-only T304 policy, give it the correct q.
    for q in (LOW, HIGH):
        assert (1-q)*Q(".0195")+q*(1+Q(".079"))/2 > 3*q/4
    for x in (Q(0), Q(".026")):
        for y in (Q(0), Q(".16")):
            k, l = (1+y)/2-x, Q(".53")
            diff = max(abs((1-q)*x+q*((1+y)/2-Q(".65"))) for q in (LOW, HIGH))
            c = 2*LOW**2*(1-LOW)**2/3
            ratio = (3*l*l*k-2*l**3-diff**2/(2*c))/k**3
            print("corner", float(x), float(y), float(ratio))
            assert ratio > Q(".75")


def uncertain():
    # A single fixed T304 rule across a band of q. The payoff difference
    # relative to any convex combination of the oracle values is concave.
    p, l = Q(".084"), Q(".53")
    b, v = Q(".65")*p, p*(1-p)
    for q in (Q(".0805"), Q(".090")):
        for x in (Q(0), Q(".024")):
            for y in (Q(0), Q(".14")):
                k, e = (1+y)/2-x, (1-q)*x+q*(1+y)/2
                d = q*(1-q)
                net = -(b-e)**2/2+Q(2, 3)*v*(
                    3*l*l*(d*k+(q-p)*(e-b))-l**3*(2*v+(1-2*p)*(q-p)))
                assert net > Q(".75")*Q(2, 3)*d*d*k**3
    # Chernoff bounds. Compare exponents without evaluating an exponential.
    # For 500 use 2.7 log(10) from above to keep the series short.
    assert 10**27 > 500**10
    for x, y, den in [(".0822", ".0805", 20), (".088", ".09", 20),
                      (".0822", ".0844", 500), (".088", ".0845", 10000)]:
        assert 200000*div(Q(x), Q(y), 0) > log_bounds(Q(den) if den == 20 else Q(10))[1]*(
            1 if den == 20 else (Q(27, 10) if den == 500 else 4))
    failure = Q(21, 10000)
    for group, u, n, k, cap in [(GROUPS[0], Q(".024"), 3500, 50, 472),
                                (GROUPS[1], Q(".14"), 750, 66, 86)]:
        x, r = Q(group[1]), Q(group[2])
        win, lose = (1-r)/(1-u), r/u
        assert win**(n-k)*lose**k > 20
        drift = (1-x)*log_bounds(win)[0]+x*log_bounds(lose)[0]
        assert drift > 0 and log_bounds(20*win)[1]/drift < cap
        failure += tail(n, k, x)
    assert failure < Q(".01")
    print("unknown q, lower power", float(1-failure))


def population(folder):
    from vote_data import load, count
    (votes, gold), _ = load(folder)
    data = count(votes[5000:])
    q, aa, bb = Q(0), Q(0), Q(0)
    for row, ref in zip(data, gold[5000:]):
        n = int(row.sum())
        u = int(row[ref])
        agree = sum(int(k)*(int(k)-1) for k in row)
        pairs = n*(n-1)
        q += Q(pairs-agree, pairs)
        aa += Q(agree-u*(u-1), pairs)
        bb += Q(pairs-agree-2*u*(n-u), pairs)
    a, b, q = aa/(len(data)-q), bb/q, q/len(data)
    print("q and conditional rates", float(q), float(a), float(b))
    assert LOW < q < HIGH
    for p, (lo, hi, *_) in zip((a, b), GROUPS):
        assert Q(lo) < p < Q(hi)


if __name__ == "__main__":
    contract()
    power()
    uncertain()
    if len(sys.argv) > 1:
        population(sys.argv[1])

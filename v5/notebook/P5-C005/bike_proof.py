"""Exact replay of selected held-out conclusions. P5-C005, Codex (GPT-6).

Independent of the numerical optimizer. All inequalities use rationals.
Read 2012 outcomes only after the forecasts were frozen at 4cab13dd.
"""
from fractions import Fraction as Q
from decimal import Decimal
from pathlib import Path
import json
import sys
from bike_data import days

RULES = json.loads(Path(__file__).with_name("bike_rules.json").read_text(), parse_float=Decimal)
K = Q(3, 1000)


def avg(seq):
    return sum(seq, Q(0))/len(seq)


def variance(col):
    return avg([x*x for x in col])-avg(col)**2


def price(p, switch=False):
    mu = avg(p)
    if switch:
        base = min(mu, 1-mu)
        value = base-avg([min(x, 1-x) for x in p])
    else:
        base, value = mu-mu*mu/2, variance(p)/2
    return base, max(value-K, 0)


def prove(p, y, estimates, lam, switch=False, frac=Q(9, 10)):
    base, cap = price(p, switch)
    assert lam > 0 and cap > 0
    # Start with always relying. Subtract maximal improvement for switching
    # to verification (or the other shift) at every possible price.
    prior = avg(y)
    outcomes = [((u-prior)**2, u) for u in y]
    n = len(estimates)
    total = []
    for opened in (0, 1):
        point = lam*(frac*cap+opened*K-base)
        for j, (d0, d1) in enumerate(estimates):
            left, right = Q(j, n), Q(j+1, n)
            rely = [w-(v-d0)**2+lam*h for (w, v), h in zip(outcomes, p)]
            other = [w-(v-d1)**2+lam*(1-h if switch else 0)
                     for (w, v), h in zip(outcomes, p)]
            point += avg(rely)/n
            advantage = [x-z for x, z in zip(rely, other)]
            if not opened:
                advantage = [avg(advantage)]
            if switch:
                assert n == 1
                reduction = [max(q, 0) for q in advantage]
            else:
                # Integral of (advantage-lam*f)_+ over [left,right].
                reduction = [(max(q-lam*left, 0)**2-max(q-lam*right, 0)**2)/(2*lam)
                             for q in advantage]
            point -= avg(reduction)
        total.append(point/variance(y))
    return min(total)


def read(d, key):
    return [Q(getattr(r, key)) for r in d]


# Multipliers found AFTER training, used only for proof of frozen readers.
# Fields: training sample size, service, target, view, multiplier, claimed lower bound.
TESTS = """
359 reg work one 3.81652 .08222
359 reg work fee 8.33989 .21700
359 reg work switch 2.19544 .52243
359 reg peak one 3.71344 .06907
359 reg peak fee 8.06214 .18506
359 reg peak switch 2.143 .44094
359 reg level one .35408 .06433
359 reg level fee .76478 .17399
359 reg level switch .20658 .41781
359 casual work one 4.41367 .01266
359 casual work fee 12.78965 .03084
359 casual work switch 1.12948 .00115
359 casual peak one 4.41408 .01211
359 casual peak fee 12.53492 .02973
359 casual peak switch 1.25297 .00158
359 casual level one .48539 .01232
359 casual level fee 1.26428 .03500
359 casual level switch .23345 .00505
28 reg work fee 8.34903 .21440
28 casual work fee 8.33325 .02128
90 reg work fee 7.92508 .21112
90 casual work fee 11.57988 .03241
180 reg work fee 8.22258 .21598
180 casual work fee 12.76249 .03048
"""


def rates(d):
    table = []
    for line in TESTS.strip().splitlines():
        size, name, label, key, lam, claim = line.split()
        rule = RULES[size][".".join((name, label, key))][1]
        value = prove(read(d, name), read(d, label),
                      [(Q(u), Q(v)) for u, v in rule], Q(lam), key == "switch")
        print(size, name, label, key, claim, float(value), flush=True)
        assert value >= Q(claim)
        table.append(value)
    return table


def sacrificed(p, y, weights, lo, hi, with_slope=False):
    """Solve the box projection by bisection and then exact active sets."""
    mu = avg(y)
    z = [u-mu for u in y]
    pairs = [(v, u, w) for x, w in zip(p, weights) for v, u in zip(x, z)]
    def clip(a):
        return min(hi, max(lo, a))
    def moment(t):
        return sum(u*w*clip(v-t*u) for v, u, w in pairs)
    left, right = Q(-8), Q(8)
    assert moment(left) >= 0 >= moment(right)
    for _ in range(40):
        t = (left+right)/2
        m = moment(t)
        if m == 0:
            break
        slope = sum(u*u*w for v, u, w in pairs if lo < v-t*u < hi)
        if slope > 0 and moment(t+m/slope) == 0:
            t += m/slope
            break
        if m > 0:
            left = t
        else:
            right = t
    assert moment(t) == 0
    loss = sum(w*((clip(v-u*t)-v)**2-(clip(v)-v)**2)
               for v, u, w in pairs)/(2*len(y))
    return (loss, t) if with_slope else loss


def compare(d):
    # Least squares even with perfect knowledge of a particular seller.
    # Use truthful play 90% of the time and the optimal blank otherwise.
    for name, limits in [("reg", (".141", ".125", ".124", ".775")),
                         ("casual", (".0262", ".0256", ".0283", ".0035"))]:
        p = read(d, name)
        for q, target in enumerate(("work", "peak", "level", "work")):
            y = read(d, target)
            def vote(x):
                if q != 3:
                    return x
                return Q(1, 2) if x == Q(1, 2) else Q(int(x > Q(1, 2)))
            blank = vote(avg(p))
            post = [(9*vote(t)+blank)/10 for t in p]
            mean = avg(post)
            cov = avg([v*u for v, u in zip(y, post)])-avg(y)*mean
            value = cov*cov/(variance(y)*mean*(1-mean))
            print("upper", name, target, q, float(value))
            assert value < Q(limits[q])


def mix(d):
    p = [read(d, name) for name in ("reg", "casual")]
    y = read(d, "work")
    ybar = avg(y)
    cr, cc = [avg([a*(u-ybar) for a, u in zip(x, y)]) for x in p]
    assert cr < 0 < cc and Q(".26633") < cc/(cc-cr) < Q(".26635")
    a, b = [price(x)[1] for x in p]
    assert Q(".02064") < a < Q(".02065") and Q(".00393") < b < Q(".00394")
    h, j = [sacrificed([x], y, [Q(1)], Q(0), Q(1)) for x in p]
    assert a-h <= 0 and Q(".00108") < b-j < Q(".00109")
    weights = [Q(1, 3), Q(2, 3)]
    top = (a+2*b)/3
    erased = top-sacrificed(p, y, weights, Q(0), Q(1))
    fee = top-sum(sacrificed(p, y, weights, Q(i, 5), Q(i+1, 5))
                  for i in range(5))
    named = top-(h+2*j)/3
    assert named < fee < Q(".005") < Q(".9")*top < erased
    assert 2*fee < erased
    print("top, hidden, fee fifth, name only", *(float(x) for x in (top, erased, fee, named)))


if __name__ == "__main__":
    assert __debug__
    rows = days(sys.argv[1] if len(sys.argv)>1 else None, 2012)
    assert len(rows) == 364 and sum(r.work for r in rows) == 248
    rates(rows)
    mix(rows)
    compare(rows)

"""T352. Enumerate the reference experiment, P5-C005, Codex (GPT-6)."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product

# X in units 1/sqrt(24). Prior weights are probabilities, not counts.
CLASSES = {3: Q(1, 4), -1: Q(3, 4)}


def response(x, y, fee):
    p = Q(8+x*y, 24)
    if fee < min(p, 1-p):
        return 'check'
    return 'accept' if p > Q(1, 2) else 'reverse'


def channel(x, field):
    fees = range(7, 9) if field == "band" else range(12)
    law = defaultdict(Q)
    for y, w in CLASSES.items():
        for j in fees:
            act = response(x, y, Q(2*j+1, 48))
            if field == "fee":
                key = (j, act)
            elif field == "bit":
                key = (act == 'check')
            else:
                key = act
            law[key] += w/len(fees)
    assert sum(law.values()) == 1
    return law


def saved(field, n):
    mass, moment = defaultdict(Q), defaultdict(Q)
    for x, prob in CLASSES.items():
        law = channel(x, field)
        for output in product(law, repeat=n):
            w = prob
            for a in output:
                w *= law[a]
            mass[output] += w
            moment[output] += w*x
    assert sum(mass.values()) == 1
    return sum(moment[a]**2/v for a, v in mass.items())/3


if __name__ == "__main__":
    for field in ("bit", "act", "fee", "band"):
        for n in range(1, 4):
            v = saved(field, n)
            print(field, n, v, float(v), float(3*v/8))
    assert saved("act", 1) == Q(395, 4071)
    assert saved("fee", 1) == Q(1, 6)
    for n in range(1, 8):
        assert saved("band", n) == 1-Q(3, 16)**(n-1)/(Q(1, 4)**(n-1)+Q(3, 4)**(n-1))

"""Exact relabeling witnesses and selected finite-horizon parity plans for W4's files."""

from fractions import Fraction as Q
from functools import cache
from itertools import product
import json
from pathlib import Path

SIGN = list(product((-1, 1), repeat=2))


def product_law(x, j):
    return tuple((1+s*x)*(1+t*j)/4 for s, t in SIGN)


def moments(law):
    return tuple(sum(p*f(s, t) for (s, t), p in zip(SIGN, law)) for f in
                 (lambda s, t: s, lambda s, t: t, lambda s, t: s*t))


def flips(law, target):
    r = [q/p for p, q in zip(moments(law), moments(target))]
    return tuple((1+s*r[0]+t*r[1]+s*t*r[2])/4 for s, t in SIGN)


def symmetrize(alpha, axes):
    group = [(s, t) for s, t in SIGN if (0 in axes or s == 1) and (1 in axes or t == 1)]
    return tuple(sum(alpha[SIGN.index((u*s, v*t))] for u, v in group)/len(group) for s, t in SIGN)


def expected(alpha, law):
    return sum(a*p for a, p in zip(alpha, law))


def policy(prior, depth, deltas, fees):
    plus = [tuple((1+d*z[i])/2 for z in SIGN) for i, d in enumerate(deltas)]
    negative = [tuple(1-p for p in row) for row in plus]
    stop = [tuple(Q(s*t == answer) for s, t in SIGN) for answer in (-1, 1)]

    @cache
    def rec(count):
        score = [p*plus[0][j]**count[0]*negative[0][j]**count[1]
                 *plus[1][j]**count[2]*negative[1][j]**count[3] for j, p in enumerate(prior)]
        choices = stop.copy()
        if sum(count) < depth:
            for i in (0, 1):
                pos = list(count)
                neg = list(count)
                pos[2*i] += 1
                neg[2*i+1] += 1
                up, down = rec(tuple(pos)), rec(tuple(neg))
                choices.append(tuple(p*u+(1-p)*v-fees[i] for p, u, v in zip(plus[i], up, down)))
        return max(choices, key=lambda a: expected(a, score))

    return rec((0, 0, 0, 0))


def main():
    rows = []
    for second in (1, 2):
        xi = (-Q(1, 2), Q(13, 14))
        ji = xi if second == 1 else (Q(1, 2), Q(13, 14))
        j0 = max(Q(0), ji[0])
        prior = product_law(Q(0), j0)
        for horizon in range(7):
            alpha = policy(prior, horizon, (Q(1, 2),)*2, (Q(1, 50),)*2)
            safe = symmetrize(alpha, [0] if j0 else [0, 1])
            value = expected(alpha, prior)
            corners = [expected(safe, product_law(x, j)) for x, j in product(xi, ji)]
            assert min(corners) == value
            rows.append(dict(reference_receipts=second, horizon=horizon, value=str(value),
                             symmetrized_alpha=list(map(str, safe)), corners=list(map(str, corners))))
    x0, j0, far, p = Q(1, 2), Q(1, 2), Q(9, 10), Q(1, 16)
    q = product_law(x0, j0)
    high = product_law(far, far)
    mu = tuple((1-p)*u+p*v for u, v in zip(q, high))
    relabel = flips(mu, q)
    a, b, d = moments(mu)
    scale = 1/a+1/b+1/d
    family = [tuple(Q(1, 2)+(e*x/a+f*j/b-e*f*x*j/d)/(2*scale) for x, j in SIGN) for e, f in SIGN]
    vv = [max(expected(row, law) for row in family) for law in (q, mu)]
    assert min(relabel) < 0 and vv[0] > vv[1]
    out = dict(rows=rows, example=dict(mixture=str(p), flip_masses=list(map(str, relabel)),
                                       product_value=str(vv[0]), mixture_value=str(vv[1]), gap=str(vv[0]-vv[1])))
    Path("file_symmetry.json").write_text(json.dumps(out, indent=2)+"\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()

"""P6-C001. Check the implications for choices using primitive payoffs.

Standard library, Python 3.10+. Fractions throughout except printed
summaries. This is a finite cross-check, not a substitute for the proofs.
Run from any directory. No input files or training required.
"""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def scores(a, b, v, k, f):
    """Actions decline/don't apply, decline/apply, buy & use 00,01,10,11."""
    t = a*b + v
    table = ((1-a-b+t, b-t), (a-t, t))
    assert min(map(min, table)) >= 0
    # Conditional on an offer, average the physical outcomes directly.
    base = (0, a-k)
    use = {plan: sum(table[A][B]*plan[B]*(A-k)
                     for A, B in product(range(2), repeat=2))-f
           for plan in product(range(2), repeat=2)}
    return {None: base[0], 'all': base[1], **use}


def optimal(a, b, v, k):
    u = scores(a, b, v, k, 0)
    return max(u.values())-max(0, a-k)


def report(s, k, a):
    return int((s == 1) != (k < a))


def check_calls(a, b, u):
    full = 0
    for k, f in product([F(i, 12) for i in range(13)], [F(i, 48) for i in range(14)]):
        rules = {s: scores(a, b, s*u, k, f) for s in (1, -1)}
        d = {s: max(val[p]+f for p in val if isinstance(p, tuple))
             - max(0, a-k) for s, val in rules.items()}
        g = {s: max(rs.values())-max(0, a-k) for s, rs in rules.items()}
        for s in (1, -1):
            for plan, value in rules[s].items():
                bought = isinstance(plan, tuple)
                def changed(w):
                    return bought and plan[report(w, k, a)] != int(k < a)
                regret = max(rules[s].values()) - value
                # One synthetic query. Its test must be common to all policies.
                weight = sum(g[w] for w in (-1, 1) if (w if changed(w) else -w) != s)
                assert regret >= weight >= 0
                # A comparison with an arbitrary threshold in Result 5.
                if k >= a:
                    for w in (-1, 1):
                        r = b if w == 1 else 1-b
                        t = w*(f+r*(k-a))
                        if changed(w) != (w*s*u > abs(t)):
                            assert 2*regret >= abs(s*u-t)
                if min(d.values()) < f < max(d.values()):
                    higher = max(d, key=d.get)
                    if (higher if bought else -higher) != s:
                        regret = g[s]-(d[s]-f if bought else 0)
                        assert regret >= min(abs(D-f) for D in d.values())
                full += 1
    return full


def inner(f, g, knots):
    """Integrate the product of linear interpolants."""
    return sum((y-x)*(2*f(x)*g(x)+f(x)*g(y)+f(y)*g(x)+2*f(y)*g(y))/6
               for x, y in zip(knots, knots[1:]))


def check_values(a, b, u):
    J = u**3/(6*b*(1-b))
    p = max(b, 1-b)
    kap = (2*p-1)**2/(2*p)
    for t in (F(0), F(1, 10), F(1, 3), F(1, 2), F(7, 8), F(1)):
        m = 2*t-1
        signs = {1: t, -1: 1-t}
        # Branch breakpoints calculated for each joint table.
        knots = {F(0), F(1), a}
        for v in (m*u, u, -u):
            knots.update([a+v/b, a-v/(1-b)])
        knots = sorted(knots)
        def external(k):
            return sum(w*optimal(a, b, s*u, k) for s, w in signs.items())
        def own(k):
            return optimal(a, b, m*u, k)
        assert inner(own, own, knots)/2 == J*abs(m)**3
        assert inner(external, external, knots)/2 == J*(1-kap*(1-m*m))
        for use in (F(0), F(1, 10), F(1, 2), F(1)):
            earned = (use*inner(own, own, knots) + (1-use)*inner(external, external, knots))/2
            assert J-earned >= J*(use+(1-use)*kap)*(1-m*m)


def bare_receipt(a, b, cov, length, density):
    """Marginalize offers for two optimal worlds plus matched cheap purchases.

    length is each extra price interval, density is a fee threshold.
    Return a distribution over refusal and ordered (B, act) pairs.
    """
    assert cov and density > 0
    assert min(a, 1-a)-length > abs(cov)/min(b, 1-b)
    mass = 0
    for y in (a+cov/b, a-cov/(1-b)):
        # Area of a triangle on one side of the strike.
        mass += abs(y-a)*optimal(a, b, cov, a)/2
    extra = length*density
    out = {None: 1-mass-2*extra}
    for B, D in product(range(2), repeat=2):
        appropriate = (B == D) == (cov > 0)
        out[B, D] = (b if B else 1-b)*(extra+mass*appropriate)
    assert sum(out.values()) == 1
    return out


def error_slice(h):
    # delta = h^3, choose h a reciprocal square for integer sample sizes.
    # n_0 = h^-2. n_1 = h^-2.5. Extra fees concentrated at height h^1.5.
    t = isqrt(h.denominator)
    assert h*t*t == 1
    l = F(1, t**3)
    a = b = F(1, 2)
    r = h/8
    # No fee is visible, so the first bin is [0,1].
    x = bare_receipt(a, b, r, F(1, 4), l)
    y = bare_receipt(a, b, -r, F(1, 4), l)
    chi = sum((x[k]-y[k])**2/y[k] for k in x)
    assert chi*t**5 < F(1, 20)
    return float(chi*t**4), float(chi*t**5)


if __name__ == "__main__":
    cases = 0
    for a, b, fraction in product((F(1, 3), F(1, 2), F(3, 4)),
                                  (F(1, 4), F(1, 2), F(2, 3)),
                                  (F(1, 2), F(1))):
        u = min(a, 1-a)*min(b, 1-b)*fraction
        cases += check_calls(a, b, u)
        check_values(a, b, u)
    print(cases, "offer, orientation and action cases checked")
    for t in (4, 8, 16, 32, 64, 128):
        print("t, chi squared times t^4 and t^5", t, *error_slice(F(1, t*t)))

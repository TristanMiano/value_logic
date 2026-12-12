"""Reproduce the short records, grade-law calculations and order separation.
P5-C001, Codex (GPT-6.3 Astra). Python standard library, no files or RNG.
"""
from collections import defaultdict
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from itertools import product

getcontext().prec = 48


def dec(x):
    return D(x.numerator) / D(x.denominator) if isinstance(x, F) else D(x)


def log2(x):
    return dec(x).ln() / D(2).ln()


def H(ps):
    return sum(-dec(x)*log2(x) for x in ps if x)


def h(x):
    return H([x, 1-x])


def s(t, e):
    return h(t)-h(t*(1-e))


def ds(t, e):
    return log2((1-t)/t)-dec(1-e)*log2((1-t*(1-e))/(t*(1-e)))


def explore(input_law, e, select):
    """Index 0 is low bit. A check flips the indicated grade with chance e."""
    joint, marg = defaultdict(F), defaultdict(F)
    def node(x, y, a, p):
        i = select(x, y, a)
        if i is None:
            joint[y, a] += p
            marg[y] += p
        else:
            b = 1 << i
            assert not a & b
            node(x, y, a | b, p*(1-e))
            node(x, y ^ b, a | b, p*e)
    for x, p in enumerate(input_law):
        node(x, x, 0, p)
    assert sum(joint.values()) == 1
    return marg, joint, sum(a.bit_count()*p for (_, a), p in joint.items()) / 3


def minority(x, y, a):
    if a or x in (0, 7):
        return None
    return min(x, x ^ 7, key=int.bit_count).bit_length()-1


def reroute(x, y, a):
    if x in (1, 6):
        return None
    if x in (0, 7):
        if a == 0:
            return 0
        if not (x ^ y) & 1 and a != 7:
            return a.bit_count()
        return None
    i = 2 if x in (2, 5) else 1
    if a == 0:
        return i
    if (x ^ y) >> i & 1:
        return None
    if not a & 1:
        return 0
    if (x ^ y) & 1 and a != 7:
        return 3-i
    return None


def verify_confidence():
    e, z = F(1, 4), F(1, 10)
    # Truth S, stronger grade G, earlier grade X, independent flips.
    mass = defaultdict(F)
    for states, nz, ne in product(range(8), repeat=3):
        g = states ^ nz
        x = g ^ ne
        p = F(1, 8)
        for noise, rate in ((nz, z), (ne, e)):
            p *= rate**noise.bit_count() * (1-rate)**(3-noise.bit_count())
        a = 0
        while (i := reroute(x, x ^ (a & ne), a)) is not None:
            a |= 1 << i
        mass[x, a, x ^ (a & ne), states] += p
    for x, a, y in {k[:3] for k in mass}:
        ps = [mass[x, a, y, s0] for s0 in range(8)]
        for i in range(3):
            q = sum(p for j, p in enumerate(ps) if ((j^y) >> i) & 1)/sum(ps)
            assert q == (z if a >> i & 1 else z + e*(1-2*z))
    print("posterior check for all flexible audit paths passed")


def main():
    verify_confidence()
    e = F(1, 4)
    x = [F(1, 8)]*8
    y, pair, t = explore(x, e, minority)
    assert t == F(1, 4)
    assert abs(H(pair.values())-3-3*dec(t)*h(e)) < D("1e-43")
    print("e=.25, t=.25")
    print("minority H(Y)/3, H(Y,A)/3", H(y.values())/3, H(pair.values())/3)
    print("fixed-order optimal rate, full-confidence cost of prototype",
          1-s(t, e), 1+dec(t)*h(e))
    # The concave hull leaves s at the tangent to (1,0).
    print("last point on s", 1/(dec(1-e)+dec(1-e)**(-dec(1-e)/dec(e))))
    print("entropy lower bound at any order", 1-h(t*e)+dec(t)*h(e))
    print("truth information per case with a priced confidence record",
          1-dec(t)*h(F(1,10))-dec(1-t)*h(F(3,10)))
    print("truth error (narrow and broad)", F(1,10)+(1-t)*e*F(4,5))
    e = F(9, 20)
    x = [F(j, 40) for j in [3, 9, 4, 4, 4, 4, 9, 3]]
    y, _, t = explore(x, e, reroute)
    gain = (H(x)-H(y.values()))/3
    # Concavity bounds the fixed-order saving at EVERY review fraction.
    b = F(283, 1000)
    upper = s(b, e) + max(-dec(b)*ds(b,e), dec(1-b)*ds(b,e))
    print("flexible order e=.45, t =", t, float(t))
    print("output", [str(y[i]) for i in range(8)])
    print("gain, uniform tangent upper", gain, upper)
    assert gain > D(".242") and upper < D(".241")


if __name__ == "__main__":
    main()

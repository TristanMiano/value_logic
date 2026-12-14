"""P5-C005 self-check. Hamming prefix example and T258 finite opponents.
Codex (GPT-6). Standard Python. Floating arithmetic only in the chain part.
"""
from collections import Counter
from fractions import Fraction as Q
from math import exp, log, tanh


def hamming(r):
    d = 2**r-1
    sizes = Counter()
    bias = Counter()
    for x in range(1 << d):
        s = 0
        for i in range(d):
            if (x >> i) & 1:
                s ^= i+1
        error = (1 << (s-1)) if s else 0
        assert x ^ error < 1 << d
        sizes[x ^ error] += 1
        bias[error] += 1
    length = d-r
    assert len(sizes) == 2**length
    assert set(sizes.values()) == {d+1}
    assert len(bias) == d+1 and set(bias.values()) == {2**length}
    gain = Q(d-1, d+1)**2
    assert (d*gain > length) == (r == 4)
    print("Hamming: jobs, bits, gross, parity", d, length, d*gain, gain)


def chain(d, alpha=.5, b=log(2)):
    beta = log(d)/2+b
    lo, hi = 1e-10, 1.0
    for _ in range(80):
        mid = (lo+hi)/2
        if tanh(beta*mid) < mid:
            hi = mid
        else:
            lo = mid
    m = (lo+hi)/2
    assert m > 0 and abs(tanh(beta*m)-m) < 1e-14
    h = m-(2*alpha)**.5/d
    assert 1 > h > 0
    # Sign observed correctly with probability (1+h)/2 for a single vote.
    # Conditional squared mean following k votes by direct enumeration.
    gains = []
    p = (1+h)/2
    for k in (1, 2, 3):
        a = 0.0
        for s in range(1 << k):
            j = s.bit_count()
            u, v = p**j*(1-p)**(k-j), (1-p)**j*p**(k-j)
            a += (u-v)**2/(2*(u+v))
        gains.append((m*m*a)**d)
    assert abs(gains[0]-(m*h)**(2*d)) < 1e-8
    assert abs(gains[1]-(2*m*m*h*h/(1+h*h))**d) < 1e-8
    # Middle fees. A threshold reveals the chosen sign on the whole band
    # exactly when the threshold stays outside on both orientations.
    if h > .5:
        assert (1-h)/4 < .125 < .375 < (1+h)/4
    print(d, *(round(z, 7) for z in [m, h, m**(2*d), *gains]))
    return gains


if __name__ == "__main__":
    assert __debug__
    for size in (2, 3, 4):
        hamming(size)
    print("length, m, h, full, one, two, three")
    for d in (4, 10, 100, 1000, 10000, 100000):
        out = chain(d)
    assert max(abs(v-w) for v, w in zip(out, (exp(-4), exp(-2.5), exp(-1)))) < 1e-4

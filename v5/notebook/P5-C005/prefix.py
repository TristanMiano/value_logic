"""Finite replays for T261-262. Python >=3.10. P5-C005 Codex (GPT-6)."""
from collections import Counter
from fractions import Fraction as Q
from math import log2, log
from random import Random


def syndrome(x):
    mask = 0
    while x:
        mask ^= (x & -x).bit_length()
        x &= x-1
    return mask


def actual(n):
    # Enumerate actual code outputs for every translation and input.
    counts = [Counter() for _ in range(2**n)]
    for x in range(2**n):
        for shift in range(2**n):
            i = syndrome(x ^ shift)
            center = x if i == 0 else x ^ (1 << (i-1))
            assert syndrome(center ^ shift) == 0
            counts[center][x] += 1
    for z in [Q(i, 10) for i in range(11)]:
        t = (1-z)*(n+1)/(2*n)
        for h, freq in enumerate(counts):
            assert sum(freq.values()) == 2**n
            law = {x: t*v/2**n for x, v in freq.items()}
            law[h] += 1-t
            assert sum(y*(-1)**((x ^ h).bit_count()) for x, y in law.items()) == z
            bias = 1-(1-z)/n
            loss = Q(0)
            for i in range(n):
                mean = sum(y*(1-2*(((x ^ h) >> i) & 1)) for x, y in law.items())
                assert mean == bias
                loss += 1-mean*mean
            assert loss == 2*(1-z)-(1-z)**2/n
    print("checked worlds x shifts x mixtures", n, 2**(2*n)*11)


def shape():
    rng = Random(5841)
    for _ in range(20000):
        a = rng.uniform(.001, 1)
        z0 = max(0, 2-1/a)
        z = rng.random()
        b = z*z
        c = 1-b*a/z0 if z < z0 else 2*a*(1-z)
        assert c <= min(1-b, 2*a*(1-z))+1e-12
        rate = a/max(z0, z)
        w = rng.random()
        assert min(1-w*w, 2*a*(1-w))+rate*(w*w-b) >= c-1e-12
    print("supporting lines", 20000)


def posterior():
    rng = Random(52406)
    # Low-support nonuniform mixtures. They may contain atoms with overlapping errors.
    for _ in range(2000):
        d = 127
        theta = rng.uniform(0, .6)
        cost = 4*theta/log2(d)
        eps = 1/log2(d)
        worlds = Counter({0: rng.random()})
        for _ in range(50):
            v = 0
            for _ in range(rng.randrange(1, 5)):
                v ^= 1 << rng.randrange(d)
            worlds[v] += rng.random()**3
        mass = sum(worlds.values())
        s = [0.0]*d
        par, entropy = 0., 0.
        for x, p in worlds.items():
            p /= mass
            par += p*(-1)**x.bit_count()
            entropy -= p*log2(p)
            while x:
                s[(x & -x).bit_length()-1] += p
                x &= x-1
        gap = sum(4*p*(1-p) for p in s)-cost*entropy
        lb = min(2*(1-theta-eps)*(1-abs(par)),
                 (1-cost/2*log2(log2(d)*2.718281828459045))*(1-par**2))-cost/log(2)
        assert gap >= lb-1e-12
    print("posteriors", 2000)


if __name__ == "__main__":
    assert __debug__
    actual(3)
    actual(7)
    shape()
    posterior()
    for r in [4, 8, 12, 16, 20, 32]:
        n = 2**r-1
        price = 3/log2(n)
        print(n, "trial hide, omit, critical price upper",
              2-1/n-price*(n+1)*r/(2*n), 1-price, 4*(n/(n+1))**2/r)

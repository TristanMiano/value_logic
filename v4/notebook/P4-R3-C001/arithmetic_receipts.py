"""Coherent roots at all finite moduli, branch portfolios, and a reciprocity check."""
from collections import Counter
from itertools import product
from math import isqrt, prod

D = (13,17,221)


def factors(n):
    d = 2
    while d*d <= n:
        if n%d == 0:
            e = 0
            while n%d == 0:
                n //= d
                e += 1
            yield d,e
        d += 1
    if n>1:
        yield n,1


def branch(p, e):
    if p==2:
        # Select the 2-adic root of 17 that is 1 mod 4. Look one digit ahead.
        r = 1
        for k in range(2,e):
            r, = [v for v in (r, r+(1<<k)) if (v*v-17) % (1<<(k+2)) == 0]
        return 17,r%(2**e)
    for d in D:
        if d%p and pow(d,(p-1)//2,p)==1:
            r = next(t for t in range(1,p) if t*t%p == d%p)
            m = p
            for _ in range(1,e):
                r += ((d-r*r)//m * pow(2*r,-1,p) % p)*m
                m *= p
            return d,r
    raise AssertionError(p)


def receipt(n):
    residue, m = 0,1
    for p,e in factors(n):
        _,r = branch(p,e)
        q = p**e
        residue += m * ((r-residue)*pow(m,-1,q) % q)
        m *= q
    return residue


def signatures():
    counts = Counter()
    for p in range(3,100001,2):
        if p in (13,17) or any(p%d==0 for d in range(3,isqrt(p)+1,2)):
            continue
        accepted = tuple(d for d in D if pow(d,(p-1)//2,p)==1)
        assert len(accepted) in (1,3)
        counts[accepted] += 1
    print("unramified primes through 100000",dict(counts))
    for n in range(1,7):
        alternatives = [(13,),(17,),(221,),D]
        words = list(product(alternatives,repeat=n))
        successes = sum(bool(set.intersection(*(set(v) for v in word))) for word in words)
        assert successes == 3*2**n-2
    print("one shared branch batch counts agree through six requests")


def irreducible():
    primes = [p for p in range(2,1000) if all(p%d for d in range(2,isqrt(p)+1))]
    for p in primes:
        y2 = {(2*y*y)%p for y in range(p)}
        assert any((x**4-17)%p in y2 for x in range(p))
    units = [y for y in range(1,17) if any((x**4-2*y*y)%17==0 for x in range(1,17))]
    assert {pow(y,8,17) for y in units}=={16}
    print("affine reductions checked at",len(primes),"primes; possible y mod 17 from its local equation",units)


def main():
    rs = {n:receipt(n) for n in range(1,1601)}
    for n,r in rs.items():
        assert prod(r*r-d for d in D)%n==0
        for p,_ in factors(n):
            assert r%(n//p) == rs[n//p]
    for e in range(3,15):
        q = 2**e
        roots = [r for r in range(q) if (r*r-17)%q==0]
        extend = [r for r in roots if (r*r-17)%(2*q)==0]
        assert len(roots)==4 and len(extend)==2 and branch(2,e)[1] in extend
    assert all(not any((x*x-d)%15==0 for x in range(15)) for d in D)
    print("coherent receipts through modulus",max(rs),"15 ->",rs[15],"; no factor is zero there")
    signatures()
    irreducible()


if __name__ == "__main__":
    main()

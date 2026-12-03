"""Identify a hidden real quadratic field from authenticated successful edits."""

from math import isqrt
from itertools import permutations

import numpy as np

from pell_handoffs import accepts_prime, bases, factors


def primes(limit):
    keep = bytearray([1]) * (limit+1)
    keep[:2] = b"\x00\x00"
    for p in range(2,isqrt(limit)+1):
        if keep[p]:
            keep[p*p::p] = bytes((limit-p*p)//p+1)
    return [i for i in range(2,limit+1) if keep[i]]


def field_bank():
    return [(d,v) for d,v in bases(5000) if all(e==1 for _,e in factors(d))]


def finite_bank():
    bank = field_bank()
    n = len(bank)
    first = np.zeros((n,n),dtype=np.int32)
    np.fill_diagonal(first,-1)
    last = None
    ps = primes(3000)
    for q in ps:
        if q%4 != 1:
            continue
        good = np.array([accepts_prime(d,v,q) for d,v in bank])
        split = (good[:,None] & ~good[None,:]) & (first==0)
        first[split] = q
        left = int(np.count_nonzero(first==0))
        if not left:
            last = q
            break
    assert last is not None
    for bound in (13,29,61,97,197,397,last):
        misses = np.count_nonzero(first>bound)
        both = np.count_nonzero(np.minimum(first,first.T)>bound)//2
        print("prime bound, unresolved directed pairs / undirected pairs with no test",
              bound,misses,both)
    h,k = np.argwhere(first==last)[0]
    print("last directed separation", n, n*(n-1), last, "passes", bank[h][0],"fails",bank[k][0])
    print("first directed prime percentiles", np.quantile(first[first>0],[.5,.9,.99,1]).tolist())
    return bank, first


def prime_witnesses(upper=2000):
    # Audit the exact Frobenius-marked prime subfamilies in the proof using residue tests.
    examples = {d:v for d,v in bases(50) if d in (2,5,10,13,17,26)}
    ps = primes(upper)
    sqroots = {p: {x*x % p:x for x in range(p)} for p in ps if p>2}
    for bad,good in permutations(examples,2):
        first = None
        for q,rts in sqroots.items():
            if good%q==0 or good%q in rts or bad%q==0 or bad%q not in rts:
                continue
            s = rts[bad%q]
            x,y = examples[bad]
            a = (x+s*y)%q
            witness = ((bad != 2 and q%8 == 5 and a in rts)
                       or (q%8 == 1 and a not in rts))
            if witness:
                assert not accepts_prime(bad,examples[bad],q) and accepts_prime(good,examples[good],q)
                if first is None:
                    first = q
        assert first is not None
        if (bad,good) in ((2,5),(5,2),(5,10),(13,17)):
            print("Frobenius example, refused/admitted fields, first marked q",bad,good,first)


def never_a_finite_certificate():
    # Positive reports at 5 and 13 fit arbitrarily many different fields.
    C = 5*13
    start = next(x for x in range(C*C) if (x*x+1)%(C*C)==0)
    rows=[]
    for i in range(8):
        a=start+i*C*C
        D=(a*a+1)//(C*C)
        assert a*a-D*C*C==-1
        kernel=1
        for q,e in factors(D):
            if e%2:
                kernel *= q
        rows.append((a,D,kernel))
    print("distinct possible old carriers for two positive receipts",rows[:4])


if __name__ == "__main__":
    finite_bank()
    prime_witnesses()
    never_a_finite_certificate()

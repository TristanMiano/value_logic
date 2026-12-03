"""Transport a negative Pell receipt after the integer unit changes."""

from collections import Counter
from math import isqrt, lcm, prod
from pathlib import Path
import sys

NOTEBOOK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(NOTEBOOK / "P4-R2-C001"))
sys.path.insert(0, str(NOTEBOOK / "P4-R3-C001"))
from pell_records import generate, check
from arithmetic_receipts import factors


def product(d, left, right, mod=None, cap=None):
    a,b = left
    x,y = right
    result = (a*x+d*b*y, a*y+b*x)
    if mod is not None:
        return tuple(v % mod for v in result)
    if cap is not None:
        return tuple(min(v,cap) for v in result)
    return result


def power(d, unit, k, mod=None, cap=None):
    result = (1,0)
    while k:
        if k & 1:
            result = product(d,result,unit,mod,cap)
        k //= 2
        if k:
            unit = product(d,unit,unit,mod,cap)
    return result


def prime_bound(d, q):
    if q==2 or d % q == 0:
        return q
    symbol = 1 if pow(d, (q-1)//2, q) == 1 else -1
    return q-symbol


def projective_order(d, unit, c):
    if c==1:
        return 1
    bound = lcm(*(prime_bound(d,q)*q**(e-1) for q,e in factors(c)))
    order = bound
    for q,_ in factors(bound):
        while order%q==0 and power(d,unit,order//q,mod=c)[1]==0:
            order //= q
    return order


def verify_order(d,unit,c,t):
    if d <= 1 or c < 1 or t < 1 or min(unit) <= 0:
        return False
    x,y = unit
    if x*x - d*y*y != -1:
        return False
    return (power(d,unit,t,mod=c)[1] == 0
            and all(power(d,unit,t//q,mod=c)[1] != 0 for q,_ in factors(t)))


def accepts_prime(d,unit,q):
    if q==2 or q%4==3:
        return False
    bound = prime_bound(d,q)
    while bound%2==0:
        bound //= 2
    return power(d,unit,bound,mod=q)[1] == 0


def accepts(d,unit,c):
    return all(accepts_prime(d,unit,q) for q,_ in factors(c))


def bases(upper):
    for d in range(2,upper+1):
        if isqrt(d)**2==d:
            continue
        proof = generate(d)
        assert check(d,proof)
        if len(proof.quotients)%2:
            yield d, (proof.x,proof.y)


def against_fresh(upper=200,limit=48):
    old = dict(bases(upper))
    total = positive = ordinary_exclusions = extra_exclusions = 0
    strongest = (0,None)
    for d in range(2,upper+1):
        if isqrt(d)**2==d:
            continue
        for c in range(1,limit+1):
            exact = generate(d*c*c)
            assert check(d*c*c,exact)
            yes = bool(len(exact.quotients)%2)
            total += 1
            if d not in old:
                assert not yes
                continue
            unit = old[d]
            t = projective_order(d,unit,c)
            assert verify_order(d,unit,c,t) and not verify_order(d,unit,c,2*t)
            assert yes == bool(t%2) == accepts(d,unit,c) == accepts(d,power(d,unit,3),c)
            if yes:
                positive += 1
                x,y = power(d,unit,t)
                assert (x,y) == (exact.x,c*exact.y)
                cap = 100*c+1
                assert (power(d,unit,t,cap=cap)[1] < cap) == (exact.y<=100)
                if exact.y.bit_length() > strongest[0]:
                    strongest = (exact.y.bit_length(),(d,c,t))
            elif any(q==2 or q%4==3 for q,_ in factors(c)):
                ordinary_exclusions += 1
            else:
                extra_exclusions += 1
    print("direct W2 comparisons, positive, elementary and additional exclusions from old positives",
          total, positive, ordinary_exclusions, extra_exclusions, "largest new denominator bits", strongest)


def questionnaires():
    old = list(bases(5000))
    prime_list = [q for q in range(2,400) if list(factors(q))==[(q,1)]]
    by_bound = []
    for bound in (5,13,29,61,97,197,397):
        ps = [p for p in prime_list if p<=bound]
        profiles = Counter(tuple(accepts_prime(d,unit,p) for p in ps) for d,unit in old)
        by_bound.append((bound,len(profiles),max(profiles.values())))
    print("old positive orders",len(old),"questionnaire (largest prime, classes, max population)",by_bound)
    def core(d):
        return prod(p for p,e in factors(d) if e%2)
    by_field = {}
    for d,unit in old:
        sig = tuple(accepts_prime(d,unit,q) for q in prime_list)
        if core(d) in by_field:
            assert sig == by_field[core(d)]
        by_field[core(d)] = sig
    print("distinct underlying fields",len(by_field),"distinct full observed profiles",len(set(by_field.values())))
    for d in (2,50,338):
        unit = dict(old)[d]
        print("raw base disposition",d,unit)
        for c in (5,13,17,65):
            t = projective_order(d,unit,c)
            print(" ",c,"order",t,"first y",power(d,unit,t)[1]//c if t%2 else None)
    d,unit,c=2,(1,1),5
    for k in (1,3,5):
        receipt = power(d,unit,k)
        t = projective_order(d,receipt,c)
        print("retained odd power",k,"edited index relative to receipt",t,
              "new y constructed",power(d,receipt,t)[1]//c)


if __name__ == "__main__":
    against_fresh()
    questionnaires()

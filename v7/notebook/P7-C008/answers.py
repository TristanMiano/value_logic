"""Exact teaching comparisons in P7-C008. Integer masses and weights."""
from fractions import Fraction
from itertools import product
from math import comb
from pathlib import Path
import sys

from evidence import table


def reductions(code, f, mass):
    # Var of the conditional mean with two groups.
    left = sum(c*p for c, p in zip(code, mass))
    total = sum(mass)
    right = total - left
    assert left and right
    def benefit(v):
        a = sum(x*p for x, p in zip(v, mass))
        b = sum(x*c*p for x, c, p in zip(v, code, mass))
        return Fraction((total*b - left*a)**2, total**2 * left * right)
    return [benefit(v) for v in f]


def scores(f, mass, w):
    out = []
    for rest in list(product(range(2), repeat=len(mass)-1))[1:]:
        key = (0, *rest)
        value = sum(a*b for a,b in zip(w, reductions(key, f, mass))) / sum(w)
        out.append((''.join(map(str,key)), value))
    return sorted(out, key=lambda p:-p[1])


def cases(out):
    a, b = zip(*product(range(2), repeat=2))
    f = (a, b, tuple(i*j for i,j in zip(a,b)))
    z = scores(f, [5,9,78,8], [33,15,52])
    assert z[0][0] == '0010' and z[1][1] < z[0][1]
    # Verify all the domination steps of Prop 134 on 361 rational pairs.
    for x,y in product(range(1, 20), repeat=2):
        mass = [(20-x)*(20-y), (20-x)*y, x*(20-y), x*y]
        # Reduction divided by maximal gives squared correlation.
        opt = [reductions(d, f, mass)[j] for j,d in enumerate(f)]
        def coeff(code):
            return [q/r for q,r in zip(reductions(code, f, mass),opt)]
        a1, b1 = coeff(a)[2], coeff(b)[2]
        for code in list(product(range(2), repeat=3))[1:]:
            u,v,t = coeff([0,*code])
            assert u+v <= 1
            assert ((u <= a1 and v <= b1) or t <= a1*u+b1*v+1-u-v)
    x, y, b = zip(*product(range(2), repeat=3))
    e = (x, tuple(i*j for i,j in zip(x,y)), tuple(i*j for i,j in zip(x,b)))
    m = scores(e, [1]*8, [1,2,2])
    assert m[0] == ('00000111', Fraction(17,150)) and m[1][1] == Fraction(1,10)
    table(out, 'answers', [dict(problem=key, code=c, numerator=v.numerator,
                                denominator=v.denominator, score=float(v))
                            for key, rows in [('dependent', z), ('three', m)]
                            for c,v in rows])


def aggregate(m, n):
    """Exact binomial sum for the averages lesson. Tie goes to zero."""
    wins = 0
    ones = 0
    for i,j in product(range(m+1), range(n+1)):
        if i*n+j*m > m*n:
            mass = comb(m,i) * comb(n,j)
            wins += mass
            ones += mass*i*j
    total = 1 << (m+n)
    # The answer for any individual pair is equally correlated by symmetry.
    return Fraction(m*(4*ones - wins*m*n)**2, wins*(total-wins)*(m*n)**2)


def verify(out):
    for m,n in [(1,1), (1,2), (2,2)]:
        pairs = [tuple(z) for z in product(range(2), repeat=m+n)]
        f = [tuple(z[i]*z[m+j] for z in pairs)
             for i in range(m) for j in range(n)]
        vals = scores(f, [1]*len(pairs), [1]*(m*n))
        agg = ''.join(str(int(sum(z[:m])*n+sum(z[m:])*m>m*n)) for z in pairs)
        assert 16*m*dict(vals)[agg] == aggregate(m, n)
        print((m,n),len(vals),vals[0][0],16*m*vals[0][1])
    rows = []
    for n in (4,8,16,32,64,128,256):
        for a in (1,2,3,4):
            m = n*a//4
            rows.append(dict(m=m,n=n,ratio=m/n,one=1.,mean=float(aggregate(m,n))))
    table(out,'answers_crossed',rows)


if __name__ == '__main__':
    cases(Path(sys.argv[1]))
    verify(Path(sys.argv[1]))

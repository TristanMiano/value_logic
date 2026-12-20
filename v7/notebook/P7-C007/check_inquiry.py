"""Rational enumeration of replies and payoffs including correlation and ties."""
from fractions import Fraction as F
from itertools import product


def gain(c,d,q,r,k):
    best = 0
    one = 0
    full = 0
    for x,y in product([-1,1],repeat=2):
        val = 0
        lone = 0
        for a,s in product([-1,1],repeat=2):
            mass = (1+k*a*s)/4
            win = a*c+s*d
            p = (1+x*(a*q[0]+s*q[1]))/2
            t = (1+y*(a*r[0]+s*r[1]))/2
            val += mass*p*t*win
            if y==1:
                lone += mass*p*win
            if x==y==1:
                full += mass*abs(win)
        best += abs(val)
        one += abs(lone)
    u,v = c+k*d,d+k*c
    z,w = [abs(m*u+n*v) for m,n in (q,r)]
    assert (one,best,full)==(z,max(z,w),max(abs(u),abs(v)))
    gap = (max(0,abs(u)-abs(v))*(1-max(abs(q[0]),abs(r[0])))+
           max(0,abs(v)-abs(u))*(1-max(abs(q[1]),abs(r[1]))))
    assert full-best>=gap


if __name__=='__main__':
    qs = [(F(x,2),F(y,2)) for x,y in product(range(-2,3),repeat=2)
          if abs(x)+abs(y)<=2]
    cases = 0
    for c,d in product(range(-2,3),repeat=2):
        for k in (-2,-1,0,1,2):
            for q,r in product(qs,repeat=2):
                gain(c,d,q,r,F(k,2))
                cases += 1
    print(cases,'exact cases')

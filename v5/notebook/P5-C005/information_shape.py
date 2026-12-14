"""Test the sharp surplus--orientation bound directly from posterior laws."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import sqrt


def check(x, weights):
    assert sum(weights) == 1
    assert sum(q*v for q,v in zip(weights,x)) == 0
    knots = sorted({F(-1), F(0), F(1), *x, *(-t for t in x)})
    phi = [sum(q*max(0,v-p) for q,v in zip(weights,x))-max(0,-p) for p in knots]
    odd = [(v-u)/2 for v,u in zip(phi,reversed(phi))]

    def norm(values):
        # area of affine square on each interval times 6
        return 2*sum((r-l)*(s*s+s*t+t*t)
                     for l,r,s,t in zip(knots,knots[1:],values,values[1:]))
    j,c = norm(phi),norm(odd)
    diff,plus = (sum(weights[i]*weights[k]*abs(v+sgn*w)**3
                      for i,v in enumerate(x) for k,w in enumerate(x))
                 for sgn in (-1,1))
    assert j == diff/2-sum(q*abs(v)**3 for q,v in zip(weights,x))
    assert c == (diff-plus)/4
    e = j-j*j-2*c
    assert e>=0 and e*e>=9*j*j*c
    return j,c


for i in range(1, 121):
    x = F(i,120)
    j,c = check([F(-1),x],[x/(1+x),1/(1+x)])
    assert j == 2*x*x/(1+x)
    assert c == (x-j)**2

count=0
for law in combinations_with_replacement(range(-4,5),10):
    if sum(law)==0:
        v = sorted(set(law))
        check([F(w,4) for w in v],[F(law.count(w),len(law)) for w in v])
        count+=1
print("balanced integer laws",count,"plus 120 equality cases")
for j in [.01,.1,3*sqrt(2)-4,.5,.75,.9,.95,.99]:
    c=((sqrt(j*j+8*j)-3*j)/4)**2
    print("value fraction %.7f, shared-policy cost %.9f, relative %.7f"%(j,c,c/j))

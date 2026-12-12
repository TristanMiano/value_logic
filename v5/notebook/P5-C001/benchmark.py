"""Endogenous and fallible dispatch comparisons, P5-C001, Codex (GPT-6.3 Astra).
Run on Python 3 with the standard library. Piecewise-linear rational integration.
"""
from fractions import Fraction as F
from collections import defaultdict

ZERO = F(0)
ONE = F(1)


def mean(law):
    assert sum(w for w,x in law)==1 and all(w>0 and abs(x)<=1 for w,x in law)
    return sum(w*x for w,x in law)


def prices(law, s):
    return tuple(sum(w*max(ZERO,sign*(x-s)) for w,x in law) for sign in (1,-1))


def grid(law, beta):
    points = sorted({-ONE,ONE,mean(law),*(x for _,x in law)})
    switches = []
    for l,r in zip(points,points[1:]):
        a = sum(prices(law,l))-4*beta
        b = sum(prices(law,r))-4*beta
        if a*b<0:
            switches.append(l-a*(r-l)/(b-a))
    return set(points+switches), switches


def optimum(law, beta, s):
    a,b = prices(law,s)
    original = mean(law)-s
    scores = (a*a/4,beta*original+b*b/4)
    take = int(scores[1]>scores[0])
    assert scores[1]-scores[0]==original*(beta-(a+b)/4)
    return take


def common_loss(laws, beta):
    # Buyer of world zero, operator optimized separately. Check both ends
    # of each interval with the defaults selected on its interior.
    pts = sorted(set.union(*(grid(law,beta)[0] for law in laws)))
    excess = ZERO
    for lo,hi in zip(pts,pts[1:]):
        actions = [optimum(law,beta,(lo+hi)/2) for law in laws]
        def diff(s):
            f,g = [prices(law,s)[a] for law,a in zip(laws,actions)]
            return f-g
        x,y = diff(lo),diff(hi)
        excess += (hi-lo)*(x*x+x*y+y*y)/24
    return excess


def examples(h):
    a = F(3,4)
    l = 2*h/a
    low = ([(a/2,-ONE),(a/2,1-l),(1-a,h/(1-a))],
           [(a/2,l-1),(a/2,ONE),(1-a,ZERO)])
    middle = ([(F(1,8),-ONE),(F(1,8),8*h-1),(F(1,2),4*h),(F(1,4),ONE)],
              [(F(1,4),4*h-1),(F(1,2),6*h),(F(1,4),ONE)])
    high = tuple([(F(1,8),F(-4,5)),(F(1,8),F(4,5)),(F(3,4),4*i*h/3)]
                 for i in range(2))
    for i,law in enumerate(middle):
        assert mean(law)==(3+i)*h
        assert sum(prices(law,4*h-1)) == 1
    for pair in (low,middle,high):
        assert mean(pair[1])-mean(pair[0])==h
    for beta,laws in [(F(1,8),low),(F(1,4),middle),(F(3,8),high)]:
        yield common_loss(laws,beta)/h**3


def desk(h):
    fixed = (F(-4,5),ZERO,F(4,5))
    firms = [[(F(1,8),fixed[0]),(F(3,4),4*j*h/3),(F(1,8),fixed[2])] for j in (0,1)]
    pts = sorted({-ONE,ONE,h,4*h/3,*fixed})
    def distribution(law,s):
        weights=defaultdict(F)
        for i,(w,x) in enumerate(law):
            for y in (-1,1):
                improvement = (int(fixed[i]>s)-int(0>s))*(y-s)
                weights[i,improvement] += w*(1+y*x)/2
        return dict(weights)
    for s in pts+[(x+y)/2 for x,y in zip(pts,pts[1:])]:
        assert distribution(firms[0],s)==distribution(firms[1],s)
    # Integrate absolute performance gaps of both actual desk plans.
    loss0=loss1=ZERO
    for x,y in zip(pts,pts[1:]):
        s=(x+y)/2
        loss0 += (y-x)/2*abs(s-h)*(int(h>s)!=int(0>s))
        loss1 += (y-x)/2*sum(w*abs(s-q)*(int(q>s)!=int(pred>s))
                                 for (w,q),pred in zip(firms[1],fixed))
    assert (loss0,loss1)==(h*h/4,h*h/3)
    print("Identical settled increments. Absolute losses:",loss0,loss1)


if __name__=="__main__":
    desk(F(9,100))
    table=[tuple(examples(F(1,n))) for n in (50,100,1000,10000)]
    print("Score regrets divided by h^3, weights 1/8, 1/4, 3/8:",*table[0])
    assert len(set(table))==1 and min(table[0])>0

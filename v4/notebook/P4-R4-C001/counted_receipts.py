"""Moment and finite-experiment checks for reinforced votes with partial provenance."""
from fractions import Fraction as Q
from math import log
from collections import defaultdict
import numpy as np


def record_law(theta,x,alpha,tag):
    # A tagged report includes fresh/copy, whether favorable or adverse.
    return {("fresh",y):tag*alpha*(theta if y else 1-theta) for y in (0,1)} | {
        ("copy",y):tag*(1-alpha)*(x if y else 1-x) for y in (0,1)} | {
        ("hidden",y):(1-tag)*(alpha*(theta if y else 1-theta)+(1-alpha)*(x if y else 1-x))
        for y in (0,1)}


def term(kind,y,x,alpha):
    if kind=="fresh":
        return y
    if kind=="hidden":
        return alpha*(y-(1-alpha)*x)
    return 0


def exact_checks():
    trial = 0
    for x in [Q(k,10) for k in range(1,10)]:
        for theta in [Q(1,4),Q(1,2),Q(3,4)]:
            for alpha in [Q(0),Q(1,4),Q(1,2),Q(1)]:
                for tag in [Q(0),Q(1,3),Q(1)]:
                    law = record_law(theta,x,alpha,tag)
                    exposure = tag*alpha+(1-tag)*alpha**2
                    expect = sum(p*term(k,y,x,alpha) for (k,y),p in law.items())
                    second = sum(p*term(k,y,x,alpha)**2 for (k,y),p in law.items())
                    assert sum(law.values())==1 and expect==exposure*theta and second<=exposure
                    alt = Q(2,3)
                    oth = record_law(alt,x,alpha,tag)
                    chi = sum((p-oth[k])**2/oth[k] for k,p in law.items() if oth[k])
                    m = alpha*alt+(1-alpha)*x
                    expected = (theta-alt)**2*(tag*alpha/(alt*(1-alt))+(1-tag)*alpha**2/(m*(1-m)))
                    assert chi==expected
                    trial += 1
    print("exact conditional means, second moments, likelihood-ratio increments",trial)


def raw_moments(theta,n0,x0,alpha,count):
    first,second = x0,x0*x0
    weight, anonymous, fresh, partial = 1.0,0.0,0.0,0.0
    for t in range(1,count+1):
        a,h = alpha(t),1/(n0+t)
        tag = t**(-0.25)
        py = a*theta+(1-a)*first
        xy = a*theta*first+(1-a)*second
        second = (1-h)**2*second+2*h*(1-h)*xy+h*h*py
        first = (1-h)*first+h*py
        weight *= 1-a*h
        anonymous += a*a
        fresh += a
        partial += tag*a+(1-tag)*a*a
    assert abs(first-(theta+weight*(x0-theta)))<1e-9
    return first,(second-2*theta*first+theta**2)**.5,weight,anonymous,partial,fresh


def terminal_law(theta,schedule,start=(1,1)):
    law = np.array([1.0])
    for t,alpha in enumerate(schedule):
        frac = (start[0]+np.arange(t+1))/(sum(start)+t)
        pos = alpha*theta+(1-alpha)*frac
        nxt = np.zeros(t+2)
        nxt[1:] += law*pos
        nxt[:-1] += law*(1-pos)
        law = nxt
    return law


def transcript_error(schedule,tag):
    """Enumerate short complete transcript laws for two possible task frequencies."""
    pairs = [(Q(1),Q(1),1,2)]
    for alpha in schedule:
        next_pairs = []
        for a,b,yes,total in pairs:
            x = Q(yes,total)
            law0,law1 = [record_law(th,x,alpha,tag) for th in (Q(1,4),Q(3,4))]
            for key,p in law0.items():
                if p or law1[key]:
                    next_pairs.append((a*p,b*law1[key],yes+key[1],total+1))
        pairs = next_pairs
    return sum(min(a,b) for a,b,_,_ in pairs)/2


def main():
    exact_checks()
    for power in (0,0.4,0.75,1.2):
        schedule = lambda t: 0.8*t**(-power)
        print("power",power,"mean raw score, RMSE, initial bias retained, anonymous/partial/full exposure",
              *(round(z,5) for z in raw_moments(0.75,4,0.25,schedule,100000)))
        for count in (100,1000):
            rates = [schedule(t) for t in range(1,count+1)]
            laws = [terminal_law(theta,rates) for theta in (0.25,0.75)]
            print("optimal error from terminal count at",count,round(np.minimum(*laws).sum()/2,6))
    rates = [Q(1,4),Q(3,4),Q(1,4),Q(1,2)]
    terminal = np.minimum(*(terminal_law(th,[float(r) for r in rates]) for th in (0.25,0.75))).sum()/2
    errors = [transcript_error(rates,c) for c in (Q(0),Q(1,2),Q(1))]
    assert float(errors[0])<=terminal+1e-12 and errors==sorted(errors,reverse=True)
    print("four votes: optimal sign error from terminal count / ordered / half tagged / fully tagged",
          terminal,*(str(v) for v in errors))


if __name__=="__main__":
    main()

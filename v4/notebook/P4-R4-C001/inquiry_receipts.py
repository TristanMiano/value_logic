"""Endogenous current testing and a successor's purchase of the test decision's context."""
from fractions import Fraction as Q
from math import log

import numpy as np

ACCURACY = Q(3,4)
COST_CAP = Q(1,8)


def parts(p, after=True, accuracy=ACCURACY, cost_cap=COST_CAP):
    """Uniform private price and test cost; integrate the triangular gain exactly."""
    d = 2*accuracy-1
    positive = 1-accuracy+d*p
    negative = 1-positive
    peak = d*p*(1-p)
    left, right = peak/negative, peak/positive
    propensity = (left+right)*peak/(2*cost_cap)
    if after:
        return propensity, left*peak/(2*cost_cap), right*peak/(2*cost_cap)
    return propensity,left*propensity,right*propensity


def pair_channel(p, left, right, signal_positive):
    """Outcomes in order (actual yes/default yes, yes/no, no/yes, no/no)."""
    down,up = (1-signal_positive)*left,signal_positive*right
    return (p-down,up,down,1-p-up)


def model(p, after=True):
    a,l,r = parts(p,after)
    return a,pair_channel(p,l,r,ACCURACY),pair_channel(p,l,r,1-ACCURACY)


def grouped(law, record, p):
    yes,up,down,no = law
    if record=="action":
        return (yes+up,down+no)
    if record=="changed":
        return (up+down,yes+no)
    if record=="direction":
        return (up,down,yes+no)
    if record=="pair":
        return law
    if record=="minority":
        return (yes+up,down,no) if p>=Q(1,2) else (yes,up,down+no)
    raise ValueError(record)


def next_task(p, after=True):
    """One judge's attainable return before it sees its own current use and inspection fee."""
    peak = (2*ACCURACY-1)*p*(1-p)
    a,_,_ = parts(p,after)
    # Uniform cost gives E[(gain-C)_+] = gain^2/(2*cost_cap).
    gain = peak*a/3 if after else COST_CAP*a*a/2
    return p*p/2+gain


def contextual_price(p, after=True):
    _,good,bad = model(p,after)
    values = []
    for i in (0,2):
        joint = [p*g+(1-p)*b for g,b in zip(good[i:i+2],bad[i:i+2])]
        mass = sum(joint)
        mean = p*sum(good[i:i+2])/mass
        fine = [p*g/w for g,w in zip(good[i:i+2],joint)]
        values.append(sum(w*next_task(q,after) for w,q in zip(joint,fine))/mass-next_task(mean,after))
    return values


def divergence(g,b):
    return sum(float(g_i)*log(float(g_i/b_i)) for g_i,b_i in zip(g,b) if g_i)


def exact_summary():
    for p in (Q(1,2),Q(3,4),Q(9,10),Q(99,100),Q(999,1000)):
        for after in (False,True):
            a,g,b = model(p,after)
            assert sum(g)==sum(b)==1 and min(*g,*b)>=0
            for j in range(4):
                assert p*g[j]+(1-p)*b[j]>0
            conditional = contextual_price(p,after)
            print("p, sees ticket price first",float(p),after,"buy",round(float(a),9),
                  "value of default on yes/no",*[f"{float(v):.7g}" for v in conditional])
            values = {}
            for record in ("action","changed","direction","minority","pair"):
                values[record] = divergence(grouped(g,record,p),grouped(b,record,p))
            raw = float(a)*float(2*ACCURACY-1)*log(float(ACCURACY/(1-ACCURACY)))
            assert raw+1e-12>=values["pair"]>=values["action"]-1e-12
            print("state information", {k:f"{v:.6g}" for k,v in values.items()},"raw",f"{raw:.6g}")
        assert parts(p,False)[0]==parts(p,True)[0]
    _,g,b = model(Q(1,2))
    assert grouped(g,"changed",Q(1,2)) == grouped(b,"changed",Q(1,2))


def numeric_parts(p,after):
    positive = .25+.5*p
    peak = .5*p*(1-p)
    a = 4*peak**2/(positive*(1-positive))
    scale = 4*peak if after else a
    return a,scale*peak/(1-positive),scale*peak/positive


def numeric_value(p,after):
    a,_,_ = numeric_parts(p,after)
    return p*p/2 + (.5*p*(1-p)*a/3 if after else a*a/16)


def finite(first, record, reps=1800, limit=25000, threshold=.90):
    rng = np.random.default_rng(41377)
    p = np.full(reps,.5)
    dates = np.zeros(reps,dtype=int)
    bought = np.zeros(reps)
    retrieved = np.zeros(reps)
    for t in range(1,limit+1):
        active = np.flatnonzero(dates==0)
        if not len(active):
            break
        v = p[active]
        a,left,right = numeric_parts(v,first)
        bought[active] += a  # predictable number, not a realized number of tests
        if record=="raw":
            get = rng.random(len(v))<a
            sign = rng.random(len(v))<.75  # all paths condition on the good state
            g,b = np.where(sign,.75,.25),np.where(sign,.25,.75)
            v = np.where(get,v*g/(v*g+(1-v)*b),v)
        else:
            gy,by = v-.25*left+.75*right,v-.75*left+.25*right
            yes = rng.random(len(v))<gy
            g,b = np.where(yes,gy,1-gy),np.where(yes,by,1-by)
            # Probability of a reversal in the observed direction under each state.
            gflip,bflip = np.where(yes,.75*right,.25*left),np.where(yes,.25*right,.75*left)
            mass = v*g+(1-v)*b
            broad = v*g/mass
            flipmass = v*gflip+(1-v)*bflip
            narrow1 = v*gflip/flipmass
            narrow0 = v*(g-gflip)/(mass-flipmass)
            value = ((flipmass*numeric_value(narrow1,first)
                      +(mass-flipmass)*numeric_value(narrow0,first))/mass
                     -numeric_value(broad,first))
            if record=="action":
                get = np.zeros(len(v),dtype=bool)
            elif record=="minority":
                get = (yes != (v>=.5))
            elif record=="buy default":
                get = value>.00025
            elif record=="pair":
                get = np.ones(len(v),dtype=bool)
            else:
                raise ValueError(record)
            retrieved[active] += get
            flip = rng.random(len(v))<gflip/g
            v = np.where(get,np.where(flip,narrow1,narrow0),broad)
        p[active] = v
        dates[active[(v<=1-threshold+1e-12)|(v>=threshold-1e-12)]] = t
    times = np.where(dates==0,limit,dates)
    print("price first, record, completed, restricted mean and quantiles, right exits, tests, fields",
          first,record,(dates>0).sum(),round(times.mean(),3),np.quantile(times,[.1,.5,.9]),
          round(np.mean(p>=threshold-1e-12),4),round(bought.mean(),3),round(retrieved.mean(),3))


def main():
    exact_summary()
    for p in (.11,.5,.78,.997):
        qt = Q(str(p))
        for after in (False,True):
            assert np.allclose(numeric_parts(p,after),list(map(float,parts(qt,after))))
            assert abs(numeric_value(p,after)-float(next_task(qt,after)))<1e-12
    for first in (False,True):
        for record in ("raw","action","minority","buy default","pair"):
            finite(first,record)


if __name__ == "__main__":
    main()

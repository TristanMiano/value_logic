"""Price individually useful tests, signed corrections and operating subsidies."""
from fractions import Fraction as Q
from itertools import product
from math import log

S = Q(3,4)
D = 2*S-1
R = S/(1-S)
COST_CAP = Q(1,8)


def posterior(k):
    return R**k/(1+R**k)


def contract(p, fraction):
    """Two offers with equal private information value and opposite defaults."""
    hplus = 1-S+D*p
    hminus = 1-hplus
    peak = D*p*(1-p)
    gain = fraction*peak
    return p-(peak-gain)/hminus, p+(peak-gain)/hplus, gain


def value_of_test(p,price):
    branches = [(p*S,(1-p)*(1-S)), (p*(1-S),(1-p)*S)]
    tested = sum(max(0,g-price*(g+b)) for g,b in branches)
    return tested-max(0,p-price)


def visits(kmax):
    """Expected visits before either boundary of the embedded walk under the good state."""
    size=2*kmax-1
    # v_j - s*v_(j-1) - (1-s)*v_(j+1) = 1_(j=0).
    diag=[Q(1)]*size
    rhs=[Q(i==kmax-1) for i in range(size)]
    for j in range(1,size):
        ratio=-S/diag[j-1]
        diag[j] -= ratio*(S-1)
        rhs[j] -= ratio*rhs[j-1]
    out=rhs.copy()
    out[-1]/=diag[-1]
    for j in reversed(range(size-1)):
        out[j]=(rhs[j]+(1-S)*out[j+1])/diag[j]
    assert sum(out)==kmax*(2*posterior(kmax)-1)/D
    return [(v+w)/2 for v,w in zip(out,reversed(out))]


def price(kmax,contract_type):
    total=[Q(0)]*5
    for k,vis in zip(range(1-kmax,kmax),visits(kmax)):
        p=posterior(k)
        fraction={"fair":Q(1),"fixed spread":Q(4,5),
                  "shrinking spread":1-min(p,1-p)}[contract_type]
        low,high,gain=contract(p,fraction)
        assert 0<=low<=p<=high<=1
        assert value_of_test(p,low)==value_of_test(p,high)==gain
        buy=gain/COST_CAP
        assert 0<buy<=1
        dates=2/buy
        # Per signed correction: two purchased tests; selected uniform costs average gain/2.
        baseline=(p-low)/2
        values=(dates,2, gain, 2*gain, dates*baseline)
        total=[old+vis*x for old,x in zip(total,values)]
    future=(posterior(kmax)-Q(1,2))**2/2
    return total,(total[3]+total[4])/future


def bounds(kmax=45):
    # Expected *predictable* sums over the entire unbounded service.
    # In the true good world the chance of ever visiting -k is r^-k.
    # Average good/bad worlds to get visits on both sides.
    totals=[Q(0)]*3
    for k in range(-kmax,kmax+1):
        p=posterior(k)
        vis=(1+R**(-abs(k)))/(2*D)
        for j,f in enumerate((Q(1), Q(4,5),1-min(p,1-p))):
            low,_,gain=contract(p,f)
            buy=gain/COST_CAP
            totals[j]+=vis*(2*gain+(p-low)/buy)
    return [float(v) for v in totals]


def robust_odds():
    for ratio in (Q(1),Q(3,2),Q(2),Q(3),Q(4)):
        low=S/(S+(1-S)*ratio)
        high=ratio*(1-S)/(ratio*(1-S)+S)
        drift=(float(low)*log(float(low/high))+float(1-low)*log(float((1-low)/(1-high)))
               if low>high else 0.)
        print("side imbalance, good lower, bad upper, robust log evidence",ratio,low,high,round(drift,6))
    for k,alpha in product(range(-6,7),(Q(1,4),Q(3,4),Q(1))):
        p=posterior(k)
        low,high,gain=contract(p,alpha)
        assert value_of_test(p,low)==value_of_test(p,high)==gain
    # At imbalance r the two possible worlds can generate identical public laws.
    good = (S*(1-S),(1-S)*S)
    bad = ((1-S)*S,S*(1-S))
    assert good==bad


def main():
    robust_odds()
    for k in (2,4,6,10):
        for design in ("fair","fixed spread","shrinking spread"):
            values,uses=price(k,design)
            print("boundary, confidence, design",k,round(float(posterior(k)),7),design,
                  "dates, actual tests, fees, information rent, baseline rent;",
                  *[round(float(v),6) for v in values],"future uses to pay counterparty",round(float(uses),4))
    for k in (10,25,45):
        print("unbounded service partial total counterparty costs, |k| <=",k,bounds(k))
    fair_total=float(2*(Q(1,4)+sum(1/(1+R**k) for k in range(1,60))))
    print("expected fair-price information rent",fair_total,"physical fees",fair_total/2)


if __name__=="__main__":
    main()

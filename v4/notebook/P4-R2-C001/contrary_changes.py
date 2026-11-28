"""First credible challenge after the physical state permanently changes."""
from functools import lru_cache
from math import ceil, expm1, log, log1p

from contrary_cases import C, W, RENT, ODDS, panel


@lru_cache(maxsize=None)
def amounts(k):
    _,p1,p0,t1,t0 = panel(k,"sequential")
    return list(zip(p1-p0,p0,(p1-p0)**2)),t1,t0,p1[-1],p0[-1]


def survival(start=.1, age=0, growth=0., alpha=2., horizon=100000):
    u = start
    odds0 = u/(1-u)
    lm = lc = 0.
    first = {}
    for i in range(1,horizon+1):
        k = ceil(log(3*(1-u)/u)/log(ODDS))
        terms,t1,t0,a1,a0 = amounts(k)
        var = u*u*(1-u)**2*sum(sig/(p+u*delta) for delta,p,sig in terms)
        gain = W*W*var/2
        pay = C*(u*t1+(1-u)*t0) - (u*a1+(1-u)*a0)*RENT
        b = min(1.,((age+i)**growth*gain/pay)**alpha)
        lm += log1p(-b*a0)
        lc += log1p(-b*a1)
        pfile = b*(u*a1+(1-u)*a0)
        u *= (1-b*a1)/(1-pfile)
        assert abs((lc-lm) - log((u/(1-u))/odds0)) < 2e-8
        for percentile in (.5,.9,.99):
            if percentile not in first and lc <= log1p(-percentile):
                first[percentile] = i
        if i in (1000,10000,horizon):
            print(f"u0={start:g} growth={growth:g} age={age} n={i} "
                  f"u_if_silent={u:.8f} warned_under_change={-expm1(lc):.6f} "
                  f"warned_under_majority={-expm1(lm):.6f}")
    print("first-warning quantiles up to horizon",first)


if __name__=="__main__":
    for u in (.5,.1,.01):
        survival(u)
    survival(.01,age=1000,growth=.6)

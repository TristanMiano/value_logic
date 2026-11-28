"""Privately paid investigations and privately verified public challenges."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import ceil, log

import numpy as np

D, W, V, G = .4, .5, .5, .5
C, FILE_FEE, RENT, USERS = .02, .02, .002, 4.
ODDS = (1+D)/(1-D)


def law(k, cap, prob, style):
    """Terminal signed count suffices, including for a censored path."""
    active, end = {0: prob**0}, {}
    reads = 0
    for t in range(1, cap+1):
        reads += sum(active.values())
        following = {}
        for state, mass in active.items():
            for s, chance in ((state+1,prob),(state-1,1-prob)):
                stop = (t == cap or (style != "all" and s == k)
                        or (style == "sequential" and s == -1))
                target = end if stop else following
                target[s] = target.get(s,0) + mass*chance
        active = following
    return end, reads


@lru_cache(maxsize=None)
def panel(k, style):
    cap = k if style == "all" else ceil(max(2*k/D, 8*log(2/(1-1/ODDS))/D**2))
    minority, t1 = law(k, cap, (1+D)/2, style)
    majority, t0 = law(k, cap, (1-D)/2, style)
    states = sorted(minority)
    p1 = np.array([minority[s] for s in states])
    p0 = np.array([majority[s] for s in states])
    assert np.allclose(p1/p0,ODDS**np.array(states))
    assert abs(sum(p1)-1) < 1e-12 and abs(sum(p0)-1) < 1e-12
    return cap,p1,p0,t1,t0


def case(u, k, style):
    u = np.atleast_1d(u)
    cap,p1,p0,t1,t0 = panel(k,style)
    read_cost = C*(u*t1+(1-u)*t0)
    # Output states in increasing order. The greatest possible count is k.
    total = u[:,None]*p1 + (1-u[:,None])*p0
    posterior = u[:,None]*p1/total
    private_gain = W*W*np.sum(total*(posterior-u[:,None])**2,axis=1)/2
    alert = total[:,-1]
    updated = posterior[:,-1]
    buy = np.minimum(1,(private_gain/(read_cost-alert*RENT))**2)
    chance = buy*alert
    public_gain = V*V*chance*(updated-u)**2/(2*(1-chance))
    need = chance*(FILE_FEE+RENT)/public_gain
    close = u*(1-buy*p1[-1])/(1-chance)
    return buy,chance,updated,close,need,read_cost/C,t1,t0,p1[-1],p0[-1],cap


def exact_paths():
    comparisons = 0
    for k,cap,style in product(range(1,5),range(4,9),("all","long","sequential")):
        if style=="all" and k!=cap:
            continue
        r = F(7,10)
        a,na = law(k,cap,r,style)
        b,nb = law(k,cap,1-r,style)
        assert sum(a.values()) == sum(b.values()) == 1
        assert all(a[s] == b[s]*(r/(1-r))**s for s in a)
        assert na == sum(F(1) for _ in range(cap)) if style=="all" else na <= cap
        for u in (F(1,20),F(1,5),F(1,2)):
            odds = u/(1-u)
            z = odds*(r/(1-r))**k
            q = z/(1+z)
            alarm = u*a[k]+(1-u)*b[k]
            assert q == u*a[k]/alarm
            if q>=F(3,4):
                assert (q-u)**2 >= F(1,16)
            comparisons += 1
    print("exact terminal law comparisons",comparisons)


def depth(u):
    return np.maximum(1,np.ceil(np.log(3*(1-u)/u)/log(ODDS)).astype(int))


def replay(n=512, dates=4096):
    rng = np.random.default_rng(98127)
    p = np.full(n,.5)
    h = rng.random(n)<.5
    flags = np.zeros(n,dtype=int)
    checks, operating_gain = np.zeros(n),np.zeros(n)
    largest = 0
    for _ in range(dates):
        minority = p <= .5
        u = np.where(minority,p,1-p)
        ks = depth(u)
        minority_true = minority==h
        uniform = rng.random(n)
        after = np.zeros(n)
        for k in np.unique(ks):
            mask = ks==k
            buy,pi,up,down,need,etime,t1,t0,a1,a0,cap = case(u[mask],int(k),"sequential")
            assert max(need) < USERS
            fire = uniform[mask] < buy*np.where(minority_true[mask],a1,a0)
            after[mask] = np.where(fire,up,down)
            flags[mask] += fire
            checks[mask] += buy*np.where(minority_true[mask],t1,t0)
            largest = max(largest,cap)
        p1 = np.where(minority,after,1-after)
        operating_gain += USERS*V*V*((h-p)**2-(h-p1)**2)/2
        p = p1
    print(f"markets={n} projects={dates} max_cap={largest} alerts={np.mean(flags):.4f} "
          f"mean_assays={np.mean(checks):.2f} mean_confidence={np.mean(np.maximum(p,1-p)):.5f} "
          f"right={np.mean((p>.5)==h):.5f} gross={np.mean(operating_gain):.5f} "
          f"expected_transfer={np.mean(flags)*(FILE_FEE+RENT):.5f}")


if __name__=="__main__":
    exact_paths()
    print("minority style k cap mean_reads buy chance_file posterior_on_file users_needed local_time")
    for prior in (.5,.1,.01,.001,.0001):
        k = int(depth(prior))
        for protocol in ("all","long","sequential"):
            b,pi,up,down,need,mean,*_,cap = case(prior,k,protocol)
            print(f"{prior:.4g} {protocol} {k} {cap} {mean.item():.3f} {b.item():.6g} "
                  f"{pi.item():.6g} {up.item():.5f} {need.item():.3f} "
                  f"{prior/(prior-down.item()):.5g}")
    replay()

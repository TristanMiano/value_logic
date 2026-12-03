"""Compare a mixture within appointments to an unknown permanent chart."""

import numpy as np

from funding_a_test import TestMarket
from rule_accounts import NATIVE, appointments, distributions, outside, routed


def bernoulli_loss(p, q):
    return p * np.log(p / q) + (1-p) * np.log((1-p)/(1-q))


def population(market, eta):
    # Undo the original 1% sensor flip then apply the designated independent error.
    conv = lambda q: eta + (1-2*eta)*(q-.01)/.98
    true, pure = conv(market.e), conv(market.e + market.v)
    fresh = np.sum(market.mass * true, axis=2, keepdims=True)
    axes = (1,2)
    kl = [np.sum(market.mass * bernoulli_loss(true,q), axis=axes) / true.shape[1]
          for q in (pure, fresh)]
    money = [np.sum(market.mass * (true-q)**2/2, axis=axes) / true.shape[1]
             for q in (pure, fresh)]
    return np.array(kl), np.array(money)


def emissions(data):
    valid = data.saved & data.sale
    u,x,B,y = (a[valid] for a in (data.u, data.x, data.board, data.lamp))
    out = np.empty((len(x), 3))
    for h in np.unique(u):
        ii, = np.where(u == h)
        mass, b, joint = distributions(NATIVE, int(h))
        for k, route in enumerate(("aligned","reversed","fresh")):
            _,j = routed(mass,b,joint,9,route)
            q = j[B[ii],x[ii]] / mass[B[ii]]
            out[ii,k] = np.where(y[ii],q,1-q)
    return out


def best_fixed(scores):
    a,b = scores[:,:2].T
    lo,hi = 0.,1.
    for _ in range(48):
        t = (lo+hi)/2
        if np.sum((a-b)/(t*a+(1-t)*b)) > 0:
            lo = t
        else:
            hi = t
    t = (lo+hi)/2
    return t, float(np.log(t*a + (1-t)*b).sum())


def mixture_run(scores, checks):
    weights = np.ones(1)
    logprob = 0.
    for n,(a,b,_) in enumerate(scores):
        t = (np.arange(n+1)+1) / (n+2)
        nxt = np.zeros(n+2)
        nxt[1:] += weights*t*a
        nxt[:-1] += weights*(1-t)*b
        evidence = nxt.sum()
        logprob += np.log(evidence)
        weights = nxt / evidence
        size = n+1
        if size in checks:
            logs = np.log(scores[:size]).sum(axis=0)
            fixed = np.logaddexp(logs[0],logs[1])-np.log(2)
            p_persist = np.exp(logs[0] - np.logaddexp(logs[0],logs[1]))
            mean = float(weights @ ((np.arange(size+1)+1)/(size+2)))
            mle, maximum = best_fixed(scores[:size])
            assert -1e-9 <= maximum-logprob <= np.log(size+1)+1e-8
            yield (size, mean, p_persist, mle, (logprob-fixed)/size, (logprob-logs[2])/size)


def main():
    market = TestMarket()
    for noise in (.001, .005, .01, .025, .05, .1):
        kl,money = population(market,noise)
        print("sensor error",noise,"KL (pure,fresh)",kl.mean(axis=1).round(6).tolist(),
              "cash regret",money.mean(axis=1).round(6).tolist(),
              "starts preferring fresh by KL",int(np.sum(kl[1]<kl[0])))
    checks = (16,64,256,1024,2048)
    for route in ("mixed","aligned"):
        for seed in (31,117,703):
            data = appointments(12000,seed,NATIVE,route,np.arange(len(outside(9))))
            rows = list(mixture_run(emissions(data)[:max(checks)], checks))
            assert len(rows)==len(checks)
            for row in (rows if seed == 31 else rows[-1:]):
                print(route,seed,"n, mean within, permanent+, best within, log edge over permanent/fresh",
                      np.array(row).round(5).tolist())


if __name__ == "__main__":
    main()

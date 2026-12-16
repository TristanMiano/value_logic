"""Actual sequence of review and purchase probabilities at fixed, perfectly insured jobs."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from school import save

LABELS = ("low_b","high_b","gap","low_fee","high_fee","out_of_low","out_of_high",
          "reached_low","reached_high","low_partial","high_partial","low_full","high_full")


@njit
def one(rate, n, max_fee, e, s, tmax, count, seed):
    np.random.seed(seed)
    A = 1-rate*2.1
    rho = 1-rate*.1
    h = max_fee*3.5
    u = s+(1-s)*e/2
    inherit = (1-s)*(1-e)
    out = np.zeros((count,13))
    for d in range(count):
        l,r,m,q = 0.,1.,1.,0.
        for t in range(tmax):
            lo = min(1.,max(0.,(l-r)/h))
            hi = min(1.,max(0.,(m-q)/h))
            assert lo <= hi + 1e-12
            if lo > 0:
                out[d,5] = 1.
            if hi < 1:
                out[d,6] = 1.
            if hi == 0:
                out[d,7] = 1.
            if lo == 1:
                out[d,8] = 1.
            if t >= 3*tmax//4:
                out[d,0] += lo
                out[d,1] += hi
                out[d,2] += hi-lo
                out[d,3] += .5*max_fee*lo*lo
                out[d,4] += .5*max_fee*hi*hi
                out[d,9] += (0<lo<1)
                out[d,10] += (0<hi<1)
                out[d,11] += (lo==1)
                out[d,12] += (hi==1)
            a,b = u+inherit*lo,u+inherit*hi
            i,j = 0,0
            for _ in range(n):
                x = np.random.random()
                i += x < a
                j += x < b
            z = i/n
            w = j/n
            l = (rho-(rho-A)*z)*l+(1-A)*z
            r = (A+(rho-A)*z)*r+(1-A)*(1-z)
            m = (rho-(rho-A)*w)*m+(1-A)*w
            q = (A+(rho-A)*w)*q+(1-A)*(1-w)
        out[d,0:5] /= tmax-3*tmax//4
        out[d,9:13] /= tmax-3*tmax//4
    return out


def summarize(design):
    for name, rate, n, fee, e, s, tmax, reps, seed in design:
        series = one(rate,n,fee,e,s,tmax,reps,seed)
        avg, err = series.mean(0),series.std(0,ddof=1)/np.sqrt(reps)
        assert np.isclose(avg[1]-avg[0],avg[2])
        yield dict(name=name,rate=rate,batch=n,fee=fee,e=e,s=s,T=tmax,reps=reps,seed=seed,
                   **dict(zip(LABELS,avg)),**dict(zip([k+"_se" for k in LABELS],err)))


def pilot():
    i = 0
    for rate in (.25,.4,.455):
        for e in (.002,.05):
            for s in (0,e**.4,e**.25,e**.1):
                i += 1
                yield "pilot",rate,1,.15,e,s,16384,128,44100+i
    for n in (1,2,4,8,16):
        for e in (.02,.08,.16):
            i += 1
            yield "pilot",.25,n,.15,e,0.,8192,128,44100+i


if __name__ == "__main__":
    save(Path(sys.argv[1])/"motive_pilot.csv",summarize(pilot()))

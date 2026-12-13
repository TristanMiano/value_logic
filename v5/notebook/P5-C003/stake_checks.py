"""Independent arithmetic, direct-cost simulation and competing benchmark for stake.py."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import numpy as np
from scipy.stats import binom
import stake


def exact_tests():
    zero = F(0)
    for ci in range(17):
        c = F(ci, 16)
        for strength in [F(1, 16), F(1, 4)]:
            a, b = c*strength, (1-c)*strength
            for j in range(65):
                t = F(j, 64)
                y = max(zero, min(F(1), (t-a)/(1-strength)))
                x = [1-t, max(zero,t-a*(1-y)), 1-y, y, 1-y, zero]
                for i, d in enumerate((a, b, zero, zero), 1):
                    assert x[i] == max(zero, 1-x[i-1]-d*x[i+1])
                    # Any signs are allowed. Integrate the actual trading
                    # receipts for the two possible actions at each cost half.
                    u, v = 1-x[i-1], x[i+1]
                    for own, other, verdict, low in product((1, -1), repeat=4):
                        w = (1+own*verdict*u)/2
                        cutoff = (1+own*verdict*x[i])/2
                        q0, q1 = (1-other*v)/2, (1+other*v)/2
                        prize = F(1+low*other, 2)
                        marginal = d*((q1-q0)*prize - (q1*q1-q0*q0)/2)
                        lo, hi = (zero, F(1,2)) if low == 1 else (F(1,2), F(1))
                        assert min(hi,max(lo,cutoff)) == min(hi,max(lo,w+marginal))
    print("2,210 four-job equilibria and 141,440 half-interval tests")


def response(s, c):
    # Synchronous computation and all simultaneous equations, random schedules.
    delta = c[:,None]
    x = np.full((len(c),len(s)),.5)
    for it in range(1000):
        raw = np.vstack((s,1-x[:-1]))
        raw[:-1] -= delta[:-1]*x[1:]
        y = np.maximum(0, raw)
        if np.max(np.abs(y-x)) < 1e-13:
            return y
        x = y
    raise AssertionError("iteration did not converge")


def ramp_tests():
    rng=np.random.default_rng(1762)
    inputs=np.linspace(0.,1.,257)
    for i in range(200):
        n=rng.integers(1,41)
        d=rng.uniform(0,.25,n)
        d[-1]=0
        x=response(inputs,d)
        mask=(x[-1]>1e-9)&(x[-1]<1-1e-9)
        assert np.all((-1)**(n-1)*np.diff(x[-1])>=-1e-11)
        if mask.sum()>=3:
            slopes=np.abs(np.diff(x[:,mask],axis=1))
            assert np.max(np.ptp(slopes,axis=1)) < 1e-9
            assert np.min(np.diff(slopes,axis=0), initial=1)>-1e-10
    print("200 arbitrary schedules x 257 initial values")


def sampling():
    rng=np.random.default_rng(310)
    m=50000
    n=25
    t=np.full(m,.57)
    x=np.repeat([[.92],[.2],[.12],[.63]],m,axis=1)
    ori=np.repeat([[-1],[1],[1],[-1]],m,axis=1)
    u,d=stake.batch(rng,t,x,ori,n)
    sig=rng.choice([-1,1],(n,len(t)))
    low=sig*np.where(rng.random(sig.shape)<(1+t)/2,1,-1)
    k=[]; e=[]; prof=[]
    for i in range(4):
        r=rng.random(sig.shape)
        buy=r<(1+sig*x[i]*ori[i])/2
        a=2*buy-1
        k.append((buy*sig*low).sum(0)/np.maximum(1,buy.sum(0)))
        if i:
            e.append(abs((a*sig).mean(0)))
        prof.append((buy*((1+low*ori[i])/2-r)).mean())
        sig=a
        low=2*(r<.5)-1
    A=np.vstack((u,d[:-1]))
    B=np.vstack((k,e))
    tests=[np.max(abs(A.mean(1)-B.mean(1))),
           np.max(abs(np.cov(A)-np.cov(B))),
           np.max(abs(stake.profit(t,x).mean(1)-prof))]
    print("batch mean, covariance and profit checks",tests)
    assert all(a<b for a,b in zip(tests, [.006,.002,.0015]))


def contrasts():
    with np.load(Path(stake.__file__).with_suffix('.npz')) as src:
        a, reps=src["a"], int(src["reps"])
    for gap, d in enumerate((1/32,1/8)):
        for b in stake.counts:
            c=np.array([.25,.5,.75])
            l,r=(1+c-d)/2,(1+c+d)/2
            # Threshold for equal prior likelihood of the two inputs.
            cut=np.log((1-l)/(1-r))*b/np.log(r*(1-l)/l/(1-r))
            m=np.floor(cut)
            e=(binom.sf(m,b,l)+binom.cdf(m,b,r))/2
            print("Full initial labeled cases",d,b,1-e.mean())
        y=a[:,1,:2,3,:,:,gap,:]
        mu=y[:,0].mean((2,3))
        se=np.sqrt(np.maximum(0,y[:,1]-y[:,0]**2).mean((2,3))/((reps-1)*6))
        for i in (0,2,3,4):
            print(stake.methods[i], "shared minus rival", (mu[1]-mu[i])[[0,1,3,4,5,11]],
                  "SE", np.hypot(se[1],se[i])[[0,1,3,4,5,11]])
        print("Accuracies by cut and side",y[:,0,0])


if __name__ == "__main__":
    exact_tests()
    ramp_tests()
    sampling()
    contrasts()

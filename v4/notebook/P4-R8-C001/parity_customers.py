"""Value of unnamed and named samples when a downstream machine uses parity."""

from fractions import Fraction as F
from functools import cache
from math import ceil, comb, factorial, log

import numpy as np
from scipy.special import logsumexp, xlogy, xlog1py, gammaln


@cache
def coverage(n, t):
    # Inclusion-exclusion counts sequences in which every component has been seen.
    return F(sum((-1)**j*comb(n,j)*(n-j)**t for j in range(n+1)), n**t)


def exact(n, t, sensor=F(0)):
    """Docket masses and posterior parity for each reported count, with optional read error."""
    prior = [F(comb(n,k),2**n) for k in range(n+1)]
    rates = [sensor+(1-2*sensor)*F(k,n) for k in range(n+1)]
    prob = []
    signed = []
    for s in range(t+1):
        levels = [w*comb(t,s)*p**s*(1-p)**(t-s) for w,p in zip(prior,rates)]
        prob.append(sum(levels))
        signed.append(sum((-1)**k*w for k,w in enumerate(levels)))
    assert sum(prob)==1 and sum(signed)==0
    tv = sum(abs(a) for a in signed)
    value = sum(z*z/p for p,z in zip(prob,signed) if p)/8
    return tv,value


def at_scale(n,t):
    k = np.arange(n+1, dtype=int)
    s = np.arange(t+1)
    p = k[:,None]/n
    log_tip = gammaln(t+1)-gammaln(s+1)-gammaln(t-s+1)
    log_prior = gammaln(n+1)-gammaln(k+1)-gammaln(n-k+1)-n*log(2)
    log_joint = log_prior[:,None]+log_tip+xlogy(s[None,:],p)+xlog1py((t-s)[None,:],-p)
    even,odd = logsumexp(log_joint[::2],axis=0), logsumexp(log_joint[1::2],axis=0)
    mass = np.exp(np.logaddexp(even,odd))
    z = np.tanh((even-odd)/2)
    assert abs(mass.sum()-1)<1e-7
    return (1+np.sum(mass*abs(z)))/2, np.sum(mass*z**2)/8


def main():
    for n in (2,3,4,5,6,8):
        for t in range(n):
            assert exact(n,t)==(0,0)
        tv, value = exact(n,n)
        cov = coverage(n,n)
        assert tv==cov==F(factorial(n),n**n) and 0<value<cov/8
        noisy,_ = exact(n,n,F(1,100))
        assert noisy == tv*F(98,100)**n
        # .01 per reading. Strictly positive surplus: floor+1, including exact ties.
        clientele = (n*F(1,100))//value + 1
        print("components, first-depth accuracy, unnamed/named value, parity customers",
              n,float((1+tv)/2),float(value),float(cov/8),clientele)
        mean_needed = (8*F(1,100)*n*n)//1 + 1
        print("mean customers needed for first reading",mean_needed)
    for n in (8,16,32):
        for mult in (.25,1,3):
            t = ceil(mult*n*n)
            acc,v = at_scale(n,t)
            named = float(coverage(n,t))
            print("n,t, accuracy unnamed/named, priced value unnamed/named",
                  n,t, round(float(acc),6),round((1+named)/2,6),round(float(v),6),round(named/8,6))


if __name__=="__main__":
    main()

"""Matched service information and competence. Exact numerators in the small cases."""
from fractions import Fraction as Q
from math import comb
import numpy as np


def small(s, j):
    d = s-j
    den = 2**(s+d)
    joint = [[0]*(s+1) for _ in range(s+1)]
    for a in range(j+1):
        for b in range(d+1):
            for c in range(d+1):
                joint[a+b][a+c] += comb(j,a)*comb(d,b)*comb(d,c)
    w = [comb(s,i) for i in range(s+1)]
    chi, change, disagreement = Q(-1), Q(0), 0
    dist = [0]*4
    for k,row in enumerate(joint):
        norm = w[k]*2**d
        assert sum(row)==norm
        chi += sum(Q(v**2,w[l]*w[k]*4**d) for l,v in enumerate(row))
        # Increasing coupling of conditional second count with marginal.
        q, left = 0, w[0]*norm
        for l,mass in enumerate(row):
            n = mass*2**s
            while n>0:
                part = min(n,left)
                change += Q(part*(l-q)**2,den*2**s)
                n -= part
                left -= part
                if not left and q<s:
                    q += 1
                    left = w[q]*norm
            disagreement += mass*abs(k-l)
            # Middle-half and untrimmed decision probabilities.
            for t in range(4*s):
                cell = dist[int(4*k>t)*2+int(4*l>t)]
                if t%4 in (1,2):
                    dist[int(4*k>t)*2+int(4*l>t)] = cell+mass
        assert q==s and left==0
    assert chi == sum((Q(comb(j,k),comb(s,k))**2 for k in range(1,j+1)),Q(0))
    expected = Q(d*comb(2*d,d),4**d*s)
    assert expected == Q(disagreement,s*den) == Q(dist[1]+dist[2],2*s*den)
    assert sum(dist)==2*s*den and dist[1]==dist[2] and dist[0]==dist[3]
    assert float(change) <= 16*(1+s/2)*float(chi)+.5*np.sqrt(float(s*chi))+1e-12
    return float(change/(j*j/s+j/np.sqrt(s))) if j else 0


def prob(n):
    # Stable normalized binomial masses.
    mode = n//2
    w = np.zeros(n+1)
    w[mode] = 1
    for k in range(mode,0,-1):
        w[k-1]=w[k]*k/(n-k+1)
    w[-mode:]=w[:mode][::-1]
    return w/w.sum()


def rows(s):
    # Compare overlap 1/8 to zero. For each fee pair compute covariance
    # by conditioning on the shared count. Work on the rare indicator
    # on either side for numerical stability in the tails.
    j = s//8
    idx = np.arange(1,s+1)[:,None]
    b = prob(s-j)
    lhs = np.r_[0,np.cumsum(b)]
    rhs = np.r_[np.cumsum(b[::-1])[::-1],0]
    ix = (idx-np.arange(j+1)).clip(0,len(lhs)-1)
    a = np.where(idx<=s/2,lhs[ix],rhs[ix])
    w = prob(j)
    p = a@w
    g = a - p[:,None]
    den = np.sqrt(p*(1-p))
    g = np.divide(g,den[:,None],out=np.zeros_like(g),where=den[:,None]>0)
    # The far tails have negligible mass. Avoid tiny floating-point divisors.
    g[den<1e-42] = 0
    cond = ((g*w)@g.T)**2
    def disagree(d):
        return d/s*prob(2*d)[d]
    p0,p1 = disagree(s),disagree(s-j)
    chi_table = [(j/s**2)**2,cond.mean(),(p0-p1)**2/(p0*(1-p0)),
                 np.diag(cond).mean(),cond[(s-1)//2,(s-1)//2],
                 sum((comb(j,k)/comb(s,k))**2 for k in range(1,j+1))]
    assert np.all(np.isfinite(chi_table))
    return chi_table


if __name__=="__main__":
    ratios = [small(s,j) for s in range(1,25) for j in range(s+1)]
    print("integer checks, max transport ratio",len(ratios),max(ratios))
    print("ports/route | iid | iid logged | shared | shared logged | half | exact")
    for s in [16,64,256,1024,4096]:
        print(s,*(f"{x:.5g}" for x in rows(s)))

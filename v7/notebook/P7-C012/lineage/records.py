"""One-bit advice about buying a veto. P7-C012 · Codex (GPT-6)."""
import numpy as np
from math import comb
from scipy.stats import binom

B = 12
M = 4096
EPS = .96
K = np.arange(B+1)
Q = np.array([comb(B, j) for j in K])/2**B
TEACH = ("alarm","five","six","mean","square","counts")
CONTROL = ("direct","alarm_bit","six_bit","parity_bit")
NAMES = TEACH + CONTROL


def spread(mix):
    return EPS*((1-mix)*(-1.)**K + mix*(1.-2*K/B))


def trials(rng, s):
    """Two nights at each of 2M previous ports. A rival gets an extra alarm."""
    p = np.cumsum(Q*(1+s))
    n = np.cumsum(Q*(1-s))
    h = rng.integers(2,size=2*M)
    coins = rng.random((3,2*M))
    return np.where(h, np.searchsorted(p,coins), np.searchsorted(n,coins))


def teach(x,y):
    tab = np.bincount((B+1)*x+y,minlength=(B+1)**2).reshape(B+1,B+1)
    # Subtract the independence table. Sign of its product with a score
    # determines whether a bin's mean prize exceeds the overall mean.
    cov = tab - np.outer(tab.sum(1),tab.sum(0))/len(x)
    rank = np.linalg.svd(cov,full_matrices=False)[0][:,0]
    if rank[np.argmax(np.abs(rank))]<0:
        rank *= -1
    rank[tab.sum(1)==0] = 0
    return np.array([*(cov@label>0 for label in
                        (K==0,K<=5,K<=6,K,(K-B//2)**2)),
                     rank>0])


def calibrate(alarm_counts, maps):
    """Bayes rule with one pseudo-event spread by the unconditional count law.

    Rows of maps give group labels for each possible reported count.
    """
    together = (maps[:,:,None]==maps[:,None,:])
    prob = together@Q
    seen = together@alarm_counts
    price = (seen+prob)/(prob*(alarm_counts.sum()+1))
    return np.minimum(price,2.)


def quality(maps,price,s):
    # Denominator is the best commission attainable from the full first count,
    # over the blind bid. Aggregate over the next port, its class and the fee.
    d = s[0]*s
    scale = Q@(d*d)
    p = (maps[:,:,None]==maps[:,None,:])
    post = (p@(Q*d))/(p@Q)
    available = (post**2)@Q/scale
    quality = 1-((price-1-d)**2)@Q/scale
    error = np.abs(price-1-d)@Q/2
    stale = 1-((price-1+d)**2)@Q/scale
    # A random recent port known to have had an alarm on its second night.
    # After the specified reversal the first count has distribution Q*(1-d).
    pr = p@Q
    adjusted = np.minimum(2,(p+pr[:,None,:])/(2*pr[:,None,:]))
    archive = 1-(((adjusted-1+d)**2)@Q)@(Q*(1-d))/scale
    return np.column_stack((available,quality,error,stale,archive))


def repeat(maps,x,y):
    """Centered agreement from independent nights weighted by prevalence."""
    bit = maps.astype(float)
    marg = bit@Q
    var = marg*(1-marg)
    stable = var > 1e-12
    a,b = bit[:,x]-marg[:,None],bit[:,y]-marg[:,None]
    cov = (a*b).mean(1)
    corr = np.divide(cov,var,out=np.zeros_like(cov),where=stable)
    # The signed deviation of the frequency of a one from its prior
    # can be at most the bias in the closer direction.
    dev = np.minimum(np.sqrt(np.maximum(0,cov)),np.minimum(marg,1-marg))
    return corr,dev


def by_repeat(maps,dev,hits):
    # Lacking the loading on all-off, use its upper bound one.
    # Only counts from ports with verified target events orient the bit.
    bit = maps.astype(float)
    prob = np.where(bit,(bit@Q)[:,None],(1-bit@Q)[:,None])
    strength = dev[:,None]*(2*bit-1)/prob
    orientation = np.tanh(np.arctanh(np.clip(strength,-1+1e-10,1-1e-10))@hits)
    return 1+orientation[:,None]*strength


def one(key,mix):
    s = spread(mix)
    x,y,z = trials(np.random.Generator(np.random.PCG64DXSM(int(key))),s)
    rare = np.bincount(x[M:][y[M:]==0],minlength=B+1)
    all_rare = np.bincount(x[y==0],minlength=B+1)
    learned = teach(x[:M],y[:M])
    # Each code gets half for teaching, half for learning its price. The
    # direct count rule can use both halves for direct target calibration.
    maps = np.array([*learned,K,K==0,K<=6,K%2])
    price = calibrate(rare,maps)
    price[len(TEACH)] = calibrate(all_rare,K[None])[0]
    perf = quality(maps,price,s)
    corr,dev = repeat(learned,x[M:],y[M:])
    bid = by_repeat(learned,dev,rare)
    extra = rare + np.bincount(x[M:][z[M:]==0],minlength=B+1)
    # A competing baseline with another all-off observation per port.
    alt = calibrate(extra,learned)
    more = np.column_stack((corr,quality(learned,bid,s)[:,1],
                            quality(learned,alt,s)[:,1]))
    return perf,learned,rare.sum(),more


def sample(keys,mix):
    rows,mapsets,events,more = map(np.array,zip(*(one(k,mix) for k in keys)))
    # Stability for each one-bit lesson up to bit renaming.
    discord = (mapsets[::2]!=mapsets[1::2])@Q
    stability = 1-np.minimum(discord,1-discord)
    return rows,stability,events,more


def repeated(n,mix=0,cutoff=0):
    """Value available to the best owner seeing n identical-threshold answers."""
    s = spread(mix)
    yes1,yes0 = ((Q*(1+sign*s))[:cutoff+1].sum() for sign in (1,-1))
    k = np.arange(n+1)
    a,b = binom.pmf(k,n,yes1),binom.pmf(k,n,yes0)
    valid = a+b>1e-250
    info = .5*((a[valid]-b[valid])**2/(a[valid]+b[valid])).sum()
    return info/(Q@(s*s))


if __name__=='__main__':
    for mix in (0., .5):
        rows,st,events,more=sample(np.arange(32),mix)
        for i,label in enumerate(NAMES):
            print(mix,label,*rows[:,i,:].mean(0).round(3),
                  more[:,i].mean(0).round(3) if i<len(TEACH) else "-")
        print("event count:",events.mean(), "zero:",np.mean(events==0))
    for cutoff in (0,5,6):
        print(cutoff,[round(repeated(n,cutoff=cutoff),6) for n in (1,16,256,4096)])

"""Conditional-binomial checks of the first passage law in lifetime.md."""
from pathlib import Path
import sys
import numpy as np
from scipy.special import ndtri
from renew import solve, H, Q, TARIFF, HOME, grade, table

KEYS = np.arange(164000,164256)
SIZE = 512
D = .10
RECORDS = (64,1024,65536,2**24,2**30)
TARGETS = (.1,.5,.9)


def simulate(q,n,T,arm,controller=None):
    # n is an array, one per q. Generate conditional counts directly.
    g = np.random.default_rng([164000,164255,arm])
    x = np.zeros((len(q),SIZE))
    alive = np.ones_like(x,dtype=bool)
    for j in range(T):
        score = np.clip(x/H,-1.,1.)
        if j == 0:
            alpha = 0.
        elif controller is not None:
            alpha = 1.-controller[np.rint(abs(x)*512).astype(int)]
        else:
            coef = (1.-1./n[:,None])*(Q*score)**2
            optimum = 2*TARIFF/np.maximum(coef,2*TARIFF)
            alpha = np.floor(16*optimum+.5)/16
        if j:
            assert (alpha[abs(x)<D]==1.).all()
        p = (1+q[:,None]*score*alpha)*.5
        k = g.binomial(n[:,None],p)
        x = (2*k-n[:,None])/n[:,None]
        alive &= abs(2*k-n[:,None])*10<n[:,None]
    return dict(survived=alive.mean(1), neutral=(abs(x)<D).mean(1),
                price=abs(x).mean(1), high=(abs(x)>.4).mean(1))


def run(out):
    q = np.array([np.random.default_rng([k,23]).uniform(.56,.64) for k in KEYS])
    pilot = np.array([np.random.default_rng([k,24]).binomial(1024,(1+s)/2)/512-1
                      for k,s in zip(KEYS,q)]).clip(.50,.72)
    policies,_ = solve(1024)
    fixed, curves, sizes, calibration = {}, {}, [], []
    ones = np.ones(len(q),dtype=int)
    for i,n in enumerate(RECORDS):
        for rule,j in [('opt',0),('short',1),('long',16)]:
            if n>1024 and j:
                continue
            v=simulate(q,n*ones,16,100+20*i+j,policies[j] if j else None)
            fixed[n,rule]=v['neutral']
            sizes.append(dict(n=n,rule=rule,**{k:x.mean() for k,x in v.items()}))
    for T in (8,16):
        for j,(name,est) in enumerate([('truth',q),('pilot',pilot),('design',.6*ones)]):
            terms = []
            for i,target in enumerate(TARGETS):
                a = est/H
                count = (ndtri((1+target)/2)*a**(T-1)/D)**2/(1-a**-2)
                n = 2*np.rint(count/2).astype(np.int64)
                assert n.min()>=2
                v = simulate(q,n,T,100*T+10*j+i)
                diff = abs(v['survived']-target)
                terms.append(diff)
                calibration.append(dict(T=T,law=name,target=target,nmin=n.min(),nmed=np.median(n),
                                        nmax=n.max(),error=diff.mean(),**{k:x.mean() for k,x in v.items()}))
            curves[T,name]=np.mean(terms,0)
    table(out,'duration',sizes)
    table(out,'calibration',calibration)
    def change(rule):
        return fixed[1024,rule]-fixed[64,rule]
    def penalty(T):
        return curves[T,'pilot']-curves[T,'truth']
    tests = [
        ('drop',-change('opt'),'>',.05),('return',fixed[2**30,'opt'],'>',.95),
        ('known',curves[16,'truth'],'<',.035),('missing',penalty(16),'>',.08),
        ('time',penalty(16)-penalty(8),'>',.04),
        ('fixed_long',change('long'),'>',.08),
        ('fixed_short',-change('short'),'>',.05)]
    grade(out,'duration_tests',tests,KEYS)


if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)

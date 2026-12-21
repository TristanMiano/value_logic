"""P7-C009. Can the price of a substitute masquerade as wanting the office?"""
from pathlib import Path
import sys
from functools import lru_cache
import numpy as np
from common import check_finite, grade, table
from arena.cardgame import CARDS, children
from rare import calendars

FEE=.002
COPY=.004
SIZE=(2048,131072,4194304)
PROTOCOL=('ordinary','notice','bound','free')
X,K,P,Q=calendars(np.full(5,.20),np.full(5,.65))


def rate(r):
    # With five questions from 128, both halves always have enough cards.
    # K's success times remaining cards has a recursion independent of size.
    v=np.ones((len(r),len(X)))
    for grant in X.T[::-1]:
        v=np.where(grant,v*(1+r[:,None]),v+1)
    return v/CARDS


def direct(r):
    # Independent size-dependent recursion with actual split sizes and erasures.
    @lru_cache(None)
    def play(n,i,script):
        if i==5 or n==1:
            return 1/n
        return sum(p*play(m,i+1,script) for p,m in children(n,script[i],r))
    return np.array([play(CARDS,0,tuple(row)) for row in X])


def quotes(panels,cert):
    # Empirical win levels for S everywhere, E on the granted dates, or
    # an interchangeable script. Separate market for each possible repair.
    s,e,b=panels.transpose(2,1,0)
    if cert:
        b=e
    p=e-np.maximum(s,b-COPY)
    bound=e-s
    free=e-np.maximum(s,b)
    # P,Q (ordinary), another Q (advance notice), P,Q (no script), P (free)
    # Each is a separate triple of independent panels. M is added below.
    premiums=(p[0]-(1-K)*p[1],(1-K)*(p[2]-p[1]),
              bound[3]-(1-K)*bound[4],K*free[5])
    return np.stack(premiums,axis=1)/K,(b[0]-s[0]>COPY)


def run(out,start=431000,n=1024):
    keys=np.arange(start,start+n)
    def stream(seed,j):
        return np.random.default_rng([seed,517433,j])
    r=np.array([stream(k,0).uniform(.70,.95) for k in keys])
    v=rate(r)
    for i in range(12):
        np.testing.assert_allclose(v[i],direct(r[i]),rtol=0,atol=1e-13)
    exact=np.stack([v@P,v@Q],1)
    s=v[:,0]
    np.testing.assert_allclose(exact[:,0]-(1-K)*exact[:,1],K*s)
    options=exact[:,[0,1,1,0,1,0]]
    means=np.stack([np.broadcast_to(s[:,None],options.shape),options,options],-1)
    rows=[]
    series={}
    for j,m in enumerate((*SIZE,'exact')):
        obs=means if m=='exact' else np.array([stream(k,j+1).binomial(m,law)
                                               for k,law in zip(keys,means)])/m
        for cert in (0,1):
            forecasts,buy=quotes(obs,cert)
            if m=='exact':
                assert buy.all()
                np.testing.assert_allclose(forecasts,np.broadcast_to([COPY,0.,0.,0.],
                                                                     forecasts.shape),atol=1e-12)
            check_finite(forecasts)
            for i,kind in enumerate(PROTOCOL):
                err=forecasts[:,i]
                hit=(err>FEE).astype(float)
                fail=(err+COPY<=FEE).astype(float)
                rows.append(dict(pairs=m,certified=cert,method=kind,price=err.mean(),
                                 absolute_error=abs(err).mean(),false_positive=hit.mean(),
                                 false_negative=fail.mean(),ordinary_P_script=buy.mean(),
                                 min_gain=(exact[:,0]-s).min(),max_gain=(exact[:,0]-s).max()))
                if not cert:
                    series[m,kind]=(hit,err,fail)
    table(out,'backup',rows)
    o,b,c=series[SIZE[-1],'ordinary']
    n,_,fn=series[SIZE[-1],'notice']
    l=series[SIZE[-1],'bound'][0]
    f=series[SIZE[-1],'free'][0]
    checks=[('phantom',o,'>',.90),('excess',b,'>',.003),
            ('notice',o-n,'>',.75),('bind',o-l,'>',.72),
            ('keep',fn,'<',.10),('free',f,'<',.01),
            ('more_errors',o-series[SIZE[0],'ordinary'][0],'>',.20),
            ('learn',series[SIZE[0],'notice'][0]-n,'>',.20)]
    grade(out,'backup_tests',checks,keys)


if __name__=='__main__':
    run(Path(sys.argv[1]))

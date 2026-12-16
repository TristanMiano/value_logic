"""Relative consent and the symmetric constant-threshold example. Codex (GPT-6)."""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from bonus import inputs,payoff,play,free,N,CREDIT,LEVEL
from measure import table


def run(work):
    body,ticket,_=inputs(work,'escrow')
    first=np.random.default_rng(871502).random((len(body),len(LEVEL)))<.5
    pay=payoff(N,LEVEL)
    rows=[]
    for name,p,h in [('direct',ticket,body-ticket),('predictor',body,0.*body)]:
        x,info=play(p,h,pay,CREDIT,first)
        _,bid,bet=free(p,h)
        dice=-.125*((bid-body)**2+(bid[:,::-1]-body)**2)
        transfer=.25*((bet[:,::-1]-p)**2-(bet-p)**2)
        def consent(x,y):
            return (x.min(1)>=-1.e-8).mean(),(y.min(1)>=-1.e-8).mean()
        pooled=[]
        for j,(d,c) in enumerate(zip(CREDIT,LEVEL)):
            y=2.*x[:,j]/(N-1)-1.
            q=y.mean(1,keepdims=True)
            g=y-q
            stake=g*(c-.5*np.log(np.maximum(abs(g),1.e-100)))
            r=-.25*(q-body)**2+stake*(p-q)+q*d*.5*np.array([1.,-1.])
            if j>=2:
                assert info[:,j,1].min()==1
                pooled.append(r)
            a,b=consent(r-dice,r-dice-transfer)
            rows.append(dict(lab=name,c=c,d=d,plain=a,scored=b,standalone=(r.min(1)>=-1.e-8).mean()))
        r=np.mean(pooled,axis=0)
        a,b=consent(r-dice,r-dice-transfer)
        rows.append(dict(lab=name,c='pooled',d='±',plain=a,scored=b,standalone=(r.min(1)>=-1.e-8).mean()))
    table(work,'drift_entry',rows)
    rows=[]
    for p in [-.25,0.,.25]:
        for h in [0.,.1,.25]:
            for c in [.5,1.,2.5]:
                for d in [0.,.4,-.4]:
                    def fun(g):
                        return (2*g*(c-.5*np.log(abs(g))) if g!=0. else 0.)-h-d
                    g=brentq(fun,-1.,1.)
                    assert abs(p)+abs(g)<1.
                    r=p+g
                    o=p-g
                    for t,y,s in [(r,o,1.),(o,r,-1.)]:
                        def gain(x):
                            q=.5*(x+y)
                            z=.5*(x-y)
                            return -.25*(q-p-s*(h+d))**2+z*(c-.5*np.log(np.maximum(abs(z),1.e-99)))*(p-q)
                        assert gain(t)>=gain(np.linspace(-1.,1.,20001)).max()-1.e-12
                    rows.append(dict(p=p,h=h,c=c,d=d,t=r,y=o,threshold=(r+o)/2))
    table(work,'drift_symmetric',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

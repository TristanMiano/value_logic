"""Can any common teaching decision win both owners' support?
Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from report_stats import gap
from retire_stats import TRUTH
from rival_stats import fetch,CASH,N,COST,SCALE
from measure import table


def gain(d,threshold):
    b=threshold.clip(-SCALE,SCALE)
    return ((b+SCALE)*d+.5*(SCALE**2-b**2)).mean(1)/(2*SCALE)


def boundary(x,y,outside):
    u,v=outside
    def outcome(weight):
        t=weight[:,None]*x+(1-weight[:,None])*y
        return gain(x,t)-u,gain(y,t)-v
    first=np.zeros(N)
    last=np.ones(N)
    a,b=outcome(first)
    c,d=outcome(last)
    # Gain difference (first minus second) is nondecreasing in weight.
    assert np.all(a<=c+1.e-12) and np.all(b>=d-1.e-12)
    for j in range(37):
        mid=(first+last)*.5
        g,h=outcome(mid)
        left=g<h
        first=np.where(left,mid,first)
        last=np.where(left,last,mid)
    z=(first+last)*.5
    z=np.where(a>=b,0.,np.where(c<=d,1.,z))
    p,q=outcome(z)
    floor=np.minimum(p,q)
    upper=z*p+(1.-z)*q
    assert np.all(upper>=floor-1.e-12)
    assert np.max(upper-floor)<1.e-9
    assert np.all((floor>COST)==(upper>COST))
    r,s=outcome(np.full(N,.5))
    surplus=np.minimum(r,s)
    assert (surplus<=floor+1.e-10).all()
    t=(z[:,None]*x+(1.-z[:,None])*y).clip(-SCALE,SCALE)
    a=TRUTH[:,None]-TRUTH[None,:]
    probability=(t+SCALE)/(2*SCALE)
    quality=.5+.5*(a.ravel()[None,:]*probability).mean(1)
    ex=gap(CASH[::2]).reshape(N,-1)
    money=.5*(gain(ex,t)+gain(-ex,t))
    lost=gain(ex,ex)-money
    return dict(bound=floor,upper=upper,weight=z,half=surplus,quality=quality,lost=lost)


def run(work):
    rows=[]
    cases=[]
    for j in (4,5,13,0,1,12):
        actor,forecast=fetch(work,j)
        for power in ([1.,.9,.8,.7,.6,.5,.4,.3,.2,.1,0.] if j in (4,0) else [1.]):
            scores=actor*power+(1.-power)*forecast
            both=gap(scores).reshape(2*N,-1)
            x,y=both[::2],both[1::2]
            cash=gap(CASH).reshape(2*N,-1)
            cost=gain(both,cash)
            correct=gap(np.tile(.80*TRUTH,(2*N,1))).reshape(2*N,-1)
            bytruth=gain(both,correct)
            neutral=gain(both,np.zeros_like(both))
            ideal=gain(both,both)
            outside={'own_money':cost,'truth':bytruth,'best':np.maximum(cost,bytruth),
                     'uninformed':neutral,'own_action':ideal}
            if power!=1.:
                outside={'own_money':cost}
            for name,base in outside.items():
                out=boundary(x,y,(base[::2],base[1::2]))
                v=out['bound']
                z=out['weight']
                u=out['upper']
                assert not (name=='own_action' and u.max()>1.e-8)
                openvote=v>COST
                simple=out['half']>COST
                off=.5 if name in ['own_money','uninformed'] else np.nan
                rows.append(dict(job=j,power=power,free=name,
                         price=v.mean(),q10=np.quantile(v,.10),median=np.median(v),
                         q90=np.quantile(v,.90),positive=(v>1.e-9).mean(),
                         equal=simple.mean(),negotiated=openvote.mean(),
                         new=(openvote&~simple).mean(),impossible=(u<=COST).mean(),
                         half=(v>.0005).mean(),double=(v>.002).mean(),
                         divergence=np.mean(abs(z-.5)),quality=out['quality'].mean(),
                         gain_quality=((out['quality']-off)*openvote).mean(),
                         cash_delta=((out['lost']+COST)*openvote).mean()
                                       if name=='own_money' else np.nan,
                         error=(u-v).max()))
                if j in (4,0) and power==1. and name in ('own_money','best'):
                    for i in range(N):
                        cases.append(dict(job=j,free=name,pair=i,**{k:h[i] for k,h in out.items()}))
    table(work,'compact',rows)
    table(work,'compact_cases',cases)


if __name__=='__main__':
    run(Path(sys.argv[1]))

"""When a common accuracy judge can only win across venues.
Codex (GPT-6) · P7-C003."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from port_train import N,P
from port_stats import PRICE,SCALE,SIGN,evaluate
from measure import table


def offers(n):
    i,j=np.array(list(product(range(n+1),range(21-n)))).T
    return .1*(i-j+10-n),.1*(i+j)-1.


def tests(v,n,co):
    m,a=offers(n)
    private=SIGN[:,None]*m[None,:]
    d=.2*private
    truth=.15*a
    x=v[:,:,0]
    y=v[:,:,1]
    plans=dict(actor=x,forecast=y,exact=d,residual=d+x-y,
               advocacy=co[:,0,None]*private,accuracy=co[:,1,None]*a[None,:],
               fitted=co[:,0,None]*private+co[:,1,None]*a[None,:],
               simple=.1*private+truth[None,:])
    base=evaluate(plans,np.stack([.2*m,-.2*m]),(SIGN<0).astype(int),a)
    action=evaluate(plans,truth,np.zeros(2*N,int),a)
    audits={key:action[key]-base[key]-PRICE for key in plans}
    assert np.allclose(audits['residual'],audits['exact']+audits['actor']-audits['forecast'])
    # Independent literal application of the threshold rule to ordered
    # comparisons and all fees by integration (second side, learned).
    for side in [0,1]:
        def direct(t):
            z=(t[:,None]-t).clip(-SCALE,SCALE)
            delta=x[side,:,None]-x[side]
            return ((delta*(z+SCALE)+.5*(SCALE**2-z**2))/(2*SCALE)).mean()
        assert abs(direct(truth)-direct(d[side])-PRICE-audits['actor'][side])<1.e-12
    return audits


def fit(z):
    # Learn an explanatory two-coordinate account from balanced offers
    # only. No extreme-outcome data in either coefficient.
    m,a=offers(10)
    assert abs(m@a)<1.e-10
    return np.stack([SIGN*(z@m)/(m@m),(z@a)/(a@a)],axis=1)


def open_region(high,low):
    # w high venue, 1-w low venue. Both strict net gains required.
    stop=high-low
    with np.errstate(divide='ignore',invalid='ignore'):
        roots=-low/stop
    left=np.where(stop>0,roots,0.).reshape(N,2).max(1).clip(0,1)
    right=np.where(stop<0,roots,1.).reshape(N,2).min(1).clip(0,1)
    valid=((stop!=0)|(low>0)).reshape(N,2).all(1)&(left<right)
    return np.where(valid,right-left,0.)


def run(work):
    rows=[]
    detail=[]
    for job in [4,5,13]:
        with np.load(work/'port'/f'dialect_{job}.npz') as z:
            panels={}
            for n in [10,13,16,19,1,4,7]:
                v=np.where(SIGN[:,None,None]==1,z[f'yes{n}_'],z[f'no{n}_'])
                if n==10:
                    co=fit(v[:,:,0])
                panels[n]=tests(v,n,co)
        for n in [10,13,16,19]:
            start=panels[n]
            opposite=panels[20-n]
            for key in start:
                x=start[key]
                y=opposite[key]
                width=open_region(x,y)
                joint=lambda h:(h>0.).reshape(-1,2).all(1)
                for s in [0.,.10,.25,.4,.5,.6,.75,.9,1.]:
                    gain=s*x+(1.-s)*y
                    observed=s*start['actor']+(1.-s)*opposite['actor']
                    ok=joint(gain)
                    rows.append(dict(job=job,model=key,yes=n,weight=s,
                          left=gain[::2].mean(),right=gain[1::2].mean(),
                          buyL=(gain[::2]>0).mean(),buyR=(gain[1::2]>0).mean(),
                          joint=ok.mean(),agree=(ok==joint(observed)).mean(),
                          votes=((gain>0)==(observed>0)).mean(),
                          new=(ok&~joint(x)&~joint(y)).mean(),any=(width>0).mean(),
                          volume=width.mean(),adv=co[:,0].mean(),accuracy=co[:,1].mean()))
                if n==19 and job==4:
                    for i in range(N):
                        k=2*i
                        detail.append(dict(model=key,pair=i,first_yes=x[k],second_yes=x[k+1],
                            first_no=y[k],second_no=y[k+1],volume=width[i]))
    table(work,'two_venues',rows)
    table(work,'venue_pairs',detail)


if __name__=='__main__':
    run(Path(sys.argv[1]))

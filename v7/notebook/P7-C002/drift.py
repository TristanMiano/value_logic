"""Account for stale meanings using realised decisions with uniform prices.

Post-hoc diagnosis compares no-change, constant recalibration and branch
recalibration. Online alternatives always use earlier observations only.
"""
from pathlib import Path
import sys
import numpy as np
from bulletin import market, trial, noise_free_benefit as gain
from rentals import cities
from city_test import omit
from school import save

ROLES=("midday","quiet")
WINDOWS=(14,28,56,84,1024)


def decompose(y,base,bit,action):
    """Return exact accounting of two-branch updates for each role.

    Requires updates constant within branches. If clipping varies within
    branch, include the exact surplus of further within-branch variation.
    """
    assert len(y)==len(bit)
    r=y-base
    d=action-base
    p=bit.mean()
    assert 0<p<1
    avg=d.mean(0)
    x=d[bit].mean(0)-d[~bit].mean(0)
    truth=r[bit].mean(0)-r[~bit].mean(0)
    between=avg[None,:]+(bit[:,None]-p)*x[None,:]
    bias=avg*(r.mean(0)-.5*avg)
    information=.5*p*(1-p)*truth**2
    mismatch=.5*p*(1-p)*(x-truth)**2
    other=((r-.5*(between+d))*(d-between)).mean(0)
    score=gain(y,base,action).mean(0)
    assert np.allclose(bias+information-mismatch+other,score,atol=1.e-12,rtol=0)
    return dict(freq_no=1-p,average_residual=r.mean(0),average_update=avg,
                jump=x,ideal_jump=truth,bias=bias*1.e3,distinction=information*1.e3,
                stale=mismatch*1.e3,extra=other*1.e3,gain=score*1.e3)


def earlier(x,a,b,w):
    """Means of up to w previous days starting at a. Return days b onward."""
    end=np.arange(b,len(x))
    start=np.maximum(a,end-w)
    prefix=np.r_[np.zeros_like(x[:1]),np.cumsum(x,axis=0)]
    n=(end-start).reshape((-1,)+(1,)*(x.ndim-1))
    return (prefix[end]-prefix[start])/n


def adjust(s,o,window,idx=1):
    """Separate adapting the base, centering messages, and shrinking responses."""
    a,b,p=s.a,s.b,s.public
    bit=o["answer"][:,idx].astype(float)
    applied=o["cut"][b:,idx]-o["base"][b:]
    base=o["base"][b:]
    rolling=(p[b:]+earlier(s.y-p,a,b,window)).clip(0.,1.)
    freq=earlier(bit,a,b,window)
    jump=o["jump"][idx]
    moved=(bit[b:,None]-freq[:,None])*jump[None,:]
    for name,ref,increment in (
        ("center",base,moved),("public",rolling,applied),
        ("both",rolling,moved),("half",rolling,.5*moved),
        ("shrink",base,.5*applied)):
        yield name,ref,(ref+increment).clip(0.,1.)


def sensitivity(tag,s,key,idx=1,src=None):
    if src is None:
        src=key
    o=trial(s,src)
    b=s.b
    y=s.y[b:]
    base=o["base"][b:]
    x=decompose(y,base,o["answer"][b:,idx],o["cut"][b:,idx])
    decomposition=[]
    adjustments=[]
    for i,role in enumerate(ROLES):
        row={k:v if np.isscalar(v) else v[i] for k,v in x.items()}
        decomposition.append(dict(city=tag,score=key,role=role,**row))
    for window in WINDOWS:
        for name,ref,action in adjust(s,o,window,idx):
            if name in ("shrink",) and window!=WINDOWS[0]:
                continue
            update=1.e3*gain(y,ref,action)
            paid=1.e3*gain(y,base,ref)
            mins=omit(update).min(0)
            for i,role in enumerate(ROLES):
                adjustments.append(dict(city=tag,score=key,role=role,change=name,
                        window=window if name!="shrink" else 0,
                        baseline_shift=paid[:,i].mean(),gain=update[:,i].mean(),
                        min14=mins[i],full_net_vs_original=(paid+update)[:,i].mean()-.15))
    return decomposition,adjustments


def main(tmp,out):
    frames=cities(tmp)
    audit=[]
    adjustors=[]
    for tag,donor in (("dc","seoul"),("seoul","dc")):
        s=market(frames[tag])
        t=market(frames[tag],source=frames[donor])
        for key in ("ridge_joint","am","level","ridge_high","public_joint","transport"):
            m=t if key=="transport" else s
            src=key if key!="transport" else "ridge_joint"
            rows,shift=sensitivity(tag,m,key,src=src)
            audit+=rows
            adjustors+=shift
    save(out/"drift.csv",audit)
    save(out/"adapt.csv",adjustors)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:]))

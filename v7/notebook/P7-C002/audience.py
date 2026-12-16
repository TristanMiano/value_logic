"""Uptake of a morning report along a continuum of objectives.

A user gives weight t to a busy midday and 1-t to a quiet evening. Each
forecast and action-price cutoff is the same convex combination. All price
integration below is exact for the daily uniform deployment price.
"""
from pathlib import Path
import sys
import numpy as np
from bulletin import market, trial, Market
from rentals import cities, PUBLIC
from forecasters import features, ridge
from drift import earlier


def common_scores(df,source=None):
    """Use earlier volume, calendar, and today's three morning aggregates only."""
    s=market(df)
    u=len(PUBLIC)
    local=features(df,s.a)[:,:u+3]
    donor=market(source) if source is not None else s
    z=features(source,donor.a)[:,:u+3] if source is not None else local
    y=donor.y
    goals=np.c_[.5+(y[:,0]-y[:,1])*.5,y.mean(1),y]
    both=np.r_[z[:donor.a],local]
    pred=ridge(both,goals,donor.a)[donor.a:]
    labels=("am","late","early","public_joint","contrast","average","high","quiet")
    return Market(labels,np.c_[local[:,u:],s.get("public_joint"),pred],s.y,s.public,s.a,s.b)


def square(err):
    const=err[:,1]
    slope=err[:,0]-err[:,1]
    return np.c_[const**2,2*const*slope,slope**2]


def curve(y,ref,act):
    return .5*(square(y-ref)-square(y-act))


def at(curves,t):
    t=np.asarray(t)
    return np.asarray(curves)@np.array([np.ones_like(t),t,t**2])


def integrate(c,lo=0.,hi=1.):
    j=np.arange(1,4)
    return float(c@((hi**j-lo**j)/j))


def pieces(c,price):
    """Find the favorable intervals of a quadratic on [0,1]."""
    poly=c.copy()
    poly[0]-=price
    bounds=[0.,1.]
    scale=max(np.max(np.abs(poly)),1.e-30)
    for r in np.roots(np.trim_zeros(poly[::-1]/scale,"f")):
        if np.isreal(r) and 0<r.real<1:
            bounds.append(r.real)
    bounds.sort()
    return [(l,h) for l,h in zip(bounds,bounds[1:]) if at(poly,(l+h)/2)>0]


def active(c,price):
    return sum((h-l for l,h in pieces(c,price)),0.)


def agreement(c,d,price):
    return sum((max(0.,min(v,b)-max(u,a)) for u,v in pieces(c,price)
                for a,b in pieces(d,price)),0.)


def branch(s,score,window=28,rate=.5,idx=1):
    """Re-center using lagged releases, shrink the calibrated jump."""
    a,b=s.a,s.b
    o=trial(s,score)
    answer=o["answer"][:,idx]
    z=answer.astype(float)
    y=s.y
    # Calibration replays use earlier public dates from the fitting segment too.
    # At deployment these are the exact same last 28 days as drift.adjust.
    error=earlier(y-s.public,0,a,window)
    ref=(s.public[a:]+error).clip(0.,1.)
    deviation=z[a:]-earlier(z,0,a,window)
    delta=deviation[:,None]*rate*o["jump"][idx]
    act=(ref+delta).clip(0.,1.)
    return dict(y=y[a:],ref=ref,act=act,q=o["q"][idx],jump=o["jump"][idx],
                answer=answer[a:],split=b-a)


def unit(row):
    """Mean endpoint decision loss over the calibration dates."""
    start=row["split"]
    return .5*((row["y"]-row["ref"])[:start]**2).mean()


def check(tag,s,name,idx=1,rate=.5):
    m=branch(s,name,rate=rate,idx=idx)
    raw=curve(m["y"],m["ref"],m["act"])
    scale=unit(m)
    assert scale>0
    b=m["split"]
    normalized=raw/scale
    c=normalized[:b].mean(0)
    g=normalized[b:].mean(0)
    old=trial(s,name)
    stale=curve(s.y[s.b:],old["base"][s.b:],old["cut"][s.b:,idx]).mean(0)/scale
    cut=at(g,[1.,.5,0.])
    exp=at(c,[1.,.5,0.])
    fee=.04
    return dict(site=tag,question=name,unit=scale,cut=m["q"],share_yes=m["answer"][b:].mean(),
                jump_mid=m["jump"][0],jump_quiet=m["jump"][1],midday=cut[0],
                center=cut[1],quiet=cut[2],mean_benefit=integrate(g),premium=integrate(g)-cut[1],
                cal_midday=exp[0],cal_center=exp[1],cal_quiet=exp[2],
                cal_share=active(c,fee),later_share=active(g,fee),overlap=agreement(c,g,fee),
                arms=int(len(pieces(g,fee))),stale_mid=at(stale,1.),stale_quiet=at(stale,0.),
                stale_reach=active(stale,fee),c0=g[0],c1=g[1],c2=g[2])


if __name__=="__main__":
    world=cities(Path(sys.argv[1]))
    for tag,source in (("dc","seoul"),("seoul","dc")):
        s=common_scores(world[tag])
        for sc in s.names+("sent",):
            if sc=="sent":
                donor=common_scores(world[tag],world[source])
                p=check(tag,donor,"contrast")
            else:
                p=check(tag,s,sc)
            print(tag,sc,round(p["unit"]*1000,3),
                  np.round([p[k] for k in ("cal_midday","cal_quiet","midday","center","quiet",
                      "mean_benefit","cal_share","later_share","overlap")],3))

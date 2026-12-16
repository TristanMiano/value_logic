"""Check sector summaries by direct counterfactual play. Test stake sensitivity."""
import sys
from pathlib import Path
import numpy as np
from sectors import data, common_scores
from audience import pieces, active, curve, branch, unit, square, at
from renewals import evaluate, summaries, deals
from school import save


def audit(s,population=10000):
    """Independent evaluation of historical scores and invoice decisions."""
    raw=branch(s,"am")
    a,b=s.a,s.b
    threshold=np.quantile(s.get("am")[a:b],.15)
    answer=s.get("am")>threshold
    residual=s.y-s.public
    r=residual[a:b]-residual[a:b].mean(0)
    def shift(mask):
        return r[mask].sum(0)/(4+mask.sum())
    jump=shift(answer[a:b])-shift(~answer[a:b])
    ref=[]
    own=[]
    for day in range(a,len(answer)):
        base=(s.public[day]+residual[day-28:day].mean(0)).clip(0.,1.)
        ref.append(base)
        own.append(np.clip(base+.5*jump*(float(answer[day])-answer[day-28:day].mean()),0.,1.))
    ref=np.array(ref)
    own=np.array(own)
    assert np.allclose(ref,raw["ref"],atol=1.e-13,rtol=0)
    assert np.allclose(own,raw["act"],atol=1.e-13,rtol=0)
    scaled=unit(raw)
    c,g=evaluate(raw)
    fee=.04
    contracts=deals(raw,fee)
    exact=g.mean(0)
    n=len(g)
    net=np.zeros(len(contracts))
    demand=net.copy()
    gainers=0
    for t in np.array_split((.5+np.arange(population))/population,40):
        w=np.stack([t,1-t])
        y=s.y[a:]@w
        def action(x):
            cutoff=x@w
            return (y-.5*cutoff)*cutoff
        values=(action(own)-action(ref))/scaled
        assert np.max(abs(values-np.r_[c,g]@np.stack([np.ones_like(t),t,t*t])))<5.e-9
        later=values[b-a:].mean(0)
        gainers+=(later>fee).sum()
        assert np.max(abs(later-at(exact,t)))<1.e-9
        for j,first in enumerate(range(b-a,len(ref),14)):
            buy=values[first-56:first].mean(0)>fee
            demand[j]+=buy.sum()
            net[j]+=(values[first:first+14].mean(0)[buy]-fee).sum()
    assert abs(active(exact,fee)-gainers/population)<=2/population
    for j,receipt in enumerate(contracts):
        assert abs(receipt["take"]-demand[j]/population)<=2/population
        assert abs(receipt["net"]-net[j]/population)<.001
    return n


def relative(site,s):
    raw=branch(s,"am")
    start=raw["split"]
    x=square(raw["y"]-raw["ref"])*.5/unit(raw)
    base=x[:start].mean(0)
    later=x[start:].mean(0)
    cal,g=evaluate(raw)
    gain=g.mean(0)
    fixed=pieces(gain,.04)
    # Beta(2,2) weights emphasize balanced objectives.
    def cdf(t):
        return 3*t*t-2*t*t*t
    centered=sum(cdf(h)-cdf(l) for l,h in fixed)
    charge=.04*base
    arms=pieces(gain-charge,0.)
    pivot=.5-.5*raw["jump"].sum()/(raw["jump"][0]-raw["jump"][1])
    p=np.array([1.,.5,0.])
    ratio=at(gain,p)/at(later,p)
    # Compare fees to the choice-specific predeployment reference losses.
    purchases=0.
    net=0.
    for i in range(0,len(g),14):
        older=np.r_[cal,g[:i]][-56:].mean(0)
        q=pieces(older-charge,0.)
        use=g[i:i+14]
        law=use.mean(0)-charge
        from audience import integrate
        purchases+=len(use)*sum(h-l for l,h in q)
        net+=len(use)*sum(integrate(law,l,h) for l,h in q)
    assert 0<pivot<1
    assert abs(at(gain,pivot))<1.e-10
    return dict(site=site,balanced_population=centered,uniform_reach=active(gain,.04),
        residual_correlation=np.corrcoef((raw["y"]-raw["ref"])[start:].T)[0,1],
        cancellation=pivot,mid_recovered=ratio[0],center_recovered=ratio[1],
        quiet_recovered=ratio[2],center_loss_scale=at(base,.5),center_fee=at(charge,.5),
        personal_reach=sum(h-l for l,h in arms),personal_center=int(at(gain-charge,.5)>0),
        personal_take=purchases/len(g),personal_net=net/len(g))


if __name__=="__main__":
    tmp,out=map(Path,sys.argv[1:])
    rows=[]
    for tag,df in data(tmp).items():
        s=common_scores(df)
        print(tag,audit(s),"later dates and 10,000 interest weights passed")
        rows.append(relative(tag,s))
    save(out/"personal_fee.csv",rows)

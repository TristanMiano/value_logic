"""Independent checks for the conditional bets, pressure and separation.
All finite checks use synthetic data. Prices are evaluated by integrals."""
from itertools import combinations
import numpy as np
from rounding import GRID,M,prob,choose,decode,construct
from scipy.stats import binom

rng=np.random.default_rng(11407)


def menu(n):
    yes=list(combinations(range(n),n//2))
    x=np.zeros((len(yes),n))
    x[np.arange(len(x))[:,None],np.array(yes)]=1
    return x


def checks():
    n=12
    full=menu(n)
    low=full[0]
    high=1-low
    def shift(t,g):
        coeff=np.clip(n*t-np.arange(n),0,1)/n
        return (2*g-1)@coeff
    for i in range(n//2+1):
        c=i/n
        true=np.abs((shift(.5-c,full)+shift(.5+c,full))/2)
        assert abs(true.max()-(.5-c))<1.e-12
        winners=(true>.5-c-1.e-12).sum()
        assert winners==((2 if i<n//2 else 1)*len(menu(2*i)) if i else 2)
        total=.25+(true**2+(.5-true)**2)/2
        assert abs(total.max()-.375)<1e-12
        assert abs(total.max()-total[0]-c*(.5-c))<1.e-12
        print("c=%.4f leaders %d/%d"%(c,winners,len(full)))

    # Compute posteriors by explicit integration over previous costs,
    # using arbitrary low/high decisions and storing only conditional thresholds.
    def advance(weights,thresholds,claim):
        den=weights@thresholds
        yes=sum(w*(np.clip(n*t-np.arange(n),0,1)/n@claim)
                for w,t in zip(weights,thresholds))
        return np.array([den,1-den]),np.array([yes/den,(.5-yes)/(1-den)])
    for p in rng.uniform(.125,.375,size=100):
        weights=np.array([1.])
        thresholds=np.array([p])
        for i in range(1,41):
            kind="first" if i%2 else ("second" if i==2 else "even")
            fair=.5+np.mean(np.minimum(thresholds,1-thresholds))
            assert abs(fair-prob(kind,p))<1e-12
            weights,thresholds=advance(weights,thresholds,[low,high][rng.integers(2)])
            assert abs(weights@thresholds-.5)<1e-12
            d=abs(thresholds[1]-.5)
            retrieved=2*d/(1+2*d) if i==1 else d if i%2 else .5-d
            assert abs(retrieved-p)<1.e-12

    # Two distinct truths, identical last rules. Recompute every optimum.
    for depth in [3,4,6,20,80]:
        cost=[]
        last=[]
        for p in [.125,.375]:
            ww,zz=advance(np.array([1.]),np.array([p]),low)
            for j in range(2,depth+1):
                ww,m=advance(ww,zz,low)
                v=p+(.25-p)*(j-1)/(depth-1)
                h=v if j%2 else .5-v
                zz=np.array([.5+h,.5-h])
                cost.append(ww@((zz-m)**2)/2)
            last.append(zz)
        assert np.max(abs(np.diff(last,axis=0)))<1e-12
        assert np.max(abs(np.array(cost)-.25**2/(8*(depth-1)**2)))<1e-11

    # Arbitrary nonmonotone responses and suboptimal claims.
    # Combine piecewise-constant buying probabilities with exact mean costs.
    x=(np.arange(n)+.5)/n
    for _ in range(512):
        prev=rng.random(n)
        u=prev.mean()
        val=2*np.abs((full-.5)@prev/n)
        m=val.max()
        g=full[rng.integers(len(full))]
        y=g@prev/n
        mu=np.array([y/u,(.5-y)/(1-u)])
        weights=np.array([u,1-u])
        policy=rng.random((2,n))
        net=weights@np.mean(policy*(mu[:,None]-x),1)
        regret=.125+m*m/(8*u*(1-u))-net
        signal=2*np.abs((full-.5)@(weights@policy)/n)
        assert abs(signal.max()-(.5-m))<=np.sqrt(6*regret)+1e-12
        exact=weights@np.clip(n*mu[:,None]-np.arange(n),0,1)
        check=2*np.abs((full-.5)@exact/n)
        assert abs(check.max()-(.5-weights@abs(mu-.5)))<1e-12


def likelihood():
    # Independent likelihood comparison vs each true and random valid quote.
    check,code,options=construct()
    books=rng.uniform(GRID[0],GRID[-1],(128,12))
    ids=choose(books)
    for kind in ("first","second","even"):
        p=prob(kind,GRID)
        for n in (16,1024):
            data=rng.binomial(n,p[ids])
            decoded=decode(kind,n,data)
            assert np.max(decoded@check.T%3)==0
            def score(z):
                return binom.logpmf(data,n,p[z]).sum(1)
            best=score(decoded)
            for competitor in (ids,np.roll(ids,1,axis=0)):
                assert (score(competitor)<=best+1.e-9).all()
            # All individually optimal coordinates for each residue.
            val=binom.logpmf(data[:,:,None],n,p)
            residue=np.stack([val[:,:,i::3].max(2) for i in range(3)],axis=2)
            direct=np.array([residue[:,np.arange(M),z].sum(1) for z in code]).max(0)
            assert np.max(abs(direct-best))<1.e-9
    print("conditional goals, depth and binomial likelihood checks pass")


if __name__=="__main__":
    checks()
    likelihood()

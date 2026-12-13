"""Independent numerical checks of T148-151. No preference data needed."""
from itertools import combinations,combinations_with_replacement
import numpy as np
from scipy.optimize import brentq
from baskets import market

rng=np.random.default_rng(75021)


def menus(h):
    # Only four-item subgames are needed, including at h=1.
    g=market("veto",min(h,np.nextafter(1.,0.)))
    items=np.array(list(combinations_with_replacement(range(5),5)),float)
    values=np.column_stack((items,items+10))
    q=g.solve(values[:,[s[0].bit_length()-1 for s in g.end]].T)[0]
    def triple(ix):
        i=g.index[(sum(1<<j for j in ix),-1)]
        price=q[g.row[i,list(ix)]].T.copy()
        if h==1:
            price=np.column_stack([items[:,[j for j in ix if j!=v]].mean(1) for v in ix])
        # New offset and scale even on overlapping slates.
        quote=rng.normal(size=(len(items),1))+rng.uniform(.5,2,size=(len(items),1))*price
        gaps=-np.diff(quote,axis=1)
        check=-np.diff(price,axis=1)
        expect=np.diff(items[:,ix],axis=1)*[h,1.,2-h]/3
        assert np.max(abs(check-expect))<1e-12
        return gaps
    results={ix:triple(ix) for ix in combinations(range(5),4)}
    counts=np.zeros(4,dtype=int)
    for i,row in enumerate(items):
        n=len(set(row))
        if n>=4:
            perm=list(range(5)) if row[1]<row[2] and row[3]<row[4] else list(range(4,-1,-1))
            step=1 if perm[0]==0 else -1
            def read(ix):
                return results[tuple(sorted(perm[j] for j in ix))][i,::step]
            x,y,z=read((1,2,3,4))
            _,yy,zz=read((0,1,3,4))
            assert np.isclose(x/z/(yy/zz-y/z),h if step==1 else 2-h)
            counts[0]+=1
        elif n==3:
            ratios={}
            for ix,u in results.items():
                positive=u[i]>1e-11
                if positive.sum()==2:
                    a,b=u[i,positive]
                    ratios[int(np.argmin(positive))]=a/b
            if len(ratios)==2:
                j,k=sorted(ratios)
                y=ratios[k]/ratios[j]
                true={(0,1):h,(0,2):h*(2-h),(1,2):2-h}[j,k]
                assert abs(true-y)<1e-11
                counts[1]+=1
            else:
                assert len(ratios)==1
                counts[2]+=1
        else:
            for ix,u in results.items():
                assert (u[i]>1e-11).sum()<=1
            counts[3]+=1
    return counts


def loss(p,q):
    return np.log(q/p)+p/q-1


def equalizer(weights,h,k):
    p=np.array([h,1,2-h])
    alt=np.array([k,1,2-k])
    alt*=np.exp(-weights@np.log(alt/p))
    assert alt.min()>=h-1e-12 and alt.max()<=2-h+1e-12
    def diff(t):
        q=p*(1-t)+alt*t
        return weights@(loss(p,q)-loss(alt,q))
    lo,hi=diff(0),diff(1)
    if hi-lo<1e-13:
        return 0.
    t=brentq(diff,0,1)
    assert abs(diff(t))<1e-10
    return weights@loss(p,p*(1-t)+alt*t)


def mixtures():
    for i in range(4096):
        h,k=np.sort(rng.uniform(.001,1,size=2))
        weights=rng.dirichlet([.2,.2,.2])
        length=np.log(k/h)+np.log((2-h)/(2-k))
        cap=np.log(np.cosh(length/4))
        assert equalizer(weights,h,k)<cap+1e-10
        assert abs(equalizer(np.array([.5,0,.5]),h,k)-cap)<1e-10


def nonmonotone():
    # Exact integrals of random piecewise-constant policies under both measures.
    a,b=.25,1.75
    cuts=np.r_[a,np.sort(rng.uniform(a,b,size=19)),b]
    y=rng.uniform(0,1,(5000,len(cuts)-1))
    p=rng.uniform(a,b,size=len(y))
    price_mass=1/cuts[:-1]-1/cuts[1:]
    log_mass=np.diff(np.log(cuts))
    normalized=p*(y@price_mass)-(y@log_mass)
    best=p/a-1-np.log(p/a)
    for q in (1/(1/a-y@price_mass),a*np.exp(y@log_mass)):
        assert np.all(best-normalized>=loss(p,q)-1e-10)
    assert np.allclose((1/np.array([1.04/1.44,1.04/.64])).mean(),1.)


def adverse():
    for _ in range(4096):
        a=rng.uniform(.01,.99)
        b=2-a
        z=np.log(b/a)
        delta=rng.uniform(0,1-a)
        r=rng.uniform(0,np.arctanh(delta)/2)
        prices=np.array(([1-delta,1+delta],[np.sqrt(1-delta*delta)]*2))
        q=prices*np.cosh(r)*np.exp(r*np.array([[1,-1],[-1,1]]))
        assert q.min()>=a-1e-12 and q.max()<=b+1e-12
        assert np.allclose(loss(prices,q).mean(1),np.log(np.cosh(r)),atol=1e-12,rtol=0)
        contrast=np.log(q[:,0]/q[:,1])
        prob=(z+contrast)*a/(2*(b-a))
        assert min(prob)>-1e-12 and max(prob)<1
        assert abs(prob[1]-prob[0]-(np.arctanh(delta)-2*r)*a/(b-a))<1e-12
    a=.25
    C=1/(1/a-1/(2-a))
    for gap in (.1,.01,.001,.0001,.00001):
        r=np.arccosh(np.exp(gap/C))
        print("regret",gap,"hazard radius",min(.375,.5*np.tanh(2*r)))


if __name__=="__main__":
    for h in (.025,.25,.75,.99,1.):
        print(h,menus(h))
    mixtures()
    nonmonotone()
    adverse()
    print("All veto checks passed.")

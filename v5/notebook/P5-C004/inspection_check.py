"""Analytic and finite-sample diagnostics following the planned test."""
from inspection import (np, W0, W1, POOL, B, f, share, gap, STAGE, CUT, SIZE,
                        PIECES, jobs, prices, blank, Path)
from inspection_scores import show
from math import comb
from scipy.optimize import minimize_scalar, linprog
from scipy.stats import binom


def audit():
    rng = np.random.default_rng(41909)
    p = rng.uniform(.04,.46,(250,2))
    for w in (W0,W1,POOL):
        for labels,u in zip(p,share(p,w)):
            a = w*.5*labels*(1-labels)
            def score(x):
                return (a/(labels+B*labels.sum()*np.array([x,1-x]))).sum()
            lo = minimize_scalar(score,method='bounded',bounds=(0,1))
            assert abs(score(u)-min(lo.fun,score(0),score(1)))<5.e-10
    # On a finite prior use all posterior probabilities on a 21-point grid.
    # Include a variable for each world-posterior pair and constrain both
    # total mass and the posterior mean within each world.
    z = p[:50]
    r = np.linspace(0,1,21)
    y = np.stack([f(z,x*W1+(1-x)*W0) for x in r], axis=1)
    L = np.kron(np.eye(len(z)), np.stack([np.ones_like(r),r]))
    val = linprog(y.ravel()/len(z), A_eq=L,b_eq=np.tile([1.,.5],len(z)),
                  A_ub=np.tile(abs(2*r-1),len(z))[None]/len(z),b_ub=[.2])
    direct = np.mean(f(z,POOL))-np.sort(gap(z))[-10:].sum()/len(z)
    assert val.success and abs(val.fun-direct)<1e-9
    print("disclosure LP for 50 worlds",direct)
    # An abstract matrix check with non-diagonal information.
    # Three rank-one increments compete in one row.
    # This tests the derivative condition, not a fit to a district.
    M = np.array([[1.25, .4],[.4, .85]])
    v = np.array([[1.,0.],[0.,1.],[.65,-.35]])
    F = np.einsum("ij,ik->ijk",v,v)*np.array([1.6,1.1,1.8])[:,None,None]
    H0 = np.array([[1.6,.16],[.16,1.1]])
    costs = [.05,.04,.005]
    def objective(x):
        return np.trace(M@np.linalg.inv(H0+np.einsum("i,ijk->jk",x,F)))+x@costs
    from scipy.optimize import minimize
    ans = minimize(objective,np.ones(3)/3,method='SLSQP',
                   constraints=[dict(type='eq',fun=lambda x:x.sum()-1)],
                   bounds=[(0.,1.)]*3,options={'ftol':1.e-13})
    assert ans.success
    H = H0+np.einsum("i,ijk->jk",ans.x,F)
    D = np.linalg.inv(H)@M@np.linalg.inv(H)
    price = np.einsum("ij,kji->k",D,F)-costs
    assert abs(ans.x@price-price.max()) < 1.e-6
    print("design",ans.x,"adjusted gains",price)
    # TV cost of one early hidden count when later counts are randomized.
    for n in (15,511,8191):
        prob = binom.pmf(np.arange(n+1),n,.45)
        assert abs(prob.max()-np.abs(np.diff(np.r_[0,prob,0])).sum()/2)<1e-10
        assert abs(comb(n+2,2)/(comb(n+3,2))-(n+1)/(n+3))<1e-10
    # Test an individual transition by explicit job draws, with an initial
    # history and an observer that knows neither the fees nor the labels.
    k,n = 30000,24
    p = np.tile([.4,.11],(k,1))
    h = blank(p)
    h[0] = [2,1]
    h[1] = [5,8]
    x = prices(h)
    district = rng.integers(2,size=(k,n))
    checked = rng.random((k,n))<2*np.take_along_axis(x,district,1)
    choice = (rng.random((k,n))>=share(x,W1)[:,None]).astype(int)
    extra = (rng.random((k,n))<B)&checked
    e = h.copy()
    for idx,take in [(district,checked),(choice,extra)]:
        for d in (0,1):
            valid = (idx==d)&take
            e[1,:,d] += valid.sum(1)
            e[0,:,d] += (valid&(rng.random((k,n))<p[:,d,None])).sum(1)
    for d in (0,1):
        e[2,:,d] = ((district==d)&checked).sum(1)
        e[3,:,d] = ((choice==d)&checked).sum(1)
    jobs(p,n,h,(W1,),rng)
    for comp in (lambda z:z,lambda z:z*z):
        a = comp(h).astype(float)
        b = comp(e).astype(float)
        std = np.sqrt((a.var(1)+b.var(1))/k)
        assert (abs(a.mean(1)-b.mean(1))<5*std+1e-10).all()
    # Large binomial smoke test. No assertion of exact floating-point replay.
    n = 1<<43
    for u in (.04,.22,.5,.98):
        sample = (rng.binomial(n,u,size=100000)-n*u)/np.sqrt(n*u*(1-u))
        assert abs(sample.mean())<.02 and abs(sample.var()-1)<.025
    print("count transition, composition ratios and large binomial checks passed")


def earlier(b):
    # New streams using the original protocol at moderate release dates.
    rng = np.random.default_rng([821251,b])
    p = rng.uniform(.04,.46,(SIZE,2))
    h = blank(p)
    jobs(p,1,h,(POOL,),rng)
    for j in range(STAGE):
        jobs(p,1<<j,h,(POOL,),rng)
    opened = gap(prices(h))>CUT
    def trial(method,w):
        a = h.copy()
        rows = []
        for j in range(STAGE,26):
            n = 1<<j
            rows.append((.5*w*n*(prices(a)-p)**2).sum(1))
            jobs(p,n,a,method,rng)
        return np.array(rows).reshape(3,4,SIZE).mean(1)
    best = (trial((W0,),W0)+trial((W1,),W1))/2
    pooled = trial((POOL,),POOL)
    return np.stack([best,pooled-best,(pooled-best)*opened,trial('fair',POOL)-best,
                     trial('none',POOL)-best],axis=-1).mean(1)


if __name__=='__main__':
    audit()
    scores = np.stack([earlier(b) for b in range(PIECES)])
    np.savez_compressed(Path(__file__).with_name('early_inspection.npz'),costs=scores)
    for j in range(3):
        print("begin at 2^",14+4*j)
        for label,v in zip(('individual','pool gap','target gain','fair gap','omit gap'),
                            scores[:,j,:].T):
            show(label,v)

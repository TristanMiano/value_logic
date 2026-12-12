"""Post-score all-record bound for the existing M4 interval decoder. P5-C002."""
import sys
from pathlib import Path
from m4_transfer import np, solve, prep, fit_rates, markets, read
from scipy.optimize import minimize_scalar


def intervals(s,w,v,y,lam,n):
    """Outward price envelopes indexed by old file and lower price error radius."""
    assert np.isin(s,[0.,1.]).all()
    D = ((s.T[:,None,:]!=s.T[None,:,:])*w).sum(2)
    a = np.arange(n)[:,None]/n
    b = a+1/n
    low,high = [],[]
    for row in D:
        c = np.sqrt(row)
        gap = np.maximum(0.,c-b)
        dmin = np.maximum(gap*gap,a*a-row)
        dmax = np.minimum(b*b+row,2-a*a-row)
        x = np.sqrt(y+lam*np.maximum(dmin-1e-14,0))
        z = np.sqrt(y+lam*(dmax+1e-14))
        # L=max(0,v-R), U=min(1,v+R); the decoder uses their midpoint.
        lo = (np.maximum(0.,(v-z).max(1))+np.minimum(1.,(v+x).min(1)))/2
        hi = (np.maximum(0.,(v-x).max(1))+np.minimum(1.,(v+z).min(1)))/2
        assert np.max(lo-hi)<1e-10
        low.append(lo)
        high.append(hi)
    return np.array(low),np.array(high),a[:,0]**2


def guarantee(lo,hi,r2,Q,V,budget,*,return_price=False):
    costs = np.maximum((lo-V[:,None])**2,(hi-V[:,None])**2)
    def bill(x):
        return x*budget + Q@np.max(costs-x*r2,axis=1)
    res = minimize_scalar(bill,method="bounded",bounds=(0.,2/budget))
    if return_price:
        return res.x
    return (Q@((V-Q@V)**2)-bill(res.x))/2


def examine(vals,h,k,n=2048):
    tr,te = vals["tr"],vals["test"]
    idx,future,_,_ = prep(vals,h)
    target = future[:,k]
    q,v = fit_rates(idx,target,tr)
    mu = q@v
    counts = np.bincount(idx[te],minlength=64)
    Q = counts/len(te)
    V = np.bincount(idx[te],weights=target[te],minlength=64)/np.maximum(1,counts)
    rng = np.random.default_rng(58176)
    for name,s,w in markets():
        d = .1*w@((s*s)@q-(s@q)**2)
        p = w[:,None]*q
        y,lam = solve(q,p,s,v,d,common=True)[-2:]
        lo,hi,r2 = intervals(s,w,v,y,lam,n)
        for _ in range(4):
            f = rng.uniform(size=(64,len(w)))
            if _:
                f = f*(.25**_)+s.T*(1-.25**_)
            j = np.arange(64)
            pos = np.floor(np.sqrt((f-s.T)**2@w)*n).astype(int)
            z = read(f,q,p,s,v,y,lam)
            assert np.min(z-lo[j,pos])>-1e-10 and np.min(hi[j,pos]-z)>-1e-10
        print(k,h,name,"radii bounds full, .75, .5, .25")
        for a in [1,.75,.5,.25]:
            print("%.8f"%guarantee(mu+a*(lo-mu),mu+a*(hi-mu),r2,Q,V,d),end=" ")
        print(flush=True)


if __name__=="__main__":
    d = dict(np.load(Path(sys.argv[1])/"table.npz"))
    for k in [1,0]:
        for h in range(2):
            examine(d,h,k)

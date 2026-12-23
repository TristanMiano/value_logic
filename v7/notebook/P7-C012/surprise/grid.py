"""Sharp intervals from two bounded-error quotes per event. Codex (GPT-6).

Only NumPy for inference. Run as a script for synthetic checks by an
independent linear optimizer. See grid.md for the observation model.
"""
import numpy as np


def _project(lit, dark, gap):
    """Project onto t=x1-x0 for x1,x0 in [0,1], one instance per row."""
    # lo <= a*t + w*x0 <= hi, with w >= 0 after a sign change.
    # Append 0 <= x0 <= 1 and 0 <= x1 <= 1 to the quote strips.
    a=lit[1]-lit[0]
    w=a-(dark[1]-dark[0])
    sign=np.where(w<0,-1.,1.)
    center=(dark[0]-lit[0])*sign
    def append(x, extra):
        return np.concatenate((x,np.broadcast_to(extra,(len(x),2))),axis=1)
    lo=append(center-gap,[0.,0.])
    hi=append(center+gap,[1.,1.])
    a=append(a*sign,[0.,1.])
    w=append(abs(w),[1.,1.])

    # Compare each lower bound on x0 against each upper bound. An original
    # w=0 row constrains t directly when paired with either box row.
    i,j=np.triu_indices(a.shape[1],k=1)
    wi,wj=w[:,i],w[:,j]
    L=wi*lo[:,j]-wj*hi[:,i]
    U=wi*hi[:,j]-wj*lo[:,i]
    M=wi*a[:,j]-wj*a[:,i]
    first=np.where(M>=0,L,-U)
    last=np.where(M>=0,U,-L)
    positive=M!=0
    low=np.divide(first,abs(M),where=positive,
                  out=np.where(first>0,np.inf,-np.inf)).max(1)
    high=np.divide(last,abs(M),where=positive,
                   out=np.where(last<0,-np.inf,np.inf)).min(1)
    return low,high


def bounds(d, initial, lit, dark, step, budget):
    """Bounds on u1-u0 under the affine common-reference model.

    d is the current scalar bid per learner, shape (n,). Each later
    array has shape (2,n,m), at bonuses -budget and +budget respectively.
    initial is unused. The bands allow errors up to and including half
    a grid step, even at ties. Empty intervals return (+inf,-inf).
    """
    del initial
    d,lit,dark=(np.asarray(x,dtype=float) for x in (d,lit,dark))
    if d.ndim!=1 or lit.shape!=dark.shape or lit.ndim!=3 or lit.shape[:2]!=(2,len(d)):
        raise ValueError("Expected (n,), (2,n,m), (2,n,m)")
    if step<0 or budget<=0 or not np.isfinite([step,budget]).all():
        raise ValueError("Use a nonnegative step and a positive budget")
    if not all(np.isfinite(x).all() for x in (d,lit,dark)):
        raise ValueError("Quote endpoints and current prices must be finite")
    lower,upper=np.empty_like(d),np.empty_like(d)
    for start in range(0,len(d),2048):
        k=slice(start,start+2048)
        x,y=lit[:,k],dark[:,k]
        if step:
            ref=np.rint(d[k]/step)*step
            # Store endpoints rint(q/step)*step in units of grid steps to
            # preserve exact integer products for ordinary quote ranges.
            x,y=np.rint(x/step),np.rint(y/step)
            gap=1.
        else:
            ref=d[k]
            # Protect unrounded floating-point evaluations of a line
            # against roundoff near a zero-width feasible region.
            scale=np.maximum(abs(x).max(0),abs(y).max(0))
            gap=128*np.finfo(float).eps*np.maximum(1.,scale)
        lo,hi=_project(x,y,gap)
        valid=lo<=hi
        lower[k]=np.where(valid,ref-.5*step-2*budget*hi,np.inf)
        upper[k]=np.where(valid,ref+.5*step-2*budget*lo,-np.inf)
    return lower,upper


def _oracle(d,lit,dark,step,H):
    """Unprojected LP in (s1,s0,z1,...,zm). Used for synthetic tests only."""
    from scipy.optimize import linprog
    m=lit.shape[-1]
    A,b=[],[]
    for i,y in enumerate([lit,dark]):
        if step:
            y=np.rint(y/step)*step
        for j in range(m):
            row=np.zeros(2+m)
            row[i]=(y[1,j]-y[0,j])/(2*H)
            row[2+j]=-1
            A.extend([row,-row])
            a=(y[1,j]+y[0,j])/2
            b.extend([step/2-a,step/2+a])
    c=np.r_[-1.,1.,np.zeros(m)]
    box=[(-H,H)]*2+[(None,None)]*m
    ref=np.rint(d/step)*step if step else d
    out=[]
    for sign in (1.,-1.):
        opt=linprog(sign*c,A,b,bounds=box,method="highs",
                    options=dict(primal_feasibility_tolerance=1.e-9))
        if opt.status==2:
            return [np.inf,-np.inf]
        assert opt.success
        out.append(ref+sign*(opt.fun-step/2))
    return out


def _check():
    rng=np.random.default_rng(649173)
    total,consistent=0,0
    for m in (1,3,9):
        n=72
        H=1.5
        s=rng.uniform(-H,H,(2,n,1))
        z=rng.normal(size=(n,m))
        k=rng.uniform(-.6,.6,(2,n,m))
        # Equal slopes, unequal proportional slopes, zero rows and points.
        k[0,::6]=k[1,::6]
        k[0,1::6]=-2*k[1,1::6]
        k[:,2::6]=0
        k[0,3::6]=0
        s[:,4::6]=np.array([H,-H])[:,None,None]
        data=z+k[:,None]*(np.array([-H,H])[None,:,None,None]-s[:,None])
        data[0,:,n//2:]+=rng.normal(size=(2,n//2,m))
        d=rng.uniform(-1,1,n)
        for step in (0.,.001,.01,.125):
            lo,hi=bounds(d,None,*data,step,H)
            mask=np.arange(n)<n//2
            truth=d-s[0,:,0]+s[1,:,0]
            assert np.all((lo[mask]<=truth[mask]+1e-9)&(truth[mask]<=hi[mask]+1e-9))
            for j in range(n):
                want=_oracle(d[j],data[0,:,j],data[1,:,j],step,H)
                np.testing.assert_allclose([lo[j],hi[j]],want,atol=2.e-8,rtol=0)
                consistent+=int(np.isfinite(want[0]))
                total+=1
    print(f"Matched {total} synthetic LPs ({consistent} feasible, {total-consistent} empty).")


if __name__=="__main__":
    _check()

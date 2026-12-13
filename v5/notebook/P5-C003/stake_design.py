"""Optimize finite contracts, then check an exact rational bound on optimality."""
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize, root
from stake_market import P


def minimize_float(m, k, M):
    # r is the strength, c the division to the first stake.
    def objective(theta, inspect=False):
        r,c=theta.reshape(2,m,k)
        a,b=r*c,r*(1-c)
        w=np.cumprod(np.column_stack((np.ones(m),1-r[:,:-1])),axis=1)
        u,v=w*a,w*b
        gaps=np.maximum(0,np.r_[0.,v.sum(1)]+np.r_[u.sum(1),0.]-np.r_[0.,np.ones(m-1),0.])
        value=(w*P(a,b)).sum()+M*np.sum(gaps**3)
        s=3*M*gaps**2
        pa=-3+2*a+b-2*a*b
        pb=-1+a+2*b-a*a
        z=P(a,b)+a*s[:-1,None]+b*s[1:,None]
        K=np.zeros(m)
        ga,gb=pa+s[:-1,None],pb+s[1:,None]
        for j in reversed(range(k)):
            ga[:,j]-=K
            gb[:,j]-=K
            K=z[:,j]+(1-r[:,j])*K
        if inspect:
            return ga,gb
        return value,np.stack((w*(ga*c+gb*(1-c)),w*r*(ga-gb))).ravel()
    best=np.inf
    for start in (.25,.17):
        th=np.stack((np.full((m,k),start),np.tile(np.arange(1,m+1)[:,None]/(m+1),(1,k))))
        res=minimize(objective,th.ravel(),jac=True,method="L-BFGS-B",
                     bounds=[(0,.25)]*(m*k)+[(0,1)]*(m*k),
                     options={"maxiter":2000,"ftol":3e-16,"gtol":1e-12,"maxls":80})
        if res.fun<best:
            best=res.fun
            chosen=res.x.reshape(2,m,k)
    # Polish stationary coordinates. Bound positions remain fixed. Final
    # certification uses no assumptions about which positions are active.
    flat=chosen.ravel()
    bounds=np.repeat([.25,1],m*k)
    mask=(flat>1e-6)&(flat<bounds-1e-6)
    mask[m*k:] &= flat[:m*k]>1e-6
    for step in range(10):
        if not mask.any():
            break
        def stationary(y):
            t=flat.copy()
            t[mask]=y
            return objective(t)[1][mask]
        opt=root(stationary,flat[mask],tol=1e-11)
        if np.all((opt.x>=0)&(opt.x<=bounds[mask])):
            flat[mask]=opt.x
        else:
            raise ValueError("polishing left the identified face")
        # A missing stake can look stationary in one division, yet offer a
        # better feasible direction in the other. Free that bound and solve.
        ga,gb=objective(flat,inspect=True)
        add=(np.minimum(ga,gb).ravel()<-1e-8)&(flat[:m*k]<1e-6)
        if not add.any():
            break
        flat[m*k:][add]=(ga<gb).ravel()[add]
        mask[:m*k][add]=True
    return flat.reshape(2,m,k)


def rational_design(theta):
    # Enter exact strengths and divisions, snapping only at the resolution below.
    r,c=theta
    def cast(x):
        return F(round(x*10**13),10**13)
    out=[]
    for rr,cc in zip(r,c):
        fr=[cast(x) for x in rr]
        fc=[cast(x) for x in cc]
        out.append([(x*y,x*(1-y)) for x,y in zip(fr,fc)])
    return out


def gap_certificate(pairs,M):
    # Convex coordinates: the lengths removed from the left and right.
    rows=[]
    for row in pairs:
        w=F(1)
        entries=[]
        for a,b in row:
            assert min(a,b)>=0 and a+b<=F(1,4)
            entries.append((w,a,b))
            w*=1-a-b
        rows.append(entries)
    X=[sum(w*a for w,a,b in row) for row in rows]
    Y=[sum(w*b for w,a,b in row) for row in rows]
    gaps=[X[0]]+[max(F(0),v+u-1) for v,u in zip(Y[:-1],X[1:])]+[Y[-1]]
    charges=[3*M*g*g for g in gaps]
    cost=reg=F(0)
    for i,row in enumerate(rows):
        # K is a lower bound obtained by minimizing the linearization over
        # all feasible removal lengths. Q tracks future width derivatives.
        K=Q=dot=F(0)
        for w,a,b in reversed(row):
            cost+=w*P(a,b)
            A=-3+2*a+b-2*a*b-Q+charges[i]
            B=-1+a+2*b-a*a-Q+charges[i+1]
            Q+=2-a*a-a*b-b*b+2*a*a*b
            dot+=w*(a*A+b*B)
            K+=min(F(0),A-K,B-K)/4
        reg+=dot-K
    assert reg>=0
    return float(cost/24),float(sum(g**3 for g in gaps)/24),float(reg/24),X,Y


def run():
    worst=0
    for m,k in [(1,1),(1,4),(1,5),(1,16),(2,4),(4,8),(4,16),(8,16)]:
        for M in (1,4,10,64,512,4096):
            theta=minimize_float(m,k,M)
            trade,loss,err,X,Y=gap_certificate(rational_design(theta),M)
            worst=max(worst,err)
            r,c=theta
            h=1-.75**k
            blank=(21*m/4*h+M*h**3)/24
            free=2*m*k/24
            single=(2*k+(m-1)*21*h/4)/24
            low=trade+M*loss
            copied=21*m/4*h/24
            print(f"m={m} k={k} M={M} cost={low:.8f} loss={loss:.8f} "
                  f"gap={err:.3g} saving={min(blank,free,single)-low:.7f} "
                  f"direct={low-copied:.8f} active={np.sum(r>1e-5,axis=1)}")
            if (m,k,M) in [(1,5,1),(1,16,64),(1,16,512),(4,8,64),(4,8,512),(4,8,4096),
                           (4,16,4096)]:
                print("L", np.round(list(map(float,X)),6))
                print("U", np.round(1-np.array(list(map(float,Y))),6))
                print("total stakes",r.round(6))
                print("first divisions",np.where(r>1e-5,c,0).round(6))
    print("max money gap",worst)
    assert worst<1e-8


if __name__=="__main__":
    run()

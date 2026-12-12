"""Solve and check Thm. 73 with heterogeneous exposures. P5-C002, Codex (GPT-6).

Use Python + NumPy + SciPy + Clarabel 0.11.1. All returned brackets use
floating point, including a re-evaluation independent of solver residuals.
"""
from itertools import combinations
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
import clarabel as cones


def pairs(n):
    return np.triu_indices(n, 1)


def compare_dual(q, p, s, v, d, y, lam):
    """Dual prices cover every mixture, via scalar convex minimization per pair."""
    r = p/q
    i,j = pairs(len(q))
    ok = r[:,i]*r[:,j] > 0
    a = np.vstack([np.ones(len(i)), np.zeros(len(i)),1/np.where(ok,r[:,i],1)])
    b = np.vstack([np.zeros(len(j)),np.ones(len(j)),1/np.where(ok,r[:,j],1)])
    w = np.vstack([y[i],y[j],lam*(s[:,i]-s[:,j])**2*ok])
    lo = np.zeros(len(i))
    hi = np.ones(len(i))
    for _ in range(48):
        t = (lo+hi)/2
        up = ((b-a)*w/(a*t+b*(1-t))**2).sum(axis=0)>0
        hi = np.where(up,t,hi)
        lo = np.where(up,lo,t)
    # Bound every denominator from above on the remaining bracket.
    lower = (w/np.maximum(a*lo+b*(1-lo),a*hi+b*(1-hi))).sum(axis=0)
    deficit = max(0.,np.max((v[i]-v[j])**2-lower))
    y = y+deficit/4+1e-12   # 1/t+1/(1-t) >= 4
    return q@y+lam*d, y


def read(f, q, p, s, v, y, lam):
    """Return one threshold common to all admissible intervals for each input."""
    f = np.atleast_2d(f)
    R = np.sqrt(y+lam*((p/q)*(f[:,:,None]-s)**2).sum(axis=1))
    lower = np.maximum(0,(v-R).max(axis=1))
    upper = np.minimum(1,(v+R).min(axis=1))
    assert np.min(upper-lower)>-1e-8
    return (lower+upper)/2


def audit_channel(rows, q, p, s, v, y, lam):
    """Rows are unnormalized message masses under q. Use old optimal prices."""
    x = np.asarray(rows)
    np.testing.assert_allclose(x.sum(0),q,atol=1e-10)
    X = x[:,None,:]*(p/q)
    f = (X*s).sum(2)/np.maximum(X.sum(2),1e-100)
    pp = (x@v)/np.maximum(x.sum(1),1e-100)
    old = (X*(f[:,:,None]-s)**2).sum()
    err = (x*(pp[:,None]-v)**2).sum()
    ans = read(f,q,p,s,v,y,lam)
    universal = (x*(ans[:,None]-v)**2).sum()
    assert universal >= err-1e-9 and universal <= q@y+lam*old+1e-8
    return old, err, universal


def solve(q,p,s,v,d,*, common=False, return_channel=False):
    """Maximize residual variance subject to the doubled old loss d."""
    n = len(q)
    exposure = p/q
    if common:
        np.testing.assert_allclose(exposure, np.broadcast_to(exposure[:,:1],exposure.shape),
                                   atol=1e-15,rtol=1e-13)
    supply = np.r_[q,d]
    C = [cones.NonnegativeConeT(n+1)]
    rows = [[] for _ in supply]
    obj = []
    info = []

    def var(cost=0.):
        obj.append(cost)
        return len(obj)-1

    def perspective(A,B,w,gap=1.):
        # One variable A, a linear expression B, A*B >= (gap*w)^2.
        C.append(cones.SecondOrderConeT(3))
        rows.extend([[(A,-1)]+[(j,-c) for j,c in B],
                     [(A,-1)]+B, [(w,-2*gap)]])

    for i,j in combinations(range(n),2):
        if v[i] == v[j]:
            continue
        w,z = var(-(v[i]-v[j])**2),var()
        info.append((i,j,w,z))
        for k,B in ((i,[(z,1)]),(j,[(w,1),(z,-1)])):
            x = var()
            rows[k].append((x,1))
            perspective(x,B,w)
        if common:
            rows[n].append((w,float(exposure[:,0] @ (s[:,i]-s[:,j])**2)))
            continue
        for r,u in zip(exposure,s):
            if r[i]*r[j]>0 and u[i]!=u[j]:
                h = var()
                rows[n].append((h,1))
                perspective(h,[(z,1/r[i]-1/r[j]),(w,1/r[j])],w,u[i]-u[j])
    if not info:
        ans = 0.,0.,0.,np.zeros(n),0.
        return (*ans,np.diag(q)) if return_channel else ans
    ii,jj,cc = zip(*[(i,j,c) for i,row in enumerate(rows) for j,c in row])
    A = sp.csc_matrix((cc,(ii,jj)),shape=(len(rows),len(obj)))
    rhs = np.r_[supply,np.zeros(len(rows)-len(supply))]
    settings = cones.DefaultSettings()
    settings.verbose = False
    settings.tol_gap_rel = settings.tol_gap_abs = settings.tol_feas = 1e-10
    settings.max_threads = 1
    Q = sp.csc_matrix((len(obj),len(obj)))
    sol = cones.DefaultSolver(Q,np.array(obj),A,rhs,C,settings).solve()
    assert str(sol.status) in ("Solved","AlmostSolved"),str(sol.status)
    y = np.maximum(1e-12,sol.z[:n])
    lam = max(0.,sol.z[n])
    upper,y = compare_dual(q,p,s,v,d,y,lam)
    # Recover actual messages. Remove tiny mass and contract all pairs as
    # necessary. This can spend less than the budget; singletons are free.
    channel = []
    for i,j,w,z in info:
        a,b = sol.x[w],sol.x[z]
        if a<1e-10 or not (0<b<a):
            continue
        row = np.zeros(n)
        row[i],row[j] = min(a*a/b,sol.x[w+2]), min(a*a/(a-b),sol.x[w+3])
        channel.append(np.maximum(row,0))
    channel = np.array(channel+[np.zeros(n)])
    X = channel[:,None,:]*exposure
    f = (X*s).sum(2)/np.maximum(1e-100,X.sum(2))
    cost = (X*(f[:,:,None]-s)**2).sum()
    mult = min(1., np.min(q/np.maximum(1e-100,channel.sum(0))))
    if cost>0:
        mult = min(mult,d/cost)
    channel *= mult
    channel = np.vstack([channel,np.diag(np.maximum(0,q-channel.sum(0)))])
    old,lower,actual = audit_channel(channel,q,p,s,v,y,lam)
    assert -1e-9 <= old <= d+1e-9 and lower <= upper+1e-8
    ans = lower,upper,actual,y,lam
    return (*ans,channel) if return_channel else ans


def conceal(q,p,s,v):
    """Optimal transport for least doubled cost of a useless record."""
    r = p/q
    mu = q@v
    d = abs(v-mu)
    L = np.flatnonzero(v<mu-1e-13)
    H = np.flatnonzero(v>mu+1e-13)
    if not len(L) or not len(H):
        return 0.
    costs,mat = [],[]
    for i in L:
        for j in H:
            lhs = r[:,i]*r[:,j]*(s[:,i]-s[:,j])**2
            rhs = r[:,i]*d[j]+r[:,j]*d[i]
            costs.append(np.sum(lhs/np.maximum(1e-100,rhs)))
            mat.append((np.arange(len(q))==i)|(np.arange(len(q))==j))
    out = linprog(costs,A_eq=np.array(mat,dtype=float).T,b_eq=q*d)
    assert out.success
    return out.fun

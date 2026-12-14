"""Generate candidate certificates for T326. Requires NumPy, SciPy, Clarabel.

The independent rational checks use only the standard library.
"""
import numpy as np
from scipy import sparse as sp
import clarabel as cb

P = np.array([8., 2., 4., 4.])/18
Z = np.array([.5,.5,1.,0.])
R = np.array([.25,1.,-.5,-.5])


def loss(i,x):
    n = x.shape[-1]
    return Z[i]**2/2 - x @ (Z[i]-np.arange(n)/n)/n + (x*x).sum(axis=-1)/(2*n*n)


def cells(x):
    # prices in independent uniform cells given one plan and signal
    n = x.shape[1]
    p = np.hstack((1-x,x))
    return (p[:,:,None]*p[:,None,:]).reshape(len(x),-1)/n**2


def master(sets,L0):
    # variables g (score), v (upper bound on its square), s (intercept), nu
    n = sets[0].shape[1]
    m = (2*n)**2
    eye = sp.eye(m,format="csc")
    zero = sp.csc_matrix((m,5))
    cone = sp.vstack([sp.hstack((0*eye,-eye,zero)),sp.hstack((-2*eye,0*eye,zero)),
                      sp.hstack((0*eye,-eye,zero))]).tocsc()[np.arange(3*m).reshape(3,m).T.ravel()]
    cols = []
    for i, x in enumerate(sets):
        f = sp.csr_matrix(cells(x))
        c = np.zeros((len(x),5))
        c[:,i] = 1
        c[:,-1] = -loss(i,x)
        cols.append(sp.hstack((-2*R[i]*f,f,sp.csr_matrix(c))))
    rest = sp.csr_matrix(([ -1. ],([0],[2*m+4])),shape=(1,2*m+5))
    rows = sp.vstack(cols+[rest])
    A = sp.vstack((rows,cone),format="csc")
    b = np.r_[np.zeros(rows.shape[0]),np.tile([1,0,-1],m)]
    q = np.r_[np.zeros(2*m),-P,L0]
    cones = [cb.NonnegativeConeT(rows.shape[0])] + [cb.SecondOrderConeT(3)]*m
    opts = cb.DefaultSettings()
    opts.verbose = False
    opts.max_threads = 1
    opts.tol_gap_abs = opts.tol_feas = opts.tol_gap_rel = 3e-10
    opt = cb.DefaultSolver(sp.csc_matrix((len(q),len(q))),q,A,b,cones,opts).solve()
    if str(opt.status) not in ["Solved","AlmostSolved"]:
        print(opt.status)
    g = np.array(opt.x[:m]).reshape(2*n,2*n)
    g = (g+g.T+g[::-1,::-1]+g.T[::-1,::-1])/4
    lam = max(opt.x[-1],0.)
    weights = np.split(np.array(opt.z)[:rows.shape[0]-1],np.cumsum([len(x) for x in sets[:-1]]))
    return g,lam,-opt.obj_val,weights,np.array(opt.x[-5:-1])


def quad(g,lam,i):
    n = len(g)//2
    u = (2*R[i]*g-g*g)/n**2
    h = u[:n,:n]
    c = h.sum()+lam*Z[i]**2/2
    b = 2*(u[n:,:n]-h).sum(axis=1)-lam*(Z[i]-np.arange(n)/n)/n
    Q = h+u[n:,n:]-u[:n,n:]-u[n:,:n]+np.eye(n)*lam/(2*n*n)
    return c,b,Q


def thresholds(n):
    x = (np.arange(n)[None,:]<np.arange(n+1)[:,None]).astype(float)
    return [x.copy() for i in range(4)]


def optimize(g,lam,i,grid,starts):
    c,b,Q = quad(g,lam,i)
    n = len(b)
    if grid:
        # coordinate moves and threshold swaps. The result is only
        # an upper example, so a local minimum suffices.
        x = starts.copy()
        for k in range(6):
            y = x.copy()
            for j in (range(n) if k%2 == 0 else reversed(range(n))):
                x[:,j] = 0
                x[:,j] = (b[j]+2*x@Q[j]+Q[j,j]<0)
            if np.array_equal(x,y):
                break
    else:
        x = starts.copy()
        inds = []
        for k in range(250):
            y=x.copy()
            for j in (range(n) if k%2 == 0 else reversed(range(n))):
                x[:,j]=0
                lin=b[j]+2*x@Q[j]
                if Q[j,j]>0:
                    x[:,j]=(-lin/(2*Q[j,j])).clip(0,1)
                else:
                    x[:,j]=(lin+Q[j,j]<0)
            if np.abs(x-y).max()<1e-10:
                break
    val = c+x@b+((x@Q)*x).sum(axis=1)
    j = val.argmin()
    return val[j],x[j]


def fit(n,L0,grid,reps=32):
    s=thresholds(n)
    seeds = np.vstack([s[0],1-s[0],np.random.default_rng(526).integers(0,2,(6*n,n))])
    for rep in range(reps):
        g,lam,up,weights,eta = master(s,L0)
        sol=[optimize(g,lam,i,grid,np.vstack([seeds,u])) for i,u in enumerate(s)]
        low = np.array([t[0] for t in sol])
        if (eta-low).max()<4e-7 or rep==reps-1:
            print("grid" if grid else "continuous",n,rep,up,low@P-lam*L0,"multiplier",lam)
            break
        s = [np.vstack([u,t[1]]) if t[0]<e-1e-8 else u
             for u,t,e in zip(s,sol,eta)]
    return g,lam,s,weights,sol
def pack(scores,mult,patterns,weights):
    # Keep only threshold policies in the adversary. Supply a little slack
    # via a small component of the fully optimal deterministic thresholds.
    n = patterns[0].shape[1]
    mass = []
    for i, (x, w) in enumerate(zip(patterns, weights)):
        row = np.zeros(n+1)
        for path, prob in zip(x, w):
            if np.all(np.diff(path)<=0):
                row[int(sum(path))] += max(prob,0.)
        a = np.rint(10**7*row/row.sum()).astype(int)
        a[round(Z[i]*n)] += 300
        mass.append(a.tolist())
    u = 100000
    return {"unit":u, "lambda":round(float(mult)*u),
            "g":np.rint(scores*u).astype(int).tolist(),"weights":mass}


if __name__=="__main__":
    import json
    g,lam,_,_,_=fit(16,1/54,False,reps=35)
    _,_,s,w,_=fit(28,1/54,True,reps=5)
    print(json.dumps(pack(g,lam,s,w)))

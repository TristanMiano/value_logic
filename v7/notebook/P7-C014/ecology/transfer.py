"""Evolved bids as teaching observations. Codex (GPT-6), P7-C014."""
from pathlib import Path
import sys

import numba as nb
import numpy as np
import field as f


N = 6
L,R = np.triu_indices(N,1)
M = len(L)
D = np.eye(N)[:,L]-np.eye(N)[:,R]
P = D.T@D/N
BLOCKS = 256
POPS = 96
RATES = (0.,.35,.35,.70,0.,0.,0.)
LABELS = 'zero intermediate repeat high opposite aligned reversed'.split()
METHODS = ('opposite linear repeat high transplant reversed aligned known '
           'young_teacher repaired trials16 trials128').split()


def contest(p):
    y = np.array([[25,27]]*2+[[15,55]]*2+[[45,5]]*2)
    z = np.stack([p,1-p],axis=-1)
    win = np.sign(y[:,None,:,None]-y[None,:,None,:])*.5
    return np.einsum('ijab,ia,jb->ij',win,z,z)


def world(i):
    seed = np.random.SeedSequence([140294,i])
    rng = np.random.default_rng(seed)
    probs = rng.uniform([.35,.35,.595,.595,.52,.52],[.65,.65,.715,.715,.66,.66])
    perm = rng.permutation(N)
    pay = contest(probs)[np.ix_(perm,perm)]
    def vector(amp):
        return rng.permutation(amp*np.cos(rng.uniform(0,2*np.pi)+2*np.pi*np.arange(N)/N))
    u,v = vector(.06),vector(.03)
    seeds = seed.spawn(1)[0].generate_state(7)
    trials = np.stack([rng.binomial(k,pay[L,R]+.5)/k-.5 for k in (16,128)])
    return pay,u,v,seeds,trials


def skew(x):
    y = np.zeros((N,N))
    y[L,R],y[R,L] = x,-x
    return y


def response(pay,u,v,arm):
    """Relative income is (b.T @ (h+A @ rivals) - b.T @ b / 2) / M."""
    r = RATES[arm]
    if arm>=4:
        m = -pay if arm==6 else pay
        vec = v if arm==5 else -v
        return m[L,R]+D.T@vec,np.zeros((M,M))
    h = D.T@((1-r)*(v+pay.mean(axis=1))+r*u)
    A = (1-r)*(D.T@pay@D)/M
    return h,A


@nb.njit
def evolve(seed,h,A):
    np.random.seed(seed)
    genes = np.zeros((POPS,M))
    nxt = np.empty_like(genes)
    w = np.empty(POPS)
    avg = np.zeros((2,M))
    for date in range(513):
        x = np.zeros(M)
        for i in range(POPS):
            for j in range(M):
                x[j] += genes[i,j]
        x /= POPS
        if 0<date<=64:
            avg[0] += x/64.
        if date>256:
            avg[1] += x/256.
        if date==512:
            break
        price = h+A@x
        total = 0.
        for i in range(POPS):
            score = 0.
            for j in range(M):
                b = genes[i,j]
                score += b*(price[j]-.5*b)
            total += np.exp((900./M)*score)
            w[i] = total
        for i in range(POPS):
            parent = np.searchsorted(w,np.random.random()*total,side='right')
            for j in range(M):
                z = genes[parent,j]+.004*np.random.randn()
                nxt[i,j] = min(.45,max(-.45,z))
        genes,nxt = nxt,genes
    return avg


@nb.njit(parallel=True)
def simulate(h,A,seeds):
    table = np.empty((len(h),2,7,M))
    for i in nb.prange(len(h)):
        for j in range(7):
            table[i,:,j] = evolve(seeds[i,j],h[i,j],A[i,j])
    return table


def predictions(bids,pay,trials,young):
    b,c,c2,c3,x,x2,x3 = bids
    def estimate(z=None,y=c,r=.35):
        base = (P@(y-(1-r)*b))/r
        if z is not None:
            B = D.T@skew(z)@D/M
            base -= ((1-r)/r)*(B@(y-b))
        return base
    return np.stack([estimate(x),estimate(),estimate(y=.5*(c+c2)),estimate(y=c3,r=.7),
                     P@x,estimate(x3),estimate(x2),estimate(pay[L,R]),estimate(young),
                     estimate(-x3),estimate(trials[0]),estimate(trials[1])])


def interior(h,A):
    return np.linalg.solve(np.eye(M)-A,h)


def run(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    nb.set_num_threads(jobs)
    pay,u,v,seeds,trials = (np.stack(x) for x in zip(*(world(i) for i in range(BLOCKS))))
    assert len(np.unique(seeds))==seeds.size
    h,A = (np.stack(x).reshape((BLOCKS,7)+x[0].shape) for x in zip(
        *(response(pay[i],u[i],v[i],j) for i in range(BLOCKS) for j in range(7))))
    opt = np.stack([[interior(h[i,j],A[i,j]) for j in range(7)] for i in range(BLOCKS)])
    for i in range(BLOCKS):
        q = predictions(opt[i],pay[i],trials[i],opt[i,4])
        np.testing.assert_allclose(q[[0,6,7,8,9]],np.tile(D.T@u[i],(5,1)),atol=1.e-13)
    assert np.max(abs(opt))<.45
    evolved = simulate(h,A,seeds)
    gains,params = [],[]
    for i in range(BLOCKS):
        d = D.T@u[i]
        fit = []
        for t in (0,1):
            bids = evolved[i,t]
            preds = predictions(bids,pay[i],trials[i],evolved[i,0,4])
            raw = np.clip(preds,-.5,.5)
            fraction = 1-np.mean((raw-d)**2,axis=1)/np.mean(d*d)
            fit.append(fraction)
        gains.append(fit)
        rms = np.sqrt(np.mean((evolved[i,1]-opt[i])**2,axis=1))
        params.append([i,np.max(abs(opt[i])),np.mean(d*d)*.5,*rms,*fit[1]])
    q = np.stack(gains)
    best,linear,second,wide,copy,reverse,aligned,known,early,repair,t16,t128 = q[:,1].T
    series = [best,best-linear,best-copy,best-reverse,best-aligned,best-aligned,known-best,
              early-linear,best-second,wide-best,best-t16,t128-best]
    labels = ('fraction linear transplant reverse aligned_low aligned_high known '
              'young_teacher replicate deeper sixteen one_twenty_eight').split()
    margins = [('>',.95),('>',.002),('>',1.),('>',.010),('>',-.005),('<',.005),
               ('<',.005),('>',.001),('>',0.),('>',.003),('>',0.),('<',.003)]
    f.contrasts(dest,labels,series,margins)
    f.write(dest/'gains.csv',['period',*METHODS],
            ([period,*m] for period,m in zip(('first64','last256'),q.mean(axis=0))))
    f.write(dest/'fit.csv',['block','bound','oracle',*['error_'+x for x in LABELS],*METHODS],
            params)


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)

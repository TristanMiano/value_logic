"""Each organism chooses two mixtures of childhood rewards, prior bids on
the learned predictions and a 2x2 matrix for revising the bids. Positions
unroll to fee-free settlement contrasts from the perspective of the player.
"""
from pathlib import Path
import numpy as np
from numba import njit
from clubs import folder

# None of these channels teaches the strategic midpoint or the tilt directly.
ATOMS = ('margin','opposite','border','outside','win','lose','strategic_flips',
         'opposite_flips','random_margin','random_border','surplus','activity')
K = len(ATOMS)
GENES = 2*K+6
# Training laws. First two columns come from the same root in every test.
WORLD = {'fixed':(0,), 'turn':(0,1), 'zero':(0,2), 'dull':(3,4),
         'broad':(0,1,5,6), 'swing':(0,5), 'rotate':(0,1,5,6,7,8)}


def gather(src,n,i,kind):
    # Return EXAMPLES x FEATURES all in differences of the two candidate moves.
    if i<100 and kind=='practice':
        kind = 'b'
    short = slice(4096) if kind=='b' else slice(None)
    with np.load(folder(src,n,i)/(kind+'.npz')) as z:
        f,v = z['f'][short,:,-41:].astype(float),z['v'][short].astype(float)
    def diff(x):
        return x[:,0]-x[:,1]
    a = np.stack([v[:,:,score,aim] for score,aim in (
        (1,1),(2,1),(1,2),(2,2),(1,0),(2,0),(1,7),(2,7),(0,1),(0,2),(7,1),(5,1))],-1)
    task = np.stack([a[:,:,0],a[:,:,1],-a[:,:,0],a[:,:,8],-a[:,:,8],a[:,:,2],a[:,:,3],
                     a[:,:,6],a[:,:,7]],-1)
    return diff(f),diff(a),diff(task)


def rms(y):
    return np.sqrt(np.mean(y*y,axis=0)).clip(1.e-7)


def bank(src,n,i):
    x,z,y = gather(src,n,i,'a')
    s,t,u = rms(x),rms(z),rms(y)
    x,z = x/s,z/t
    # Fit a prediction for each primitive. A genome can equivalently
    # train two ridge regressions directly on its own compound rewards.
    reg = .15*(x*x).sum()/x.shape[1]
    w = np.linalg.solve(x.T@x+reg*np.eye(x.shape[1]),x.T@z)
    return s,t,u,w


def school(bank,data):
    s,t,u,w = bank
    x,z,y = data
    return (x/s)@w,y/u,z/t


def summaries(f,y,episodes,extent,key):
    # Full-bank mean updating history plus a fixed list of short histories.
    rng = np.random.default_rng(key)
    idx = rng.integers(0,len(f),size=(episodes,extent))
    groups = [slice(None),*idx]
    cov,mark = [],[]
    for j in groups:
        a = f[j]
        cov.append(a.T@a/len(a))
        mark.append(a.T@y[j]/len(a))
    return np.stack(cov),np.stack(mark)


@njit(cache=True)
def fitness(g,cov,mark,prize,fee,shortage):
    """Selection against the expected square premium on the school market,
    evaluating uniformly over the recorded episodes and tasks. Constant
    E[y^2] omitted. M rows pay the cost if ANY input is connected.
    """
    b,t = g[2*K],g[2*K+1]
    a,e,c,d = g[2*K+2:]
    scale = np.empty(2)
    for k in range(2):
        norm = 0.
        for j in range(K):
            u = 0.
            for l in range(K):
                u += cov[0,j,l]*g[2*l+k]
            norm += g[2*j+k]*u
        if norm<1.e-12:
            return -1.e12
        scale[k] = 1./np.sqrt(norm)
    w = g[:2*K].reshape(K,2)*scale
    # terms of the full-market loss
    h = w.T@cov[0]@w
    q = w.T@mark[0]
    base = h[0,0]*b*b+2*h[0,1]*b*t+h[1,1]*t*t
    before = 0.
    for z in prize:
        before += 2*(q[0,z]*b+q[1,z]*t)-base
    score=0.
    m = len(cov)-1
    for r in range(1,len(cov)):
        u0=u1=0.
        for k in range(K):
            s=0.
            for l in range(K):
                s += cov[r,k,l]*(w[l,0]*b+w[l,1]*t)
            u0 -= w[k,0]*s
            u1 -= w[k,1]*s
        for z in prize:
            j0,j1 = u0,u1
            for l in range(K):
                j0 += w[l,0]*mark[r,l,z]
                j1 += w[l,1]*mark[r,l,z]
            rb = b+a*j0+e*j1
            rt = t+c*j0+d*j1
            score += 2*(q[0,z]*rb+q[1,z]*rt)-(h[0,0]*rb*rb+2*h[0,1]*rb*rt+h[1,1]*rt*rt)
    levy = fee*((a!=0 or e!=0)+(c!=0 or d!=0))
    return ((1.-shortage)*score/m+shortage*before)/len(prize)-levy


@njit(cache=True)
def evolve(seed,cov,mark,prize,fee,shortage,pop,times,zero,full):
    np.random.seed(seed)
    old = np.random.normal(0.,.25,(pop,GENES))
    # Every matrix entry is nonzero in the beginning, almost surely.
    val = np.empty(pop)
    for j in range(pop):
        val[j] = fitness(old[j],cov,mark,prize,fee,shortage)
    records = np.empty((len(times),GENES+1))
    h=0
    for gen in range(times[-1]+1):
        ranks = np.argsort(-val)
        if gen==times[h]:
            records[h,:GENES] = old[ranks[0]]
            records[h,-1] = val[ranks[0]]
            h+=1
            if h==len(times):
                break
        pool = np.empty_like(old)
        scores = np.empty_like(val)
        pool[0] = old[ranks[0]]
        scores[0] = val[ranks[0]]
        for j in range(1,pop):
            k = ranks[np.random.randint(0,pop//4)]
            base = old[k].copy()
            # Symmetric point mutation with a spectrum of step sizes.
            sd = .005*10**(2.*np.random.rand())
            prob = (1.,.1,.03,.2)[np.random.randint(4)]
            force = np.random.randint(0,GENES)
            for l in range(GENES):
                if np.random.rand()<prob or l==force:
                    delta = sd*np.random.randn()
                    erase = np.random.rand()<zero
                    if erase and not (full and l>=2*K+2):
                        base[l]=0.
                    else:
                        base[l]+=delta
            pool[j] = base
            scores[j] = fitness(base,cov,mark,prize,fee,shortage)
        val = scores
        old = pool
    return records

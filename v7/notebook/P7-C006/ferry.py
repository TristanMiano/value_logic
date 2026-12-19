"""Opportunity, visit, closure. Finite known menu processes with scalar learners."""
from dataclasses import dataclass
from support import np, center, rms, unit, cos, gather

N, DRAWS = 64, 12
X = ((np.arange(N)[:, None] >> np.arange(6)) & 1)*2. - 1.
assert np.all(X[:32, :5] == X[32:, :5])
FEATURE = np.column_stack([X[:, :5]]+[X[:, i]*X[:, j] for i in range(5) for j in range(i)])
BASE = .34


@dataclass
class Ports:
    idx: np.ndarray
    r: np.ndarray
    u: np.ndarray
    alt: np.ndarray


def world(seed):
    gen = np.random.default_rng([764, seed])
    # Each base dock has 12 possible morning schedules, each with a
    # compulsory route. A battery permits a choice on the same schedule.
    def menus(reverse):
        t = gen.integers(0, N, (N//2, DRAWS, 2))
        tied = t.copy()
        tied[:, :, 1] = tied[:, :, 0]
        return np.vstack([t,tied] if reverse else [tied,t])
    idx = menus(False)
    alt = menus(True)
    b = gen.normal(size=(2, FEATURE.shape[-1]))
    b[:, 5:] *= .5
    v, w = unit(b @ FEATURE.T)
    w = unit(w - (v*w).mean()*v)
    rho = gen.uniform(-.9, .8)
    r = gen.uniform(.23,.47)*v
    u = rho*v + np.sqrt(1-rho*rho)*w
    return idx, r, u, alt


def worlds(keys):
    return Ports(*(np.stack(z) for z in zip(*(world(k) for k in keys))))


def schedules(w, h, kind='mixed', exchange=False):
    # r and u may be scaled by constants together within a world.
    if kind == 'mixed':
        r, u = w.r, w.u
    elif kind == 'end':
        r, u = w.u*0, w.u
    elif kind == 'flow':
        r, u = BASE*w.u, w.u*0
    elif kind == 'twin':
        r, u = w.r + 2*BASE*w.u, -w.u
    elif kind == 'bends':
        r, u = w.r + 1.8*(h-BASE)**2 * X[:,5], w.u
    else:
        raise ValueError(kind)
    return (w.alt if exchange else w.idx), r+h*u


def offer(v, idx):
    return gather(v, idx)


def step(v, idx):
    return offer(v, idx).max(-1).mean(-1)


def solve(y, h, idx, tol=1e-11):
    # Solve on contrasts. Check uncentered Bellman residual up to a constant.
    v = center(y)
    for j in range(300):
        nxt = center(y + (1-h)*step(v,idx))
        d = abs(nxt-v).max()
        if d < tol:
            return nxt
        v = nxt
    raise RuntimeError((h,d))


def recover(v, h, idx):
    return center(v - (1-h)*step(v,idx))


def gvalue(score, y, h, idx):
    # Expected true return of this exact greedy policy from uniform start.
    # Break score ties equiprobably. Fixed point on centered contrasts keeps
    # the additive term of (1-discount)*value, so the final normalization cancels.
    opts = offer(score, idx)
    plus = np.sign(opts[...,1]-opts[...,0])*.5
    v = center(y)
    for j in range(300):
        z = offer(v, idx)
        ev = (z.mean(-1)+(z[...,1]-z[...,0])*plus).mean(-1)
        tot = y + (1-h)*ev
        nxt = center(tot)
        if abs(nxt-v).max() < 1e-10:
            return tot.mean(-1)
        v = nxt
    raise RuntimeError(h)


def actions(score, idx):
    z = offer(score,idx)
    return np.sign(z[...,1]-z[...,0])


def disagree(v, y, idx):
    # Only genuine two-option decisions. Count a tie against strict as one half.
    d = np.abs(actions(v,idx)-actions(y,idx))*.5
    return d.sum((-1,-2))/(idx[...,0]!=idx[...,1]).sum((-1,-2))


class Bench:
    def __init__(self, y, h, idx):
        self.y, self.h, self.idx = y, h, idx
        self.v = solve(y,h,idx)
        self.base = gvalue(y*0,y,h,idx)
        self.gain = gvalue(self.v,y,h,idx) - self.base
        assert np.min(self.gain)>1e-8

    def quality(self, score):
        return (gvalue(score,self.y,self.h,self.idx)-self.base)/self.gain


def between(lo,hi,h1,h3,h):
    return ((h3-h)*lo+(h-h1)*hi)/(h3-h1)


def align(d, hs):
    # Rescale unit rays to minimize squared distance to the middle ray.
    # Use constrained least squares, enumerate active sets in dimension 2.
    a,b,c = unit(d).swapaxes(0,1)
    uv,uw,vw = cos(a,b),cos(a,c),cos(b,c)
    denom = np.maximum(1-uw**2,1e-12)
    x = (uv-uw*vw)/denom
    y = (vw-uw*uv)/denom
    outside = (x<=0)|(y<=0)|(denom < 1e-9)
    x = np.where(outside, np.where(uv>vw, np.maximum(uv,0), 0), x)
    y = np.where(outside, np.where(vw>uv, np.maximum(vw,0), 0), y)
    # Collinear or conflicting endpoints have no reliable length ratio.
    # Return equal lengths on tied boundaries with both weights zero.
    both = (x+y)<1e-9
    x, y = np.where(both,.5,x), np.where(both,.5,y)
    w = (hs[2]-hs[1])/(hs[2]-hs[0])
    return a*(x/w)[:,None], c*(y/(1-w))[:,None], outside

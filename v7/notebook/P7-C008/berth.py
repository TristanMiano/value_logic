"""Prices of assignment rules. Two independent executions of the contract
definition, a direct enumeration and a faster implementation by contrasts."""
import numpy as np
from dispatch import assignments

# Each y is (physical shell, extra redemption unit).
X = np.array([0.,0.,1.,1.])
Z = np.array([0.,1.,0.,1.])
F = np.stack([2*X-1, 2*Z-1, (2*X-1)*(2*Z-1)], axis=1)
H4 = np.column_stack((np.ones(4), F))
POOL = np.kron(H4, H4)
I = np.eye(4)


def markets(q):
    """Stationary one-, two-, three-letter probabilities, batch first."""
    n = len(q)
    mat = q.transpose(0,2,1) - I
    mat[:, -1] = 1
    p = np.linalg.solve(mat, np.broadcast_to(I[-1], (n,4))[...,None])[...,0]
    pair = p[:,:,None]*q
    triple = pair[:,:,:,None]*q[:,None,:,:]
    return p,pair,triple


def governed(W, q):
    """Local ex ante prices of replacing a randomized rule, 9 per prefix.
    Final axes are signal contrast and result contrast, respectively.
    """
    p, pair, triple = markets(q)
    d = W @ F * .5
    conditional = triple[...,None]*d[:,None,None,:,:]
    prices = F.T @ conditional.reshape(-1,16,4,3)
    return prices


def complete(W, q):
    """Explicitly score the 24 rules, averaging within contrast.
    This calculation shares no price algebra with governed.
    """
    a = assignments(4)
    t = markets(q)[2].reshape(-1,16,4)
    value = sum(t[...,i,None]*W[:,None,i,a[:,i]] for i in range(4))
    L = np.empty((len(q),16,3,3))
    for i in range(3):
        for j in range(3):
            same = (F[a,j] == F[None,:,i]).all(1)
            opp = (F[a,j] == -F[None,:,i]).all(1)
            assert same.sum() == opp.sum() == 4
            L[...,i,j] = value[...,same].mean(-1)-value[...,opp].mean(-1)
    return L


def elicit(prices, bits, scheme):
    """144 bids on [-4,4]. Use interval midpoints and buy only strictly.
    At zero bits return theoretical exact bids. The short range alternative
    permits saturation on [-.25,.25] for local offers only.
    """
    pooled = scheme in ("pool","compact")
    G = POOL if pooled else np.eye(16)
    bids = G @ prices.reshape(-1,16,9)
    if np.max(abs(bids)) >= 4:
        raise ValueError("bid outside scale")
    if bits:
        # Equal length cells with signed ties assigned to the lower interval.
        cut = {"short":.25,"compact":1}.get(scheme,4.)
        step = 2*cut*(.5**bits)
        bids = np.clip((np.ceil(bids / step)-.5)*step, -cut+step/2, cut-step/2)
    d = 16 if pooled else 1
    return (G.T @ bids/d).reshape(-1,4,4,3,3)


def belief(L):
    """Recover reverse rows from ALL prices on the same last two letters.
    Repair sampling/rounding errors by positive projection and normalization.
    """
    A = L.sum(axis=1)
    numer = (L*A[:,None]).sum(axis=(-2,-1))
    denom = (A*A).sum(axis=(-2,-1))
    back = (numer / np.maximum(denom[:,None,:], 1.e-20)).transpose(0,2,1)
    back = np.maximum(.0001, back)
    back /= back.sum(axis=-1, keepdims=True)
    p, r, _ = markets(back)
    q = r.transpose(0,2,1) / p[:,:,None]
    return q


def recover(L, q=None, penalty=0., variant="free", alert=None):
    """Invert price contrasts to get the four centered, contingent utilities.
    'constant' constrains only the pure shell contrast to be the same for all
    four signals. 'level' is the solution omitting the weak direction.
    """
    if q is None:
        q = belief(L)
    B = L.sum(axis=1).reshape(-1,12,3)
    _, pair, _ = markets(q)
    A = (pair[:,:,None,:] * F.T).reshape(-1,12,4)
    if alert is not None:
        notice, credibility = alert
        A = np.concatenate([A, credibility*pair.sum(1)[:,None,:]],axis=1)
        B = np.concatenate([B,notice[:,None,:]],axis=1)
    u, s, vt = np.linalg.svd(A, full_matrices=False)
    coeff = s / np.maximum(1e-24, s*s + penalty**2)
    coeff[s<1e-11] = 0
    if variant == "level":
        coeff[:,-1] = 0
    d = (vt.transpose(0,2,1) * coeff[:,None,:]) @ (u.transpose(0,2,1) @ B)
    if variant == "constant":
        a = A.sum(axis=-1)
        c = (a * B[:,:,0]).sum(1) / np.maximum(1e-14,(a*a).sum(1))
        d[:,:,0] = c[:,None]
    return d @ F.T * .5, q, s


def response(W):
    """Signed bid for a physical shell replacing a certificate, at either
    service level and all four signals."""
    return W[...,2:]-W[...,:2]


def warn(W, q, strength, bits):
    """One alert about the last signal. Follow a balanced pattern or its
    opposite as advised. Common comparison against doing the reverse.
    """
    p = markets(q)[0]
    out = strength * ((p[:,None,:] @ W @ F)[:,0,:] * .5)
    if not bits:
        return out
    if np.max(abs(out))>=4:
        raise ValueError("alert bid outside range")
    step = 8*(.5**bits)
    return (np.ceil(out/step)-.5)*step


def trial_check():
    rng = np.random.default_rng(301978)
    q = rng.dirichlet(np.ones(4)*2,(53,4))
    W = rng.uniform(-.7, .9, (53,4,4))
    p = governed(W,q)
    assert np.max(abs(p-complete(W,q))) < 1e-12
    for g in ["single", "pool"]:
        L = elicit(p, 0, g)
        Y, b, _ = recover(L)
        assert np.max(abs(Y-W+W.mean(-1,keepdims=True))) < 1e-11
        assert np.max(abs(b-q)) < 1e-11
    # Realize the independent-law ambiguity while retaining all prices.
    p = rng.dirichlet(np.ones(4)*2,53)
    q = np.broadcast_to(p[:,None,:],(53,4,4))
    alt = W + (2*X-1) / p[...,None]
    assert np.max(abs(complete(W,q)-complete(alt,q))) < 1e-11
    # Price the warning by explicitly randomized local policies.
    gamma = .3
    a = assignments(4)
    rew = W[:,np.arange(4)[None,:],a]
    for j in range(3):
        plus = (F[a,j]==F[None,:,0]).all(1)
        minus = (F[a,j]==-F[None,:,0]).all(1)
        coupon = (rew[:,plus,:].mean(1)-rew[:,minus,:].mean(1))
        delta = p * (gamma*F[:,0]) * coupon
        assert np.max(abs(delta.sum(1)-warn(W,q,gamma,0)[:,j])) < 1e-12
    cost = elicit(governed(W,q),0,"pool")
    ans,_,_ = recover(cost,alert=(warn(W,q,gamma,0),gamma))
    assert np.max(abs(ans-W+W.mean(-1,keepdims=True))) < 1.e-10
    print("Assignment and inference checks passed")


if __name__ == "__main__":
    trial_check()

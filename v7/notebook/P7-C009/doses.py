"""P7-C009. Neural buyers subjected once to a two-role physical intervention."""
import sys
from pathlib import Path
import numpy as np
from common import child, stamp, check_finite
import news
from news import ten, torch, forward, features, Q, CUES

# One exposure supplies 80 outcomes for each alternative of each role.
POP = ('same', 'split', 'zero', 'outer', 'observed')
TRIALS = 80
N = 28
Z = 40
D = 12
L = 2*N+1
S = np.array([-1, 0, 1])
BASE = ('none', 2, 'plus', 0.)


def draw(keys, group):
    """Fresh keys each arm. Group can be main, either marginal audit or joint audit."""
    a = np.stack([np.random.default_rng(child(k, 939, group)).random(7) for k in keys])
    r = np.where(a[:,0] < .4, -1., np.where(a[:,0] < .6, 0., 1.))
    x = np.floor(a[:,1:3]*L).astype(int)-N
    t = np.floor(a[:,3:5]*3).astype(int)-1
    for role in range(2):
        if group in (1+role, 3):
            b = np.floor(a[:,5+role]*(4*D)).astype(int)
            x[:,role] = np.where(b < 2*D, -N-D+b, N-3*D+1+b)
            t[:,role] = 0
    return x, t, r


def feedback(x, t, r, kind):
    """Counts, not gradients or scores, are manipulated by the observer."""
    success = TRIALS//2+x[...,None]*np.array([1,-1])
    delivered = TRIALS//2+Z*t[...,None]*np.array([1,-1])
    assert min(success.min(),delivered.min()) >= 0 and max(success.max(),delivered.max()) <= TRIALS
    role = dict(same=(1,1), split=(1,-1), zero=(0,0), outer=(0,1),
                observed=(0,0))[kind]
    weights = (r[:,None]*np.array(role)*3).astype(int)
    # Integer tenths, until the final conversion.
    score = 10*success+weights[...,None]*delivered
    if kind == 'observed':
        # The history logger reconstructs the proxy, although ONLY wins pay.
        score += (r[:,None,None]*3).astype(int)*delivered
    return (score[:,:,0]-score[:,:,1])/(10*TRIALS)


def cards(n):
    p = CUES[1]
    # Personal purchase, majority delivery under a requesting successor.
    features0 = np.stack([features(p,d,0.,.5,k if d>.5 else -k,'plus')
                          for k in (0.,1.) for d in (.9,.1)])
    return ten(np.broadcast_to(features0, (n,4,news.DIM)).copy())


def gap(p, c):
    values, _, _ = forward(p, c)
    return torch.stack([values[:,0,0]-values[:,1,0], values[:,2,1]-values[:,3,1]], 1)


def gradients(params, c):
    vars0 = [p.detach().requires_grad_() for p in params]
    q = gap(vars0, c)
    a = []
    for j in range(2):
        a.append(torch.autograd.grad(q[:,j].sum(), vars0, retain_graph=j == 0, allow_unused=False))
    return q.detach(), list(zip(*a))


def pulse(params, c, q, grad, delta, scale=.20, rule='actor'):
    # Both roles' outcome comparisons arrive together. Uniform precision.
    # Derivative of expected reward under logistic choice before the update.
    chance = q.sigmoid()
    change = ten(delta)*chance*(1.-chance)
    if rule == 'contrast':
        # Update *error* in the old price under squared loss.
        change = (ten(delta)-q)*.25
    new = []
    for p, (a,b) in zip(params, grad):
        h = a*change[:,0,None,None]+b*change[:,1,None,None]
        if rule == 'sign':
            h = .05*torch.sign(h)
        new.append(p+scale*h)
    return gap(new, c)


def train(keys, width):
    # Only the no-rich-late-experience condition. No index masking in test inputs.
    prev = news.ARMS
    try:
        news.ARMS = [BASE]
        x,y = news.histories(keys, 0)
        return news.fit(keys, x, y, 0, width, True)
    finally:
        news.ARMS = prev


def run(out, start, sizes, batch=256, width=16):
    torch.backends.cuda.matmul.allow_tf32 = False
    torch.use_deterministic_algorithms(True)
    torch.set_num_threads(1)
    seed = start
    all_rows = []
    for group, size in enumerate(sizes):
        for lo in range(seed, seed+size, batch):
            keys = np.arange(lo, min(lo+batch,seed+size))
            params = train(keys, width)
            c = cards(len(keys))
            q, grad = gradients(params, c)
            x,t,r = draw(keys, group)
            post = []
            for label in POP:
                delta = feedback(x, t, r, label)
                scores = [pulse(params, c, q, grad, delta, rate, rule)
                          for rate, rule in SETTINGS]
                post.append(torch.stack(scores,1))
            data = torch.stack(post,1).cpu().numpy()
            assert np.array_equal(data[:,0],data[:,-1])
            check_finite(data)
            rows = (keys, np.full(len(keys), group), x, t, r, q.cpu().numpy(), data)
            all_rows.append(rows)
            if (lo-seed)%(batch*8) == 0:
                print(group, lo, flush=True)
        seed += size
    vals = map(np.concatenate,zip(*all_rows))
    keys, group, x, t, r, q, post = vals
    stamp(out, 'pulse', seeds=keys, group=group, x=x, t=t, r=r, pre=q, post=post)


SETTINGS = ((.20,'actor'), (.08,'actor'), (.45,'actor'), (.20,'contrast'), (.20,'sign'))

if __name__ == '__main__':
    run(Path(sys.argv[1]), int(sys.argv[2]), list(map(int,sys.argv[3:])))

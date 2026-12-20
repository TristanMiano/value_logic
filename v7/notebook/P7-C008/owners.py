"""P7-C008. Utility learners with and without a history of separate services."""
import argparse
from pathlib import Path
import numpy as np
import torch
from evidence import child, check_finite, stamp
from berth import X, Z, F, governed, recover, response, elicit, markets

ITEMS = np.concatenate([np.repeat(np.eye(4), 4, axis=0),
                        np.tile(F[:,:2], (4,1))],axis=1)
# Initial circumstances, followed by periods with and without separate service.
EXPOSURES = ("coupled", "separate", "partial", "direct", "match", "varied")
VERSION = 1


def episode(root):
    """Independent ecology, tastes, old/new records, forecast learning."""
    rng = np.random.default_rng(child(root, 811))
    p = rng.uniform(.4,1.6,4)
    p /= p.sum()
    rate = rng.uniform(.4,.95,4)
    sign = rng.choice([-1,1])
    need = rng.permutation([1.,1.,-1.,-1.])
    direct = sign*rng.uniform(.25,.45,1)
    match = need*rng.uniform(.25,.45,1)
    random = rng.uniform(-.52,.52,(4,2))
    manual = rng.permutation(4)
    return p, rate, direct, match, random, manual


def worlds(roots):
    p, rate, direct, match, random, manual = (np.stack(t) for t in
                                             zip(*(episode(k) for k in roots)))
    base = rate[:,:,None]*Z
    n = len(p)
    target = np.broadcast_to(base[:,None],(n,len(EXPOSURES),4,4)).copy()
    target[:,3] += direct[:,:,None]*X
    target[:,4] += match[:,:,None]*X
    target[:,5,:,2:] += random
    return p, target, manual


def archive(roots, replica, market):
    """Learn a stationary Markov model by counts pooled over thousands of
    historical deliveries. For zero use one empirical distribution in all rows.
    For 'mist' estimate four rows despite signal independence.
    """
    p, _, m = worlds(roots)
    rho = 0. if market == "mist" else float(market)
    true = (1-rho)*p[:,None,:] + rho*np.eye(4)[m]
    src = [np.random.default_rng(child(k, 815, replica)) for k in roots]
    obs = np.array([[r.multinomial(512,t) for t in Q] for r,Q in zip(src,true)])
    if market == 0:
        obs = np.repeat(obs.sum(1,keepdims=True),4,axis=1)
    q = (obs+1)/(obs+1).sum(-1,keepdims=True)
    return true, q


def records(root, replica):
    """Same realized state/claims and noise across truth conditions when
    training on full variation. Signals stratified evenly, choices of goods
    random within each. Earlier physical good sometimes tied to service.
    """
    rng = np.random.default_rng(child(root, 819, replica))
    # 64 assessments per signal state, independent across agents.
    z = rng.integers(2, size=(4,64))
    x = rng.integers(2, size=(4,64))
    flip = rng.random((4,64)) < .025
    hidden = np.stack([z,x,z^flip,x,x,x])
    index = 2*hidden + z
    counts = np.eye(4)[index]
    noise = rng.normal(0,.08,(4,64))
    return counts.sum(2), (counts*noise[None,:,:,None]).sum(2)


def initial(root, rep, width):
    """Paired initialization for different feedback conditions."""
    r = np.random.default_rng(child(root, 821, rep, width))
    arrays = []
    for a, b in [(6,width),(width,width),(width,1)]:
        arrays += [r.normal(size=(a,b))/a**.5,
                   r.normal(scale=.15,size=(1,b))]
    return arrays


def network(parts, inputs):
    u,b,v,d,w,e = parts
    h1 = torch.tanh((inputs @ u)+b)
    h2 = torch.tanh(torch.bmm(h1, v)+d)
    pred = (torch.bmm(h2,w)+e).reshape(-1,4,4)
    return pred, h1, h2


def judges(roots, width, replica, steps=256, device="cuda", keep_network=False):
    """Each fit has its own parameters, observations and optimizer states.
    Sharing the batch kernel imposes no gradient sharing across agents.
    """
    count = len(EXPOSURES)
    _, target, _ = worlds(roots)
    mass, noise = (np.stack(x) for x in zip(*(records(k,replica) for k in roots)))
    mask = mass.reshape(-1,4,4)
    mean = target.reshape(-1,4,4) + noise.reshape(-1,4,4)/np.maximum(1,mask)
    def ten(a):
        return torch.as_tensor(a, dtype=torch.float32, device=device)
    features = ten(ITEMS)
    parms = [ten(np.repeat(np.stack(a),count,axis=0)).requires_grad_()
             for a in zip(*(initial(k,replica,width) for k in roots))]
    a,y = ten(mask/256),ten(mean)
    optim = torch.optim.Adam(parms, .016, foreach=False)
    log = {}
    for i in range(steps+1):
        W, h, g = network(parms, features)
        if i in (0,8,64,steps):
            log[i] = W.detach().cpu().numpy().reshape(target.shape).astype(float)
        if i == steps:
            break
        loss = (a*(W-y).square()).sum()
        optim.zero_grad(set_to_none=True)
        loss.backward()
        optim.step()
    hidden = [l.detach().cpu().numpy().reshape(len(roots),count,16,width)
              for l in (h, g)]
    check_finite(*log.values(), *hidden)
    saved = tuple(t.detach().clone() for t in parms) if keep_network else None
    return log, hidden, saved


def sample():
    torch.set_num_threads(1)
    torch.use_deterministic_algorithms(True)
    roots = np.arange(100,148)
    log,_,_ = judges(roots,16,0)
    D = response(log[256])
    print("D avg and SD",D.mean((0,2,3)).round(3),D.std((0,2,3)).round(3))
    print("fit by arm",np.sqrt(((log[256]-worlds(roots)[1])**2).mean((0,2,3))).round(3))
    for w in (0,"mist",.05,.2,.6,.9):
        _,q = archive(roots,0,w)
        B = np.repeat(q,len(EXPOSURES),axis=0)
        A = log[256].reshape(-1,4,4)
        P = governed(A, B)
        for bits in (8,11,14,0):
            obs = elicit(P,bits,'pool')
            V,Q,S = recover(obs,penalty=2**(-bits) * 2 if bits else 0)
            error = np.abs(response(V)-response(A)).mean(axis=(1,2))
            print(w,bits,'belief',round(abs(Q-B).mean(),5),'minSV',round(S[:,-1].mean(),4),
                  'MAE',round(error.mean(),4),np.round(error.reshape(-1,6).mean(0),3))


if __name__ == "__main__":
    sample()

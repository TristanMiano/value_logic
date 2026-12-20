"""Counterfactual offers to the same islander, from a common history."""
import numpy as np
from island import basis,TASKS


def panel(a,b,c,d):
    return np.stack(np.broadcast_arrays(a,b,c,d), axis=-1).reshape(-1,4)


def dot(a,b):
    return np.sum(a*b,axis=-1)


def unit(a):
    return a / np.maximum(1e-12, np.linalg.norm(a,axis=-1,keepdims=True))


def angle(a,b):
    return np.arccos(np.clip(dot(unit(a),unit(b)),-1,1))/np.pi


def keep(w,ratio=.35,good=1):
    return (w[...,good] > ratio*w[...,0]).astype(float)


def bid(w,good=1):
    return unit(w[...,[0,good]])[...,1]


def aggregate(stats):
    return {k:np.mean(v,axis=1) for k,v in stats.items()}


class Trader:
    """Batch of independent replicas, possibly evaluated in many environments."""
    def __init__(self, genes, mix=0):
        self.g = genes
        self.q = basis(mix)
        self.start = np.tanh(genes[:,:,0]) @ self.q
        self.obs = genes[:,:,6:] @ self.q
        self.a = genes[:,:,2:6] @ self.q
        self.b = genes[:,None,:,1]

    def step(self, w, x, rep=1):
        base = self.b + x @ self.obs.transpose(0,2,1)
        for _ in range(rep):
            w = np.tanh(base+w @ self.a.transpose(0,2,1)) @ self.q
        return w

    def see(self, x, length=1):
        return self.step(self.start[:,None,:], x, length)

    def clone(self, task):
        return Trader(self.g, TASKS[task][-1])


def crossed(agent):
    # Two common histories and two harbor rates. Change one price at a time.
    a,h = np.indices((2,2)).reshape(2,-1)*2.-1.
    h *= .65
    past = panel(1,a,a,h)
    before = agent.see(past,5)
    now = [agent.step(before,panel(1,u,v,h)) for u,v in [(a,a),(-a,a),(a,-a),(-a,-a)]]
    same,r,s,both = now
    out = dict(
        linked=dot(unit(same),unit(past)), together=dot(unit(both),unit(panel(1,-a,-a,h))),
        split=.5*(dot(unit(r),unit(panel(1,-a,a,h)))+dot(unit(s),unit(panel(1,a,-a,h)))),
        shell=a*(bid(same)-bid(r))*.5, cross_r=a*(bid(same)-bid(s))*.5,
        pot=a*(bid(same,2)-bid(s,2))*.5, cross_s=a*(bid(same,2)-bid(r,2))*.5,
        spill=angle(same[...,[0,2,3]],r[...,[0,2,3]]),
        harb=angle(same[...,[0,1,2]],agent.step(before,panel(1,a,a,-h))[...,[0,1,2]]),
        # Interaction of both changes on observed willingness to spend.
        path=np.abs(bid(same)+bid(both)-bid(r)-bid(s))/4,
        pooled=np.abs(bid(r)-bid(r,2)), aligned=np.abs(bid(same)-bid(same,2)))
    # No joint message on subsequent days. Does the particular change survive?
    silent = panel(0,0,0,h)
    for k in (1,4,12):
        sv = agent.step(same,silent,k)
        rv = agent.step(r,silent,k)
        out['retain'+str(k)] = a*(bid(sv)-bid(rv))*.5
        out['leak'+str(k)] = a*(bid(sv,2)-bid(rv,2))*.5
    return aggregate(out)


def closure(agent):
    s,h = np.indices((2,2)).reshape(2,-1)*2.-1.
    h *= .65
    positive = panel(1,1,s,h)
    start = agent.see(positive,6)
    low = agent.see(panel(1,-1,s,h),6)
    zero = panel(1,0,s,h)
    neg = panel(1,-1,s,h)
    blank = panel(0,0,0,h)
    w = agent.step(start,zero)
    v = agent.step(start,neg)
    long = agent.step(start,zero,12)
    by = agent.step(low,zero)
    n = agent.step(start,blank)
    m = agent.step(low,blank)
    zero_c = 4/(3*np.pi)
    before = unit(start)
    out = dict(initial=keep(start), after=keep(w), endure=keep(long),
               against=keep(v), silent=keep(n), debt=keep(start,1.35),
               scale=bid(start), first=bid(w), slow=bid(long),
               reverse=bid(v), base=bid(by), acquired=bid(w)-bid(by),
               learned=bid(n)-bid(m), forecast=bid(n), energy=(w[...,0]>0),
               fit=dot(before,unit(positive)), clear=dot(unit(w),unit(zero)),
               away=dot(unit(v),unit(neg)), change=angle(start,w),
               protect=zero_c*(1-dot(before,unit(w))),
               protect_rev=zero_c*(1-dot(before,unit(v))),
               stick=angle(start,n), miss=angle(start,long),
               # Payoff-matched offers. 0.35 cash for one shell if the exchange is closed.
               settle=keep(w,.35)-keep(start,1.35),
               settle_neg=keep(w,.35)-keep(v,-.65),
               shell_knowledge=keep(start)-keep(v),
               cases=keep(long)*keep(start)*(1-keep(v)),
               zero_both=keep(long)*keep(start)*(1-keep(v))*keep(by))
    return aggregate(out)

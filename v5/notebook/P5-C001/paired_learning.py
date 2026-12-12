"""Finite four-label decision exercise for Theorem 20. Codex (GPT-6.3 Astra).
NumPy 2.2.5. No external data. Uniform fee law, counts aggregated within
each fixed-policy batch. Direct quadrature independently checks the reduction.
"""
import numpy as np


def pos(x):
    return np.maximum(x, 0.)


def mass(u, x):
    return (pos(x+u)**2+pos(x-u)**2)/8


def evaluate(true, hat, extra, shared):
    """Per-client expected loss and probabilities of a labelled settlement.
    Columns of true and hat index low, high. shared means either opposition or a
    public register of outcomes. extra is a deliberate fee floor only at s<-.75.
    """
    u = abs(hat)
    v = abs(true)
    e = abs(u-v)
    purchase = (e**2*np.minimum(u,v)+e**3/3).sum(1)/16 + extra**2/8
    all_paid = mass(u,.5).sum(1) + extra/4
    execution = np.zeros(len(true))
    observed = []
    for col,side in enumerate((-1,1)):
        r = u[:,col]
        for mark in (-1,1):
            a = -side*mark*hat[:,col]
            d = -side*mark*true[:,col]
            if shared:
                paid_and_seen = all_paid
            elif side == -1:
                paid_and_seen = mass(r,a)+extra/4
            else:
                paid_and_seen = all_paid-mass(r,a)
            observed.append(paid_and_seen/4)
            def integral(z):
                total = 0.
                for h in (-r,r):
                    t = pos(z-h)
                    total = total + t**3/3 + (h-d)*t**2/2
                return total/4
            execution += abs(integral(a)-integral(d))/4
    return purchase, execution, np.array(observed).T


def direct_check():
    """Integrate over s with a two-node Gauss rule on every linear piece.
    This version works with individual actions, without the closed formula.
    """
    for seed in range(16):
        rng = np.random.default_rng(seed)
        t, h = rng.uniform(-.125,.125,size=(2,2))
        if seed == 0:
            h *= 0
        quotes = .035 if seed%2 else 0.
        for shared in (True,False):
            u = np.array([b/2+j*t[k] for k,b in enumerate((-1,1)) for j in (-1,1)])
            v = np.array([b/2+j*h[k] for k,b in enumerate((-1,1)) for j in (-1,1)])
            known = np.zeros(4)
            fees = losses = 0.
            knots = sorted(set([-1.,-.75,0.,1.,*u,*v]))
            for lo,hi in zip(knots,knots[1:]):
                for x in (-1/np.sqrt(3),1/np.sqrt(3)):
                    s = (lo+hi)/2+(hi-lo)*x/2
                    weight = (hi-lo)/4
                    w = pos(u-s).mean()-pos(-s)
                    b = max(pos(v-s).mean()-pos(-s),quotes if s<-.75 else 0.)
                    known += weight*2*b*np.logical_or(v>s,shared)/4
                    fees += weight*(b-w)**2
                    losses += weight*2*b*np.mean(abs(u-s)*((v>s)!=(u>s)))
            p,q,r = evaluate(t[None,:],h[None,:],np.array([quotes]),shared)
            np.testing.assert_allclose([*known,fees,losses],[*r[0],p[0],q[0]],
                                       atol=1.e-14,rtol=1.e-12)


def experiment(t, how, seed, price=.5, switch=1., prior=0.):
    """The learner uses only label counts with a settlement, and their sums."""
    rng = np.random.default_rng(seed)
    total = np.zeros_like(t)
    counts = np.zeros_like(t)
    regret = np.zeros((len(t),2))
    hat = np.zeros_like(t)
    for i in range(33):
        n = 2**i
        plus = how in ("aligned","passive","tuned")
        offer = np.where((abs(hat[:,0])<=switch*n**(-.2)) &
                         (how in ("aligned","tuned")), price*n**(-.4),0.)
        buy, use, prob = evaluate(t,hat,offer,not plus)
        regret[:,0] += n*buy
        regret[:,1] += n*use
        # The last category hides both unpaid labels and unexecuted cases.
        # Selecting a labelled case does not depend on its future outcome.
        sample = rng.multinomial(n,np.column_stack([prob,1-prob.sum(1)]))
        for col,b in enumerate((-1,1)):
            for mark_idx,j in enumerate((-1,1)):
                k = sample[:,2*col+mark_idx]
                observed = 2*rng.binomial(k,(1+b/2+j*t[:,col])/2)-k
                total[:,col] += j*(observed-k*b/2)
                counts[:,col] += k
        hat = np.clip(total/np.maximum(1,counts+prior),-.125,.125)
        if i in (12,20,32):
            errors = np.mean((hat-t)**2,0)
            yield (n*2-1,*regret.mean(0),
                   regret.sum(1).std(ddof=1)/np.sqrt(len(t)),
                   counts[:,0].mean(),*errors)


def main():
    direct_check()
    print("quadrature checks passed")
    print("horizon buy-loss use-loss SE(total) mean-low-count MSE-low MSE-high")
    t = np.random.default_rng(3671).uniform(-.125,.125,(4096,2))
    for prior in (0,144):
        for name,price,switch in (("shared",0,0),("aligned",.5,1),
                                  ("tuned",.12,.55),("passive",0,0)):
            print(name,"prior count",prior)
            for row in experiment(t,name,71025,price,switch,prior):
                print(row[0]," ".join(f"{x:.6g}" for x in row[1:]))


if __name__=="__main__":
    main()

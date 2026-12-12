"""Numerical exercise for Thm. 74. Codex (GPT-6), P5-C002."""
import numpy as np


def strata():
    # Exhaust deterministic buy sets on sixteen intervals, integrate exactly.
    n = 16
    idx = np.arange(n)
    p = ((np.arange(2**n)[:,None] >> idx)&1).astype(float)
    t = p.mean(1)
    u2 = (p*(2*idx+1)).mean(1)/n-t*t
    assert u2.min()>-1e-14
    for r in [1,2,4,8,16]:
        probs = p.reshape(-1,r,n//r).mean(2)
        v = (probs*(1-probs)).sum(1)/r**2
        assert np.all(v<=u2+1/(4*r*r)+1e-13)
        print(r,"strata; largest excess times 4n²", (v-u2).max()*4*r*r)


def trial(rule, n, samples, rng):
    def ask(x):
        return rng.random(x.shape)<rule(x)
    def mean(x):
        return x.mean(axis=1)
    def raw():
        return mean(ask(rng.random((samples,n))))
    def planned():
        return mean(ask((rng.random((samples,n))+np.arange(n))/n))
    def center(k, choose):
        a = np.zeros(samples)
        w = np.ones(samples)
        for _ in range(k):
            x = rng.random(samples)
            if choose:
                x = a+w*(.375+.25*x)
            step = w*.25*((x>a+.375*w)&(x<a+.625*w))
            a += ask(x)*step
            w -= step
        return a+w*.5
    def logged():
        a = center(n//2,False)
        x = rng.random((samples,n-n//2))
        return a+mean(ask(x)*1.-(x<a[:,None]))
    def active():
        # Spend ~one log unit per breadth reduction and the rest on correction.
        depth = min(n//2,int(np.ceil(2*np.log(n))))
        rho = .75**depth
        a = center(depth,True)[:,None]
        low = np.log1p(a/rho)
        z = low+np.log1p((1-a)/rho)
        t = z*rng.random((samples,n-depth))-low
        x = a+np.sign(t)*rho*np.expm1(abs(t))
        y = ask(x)*1.-(x<a)
        return a[:,0]+mean(y*z*(rho+abs(x-a)))
    return np.stack([raw(),planned(),logged(),active()])


def main():
    strata()
    rng = np.random.default_rng(88807)
    for n in (16,64,256):
        for name,rule in [
            ("threshold",lambda x:x<.421),
            ("inversions",lambda x:(x<.365)|((x>=.421)&(x<.477))),
            ("stochastic",lambda x:.95*(x<.414)+.02),
            ("narrow",lambda x:.5*((x<.413)*1.+(x<.429)))
        ]:
            x = (np.arange(10000)+.5)/10000
            p = rule(x)
            t = p.mean()
            u2 = (2*x*p).mean()-t*t
            out = np.concatenate([trial(rule,n,1000,rng) for _ in range(12)],axis=1)
            assert np.all(np.isfinite(out))
            error = (out-t)**2
            print(n,name,"twice waste %.7f"%u2,"mean squared errors",
                  np.round(error.mean(axis=1),7),"largest SE %.7f"%
                  np.max(error.std(axis=1,ddof=1)/np.sqrt(error.shape[1])))
    # The numerical budget sweep compares estimators under equal costs. The
    # constants here are deliberately different from the sufficient budgets.


if __name__=="__main__":
    main()

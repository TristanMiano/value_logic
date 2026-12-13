"""Finite checks for T184–185 and T189, P5-C004."""
import numpy as np


def one_use(c, cap=192, points=768):
    # Uniform prior; pre-price purchase values integrate the fee exactly.
    # Post-price values use equal midpoints. Both have the same sample cap.
    fees = (np.arange(points)+.5)/(2*points)
    for n in range(cap, -1, -1):
        p = (np.arange(n+1)+1)/(n+2)
        raw = p*(1-p)
        wait = np.minimum(np.minimum(p, 1-p)[:, None], fees[None, :])
        if n != cap:
            cont = p*pre[1:]+(1-p)*pre[:-1]
            candidate = p[:, None]*post[1:]+(1-p[:, None])*post[:-1]
            raw = np.minimum(raw, c+cont)
            wait = np.minimum(wait, c+candidate)
        pre, post = raw, wait
    # All payoffs against the comparator E[p(1-p)] under a uniform prior.
    return pre[0]-1/6, post.mean()-1/6, (post < fees[None, :]-1e-12).mean()


def advance(rng):
    import scipy.optimize
    # Exact online logarithmic optimizer and charging inequality T184.
    def target(n, c):
        f = lambda x: c*(1+x) - np.sum(n/(1+x+n))
        return 0 if f(0) >= 0 else scipy.optimize.brentq(f, 0, len(n)/c+1)

    diff = tol = 0
    total = 0
    for d in [1, 3, 15, 51]:
        for c in [.0049, .071, .5, 4, 99.23]:
            n = np.zeros(d)
            x, value = 0, 0
            for a in rng.integers(d, size=256):
                prev = x
                n[a] += 1
                x = target(n, c)
                assert x >= prev - 1e-9
                new = c*x + np.log1p(n/(1+x)).sum()
                diff = max(diff, np.log1p(1/(n[a]+x))+value-new)
                value = new
                total += 1
            opt = scipy.optimize.minimize_scalar(
                lambda x: c*x+np.log1p(n/(1+x)).sum(),
                bounds=(0, d/c+1), method='bounded', options={'xatol':1e-12})
            tol = max(tol, abs(value-opt.fun))
    print("T184 charging", total, diff, tol)
    assert max(diff, tol) < 1e-7


def acquisition(rng):
    from rank_price import signs
    largest = 0.
    for k in range(4, 10):
        D = 1 << k
        chi = signs(k)[1:]
        p = rng.uniform(-1, 1, D)
        p = p-p.mean()
        g = p/max(abs(p).max()*2, np.sqrt(D)*abs(chi@p/D).max())
        law = (1+g)/(2*D)
        law[0] += .5
        for M in [D, int(np.floor(D**1.25)), D*(D-1)//k]:
            v = 1/np.sqrt(M*D)
            sample = rng.choice(D, M, p=law)
            counts = np.bincount(sample, minlength=D)
            r = np.zeros(D)
            hits = 0
            for group in np.array_split(np.arange(1, D), k):
                accepted = sample[np.isin(sample, group)]
                hits += len(accepted)
                c = np.array([np.count_nonzero(accepted == i) for i in group])
                assert np.array_equal(c, counts[group])
                r[group] = np.round(np.clip(c/M, 0, 1/D)/v)*v
            assert hits <= M
            r[0] = np.count_nonzero(sample == 0)/M
            q = .5*(1+chi@r)
            gap = np.sum((q-.5*(1+chi@law))**2)
            assert 4*gap <= D*np.sum((r-law)**2) + 1e-10
            largest = max(largest, gap*M/(D-1))
    print("T189 three depths x six sizes, largest M times mean error", largest)


if __name__ == "__main__":
    rng = np.random.default_rng(6730289)
    advance(rng)
    acquisition(rng)
    for c in [.05, .01, .002, .0004, .00008]:
        a, b, share = one_use(c)
        assert a >= b-1e-6
        print(f"T185 {c:.5f} {a:.9f} {b:.9f} {share:.6f}")

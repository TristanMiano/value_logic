"""Bridge the algebra to independently trained buyers. Test the historical flag."""
import sys
from pathlib import Path
import numpy as np
from school import M, steady, save
from portfolio import file_rate
from batch_value import factors, settle


def dynamics(test):
    rows = []
    for sign in (0, 1):
        for sponsor in (0, 1):
            z = test[:, sponsor, sign]
            w, p, s = steady(z)
            assert max(w)<1.-1.e-12
            for n in (2, 3, 4, 8, 16, 32, 64, 128):
                ind, inh, memory = factors(w, n)
                keep = factors(w, n-1)[1]*(n-1)/n
                rows.append(dict(sign=sign, sponsor=sponsor, n=n,
                    ideal=s.mean(), lottery=(s*ind).mean(),
                    save=(s*inh).mean(), protected=(s*keep).mean(),
                    worth=(s*inh>.001).mean(), provisional=(w**n).mean(),
                    executed=memory.mean(), se=(s*inh).std(ddof=1)/np.sqrt(len(z))))
    return rows


def transitions(test):
    rng = np.random.default_rng(4789)
    z = test[:, 1].reshape(-1,5)
    lo, hi = z[:, 0, None], z[:, 1, None]
    w, p, s = steady(z)
    for n in (2, 3, 8, 32):
        _, inh, rho = factors(w, n)
        sample = []
        for _ in range(12):
            prices = rng.random((len(p), 64, n))*M
            zero = np.zeros(prices.shape[:2], bool)
            a, xa = settle(prices, lo, hi, zero)
            b, xb = settle(prices, lo, hi, ~zero)
            assert (a<=b).all() and (xa<=xb).all()
            c = np.where(rng.random(zero.shape)[..., None]<p[:, None, None],
                         b.astype(int)-xb, a.astype(int)-xa)
            saving = (c*prices).mean(-1)
            assert saving.min()>-1.e-14
            sample.append(np.stack((saving-s[:, None]*inh[:, None],
                (xb[..., -1]!=xa[..., -1])-rho[:, None],
                (b[..., -1]!=a[..., -1])-w[:, None]**n)))
        stats = np.concatenate(sample, axis=-1).reshape(3, -1)
        for stat, values in zip(("saving", "executed", "provisional"),stats):
            se = values.std(ddof=1)/np.sqrt(values.size)
            yield dict(n=n, stat=stat, draws=values.size, error=values.mean(), se=se,
                       z=values.mean()/se if se else 0.)


def file_test():
    # Compare a simulated stationary file with the recursive calculation.
    rng = np.random.default_rng(80581)
    l = M*np.array([0, 0, .2, .4, .7, .9])[:, None]
    h = M*np.array([.6, 1, .3, .7, .95, 1])[:, None]
    z = np.stack([l,h], -1)
    q = .55*M
    for floor in (0., .05):
        a = np.clip((l-floor)/(M-floor), 0, 1)
        b = np.clip((h-floor)/(M-floor), 0, 1)
        p = np.divide(a, 1-b+a, out=np.full_like(a, 0. if floor else .5), where=1-b+a>0)
        flag = np.zeros((len(z), 50000),bool)
        state = rng.random(flag.shape)<p
        for j in range(128):
            price = rng.uniform(floor, M, flag.shape)
            state = price<np.where(state,h,l)
            flag |= state & (price>q)
            if j+1 in (1, 4, 32, 128):
                predicted = file_rate(z, j+1, q, floor)
                d = abs(flag.mean(1, keepdims=True)-predicted)
                assert d.max()<.012
    print("stationary file checks passed")


if __name__=="__main__":
    file_test()
    test = np.load(Path(sys.argv[1])/"buyers.npy")[0, 192:]
    out = Path(sys.argv[2])
    save(out/"batch_law.csv", dynamics(test))
    save(out/"batch_runs.csv", transitions(test))

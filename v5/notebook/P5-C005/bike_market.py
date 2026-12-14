"""T271-272 projected and finite-price systems. P5-C005, Codex (GPT-6).

Prices, losses and decisions are hypothetical, on measured historical cases.
Numerical analysis. The arguments turn every finite lower dual into a
one-sided certificate. Separate replay verifies selected bounds outward.
"""
import numpy as np
from scipy.optimize import brentq, minimize_scalar
from bike_data import col

COST = .003
UNSEEN = ((0., 1.),)
FIFTHS = tuple((j/5, (j+1)/5) for j in range(5))


def price(p, how="check", cost=COST):
    if how == "check":
        raw = p.mean()-.5*p.mean()**2
        best = p.mean()-.5*np.mean(p*p)
    elif how == "switch":
        raw = min(p.mean(), 1-p.mean())
        best = np.minimum(p, 1-p).mean()
    else:
        raise ValueError(how)
    return raw, raw-best, max(0., raw-best-cost)


def clip_price(p, y, prob, bins=UNSEEN):
    """Binary target. Probabilities for jobs within one public group."""
    def weight(v):
        return np.mean(v, axis=1)@prob
    z = y-y.mean()
    value = 0.
    for a, b in bins:
        def cov(t):
            return weight(np.clip(p-t*z, a, b)*z)
        t = brentq(cov, -10, 10)
        residual = np.clip(p-t*z, a, b)-p
        value += .5*weight(residual**2-(np.clip(p, a, b)-p)**2)
    return float(value)


def transport(p, y, prob):
    """Exact fees kept. Integrate weighted empirical quantiles."""
    def cdf(a):
        index = np.where(y == a)[0]
        p0 = p[:, index].ravel()
        weights = np.repeat(prob/len(index), len(index))
        live = weights > 0
        s = np.argsort(p0[live])
        r = np.cumsum(weights[live][s])
        assert abs(r[-1]-1.) < 1e-10
        r[-1] = 1.
        return p0[live][s], r
    x1, u = cdf(1)
    x2, v = cdf(0)
    ends = np.unique(np.r_[0, u, v])
    mid = (ends[1:]+ends[:-1])/2
    diff = x1[np.searchsorted(u, mid)]-x2[np.searchsorted(v, mid)]
    return .5*y.var()*np.dot(np.diff(ends), diff**2)


def onset(x, y, weights, cost=COST):
    w = np.array(weights)
    p = np.atleast_2d(x)
    assert len(p) == len(w) and abs(np.sum(w)-1) < 1e-10
    assert set(y) == {0., 1.}
    P = max(0., (np.var(p, axis=1)@w)/2-cost)
    s = np.mean(p*(y-y.mean()), axis=1)@w
    guess = .5*s*s/y.var()
    hidden = clip_price(p, y, w)
    bins = clip_price(p, y, w, FIFTHS)
    full = transport(p, y, w)
    assert guess-1e-10 <= hidden <= bins+1e-10 and bins <= full+1e-10
    return s, P, *(max(0., P-h) for h in (guess, hidden, bins, full))


def rates(p, bins, how):
    if how == "check":
        return np.array([np.clip((p-a)/(b-a), 0, 1) for a, b in bins])
    assert how == "switch" and bins == UNSEEN
    return np.array([np.where(p == .5, .5, 1.*(p > .5))])


def fit(p, y, bins, how, amp=1.):
    # Forecast based on literal optimal decisions, shrunk toward reference mean.
    j = rates(p, bins, how)
    def means(weights):
        v = weights.mean(axis=1)
        mu = np.divide(np.mean(weights*y, axis=1), v, where=v>0,
                       out=np.full(len(v), y.mean()))
        return y.mean()+amp*(mu-y.mean())
    return np.stack([means(1-j), means(j)], axis=-1)


def score(p, y, pred, bins=UNSEEN, how="check"):
    # Every gain includes its bin probability conditional on the selected set.
    # No normalization of the outcome with information from the payment scheme.
    pr = rates(p, bins, how)
    lengths = np.array([b-a for a, b in bins])[:, None]
    den = lengths.sum()
    u, v = pred[:, 0, None], pred[:, 1, None]
    estimate = (1-pr)*u+pr*v
    avg = np.mean(lengths*estimate, axis=1).sum()/den
    mse = np.mean(lengths*((1-pr)*(y-u)**2+pr*(y-v)**2), axis=1).sum()/den
    return 1-mse/y.var(), 1-(mse-(avg-y.mean())**2)/y.var()


def dual(p, y, pred, bins=UNSEEN, how="check", frac=.9, cost=COST,
         floor=None, return_certificate=False):
    # Use a lower dual value at a computed multiplier. Any lambda is valid.
    raw, _, net = price(p, how, cost)
    req = frac*net if floor is None else floor
    assert req <= net+1e-12
    length = sum(b-a for a, b in bins)
    assert all(0 <= a < b <= 1 for a, b in bins)
    assert all(b <= c for (_, b), (c, _) in zip(bins, bins[1:]))
    parts = []
    last = 0
    for (a, b), (u, v) in zip(bins, pred, strict=True):
        if last < a:
            parts.append((last, a, np.zeros_like(y), np.zeros_like(y)))
        g, h = [((y-y.mean())**2-(y-d)**2)/length for d in (u, v)]
        parts.append((a, b, g, h))
        last = b
    if last < 1:
        parts.append((last, 1, np.zeros_like(y), np.zeros_like(y)))

    def objective(lam):
        value = []
        for blank in (True, False):
            ans = lam*(req-raw+(0 if blank else cost))
            z = p.mean() if blank else p
            for a, b, g, h in parts:
                if blank:
                    g, h = g.mean(), h.mean()
                if how == "switch":
                    ans += np.minimum(g+lam*z, h+lam*(1-z)).mean()
                elif lam == 0:
                    ans += (b-a)*np.minimum(g, h).mean()
                else:
                    t = np.clip(z+(g-h)/lam, a, b)
                    ans += np.mean((g+lam*z)*(b-t)+h*(t-a)+lam*(t**2-a*a)/2)
            value.append(ans)
        return min(value)/y.var()

    opt = minimize_scalar(lambda r: -objective(r), bounds=(0., 4000),
                          method="bounded", options={"xatol": 2e-9})
    lam = round(float(opt.x), 5)
    answer = float(objective(lam))
    if return_certificate:
        return answer, lam
    return answer


def frozen_rule(p, y, bins=UNSEEN, how="check", frac=.9):
    def fit_amp(amp):
        return fit(p, y, bins, how, amp)
    opt = minimize_scalar(lambda a: -dual(p, y, fit_amp(a), bins, how, frac),
                          bounds=(0, 1), method="bounded", options={"xatol": .001})
    amp = round(float(opt.x), 2)
    return np.round(fit_amp(amp), 4), amp


def report(d):
    x = np.array([col(d, key) for key in ("reg", "casual")])
    for target in ("work", "peak"):
        y = col(d, target)
        for a in (1., 0., 1/3, .5):
            print("onset", target, round(a, 4),
                  np.round(onset(x, y, [a, 1-a]), 6))
    for name in ("reg", "casual"):
        p = col(d, name)
        for how, bins in [("check", UNSEEN), ("check", FIFTHS), ("switch", UNSEEN)]:
            y = col(d, "work")
            pred, amp = frozen_rule(p, y, bins, how)
            print(name, how, len(bins), amp, "policy vs floor", round(score(p, y, pred, bins, how)[0], 5),
                  round(dual(p, y, pred, bins, how), 5), pred.tolist())


if __name__ == "__main__":
    import sys
    from bike_data import days
    report(days(sys.argv[1] if len(sys.argv)>1 else None, 2011))

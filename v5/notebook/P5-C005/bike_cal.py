"""Exploratory calibration stress tests after 4cab13dd. One recorded action/day.

All later actions integrated out, with worst-case guarantee via T272. Monte
Carlo is over hypothetical earlier observations only. Codex (GPT-6), P5-C005.
"""
import sys
import numpy as np

from bike_data import days, col
from bike_market import dual, price, COST, FIFTHS, UNSEEN


def train_once(p, y, n, bins, rng, repeats=1024):
    # A separate honest visit on each calibration date. Store one vote
    # (and, if requested, the fee bin). Never use shares in the estimator.
    fees = rng.random((repeats, n))
    vote = fees < p[:n]
    nb = len(bins)
    keys = 2*np.floor(nb*fees).astype(int)+vote
    offset = 2*nb*np.arange(repeats)[:, None]
    idx = (keys+offset).flatten()
    size = repeats*nb*2
    count = np.bincount(idx, minlength=size)
    mass = np.bincount(idx, weights=np.tile(y[:n], repeats), minlength=size)
    mu = y[:n].mean()
    preds = mu+.70*(mass-mu*count)/(count+5)
    return preds.reshape(repeats, nb, 2)


def parts(p):
    p = np.sort(p)
    tail = lambda v: np.r_[np.cumsum(v[::-1])[::-1], 0]/len(p)
    c0, c1, c2 = tail(np.ones_like(p)), tail(p), tail(p**2)
    def second(u):
        k = np.searchsorted(p, u)
        return c2[k]-2*u*c1[k]+(u*u)*c0[k]
    return second


def replay(p, y, pred, bins, fraction=.9):
    prior, _, top = price(p)
    pm, ym = p.mean(), y.mean()
    if len(bins) == 1:
        assert bins == UNSEEN
    else:
        assert bins == FIFTHS
    l = np.array([a for a, _ in bins])
    h = np.array([b for _, b in bins])
    common = np.stack([(t-ym)**2-(t-pred)**2 for t in (0, 1)], axis=1)
    groups = np.array([1-ym, ym])
    g = common[:, :, :, 0]
    diff = common[:, :, :, 0]-common[:, :, :, 1]
    base = (g*groups[None, :, None]).sum(1)
    d0 = (diff*groups[None, :, None]).sum(1)
    lower = (base*(h-l)).sum(1)
    sq = [parts(p[y == t]) for t in (0, 1)]
    def val(lam):
        # Integrate advantage of the check over reliability decisions.
        blank_cut = pm+d0/lam[:, None]
        blank = (np.maximum(blank_cut-l, 0)**2-np.maximum(blank_cut-h, 0)**2).sum(1)
        opened = np.zeros(len(lam))
        for t in (0, 1):
            x = diff[:, t]/lam[:, None]
            opened += groups[t]*(sq[t](l-x)-sq[t](h-x)).sum(1)
        return (lower+lam*(pm-prior+top*fraction+np.minimum(-blank/2,COST-opened/2)))/y.var()
    lo = np.full(len(pred), 1e-4)
    hi = np.full(len(pred), 200.)
    for _ in range(38):
        a, b = (2*lo+hi)/3, (lo+2*hi)/3
        choose = val(a) <= val(b)
        lo, hi = np.where(choose, a, lo), np.where(choose, hi, b)
    v = val((hi+lo)/2)
    for i in (0, 24, 60):
        assert abs(v[i]-dual(p,y,pred[i],bins)) < 1e-4
    return v


def go(archive=None):
    old, later = days(archive, 2011), days(archive, 2012)
    rng = np.random.default_rng(2405)
    y, z = col(old, "work"), col(later, "work")
    for name in ("reg", "casual"):
        p, q = col(old, name), col(later, name)
        for bins in (UNSEEN, FIFTHS):
            for n in (28, 90, 180, 359):
                rules = train_once(p, y, n, bins, rng)
                v = replay(q, z, rules, bins)
                print(name, len(bins), n, np.round(np.quantile(v, [.05,.5,.95]),5),
                      int((v>0).sum()), flush=True)


if __name__ == "__main__":
    assert __debug__
    go(*sys.argv[1:])

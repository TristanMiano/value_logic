"""Recompute the prospective vehicle test, without fitting or choosing on later data."""
import argparse
import hashlib
from io import BytesIO
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np
from scipy.linalg import qr
from scipy.spatial.distance import pdist


SOURCE = "https://archive.ics.uci.edu/static/public/9/auto+mpg.zip"
DIGEST = "48b830e11feee5572525f8f1691ddb9d38d3d7b7063edcd8fca672c2a5e17d8d"
MARKETS = dict(all=[0, 1, 2, 3, 4], engine=[1, 2, 3], weight=[0], acceleration=[4])
PRICE = .40
PROFITS = np.array([0., .05, .10, .15])


def load(archive=None):
    raw = Path(archive).read_bytes() if archive else urlopen(SOURCE, timeout=45).read()
    with ZipFile(BytesIO(raw)) as z:
        data = z.read("auto-mpg.data")
    assert hashlib.sha256(data).hexdigest() == DIGEST
    tab = np.genfromtxt(BytesIO(data), usecols=range(8), missing_values="?")
    assert tab.shape == (398, 8) and np.isnan(tab).sum() == np.isnan(tab[:, 3]).sum() == 6
    tab = tab[np.isfinite(tab).all(axis=1)]
    order = np.argsort(tab[:, 6], kind="stable")
    tab = tab[order]
    n = (tab[:, 6] <= 76).sum()
    raw = tab[:, [4, 2, 3, 1, 5]]
    rank = ((raw[:, None, :] > raw[None, :n, :]).mean(axis=1)
            + .5*(raw[:, None, :] == raw[None, :n, :]).mean(axis=1))
    return raw, .625+.25*rank, tab[:, 0].copy(), n


def normalize(p, target):
    mu = p.mean(axis=0)
    price_scale = p.var(axis=0).mean()
    x = (p-mu)/np.sqrt(p.shape[1]*price_scale)
    y = (target-target.mean())/target.std()
    return x, y, price_scale


def decoder(x, y, lam):
    """Best unconstrained common decoder for this multiplier, in local units."""
    joint = np.column_stack([x, y])
    q, r = qr(joint, mode="economic")
    vals, vecs = np.linalg.eigh(r[:, :-1]@r[:, :-1].T - lam*np.outer(r[:, -1], r[:, -1]))
    assert vals[0] < -1e-9  # a component outside the grade span
    w = q @ vecs[:, 0]
    b = (x.T@w)/(lam*(y@w))
    assert lam*(b@b) < 1
    return b


def transformed(x, y, lam, b):
    # Row orientation of X and of the centered score H.
    inv = np.eye(len(b))
    a = lam*(b@b)
    if a > 0:
        inv += np.outer(b, b)*(1/np.sqrt(1-a)-1)/(b@b)
    assert a < 1
    return (x - lam*np.outer(y, b)) @ inv


def upper(w, price=PRICE):
    """Conservative bounds on the transformed gain less the price.

    First bound all root splits by size with the first two singular values.
    Then treat both children split, just one split or neither. For one split
    the other child is a leaf. Bound energy on each side separately.
    """
    n = len(w)
    assert np.max(abs(w.mean(0))) < 1e-8
    vals, vecs = np.linalg.eigh(w.T@w/n)
    l1, l2 = vals[-1], vals[-2] if len(vals) > 1 else 0.
    total = vals.sum()
    scores = np.sort(w@vecs[:, -1])
    k = np.arange(1, n)
    p = k/n
    frac = (np.maximum(-np.cumsum(scores)[:-1], np.cumsum(scores[::-1])[:-1])**2
            / (k*(n-k)*l1))
    root = l2+(l1-l2)*frac
    energy = np.sort((w*w).sum(axis=1))
    deeper = np.cumsum(energy[::-1])[:-1]/n + p*root
    diameter = np.max(pdist(w, metric="sqeuclidean"))/4
    coarse = root.max()-price
    one = np.max(np.minimum(deeper, total) - (1+p)*price)
    all_tree = max(coarse, total-2*price, one)
    # Extra questions collectively cannot earn more per answer than diameter.
    ratio = min(1., price/max(diameter, 1.e-16))
    all_tree = min(all_tree, total-price-ratio*(total-root.max()))
    assert all_tree >= coarse-1e-10
    return np.array([all_tree, coarse, total-price])


def certificate(x, y, price=PRICE, grid=None):
    if grid is None:
        grid = np.geomspace(.02, 10., 241)
    rows, bs = [], []
    for l in grid:
        b = decoder(x, y, l)
        w = transformed(x, y, l, b)
        bs.append(b)
        rows.append(upper(w, price))
    rows = np.array(rows)
    # Allow public no-file randomization for the first two guarantees.
    penalties = np.column_stack([np.maximum(0, rows[:, :2]), rows[:, :2],
                                 np.maximum(0, rows[:, 2])])
    curve = (PROFITS[None, None, :]-penalties[:, :, None])/grid[:, None, None]
    indices = np.argmax(curve, axis=0)
    return curve.max(axis=0), grid[indices], np.array(bs)[indices]


def means(x, z, n):
    return np.stack([x[:n][~z[:n]].mean(axis=0), x[:n][z[:n]].mean(axis=0)])


def lloyd(x, n):
    direction = np.linalg.eigh(np.atleast_2d(np.cov(x[:n].T)))[1][:, -1]
    a = x@direction
    z = a > np.median(a[:n])
    for _ in range(200):
        u, v = means(x, z, n)
        new = (2*x-u-v)@(v-u) > 0.
        if np.array_equal(new[:n], z[:n]):
            return new
        z = new
    raise AssertionError("centroid iteration failed")


def threshold(raw, x, n):
    best, out = -1, None
    for f in raw.T:
        order = np.argsort(f[:n])
        k = np.flatnonzero(np.diff(f[order]))+1
        cum = np.cumsum(x[order]-x[:n].mean(axis=0), axis=0)
        values = (cum[k-1]**2).sum(axis=1)/(k*(n-k))
        j = np.argmax(values)
        if values[j] > best:
            best, out = values[j], f > f[order[k[j]-1]]
    return out


def labels(raw, p, n, freq, method):
    x = p*np.sqrt(freq)
    if method == "centroid":
        return lloyd(x, n)
    if method == "threshold":
        return threshold(raw, x, n)
    if method == "raw":
        return lloyd((raw-raw[:n].mean(axis=0))/raw[:n].std(axis=0), n)
    if method == "weight":
        return raw[:, 0] > np.median(raw[:n, 0])
    raise ValueError(method)


def score(z, p, target, n, b, b2):
    tr, te = slice(n), slice(n, None)
    results = []
    for s in (tr, te):
        x, y, unit = normalize(p[s], target[s])
        act = means(p, z, n)[z[s].astype(int)]
        h = (act-p[s].mean(axis=0))/np.sqrt(p.shape[1]*unit)
        gross = 1-np.mean(np.sum((x-h)**2, axis=1))
        yhat = means(target, z, n)[z[s].astype(int)]
        fuel = 1-np.mean((target[s]-yhat)**2)/target[s].var()
        old_decode = (target[tr].mean()+target[tr].std()*
                      ((act-p[tr].mean(axis=0))@b)/np.sqrt(p[tr].var(axis=0).sum()))
        old = 1-np.mean((target[s]-old_decode)**2)/target[s].var()
        translated = 1-np.mean((y-h@b)**2)
        fixed = 1-np.mean((y-h@b2)**2)
        bit = z[s].astype(float)
        if bit.std() > 0:
            bit = (bit-bit.mean())/bit.std()
            fresh = np.sum((x.T@bit/len(bit))**2)
            fresh_y = np.mean(y*bit)**2
        else:
            fresh = fresh_y = 0.
        results.extend([gross, fuel, old, translated, fixed, fresh, fresh_y])
    return results


def main(archive=None):
    raw, p, target, n = load(archive)
    design = np.column_stack([np.ones(len(raw)), raw])
    ols = design @ np.linalg.lstsq(design[:n], target[:n], rcond=None)[0]
    print("complete", len(raw), "training", n, "mean & SD of MPG",
          [np.round([y.mean(), y.std()], 5) for y in [target[:n], target[n:]]])
    print("OLS fuel saving", 1-np.mean((target[n:]-ols[n:])**2)/target[n:].var())
    rng = np.random.default_rng(47021)
    for name, cols in MARKETS.items():
        data = p[:, cols]
        print("\n", name)
        x, y, scale = normalize(data[:n], target[:n])
        earlier, _, b = certificate(x, y)
        x2, y2, scale2 = normalize(data[n:], target[n:])
        later, lam, b2 = certificate(x2, y2)
        print("unit", scale, scale2, "old", earlier[0], "later\n", later, "\nlambda", lam[0])
        print("decoder", b[0, 2], b2[0, 2])
        pilot = rng.integers(len(cols), size=(32, 512))
        for count in (None, 64, 512):
            if count is not None and len(cols) == 1:
                continue
            freq = ([np.full(len(cols), 1/len(cols))] if count is None else
                    [np.bincount(seq[:count], minlength=len(cols))/count for seq in pilot])
            for method in (["centroid", "threshold", "weight", "raw"]
                           if count is None else ["centroid", "threshold"]):
                scores = []
                for q in freq:
                    z = labels(raw, data, n, q, method)
                    scores.append(score(z, data, target, n, b[0, 2], b2[0, 2]))
                a = np.array(scores)
                print(count, method, "old", a[:, :2].mean(axis=0),
                      "new", a[:, 7:].mean(axis=0), "sd gain", a[:, 7].std())
                assert np.all(a[:, 7]-PRICE-lam[0, 2]*a[:, 11] <=
                              .1-lam[0, 2]*later[0, 2]+1.e-8)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", help="optional local auto+mpg.zip")
    np.set_printoptions(precision=5, suppress=True)
    main(parser.parse_args().archive)

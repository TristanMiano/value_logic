"""Exploratory direct alternatives in exactly the same 16 public catalogues."""
from pathlib import Path
from boards import cases, features, cli
from pool_cases import old_only
from pool import PRICE, principal
from firm_report import interval
import numpy as np
from scipy.special import xlogy


def binary(centers, p, bill):
    # Cross moment E[X 1_A] for each binary partition. Two posteriors.
    v = p*(1-p)
    gain = (centers*centers).sum(axis=1) / np.where(v > 0, v, 1.)
    ent = (-xlogy(p, p)-xlogy(1-p, 1-p)) / np.log(2)
    gain = np.where(v > 0, gain, 0)
    assert np.min(ent) >= -1e-10
    gross = gain.max()
    price = (gain/np.where(ent > 1e-12, ent, 1.)).max()
    return np.array([gross, price, (gain-bill).max(), (gain-bill*ent).max()])


def run(work, b, data, mat):
    outcomes = old_only(work, b, data)
    N = len(outcomes)
    X = (outcomes-outcomes.mean(0))/np.sqrt(48)
    # old judgments, cell coordinates and all pair/formation facts
    def observable(a):
        return binary((a.T @ X)/N, a.mean(0), PRICE)
    z = principal(X, np.ones(48)/48)
    order = np.argsort(X @ z, kind='stable')
    sorted_sales = (X@z)[order]
    distinct = np.flatnonzero(np.diff(sorted_sales) > 1e-11)
    p = (distinct+1)/N
    threshold = binary(np.cumsum(X[order], axis=0)[distinct]/N, p, PRICE)
    scores = [observable(outcomes), observable(mat[:, :84]), observable(mat[:, 84:]), threshold]
    # Upgrade principal threshold to optimally partitioning the catalogue
    # with two scalar codewords via standard Lloyd restarts.
    from firm import lloyd
    for i in range(10):
        y = lloyd(X, np.random.default_rng([8319, b, i]), bits=1, starts=1,
                  steps=25, fit=slice(None))
        scores.append(observable(y[:, None].astype(float)))
    return np.vstack([scores[:4], np.max(scores[4:], axis=0)])


if __name__ == "__main__":
    work, blocks = cli()
    data = cases(work)
    mat = features(data[0]).astype(float)
    ans = np.array([run(work, b, data, mat) for b in blocks])
    np.savez_compressed(work/'single.npz', scores=ans, ids=blocks)
    for name, x in zip(['old', 'occupancy', 'formations','threshold', 'lloyd'], ans.transpose(1,0,2)):
        print(name, x.mean(0), "max", x.max(0))
        print("net", interval(x[:, 2]))

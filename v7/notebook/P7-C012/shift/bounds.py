"""P7-C012, Codex (GPT-6). Small numerical checks of shift/bounds.md."""
from itertools import combinations
import numpy as np


def span(x):
    return float(np.ptp(x))


def response(k, p):
    return (k.T @ p) / p


def condition(k, p):
    n = len(p)
    t = k.T * p / (k.T @ p)[:, None]
    r = np.eye(n) - t
    pi = np.linalg.solve(r.T + np.ones((n, n)), np.ones(n))
    m = np.linalg.inv(r + pi[None, :])
    pairs = np.abs(m[:, None, :] - m[None, :, :]).sum(axis=-1) / 2
    i, j = np.unravel_index(pairs.argmax(), pairs.shape)
    kappa = float(pairs[i, j])
    assert kappa >= 1 - pi.min() - 1e-9
    extremal = m @ (m[i] > m[j])
    assert abs(span(r @ extremal) - 1) < 1e-8
    assert abs(span(extremal) - kappa) < 1e-8
    return kappa, extremal


def outer(k, lo, hi, bins):
    """Small LPs by vertex enumeration. Use tolerances only for this numerical check."""
    n = len(k)
    active = np.array(list(combinations(range(3*n), n - 1)))
    points = []
    grid = np.linspace(1 / hi.max(), 1 / lo.min(), bins + 1)
    for left, right in zip(grid[:-1], grid[1:]):
        a = np.vstack([np.eye(n), k.T - np.diag(left * lo), np.diag(right * hi) - k.T])
        sys = np.concatenate([a[active], np.ones((len(active), 1, n))], axis=1)
        sys = sys[np.abs(np.linalg.det(sys)) > 1e-10]
        vertices = np.linalg.solve(sys, np.eye(n)[-1])
        valid = vertices[(vertices @ a.T >= -1e-10).all(axis=1)]
        if len(valid):
            points.extend(valid[:, 0])
    return np.array([min(points), max(points)])


def direct_switch(v):
    # K sends to a uniformly chosen different site.
    left, right = 1 / v.max(), 1 / v.min()
    for _ in range(70):
        mid = (left + right) / 2
        p = 1 / (1 + (len(v) - 1) * mid * v)
        if p.sum() > 1:
            left = mid
        else:
            right = mid
    return p


def run():
    for n in range(2, 13):
        p = np.full(n, 1/n)
        cycle = np.roll(np.eye(n), 1, axis=1)
        switch = (1 - np.eye(n)) / (n - 1)
        assert abs(condition(cycle, p)[0] - (n*n // 4)/n) < 1e-10
        assert abs(condition(switch, p)[0] - (n-1)/n) < 1e-10
    print("cycle and uniform-switch coefficients agree for 2 to 12 sites")
    rng = np.random.default_rng(74212)
    count = 0
    for n in range(2, 9):
        for _ in range(40):
            k = rng.random((n, n))
            k[rng.random(k.shape) < .4] = 0
            k += np.roll(np.eye(n), 1, axis=1)
            k /= k.sum(axis=1, keepdims=True)
            p = rng.dirichlet(np.ones(n) * 2)
            cond, h = condition(k, p)
            for u in (h, rng.normal(size=n)):
                p2 = p * np.exp(.001 * u / span(u))
                p2 /= p2.sum()
                delta = span(np.log(response(k, p) / response(k, p2)))
                assert -np.expm1(-.001) <= cond * np.expm1(delta) + 1e-10
                count += 1
    print(count, "finite perturbations satisfy reverse-chain bound")
    a = np.array([[.5, .5], [0, 1]])
    cond, _ = condition(a, np.array([.5, .5]))
    assert abs(cond - 3) < 1e-12
    exact = -np.log(.99)
    bound = -np.log1p(-cond / 299)
    assert bound >= exact
    print(f"triangular example: exact log radius {exact:.8f}, certificate {bound:.8f}")
    k = (1 - np.eye(3)) / 2
    v = np.array([4., 7/3, 1.])
    lo, hi = v * [.99, .99, 1], v * [1.01, 1.01, 1]
    targets = np.array([direct_switch(np.array([hi[0], lo[1], 1]))[0],
                        direct_switch(np.array([lo[0], hi[1], 1]))[0]])
    previous = np.array([0., 1.])
    for bins in (16, 128, 1024):
        edge = outer(k, lo, hi, bins)
        assert previous[0] <= edge[0] + 1e-10 and previous[1] >= edge[1] - 1e-10
        assert edge[0] <= targets[0] + 1e-10 and edge[1] >= targets[1] - 1e-10
        print(f"{bins} bins, outer range for p1", edge)
        previous = edge
    print("direct inversion at opposite corners", targets)


if __name__ == "__main__":
    run()

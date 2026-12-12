"""Paid purchases and the cost of a missing comparison. See network_plan.md.

P5-C001, Codex (GPT-6.3 Astra). No external data.
"""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

from collections import deque
from itertools import combinations, product

import numpy as np
from scipy.linalg import hadamard

K, R, COUNT, FEE = 4, 2, 256, .4
U = hadamard(K)[:, 1:3] / 2
CENTER = np.eye(K) - np.ones((K, K)) / K


def rotation(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])


def sectors(n):
    x = np.stack([.22 * U @ rotation(.37*i) for i in range(n)])
    # Verify the individual skill bound and match expectation over all worker types.
    means = 2*x @ np.array(list(product([-1, 1], repeat=R))).T
    assert np.max(abs(means)) <= .5
    for i, j in product(range(n), repeat=2):
        assert np.allclose(means[i] @ means[j].T/K, K*x[i] @ x[j].T)
        assert np.max(abs(K*x[i] @ x[j].T)) < .5-FEE
    return x


def networks():
    yield "self", [(0, 0)], [1.]
    for n in [3, 4, 5]:
        ring = [(i, (i+1) % n) for i in range(n)]
        yield f"ring{n}", ring, [1/n]*n
        if n == 3:
            yield "thin3", ring, [.495, .01, .495]
    yield "full5", list(combinations(range(5), 2)), [.1]*10


def lifted(edges, probs):
    n = max(max(p) for p in edges) + 1
    W = np.zeros((2*n, 2*n))
    for (i, j), p in zip(edges, probs):
        W[i, j+n] += p/2
        W[j, i+n] += p/2
    W += W.T.copy()
    assert np.isclose(W.sum(), 2)
    return W


def route(W, s, t):
    queue = deque([[s]])
    seen = {s}
    while queue:
        path = queue.popleft()
        if path[-1] == t:
            return path
        for k in np.flatnonzero(W[path[-1]] > 1e-10):
            if k not in seen:
                queue.append(path + [int(k)])
                seen.add(k)
    return None


def flows(W, s, t):
    n = len(W)//2
    if route(W, s, t+n) is None:
        return np.inf, [], None
    b = np.eye(2*n)[s] - np.eye(2*n)[t+n]
    lap = np.diag(W.sum(0)) - W
    voltage = np.linalg.pinv(lap, hermitian=True) @ b
    curr = W * np.maximum(0., voltage[:, None] - voltage[None, :])
    resistance = b @ voltage
    assert np.allclose(lap @ voltage, b)
    assert np.isclose(np.sum(curr[W > 0]**2/W[W > 0]), resistance)
    decomp = []
    while (path := route(curr, s, t+n)) is not None:
        links = list(zip(path, path[1:]))
        coeff = min(curr[p] for p in links)
        for p in links:
            curr[p] -= coeff
        decomp.append((coeff, [i % n for i in path]))
    assert np.max(curr) < 1e-9 and np.isclose(sum(p for p, _ in decomp), 1)
    return resistance, decomp, voltage


def blocks(x, edges):
    out = {}
    for i, j in edges:
        out[i, j] = x[i] @ x[j].T
        out[j, i] = out[i, j].T
    return out


def solve(out, decomp, cutoff=.02):
    """Use edge transpose when traversing the other copy. Work in batches."""
    estimate, rejected = 0., False
    for alpha, path in decomp:
        piece = np.eye(K)
        for k, (i, j) in enumerate(zip(path, path[1:])):
            if k % 2:
                u, sv, vh = np.linalg.svd(out[j, i], full_matrices=False)
                rejected = rejected | (sv[..., R-1] < cutoff) | (sv[..., R] >= cutoff)
                nonzero = np.maximum(sv[..., :R], cutoff)
                term = (vh[..., :R, :].swapaxes(-2, -1) / nonzero[..., None, :])
                piece = piece @ term @ u[..., :, :R].swapaxes(-2, -1)
            else:
                piece = piece @ out[i, j]
        estimate += alpha * piece
    return np.where(np.asarray(rejected)[..., None, None], 0., estimate), rejected


def check_graph(name, edges, p):
    W = lifted(edges, p)
    n = len(W)//2
    x = sectors(n)
    out = blocks(x, edges)
    if name == "ring4":
        # Same observable grades and cash settlements, different within-sector target.
        y = x * np.array([1.1, 1/1.1, 1.1, 1/1.1])[:, None, None]
        assert max(abs((out[a] - blocks(y, edges)[a])).max() for a in out) < 1e-12
        assert np.linalg.norm(x[0] @ x[0].T - y[0] @ y[0].T) > .01
    modes = set()
    for s, t in product(range(n), repeat=2):
        resistance, paths, volts = flows(W, s, t)
        if not paths:
            assert name == "ring4" and (s + t) % 2 == 0
            continue
        estimate, rejected = solve(out, paths)
        assert not rejected and np.allclose(estimate, x[s] @ x[t].T)
        # Scaling and rotation alternatives from Theorem 41.
        v = (volts - volts[t+n])/resistance
        a, b = (v[:n] - v[n:])/2, (v[:n]+v[n:])/2
        delta, c = .1, .125
        base = np.stack([c * U]*n)
        if a[s] + a[t] >= .5-1e-12:
            modes.add("scale")
            shifted = np.exp(delta*a)[:, None, None]*base
        else:
            modes.add("rotate")
            shifted = np.stack([base[j] @ rotation(delta*b[j]) for j in range(n)])
        err = lambda i, j: np.linalg.norm(shifted[i] @ shifted[j].T - base[i] @ base[j].T)
        loss = sum(f*err(i, j)**2 for (i, j), f in zip(edges, p))
        assert err(s, t) > .5*c*c*delta
        assert loss * resistance <= 4*c**4*delta**2
    res, paths, _ = flows(W, 0, 0)
    print(name, "R", round(res, 6), "paths", len(paths), sorted(modes))
    if name in ("ring3", "ring5", "thin3"):
        assert np.isclose(res, sum(1./f for f in p))
    return W, x, res, paths


def sample(rng, x, edges, probs, T):
    """Generate T joint observations by conditional binomial splitting."""
    masses = np.repeat(probs, K*K)/(K*K)
    counts = rng.multinomial(T, masses, size=COUNT).reshape(COUNT, len(edges), K, K)
    assert np.all(counts.sum((1, 2, 3)) == T)
    paid, raw = {}, {}
    for k, ((i, j), p) in enumerate(zip(edges, probs)):
        n = counts[:, k]
        sigma = (-1)**k
        true = K*x[i] @ x[j].T
        # Plus counts are sigma H Y = +1.
        plus = rng.binomial(n, (1+sigma*true)/2)
        a, b = rng.binomial(plus, FEE), rng.binomial(n-plus, FEE)
        # If sigma H Y = +1, the only nonzero change pays -2.
        total = 2*(rng.binomial(b, .75) - rng.binomial(a, .25))
        for dct, vals in [(paid, -sigma*total/FEE), (raw, sigma*(2*plus-n))]:
            val = (K/(p*T)) * (CENTER @ vals @ CENTER)
            if i == j:
                val = (val + val.swapaxes(-2, -1))/2
            dct[i, j], dct[j, i] = val, val.swapaxes(-2, -1)
    return paid, raw


def evaluate(out, paths, target, cutoff=.02):
    estimate, bad = solve(out, paths, cutoff)
    estimate = (estimate + estimate.swapaxes(-2, -1))/2
    estimate /= np.maximum(1., 4*np.linalg.norm(estimate, axis=(-2, -1), keepdims=True))
    mse = np.sum((estimate-target)**2, axis=(-2, -1))
    # At future use clip to feasible transfer scores, then apply Theorem 27.
    f = np.clip(K*estimate, -.25, .25)/K
    regret = 500*np.sum((f-target)**2, axis=(-2, -1))
    return mse, regret, np.mean(bad)


def main():
    rng = np.random.Generator(np.random.PCG64(41147))
    print("T mse*volume/R (paid,raw) loss/1000 (paid,raw,one)"
          " paired SE (paid-raw,paid-one), rejected (paid,raw)")
    for name, edges, probs in networks():
        W, x, res, paths = check_graph(name, edges, probs)
        if not paths:
            continue
        target = x[0] @ x[0].T
        n = len(W)//2
        one = [(1., [j % n for j in route(W, 0, n)])]
        for T in (10_000, 100_000, 10**6, 10**7, 10**8):
            paid, raw = sample(rng, x, edges, probs, T)
            a, u, cut = evaluate(paid, paths, target)
            b, v, cut_raw = evaluate(raw, paths, target)
            _, z, _ = evaluate(paid, one, target)
            se = lambda val: val.std(ddof=1)/np.sqrt(COUNT)
            print(T, *(f"{val:.6f}" for val in (
                T*a.mean()/res, T*b.mean()/res, u.mean(), v.mean(), z.mean(),
                se(u-v), se(u-z), cut, cut_raw)))
    print("Ignoring all transfer", 500*np.sum(target**2))


if __name__ == "__main__":
    main()

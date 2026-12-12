"""Checks of price projection, attainable size profiles and a proposed bit.
P5-C001, Codex (GPT-6.3 Astra). Run python split_market.py.
"""
from itertools import product

import numpy as np
from scipy.linalg import helmert


def block(widths):
    return [np.arange(sum(widths[:i]), sum(widths[:i+1])) for i in range(len(widths))]


def project(parts):
    P = np.zeros((sum(map(len, parts)),) * 2)
    for section in parts:
        if len(section):
            P[np.ix_(section, section)] = 1/len(section)
    return P


def refine(parts, z):
    return [g[z[g] == t] for g in parts for t in (-1, 1) if np.any(z[g] == t)]


def loss(K, P):
    return .5 * np.mean((K - P @ K @ P) ** 2)


def pay(K, Q, P):
    values = Q + np.array([-1., 1.])[:, None, None] * K
    prices = P @ values @ P
    return np.mean(prices * (values - prices/2))


def verify(profile):
    groups = block(profile)
    n, d = sum(profile), max(profile) - 1
    X = np.zeros((n, d))
    for g in groups:
        if len(g) > 1:
            X[g, :len(g)-1] = helmert(len(g)).T
    K = X @ X.T / (4*d)
    Q = np.full((n,n), .5)
    P = project(groups)
    initial = pay(K, Q, P)
    initial_loss = loss(K, P)
    assert abs(pay(K, Q, np.eye(n)) - initial - initial_loss) < 1e-14
    best, total = 0., 0
    for g in groups:
        for end in product((-1,1), repeat=len(g)-1):
            take = np.array((1,)+end) > 0
            if take.all():
                continue
            u = np.zeros(n)
            u[g] = take - take.mean()
            u /= np.linalg.norm(u)
            z = np.ones(n)
            z[g[take]] = -1
            nxt = project(refine(groups, z))
            assert np.allclose(nxt, P + np.outer(u, u), atol=1e-12)
            calc = np.linalg.norm(P @ K @ u)**2 + .5 * (u.T @ K @ u)**2
            actual = pay(K, Q, nxt) - initial
            assert abs(calc / n**2 - actual) < 1e-14
            best = max(best, actual)
            total += 1
    W = sum(min(a-1,b-1) for a in profile for b in profile)
    assert abs(initial_loss/best - W) < 1e-7
    print(profile, "splits", total, "ratio", W)


def test_bit(seed=719):
    rng = np.random.Generator(np.random.PCG64(seed))
    n = 7
    signatures = np.array(list(product((-1.,1.), repeat=n)))
    # Uniform mixture of three skill vectors. Integrate exactly over released signs.
    # With a common withheld grade the signs have means theta_i*Y/2. A global
    # reversal does not change the partition, so take Y=1 here.
    ratios = []
    for _ in range(16):
        X = rng.uniform(-.5, .5, size=(n,3))
        K = X @ X.T / 3
        partition = block([3, 4])
        P = project(partition)
        old = loss(K, P)
        prob = ((1+signatures[:, :, None]*X[None, :, :]/2)/2).prod(1).mean(1)
        assert np.isclose(prob.sum(), 1.)
        second = signatures.T @ (prob[:,None] * signatures)
        assert np.allclose(second - np.diag(np.diag(second)), (K - np.diag(np.diag(K))) / 4)
        new = np.array([loss(K, project(refine(partition, z))) for z in signatures])
        ratios.append((old - prob @ new)/old**2)
    assert min(ratios) >= 1/32
    print("exhaustive tags, minimum gain over squared loss in 16 checks", round(min(ratios), 5))


if __name__ == "__main__":
    for widths in [[2], [5], [2, 2, 2], [3, 4, 4], [1, 2, 4, 8], [6, 6, 6, 6], [2, 2, 9]]:
        verify(widths)
    test_bit()

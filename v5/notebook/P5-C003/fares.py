"""Small, seeded readout checks. No use of landings except explicit direct baseline."""
from itertools import combinations
from math import comb, pi, sqrt
import numpy as np


def constants():
    m, d, ell, p = 128, 15, 84, .15
    bound = comb(m, d) * 2**(d-1) * sum(
        comb(m-d, j) * p**j * (1-p)**(m-d-j)
        for j in range(ell-d, m-d+1)
    )
    gap = .5*p/(1.5*sqrt(32)*pi)
    print("T116 failure upper, gap lower", bound, gap)
    assert bound < .000014 and gap > .0028


def panel(rng, m, n):
    # Two different stochastic onward choices per port.
    ports = np.eye(n)
    p = np.stack([.75*np.roll(ports, j, axis=0)+.25*ports for j in (-1, 2)], axis=1)
    # Inverse CDF, density in Theorem 116.
    unif = rng.random((m, n, 2))
    lo, hi = -np.ones_like(unif), np.ones_like(unif)
    for _ in range(56):
        u = .5*(lo+hi)
        above = .5*(1+u+np.sin(pi*u)/pi) > unif
        hi, lo = np.where(above, u, hi), np.where(above, lo, u)
    reward = .5+.5*u
    v = np.zeros((m, n))
    for _ in range(60):
        q = .5*reward + .5*(v @ p.reshape(-1, n).T).reshape(reward.shape)
        gap = np.abs(q.max(axis=2)-v).max()
        v = q.max(axis=2)
    assert gap < 1e-14
    # Independent check by solving the optimal policies.
    for r, w, a in zip(reward, v, q.argmax(axis=2)):
        ix = np.arange(n), a
        sol = np.linalg.solve(np.eye(n)-.5*p[ix], .5*r[ix])
        assert np.max(np.abs(w-sol)) < 1e-13
    return v


def damage(rng):
    n, m, k = 4, 9, 3
    v = panel(rng, m, n)
    x = np.array([0, .3, .1, .6])
    bad = np.array([.7, 0, .3, 0])
    cnt, err = 0, 0.
    # Any 3 clean rows suffice. Attack all 84 locations, targeting a false law.
    for ix in combinations(range(m), k):
        ref, info = v.copy(), v@x
        ref[list(ix)] = rng.random((k, n))
        info[list(ix)] = ref[list(ix)] @ bad
        found = False
        for basis in combinations(range(m), n-1):
            rows = list(basis)
            y = np.linalg.solve(np.vstack((ref[rows], np.ones(n))), np.r_[info[rows], 1])
            if np.count_nonzero(np.abs(ref@y-info) < 1e-10) >= m-k:
                err = max(err, np.linalg.norm(y-x, 1))
                cnt += 1
                found = True
        assert found
    print("damage locations, exhaustive acceptable basis count, max L1", comb(m,k), cnt, err)
    assert err < 1e-8


def project(x):
    u = np.sort(x)[:, ::-1]
    offsets = (np.cumsum(u, 1)-1)/np.arange(1, x.shape[1]+1)
    return np.maximum(0, x-offsets.max(axis=1, keepdims=True))


def trial(rng):
    n, m = 16, 128
    v = panel(rng, m, n)
    x = rng.dirichlet(np.ones(n), 512)
    uniform = np.ones(n)/n
    h = np.linalg.qr(np.eye(n)[:, :-1]-np.eye(n)[:, [-1]])[0]
    sv = np.linalg.svd(v@h, compute_uv=False)/np.sqrt(m)
    print("panel certified sensitivity a >=", sv.min())
    # Unconstrained least squares on contrasts followed by Euclidean projection.
    # Not generally the price-space constrained least squares of the proof.
    read = h @ np.linalg.pinv(v@h)
    price = x @ v.T

    def tv(y):
        return np.abs(x-y).sum(axis=1).mean()/2

    def score(z):
        return tv(project(uniform + (z-uniform@v.T) @ read.T))

    assert score(price) < 1e-12
    print("uniform", tv(x*0+uniform))
    print("per buyer | bisection | logged midpoint | hidden | direct")
    for k in [1, 4, 8, 16, 64, 256, 1024, 4096]:
        lo, hi = np.zeros_like(price), np.ones_like(price)
        for _ in range(min(k, 52)):
            b = .5*(lo+hi)
            buy = (price >= b)
            lo, hi = np.where(buy, b, lo), np.where(buy, hi, b)
        # Sufficient statistics for k iid uniform fees per buyer.
        count = rng.binomial(k, price)
        high_buy = price * rng.random(price.shape)**(1/np.maximum(1, count)) * (count>0)
        low_reject = 1 - (1-price) * rng.random(price.shape)**(1/np.maximum(1, k-count)) * (count<k)
        direct = rng.multinomial(m*k, x)/(m*k)
        print(k, *(f"{s:.6f}" for s in (score(.5*(lo+hi)), score(.5*(high_buy+low_reject)),
                                       score(count/k), tv(direct))))


if __name__ == "__main__":
    constants()
    rng = np.random.default_rng(170301)
    damage(rng)
    trial(rng)

"""Checks for the adaptive and preset follow-ups of one.md. Run python follow.py."""
from itertools import product, combinations
import numpy as np
from one import OFFERS


def questions(t):
    offers, orders = OFFERS[4]
    idx = {a: i for i, a in enumerate(offers)}
    pair = np.zeros((len(t), 4, 4))
    for k, (a, b) in enumerate(offers[:6]):
        pair[:, a, b] = pair[:, b, a] = t[:, k]
    who = np.arange(len(t))
    start = np.array(offers[:6])[t[:, :6].argmax(1), 0]
    r = pair[who, start]
    r[who, start] = -np.inf
    rank = np.argsort(r, axis=1, kind='stable')
    trip = np.zeros((4, 4, 4), dtype=int)
    for a, b, c in product(range(4), repeat=3):
        if len({a, b, c}) == 3:
            trip[a, b, c] = idx[tuple(sorted((a, b, c)))]
    def test(a, b, c):
        return pair[who, a, b]+pair[who, b, c]-np.minimum(pair[who, a, c], t[who, trip[a, b, c]])
    cheap = t[:, :6].min(1)
    adaptive = np.minimum(cheap, np.maximum(test(*rank[:, :3].T), test(*rank[:, 1:].T)))
    bound = t[:, orders]
    x = bound[..., 0]+bound[..., 1]
    fixed = []
    for k in range(6, 10):
        outer = bound[..., 2]
        rhs = np.where(orders[..., 3] == k, outer, np.minimum(outer, bound[..., 3]))
        fixed.append(np.minimum(cheap, (x-rhs).max(-1).min(-1)))
    return np.stack([adaptive, *fixed], 1)


def bills(pay):
    return np.stack([pay[:, :, a].max(2).sum(1)-pay[:, :, a].sum(1).max(1)
                     for a in OFFERS[4][0]], 1)


if __name__ == '__main__':
    data = np.array(list(product(range(3), repeat=8))).reshape(-1, 2, 4)
    t = bills(data)-0.25
    assert (questions(t) == -0.25).all()
    u = np.array(list(product(range(1, 4), repeat=6))).reshape(-1, 2, 3)
    p = np.concatenate([np.zeros_like(u[:, :, :1]), u.cumsum(2)], axis=2)
    p[:, 1] *= -1
    exact = bills(p)+1.5
    assert (questions(exact) == 1.5).all()
    # Exact and noisy end-point reversals, ties and almost free pairs.
    for eps in (0.25, 0.5, 1, 3):
        rng = np.random.default_rng(3414)
        for x, base in ((t, -0.25), (exact, 1.5)):
            trial = questions(x+eps*rng.choice([-1, 1], size=x.shape))
            assert np.max(np.abs(trial-base)) <= 3*eps
    a = [[0, 2, 6, 8], [0, -3, -4, -7]]
    b = [[0, 3, 5, 8], [0, -3, -5, -8]]
    x, y, z = bills(np.array([a, b, np.array(a)[:, ::-1]]))+np.array([1, 0, 1])[:, None]
    for i, j in combinations(range(4), 2):
        assert x[:6].tolist() == y[:6].tolist() == z[:6].tolist()
        assert (x[i+6] == y[i+6]) or (z[i+6] == y[i+6])
    assert np.array_equal(x[:8], y[:8])
    print('Passed', len(data), 'small arrays and', len(p), 'reversal arrays.')

"""P7-C008. Independent finite checks for substitution.md, coordinates.md."""
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from evidence import table


def solve(cost, eq=None, le=None, bounds=(0, None), unbounded=False):
    args = {}
    for name, data in [('eq', eq), ('ub', le)]:
        if data is not None:
            args['A_' + name], args['b_' + name] = data
    res = linprog(cost, method='highs', bounds=bounds, **args,
                  options={'primal_feasibility_tolerance': 1e-9,
                           'dual_feasibility_tolerance': 1e-9})
    if unbounded and res.status == 3:
        return None
    if not res.success:
        raise RuntimeError(res.message)
    return res


def penalty(k, v, bound=None):
    """Find lotteries maximizing the excess price with bounded or free services."""
    n, m = k.shape
    x = np.eye(2).repeat(n, axis=1)
    y = np.r_[k, -k].T
    c = np.r_[-v, v]
    if bound is None:
        res = solve(c, (np.r_[x, y], np.r_[1., 1., np.zeros(m)]))
    else:
        res = solve(np.r_[c, np.full(m, bound)], (np.c_[x, np.zeros((2, m))], np.ones(2)),
                    (np.c_[np.r_[y, -y], -np.tile(np.eye(m), (2, 1))], np.zeros(2 * m)))
    return -res.fun, res.x[:2 * n].reshape(2, n)


def sign(k, d, target=None):
    """Return rho or eta, and the two lotteries."""
    n, m = k.shape
    z = np.r_[k, -k].T
    a = np.r_[d, -d].T
    x = np.r_[np.eye(2).repeat(n, axis=1), z]
    b = np.r_[1., 1., np.zeros(m)]
    if target is None:
        res = solve(-a.sum(0), (x, b), (-a, np.zeros(m)))
    else:
        res = solve(np.r_[np.zeros(2 * n), -1.],
                    (np.c_[np.r_[x, a], np.r_[np.zeros(m + 2), -target]],
                     np.r_[b, np.zeros(m)]))
    return -res.fun, res.x[:2 * n].reshape(2, n)


def uniform(k, v, bound=None):
    n, m = k.shape
    h = np.c_[k, np.ones(n)]
    box = (None, None) if bound is None else (-bound, bound)
    return solve(np.r_[np.zeros(m + 1), 1.],
                 le=(np.c_[np.r_[h, -h], -np.ones(2 * n)], np.r_[v, -v]),
                 bounds=[box] * m + [(None, None), (0, None)]).fun


def challenge(k, d, v, c):
    n, m = k.shape
    out = {}
    for b in [None, .7]:
        gap, (p, q) = penalty(k, v, b)
        miss = np.linalg.norm((p - q) @ k, 1)
        assert b is not None or miss < 1e-7
        assert abs(gap - (p - q) @ v + (b or 0.) * miss) < 1e-7
        assert abs(gap - 2 * uniform(k, v, b)) < 1e-7
        out['unrestricted' if b is None else 'bounded'] = max(0, gap)
    rho, (p, q) = sign(k, d)
    assert np.min((p - q) @ d) > -1e-7 and abs((p - q) @ d.sum(1) - rho) < 1e-7
    assert np.max(abs((p - q) @ k)) < 1e-7
    # Direct rival LP. Rescale any hidden h>0 so sum h = 1.
    eq = np.r_[np.c_[k, -d, np.zeros(n)],
               np.r_[np.zeros(m), np.ones(m), 0.][None]]
    # A normalized null direction might not exist.
    res = None
    if np.linalg.matrix_rank(eq) > np.linalg.matrix_rank(eq[:-1]):
        res = solve(np.r_[np.zeros(m * 2), -1], (eq, np.r_[np.zeros(n), 1.]),
                    (np.c_[np.zeros((m, m)), -np.eye(m), np.ones(m)], np.zeros(m)),
                    bounds=(None, None))
    assert (res is not None and res.fun < -1e-7) == (rho < 1e-7)
    a = np.c_[k, d]
    eta, (p, q) = sign(k, d, c)
    t = np.r_[np.zeros(m), c]
    assert abs((p - q) @ a - eta * t).max() < 1e-7
    u = solve(-t, le=(np.r_[a, -a], np.ones(2 * n)), bounds=(None, None), unbounded=True)
    assert (u is None) == (eta < 1e-7)
    if u is not None:
        assert abs(eta * u.fun + 2) < 1e-6
    out.update(rho=max(0, rho), eta=max(0, eta))
    return out


def cancellation():
    # One task. A general expected utility ranks by success chance, reverse or constant.
    probs = np.array([0., .2, .5, 1.])
    k = np.c_[1 - probs, probs]
    for v in map(np.array, product(range(4), repeat=4)):
        a, b = np.nonzero(v[:, None] > v)
        if not len(a):
            continue
        strict = k[a] - k[b]
        a, b = np.nonzero(v[:, None] == v)
        ties = k[a] - k[b]
        u, s, _ = np.linalg.svd(ties.T, full_matrices=True)
        h = strict @ u[:, sum(s > 1.e-8):]
        j = len(h)
        res = linprog(np.zeros(j), A_eq=np.r_[h.T, np.ones((1, j))],
                      b_eq=np.r_[np.zeros(h.shape[1]), 1.])
        assert res.status in [0, 2]
        assert (res.status == 2) == (all(np.diff(v) > 0) or all(np.diff(v) < 0))


def rankings():
    for size in range(1, 9):
        n = connected = total = unique = diam = 0
        for sub in range(1, 256):
            if sub.bit_count() != size:
                continue
            n += 1
            states = [x for x in range(8) if sub >> x & 1]
            diff = np.bitwise_xor.outer(states, states)
            edges = np.isin(diff, [1, 2, 4])
            slices = [(diff & x) == 0 for x in range(8)]
            ok = True
            for mask in slices:
                dist = np.where(edges & mask, 1, 999)
                np.fill_diagonal(dist, 0)
                for p in range(size):
                    dist = np.minimum(dist, dist[:, [p]] + dist[[p], :])
                length = np.max(dist[mask])
                if length >= 999:
                    ok = False
                else:
                    # Score equal to distance from the diameter endpoint in its slice.
                    i, j = np.argwhere(mask & (dist == length))[0]
                    v = np.where(mask[i], dist[i], 0)
                    assert (abs(np.subtract.outer(v, v))[edges & mask] <= 1).all()
                    assert abs(v[j] - v[i]) == length
                    diam = max(diam, length)
            connected += ok
            allunique = True
            for z in range(1 << size):
                v = np.array([(z >> x) & 1 for x in range(size)])
                changed = v[:, None] != v
                required = np.bitwise_or.reduce(diff[edges & changed], initial=0)
                sufficient = {x for x, mask in enumerate(slices) if not np.any(mask & changed)}
                mins = {x for x in sufficient if not any(y & x == y for y in sufficient - {x})}
                assert required == np.bitwise_and.reduce(list(mins))
                assert (len(mins) == 1) == (required in sufficient)
                unique += len(mins) == 1
                allunique &= len(mins) == 1
                total += 1
            assert allunique == ok
        yield dict(states=size, sets=n, every_slice_connected=connected,
                   binary_tests=total, unique=unique, max_connected_diameter=diam)


def main(out):
    cancellation()
    table(out, 'substitute_rankings', list(rankings()))
    s = np.array([[1., 0.], [.6, .4], [0., 1.]])
    t = np.full((2, 2), .5)
    rows = []
    for name, k, d, v, c in [
        ('retained', s, s * [[0], [1], [0]], [0., .7, 1.], [.6, .4]),
        ('day', t, .5 * np.eye(2), [1.5, .5], [.5, .5]),
        ('day_difference', t, .5 * np.eye(2), [1.5, .5], [1, -1]),
        ('tiny', t, .05 * np.c_[np.ones(2), [1., 0]], [1., 0.], [0., 1.]),
        ('full', np.tile(np.eye(2), (2, 1)), np.r_[np.eye(2), np.zeros((2, 2))],
         [3., 1., 0., 0.], [.5, .5])
    ]:
        rows.append(dict(case=name, **challenge(k, d, np.asarray(v), np.asarray(c))))
    table(out, 'substitute_plans', rows)
    rng = np.random.default_rng(9137)
    for n, m, j in product(range(2, 10), range(2, 5), range(6)):
        k = rng.integers(1, 10, (n, m)).astype(float)
        k /= k.sum(1, keepdims=True)
        d = k * rng.integers(0, 2, (n, 1 if j < 3 else m))
        challenge(k, d, rng.normal(size=n), np.ones(m) / m)
    print('All finite domain and LP checks passed.')


if __name__ == '__main__':
    main(Path(sys.argv[1]))

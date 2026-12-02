"""Exact uniform-area checks for the W1 exemplar / W2 limit comparison."""

from fractions import Fraction as F
from itertools import combinations

import numpy as np


# The first two coordinates of the demand simplex suffice.
SIMPLEX = [(F(0), F(0)), (F(1), F(0)), (F(0), F(1))]
SCHOOLS = [(1, 0, 0), (0, 1, 0), (0, 0, 1),
           (F(1, 2), F(1, 2), 0), (F(1, 3),) * 3]


def clip(points, margin):
    """Intersect an ordered convex polygon with the affine inequality margin >= 0."""
    result = []
    for a, b in zip(points, points[1:] + points[:1]):
        ma, mb = margin(a), margin(b)
        if ma >= 0:
            result.append(a)
        if (ma < 0 < mb) or (mb < 0 < ma):
            t = ma / (ma - mb)
            result.append(tuple(x + t * (y - x) for x, y in zip(a, b)))
    return result


def return_at(v, point):
    x, y = point
    return v[0] * x + v[1] * y + v[2] * (1 - x - y)


def area_share(schools, i, tol):
    points = SIMPLEX
    for rival in schools:
        points = clip(points, lambda z: tol + return_at(schools[i], z) - return_at(rival, z))
    twice_area = sum(x * v - y * u for (x, y), (u, v)
                     in zip(points, points[1:] + points[:1]))
    assert 0 <= twice_area <= 1
    return twice_area


def shrinking_dates():
    rng = np.random.default_rng(20261202)
    scores = np.asarray(SCHOOLS, dtype=float)
    n = 100_000
    weights = rng.dirichlet(np.ones(3), n)
    values = weights @ scores.T
    gap = values.max(axis=1)[:, None] - values
    dates = np.arange(1, n + 1)
    for power in (.5, 1., 1.5):
        eps = dates**(-power)
        admissible = gap <= eps[:, None]
        print("precision t^-", power, "last half edge/center",
              admissible[n // 2:, 3:].sum(axis=0).tolist(),
              "expected", np.round([np.sum(4 * eps[n//2:] * (1 + 2 * eps[n//2:]) / 3),
                                    np.sum(9 * eps[n//2:]**2)], 4).tolist())
    assert not np.any(gap[:, 3:] == 0)


def common_fact():
    """Three accurate services can jointly screen a contrary school."""
    # T is the actual side of a public physical threshold. A pupil on the wrong
    # side gives up 1/32 on the common tariff relative to a calibrated pupil.
    p, q = F(1, 2), F(3, 4)
    public_loss = (p - q)**2 / 2
    correct = [tuple(F(int(i == j)) for j in range(3)) for i in range(3)]
    for work in (F(1, 4), F(1, 3), F(3, 8)):
        wrong = (work - public_loss,) * 3
        margin = F(1, 3) - wrong[0]
        actual = min(max(return_at(v, z) for v in correct) - return_at(wrong, z)
                     for z in SIMPLEX + [(F(1, 3), F(1, 3))])
        assert actual == margin
        print("balanced rival", work, "uniform accuracy margin", margin)


def main():
    for denom in range(6, 107):
        e = F(1, denom)
        assert area_share(SCHOOLS, 3, e) == 4 * e * (1 + 2 * e) / 3
        assert area_share(SCHOOLS, 4, e) == 9 * e**2
    for i, j in combinations(range(3), 2):
        assert area_share(SCHOOLS, i, F(0)) == area_share(SCHOOLS, j, F(0)) == F(1, 3)
    print("exact polygon areas on 101 positive tolerances and all strict-winner cells")
    common_fact()
    shrinking_dates()


if __name__ == "__main__":
    main()

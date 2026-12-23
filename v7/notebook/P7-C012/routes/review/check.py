"""P7-C012, Codex (GPT-6). Independent rational cap optimization, no data files."""

from fractions import Fraction as Q
from math import sqrt

ZERO, ONE = Q(0), Q(1)
THIRD, HALF = Q(1, 3), Q(1, 2)


def average(law, f):
    return sum(prob * f(q) for q, prob in law)


def prices(law, cap, optimize):
    p = average(law, lambda q: q)
    assert sum(prob for _, prob in law) == 1 and all(
        0 <= q <= 1 and prob > 0 for q, prob in law
    )
    return average(law, lambda q: optimize(q, cap)) - optimize(p, cap)


def area(x):
    """Trapezoids under the three linear pieces of r, in units w=1."""
    z = min(x, THIRD)
    area1 = z * z
    z = min(max(THIRD, x), HALF)
    area2 = (z - THIRD) * (2 * THIRD + (3 - 5 * z) / 2) / 2
    z = max(HALF, x)
    return area1 + area2 + (z - HALF) * (Q(1, 4) + (3 * z - 1) / 2) / 2


def optimize(q, d):
    # The middle piece is convex. Enumerate all endpoints and other stationary points.
    xs = ZERO, d, THIRD, HALF, q / 2, (2 * q + 1) / 3
    return max(q * x - area(x) for x in xs if x <= d)


def binary(q, d):
    return max(ZERO, q * d - area(d))


def price(law, d):
    return prices(law, d, optimize)


def slope(law, d, change):
    return (price(law, d + change) - price(law, d)) / change


def right(law, d):
    # Richardson extrapolation cancels local quadratic terms, if branches persist.
    estimates = []
    for h in (Q(1, 10**7), Q(1, 10**8)):
        estimates.append(2 * slope(law, d, h) - slope(law, d, 2 * h))
    assert estimates[0] == estimates[1]
    return estimates[0]


def first_slope(law, c, step):
    t = c / 2 if c <= 2 * THIRD else (2 * c + 1) / 3
    return slope(law, t, -step)


def recover(law):
    step = Q(1, 10**5)
    cuts = [Q(j, 100) for j in range(1, 100)] + [2 * THIRD]
    jhat = {c: first_slope(law, c, step) for c in cuts}
    err = max(abs(jhat[c] - prices(law, c, lambda q, t: max(q - t, ZERO))) for c in cuts)
    assert err <= 2 * step
    p = max(jhat, key=jhat.get)
    assert p == Q(3, 5)

    def call(c):
        return jhat[c] + max(p - c, ZERO)

    survival = [(call(Q(i, 100)) - call(Q(i + 1, 100))) * 100 for i in [20, 50, 90]]
    assert survival == [ONE, HALF, ZERO]
    # Also compare with prices optimized directly over the two endpoints.
    for k in range(1, 101):
        d = Q(k, 100)
        forecast = d * first_slope(law, area(d) / d, step)
        assert abs(forecast - prices(law, d, binary)) <= 2 * step * d
    print(f"first hits {len(cuts)}, max error {float(err):.8g}, prior {p}, "
          f"survival {' '.join(map(str, survival))}, whole quotes 100")


def two_points(p, low, high=ONE):
    mass = (high - p) / (high - low)
    return [(low, mass), (high, 1 - mass)]


def fixed_prior(law):
    # Half cap, posterior at the two-way tie. Check actual payoff through the cap.
    assert area(HALF) == Q(3, 16)
    assert optimize(HALF, HALF) == Q(1, 16) == HALF**2 - area(HALF)
    assert right(law, HALF) == Q(-3, 40)
    assert right(law, HALF / 2) == Q(1, 20)
    p = Q(3, 5)
    limit = Q(-1, 5)
    observed = [right(two_points(p, HALF - Q(1, k)), HALF) for k in (10, 100, 1000, 10000)]
    assert all(y < x for x, y in zip(observed, observed[1:]))
    assert limit < observed[-1] < limit + Q(1, 1000)
    # Same prior with a low posterior exactly at the switching belief (tie goes right).
    assert right(two_points(p, HALF), HALF) == 0
    print("half-cap slopes approaching infimum", *(f"{float(x):.6f}" for x in observed))

    # Locate the end of the gap by bisection on the signs of exact rational payoffs.
    lo, hi = Q(1, 4), 2 * THIRD
    for _ in range(48):
        mid = (lo + hi) / 2
        d = (1 + 2 * mid) / 3
        if mid * d - area(d) < mid * (mid / 2) - area(mid / 2):
            lo = mid
        else:
            hi = mid
    assert abs(float(lo) - (sqrt(6) - 2)) < 1e-14
    assert lo**2 + 4 * lo < 2 < hi**2 + 4 * hi
    print(f"boundary {float(lo):.12f}")


def order():
    first = two_points(HALF, ZERO, Q(3, 4))
    second = [(1 - q, prob) for q, prob in first]

    def uniform(q, d):
        x = min(q, d)
        return q * x - x**2 / 2

    def whole(q, d):
        return max(ZERO, q * d - d**2 / 2)

    for opt in uniform, whole:
        for k in range(101):
            d = Q(k, 100)
            assert prices(first, d, opt) >= prices(second, d, opt)

    def hinge(q, c):
        return max(ZERO, q - c)

    assert prices(first, Q(1, 4), hinge) > prices(second, Q(1, 4), hinge)
    assert prices(first, Q(3, 4), hinge) < prices(second, Q(3, 4), hinge)
    print("both uniform menus ordered at 101 caps, hinges cross")

    x = [(Q(1, 16), HALF), (Q(3, 16), HALF)]
    y = [(ZERO, Q(1, 8)), (Q(1, 8), Q(3, 4)), (Q(1, 4), Q(1, 8))]
    for n in range(1, 101):
        d = Q(n, n + 1)
        assert prices(x, d, uniform) == prices(y, d, uniform) == Q(1, 512)
        assert prices(x, d, whole) == prices(y, d, whole) == ZERO
    assert prices(x, Q(1, 8), hinge) == 2 * prices(y, Q(1, 8), hinge) == Q(1, 32)
    print("integer menu quotes identical at 100 caps, threshold value ratio 2")


def fee_table():
    # Direct integration of the four-block example in ../fees.md.
    def gain(q, d):
        xs = ZERO, d, HALF, q / (4 - 3 * q), 4 * q / (1 + 3 * q)

        def value(x):
            z = min(x, HALF)
            u = q * z / 5 - (4 - 3 * q) * z**2 / 10
            return u + 4 * q * (x - z) / 5 - (1 + 3 * q) * (x**2 - z**2) / 10

        return max(value(x) for x in xs if x <= d)

    law = [(HALF, HALF), (Q(3, 5), HALF)]
    vals = [prices(law, Q(n, n + 1), gain) for n in (1, 2, 3, 4, 6)]
    assert vals[3] == 0
    assert [f"{float(x):.7f}" for x in vals] == [
        "0.0003095", "0.0022222", "0.0003125", "0.0000000", "0.0002156"
    ]
    print("four fee blocks", *(str(x) for x in vals))


if __name__ == "__main__":
    example = [(Q(2, 5), HALF), (Q(4, 5), HALF)]
    recover(example)
    fixed_prior(example)
    order()
    fee_table()

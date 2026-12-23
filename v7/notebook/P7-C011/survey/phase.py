"""Deterministic checks for phase.md. Standard library only, no simulation samples."""
from decimal import Decimal, localcontext
from fractions import Fraction as F

s = F(3, 10)
U = 4 * (1 - (1 - s * F(38, 100)) ** 6) - 3 * s**2 - F(1, 20)
D = 5 * s**2 - F(1, 20)
S = U - D


def full_step(a, b, c, t, k):
    """Active financial, active steadfast, all financial. Everyone copies adults."""
    w = k + U * a + S * b
    new_c = (k * c + U * a) / w
    new_x = (k + S) * b / w
    return t * new_c * new_x, (1 - t * new_c) * new_x, new_c


def check():
    for k in (F(1, 5), F(17), F(60), F(100)):
        q = k + S
        h = S / q
        end = (S + D * h) / U
        assert h < end < 1 and S / U < end
        for t in (F(0), h, F(3, 25), F(39, 50), S / U, end, F(1)):
            j = (t * U - S) / D
            if 0 < j < h:
                c = j / t
                x = (S - q * j) / (S + D * j)
                assert 0 < x <= 1 - c
                state = j * x, (1 - j) * x, c
                assert full_step(*state, t, k) == state
            for c in (F(0), F(1, 5), F(3, 4), F(1)):
                u = t * c
                for x in (F(0), (1 - c) / 2, 1 - c):
                    a, b, new_c = full_step(u * x, (1 - u) * x, c, t, k)
                    xp, up = a + b, t * new_c
                    w = k + (S + D * u) * x
                    assert xp <= 1 - new_c
                    assert xp * w == q * (1 - u) * x
                    assert (up - j) * w == (u - j) * (k + S * x)
                    if u > 0 and x > 0 and j == 0:
                        assert 1 / up - 1 / u == D * x / (k + S * x)
                    if j == h and u != h and x > 0:
                        assert xp / (h - up) - q / S == (
                            x / (h - u) - q / S
                        ) * k / (k + S * x)


def critical_example(k, initial_u, steps=1600):
    """These decimals illustrate the rates. They are not a proof of the limits."""
    def d(v):
        return Decimal(v.numerator) / Decimal(v.denominator)

    with localcontext() as ctx:
        ctx.prec = 50
        h = S / (k + S)
        p, q, a, b = d(k), d(k + S), d(S), d(D)
        x, u = d(F(1, 5)), d(initial_u)
        for _ in range(steps):
            w = p + (a + b * u) * x
            x, u = q * (1 - u) * x / w, u * (p + d(S + D * h) * x) / w
        if initial_u == h:
            assert abs(1 / x - d(5 + steps * (S + D * h) / k)) < Decimal("1e-38")
        return float(x)


if __name__ == "__main__":
    check()
    k = F(17)
    h = S / (k + S)
    t = F(39, 50)
    j = (t * U - S) / D
    x = (S - (k + S) * j) / (S + D * j)
    print("h, t0, t*", *map(float, (h, S / U, (S + D * h) / U)))
    print("mixed x, c, deleting, retaining", *map(float, (x, j / t, x * j, x * (1 - j))))
    print("critical income", float(S * (1 - j) / j))
    for u in (F(1, 25), h, F(1, 10)):
        print("critical u0, x1600", float(u), critical_example(k, u))
    r = F(1, 50)
    assert r < D / (17 + U) and r > U / (100 + U)
    print("low income, birth share", float(1 - r * (17 + U) / U))

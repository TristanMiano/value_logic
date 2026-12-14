"""T260, stronger supporting lines and explicit opponents. Codex (GPT-6).
Self-contained with triangles.py. All comparisons in exact arithmetic.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod

import triangles as tri

HIGH = Q(11900, 100000)
LOW = Q(11898, 100000)
RUNS = [
    # required share, penalty, intercept, tangent index, h, k, p, q, d in thousandths
    (90, 1954, 1606, 17, 689, 807, 575, 645, 92),
    (95, 1246, 1825, 22, 743, 828, 608, 656, 69),
    (98, 727, 2025, 31, 789, 843, 635, 665, 45),
]


def ceiling(v, scale=10**9):
    return Q(-((-v*scale)//1), scale)


def exp_upper(x):
    # e^x <= (1+x/256+x^2/(2*256^2*(1-|x|/768)))^256
    # for |x|/256 < 3. Round up after every square.
    x /= 256
    assert abs(x) < 3
    v = 1+x+x*x/(2*(1-abs(x)/3))
    for _ in range(8):
        v = ceiling(v*v, 10**13)
    return v


def verify(p, q, z, v):
    if q <= 1/tri.B-1:
        return True
    f = ceiling(tri.upper(p, q, z, v))
    if f > HIGH:
        return False
    if f <= Q(1606, 10000)-HIGH:
        return True
    r = (p+z)/(1+p*z)
    left = max(0, -ceiling(-tri.atanh_bounds(p)[0]/tri.B))
    right = min(1, ceiling(tri.atanh_bounds(q)[1]/tri.B))
    if left > right:
        return True
    for _, a, b, n, *_ in RUNS:
        lam, C = Q(a, 10000), Q(b, 10000)
        if f <= C-HIGH:
            continue
        pen = min(lam*h*h*(r*r-lam*h*h/2) for h in (left, right))
        if pen < exp_upper(n*(2*f-C))*Q(n, n+1)**n/(n+1):
            return False
    return True


def log_upper(y):
    shifts = 0
    while y < 1:
        y *= 2
        shifts -= 1
    while y >= 2:
        y /= 2
        shifts += 1
    lo, hi = tri.atanh_bounds(Q(1, 3))
    return tri.log_upper(y)+2*shifts*(lo if shifts < 0 else hi)


def attack(h, k, p, q, d):
    """Return a lower bound on net and the observed correlation, exactly."""
    data = []
    for i, u, j, v in product((-1, 1), repeat=4):
        weight = (1-d*i*j)*prod((1+p*a)*(1+q*b)*(1+q*a*b) for a, b in [(i, u), (j, v)])
        gross = tri.B*(h*(i+j)+k*(u+v+i*u+j*v)-h*h-2*k*k)
        data.append((weight, gross, i*j))
    total = sum(w for w, _, _ in data)
    money = sum(w*(g-log_upper(16*w/total)) for w, g, _ in data)/total
    corr = h*h*sum(w*y for w, _, y in data)/total
    return money, corr


def check():
    m = Q(8661, 10000)
    kl = ((1+3*m)*log_upper(1+3*m)+3*(1-m)*log_upper(1-m))/4
    assert 3*tri.B*m*m/2-kl > LOW
    for share, a, b, n, *numbers in RUNS:
        lam, C = Q(a, 10000), Q(b, 10000)
        assert lam <= tri.B and lam <= 2*Q(7, 10)**2
        net, corr = attack(*(Q(x, 1000) for x in numbers))
        assert net >= Q(share, 50)*HIGH
        mean = (Q(share, 50)*LOW-C)/lam
        assert 0 < mean <= corr
        print(share, "gain bounds", float(mean**2), float(corr**2),
              "net>=", float(net), "required<=", float(Q(share, 50)*HIGH))


if __name__ == "__main__":
    assert __debug__
    check()
    tri.verify = verify
    tri.subdivide()

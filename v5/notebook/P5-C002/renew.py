"""P5-C002. Repeated checks with competing interests, exact and numerical checks."""
from fractions import Fraction as F

import numpy as np


def receipt_thresholds():
    for n in range(5):
        z = F(1, 1+3**n)
        # c=.40 gives .15 cost on a mistake to use, .35 on a mistake to refuse.
        a, b = F(15, 100), F(35, 100)
        q = F(1) if n == 0 else F(1, 2)
        active = a*z/2
        other = a*(1-z)/2 if n == 0 else b*z/2
        first_best = min(a/2, (a+b)*z)
        order_loss = a-(a+b)*z
        print("n, roles, total, integrated price, extra use cost", n,
              *(float(y) for y in (active/q, other/q, (active+other)/q,
                                    first_best, order_loss)))
        if n == 1:
            assert (active+other)/q == F(1, 8)
            assert F(3, 100) > order_loss > F(2, 100)
            assert active/q - (active+F(3, 200)) == F(3, 800)
            assert other/q - (a*(1-z)/2-F(3, 200)) == F(37, 800)
        assert (first_best == a/2) == (n <= 1)


def discounted(pct, N=512):
    # Integer finite-horizon recursion for W(j)*(1+3^|j|).
    # Evaluate from zero and bound the discounted tail separately.
    base = 800
    scale = 1
    x = [0]*(2*N+3)
    for width in range(N, 0, -1):
        y = []
        for j in range(-width, width+1):
            k = width+1+j
            s = 1 if j > 0 else -1
            if j == 0:
                flow = 60  # 800*2*.0375
                cont = 2*(x[k-1]+x[k+1])
            elif abs(j) == 1:
                flow = 108 if j > 0 else 132  # 800*4*(.03375 or .04125)
                cont = 2*(x[k+s]+3*x[k-s])
            else:
                flow = 60 if j > 0 else 140  # 800*(.075 or .175)
                cont = 4*x[k]+x[k+s]+3*x[k-s]
            y.append(flow*scale+pct*cont)
        x = y
        scale *= base
    d = F(pct, 100)
    lower_w = F(x[-1], 4*scale)
    upper_gap = (F(3, 800)-(1-d)*lower_w)/2
    lower_gap = upper_gap-F(1, 20)*d**N
    print("discount, 512 jobs loss at +1, one-job deviation cost interval",
          float(d), float(lower_w), float(lower_gap), float(upper_gap))
    if pct == 97:
        assert upper_gap < 0
    if pct == 98:
        assert lower_gap > 0


def forward(K, T=512):
    # Conditional on H. At a purchase the repeat probability is 3/4.
    # Symmetry gives the unconditional errors and joint gross costs.
    j = np.arange(-T-1, T+2)
    q = np.where(abs(j) <= K, 1., .5)
    now = np.zeros_like(q)
    now[T+1] = 1.
    total = np.zeros_like(q)
    for _ in range(T):
        total += now
        used = now*q
        now = now-used + .75*np.roll(used, 1)+.25*np.roll(used, -1)
    assert abs(sum(total)-T) < 1e-10
    public = sum(total[j < 0]) + .5*total[T+1]
    table = sum(total[j < -K]) + .5*sum(total[abs(j) <= K])
    lost = .25*sum(total[j < -K]) + .075*sum(total[abs(j) <= K])
    coupons = .5*sum(total[abs(j) == 1]) if K == 1 else 0.
    predicted = [2+3.**-K, 1.5+K+1.5*3.**-K,
                 .15*(1.5+K-.5*3.**-K)+.5*3.**-K]
    print("K, public, table, loss, coupons for K=1", K, public, table, lost, coupons)
    np.testing.assert_allclose([public, table, lost], predicted, atol=1e-8, rtol=0)
    if K == 1:
        assert abs(coupons-4/3) < 1e-8


if __name__ == "__main__":
    receipt_thresholds()
    for pct in [97, 98]:
        discounted(pct)
    for K in range(4):
        forward(K)

"""Who funds the first paid pilot under different information and collection rights?"""

import numpy as np
from scipy.signal import fftconvolve
from scipy.stats import binom

from private_receipts import laws


def pooled(law, cost, n, cells=65536):
    """Outward discretization of the realized sum; FFT evaluates the truncated polynomial."""
    delta = cost / cells
    tail, _ = law.tail(delta * np.arange(cells + 1))
    component = np.maximum(0, tail[:-1] - tail[1:])
    power, result = n, np.array([1.])
    while power:
        if power % 2:
            result = fftconvolve(result, component)[:cells].clip(min=0)
        power //= 2
        if power:
            component = fftconvolve(component, component)[:cells].clip(min=0)
    z = delta * np.arange(cells)
    chance_low = 1 - result.sum()
    chance_high = 1 - result[:max(0, cells-n)].sum()
    guaranteed = n * law.mean - cost
    net_low = guaranteed + np.dot(result, np.maximum(0, cost - z - n*delta))
    net_high = guaranteed + np.dot(result, cost-z)
    return np.clip([chance_low, chance_high], 0, 1), np.maximum(0, [net_low, net_high])


def equal_club(law, cost, n):
    """Distribution of the largest k such that k buyers each value access at >= C/k."""
    shares = cost / np.arange(1, n+1)
    p, u = law.tail(shares)
    p = p.clip(0, 1)
    count = binom.pmf(np.arange(n+1), n, p[-1])
    sizes = np.zeros(n+1)
    surplus = 0.
    for k in range(n, 0, -1):
        sizes[k] = count[k]
        if p[k-1] > 0:
            surplus += sizes[k] * (k*u[k-1] / p[k-1] - cost)
        if k == 1:
            sizes[0] = count[0]
            break
        source = np.arange(k)
        retain = min(1., p[k-2]/p[k-1]) if p[k-1] else 0.
        thinning = binom.pmf(source[None, :], source[:, None], retain)
        count = count[:k] @ thinning
    assert abs(sizes.sum() - 1) < 1e-10
    return 1-sizes[0], surplus, np.arange(n+1) @ sizes


def public_shares(law, cost, n, shares):
    """Sequential public provision with refundable equal pledges and privately known benefits."""
    b = cost / shares
    success, gross = np.zeros(shares+1), np.zeros(shares+1)
    success[0] = 1.
    for k in range(1, n+1):
        # With h shares still needed, subscribing leads to state h-1, declining to h.
        ready, decline = success[:-1], success[1:]
        margin = ready - decline
        threshold = np.divide(b*ready, margin, out=np.full(shares, np.inf), where=margin > 1e-15)
        # A purchase exactly at its privately known reservation price is allowed.
        pledge, u = law.tail(threshold)
        updated = (u * ready + (law.mean-u)*decline
                   + pledge*gross[:-1] + (1-pledge)*gross[1:])
        success = np.r_[1., decline + pledge*margin]
        gross = np.r_[k*law.mean, updated]
    return float(success[-1]), float(gross[-1] - cost*success[-1])


def main():
    cost, regimes = laws()
    print(f"incremental pilot cost {cost:.10f}")
    for name, law in zip(("before file", "own file", "own strike"), regimes):
        print(name, "mean, max, mass positive", law.mean, law.maximum,
              float(law.tail(1e-14)[0]))
        for n in (10, 19, 35, 100):
            pool_p, pool_net = pooled(law, cost, n)
            club = equal_club(law, cost, n)
            provision = [public_shares(law, cost, n, m) for m in range(1,n+1)]
            best = max(range(n), key=lambda i: (round(provision[i][1], 13), -i))
            print(f" n={n} pool probability {pool_p.round(6)} net {pool_net.round(7)},"
                  f" club {club[0]:.6f} net {club[1]:.7f} users {club[2]:.3f},"
                  f" public one {provision[0][0]:.6f} net {provision[0][1]:.7f},"
                  f" public best m={best+1} p={provision[best][0]:.6f} net={provision[best][1]:.7f}")
        if name == 'own strike':
            print("single patron, upper-end threshold ratio", cost / law.maximum)
            print("one patron after 1000 and 5000 invitations",
                  *(public_shares(law, cost, k, 1)[0] for k in (1000,5000)))


if __name__ == "__main__":
    main()

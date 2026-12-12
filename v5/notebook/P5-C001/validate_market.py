"""One review of the fitted rule under a fixed total budget.
P5-C001, Codex (GPT-6.3 Astra). Run python validate_market.py.
"""
from panel_market import N, REPS, np, hadamard, sign, risk, clean, experiment


def balanced(K, t, d, rng):
    # Spend no tests on the known diagonal, balance unordered pairs as evenly as possible.
    i, j = np.triu_indices(N, 1)
    q, extra = divmod(N * t, len(i))
    m = np.full(len(i), q)
    m[rng.choice(len(i), extra, replace=False)] += 1
    assert m.sum() == N*t and m.min() >= 1
    products = 2 * rng.binomial(m, (K[i, j] + 1) / 2) / m - 1
    A = np.zeros_like(K)
    A[i, j] = A[j, i] = products
    return np.clip(clean(A, d), -.25, .25)


def check(K, M, i, j, product):
    contrast = M.copy()
    np.fill_diagonal(contrast, 0.)
    mass = (contrast ** 2).sum() / (N * (N-1))
    a = np.clip(np.mean(contrast[i, j] * product) / max(mass, 1e-20), 0., 1.)
    estimate = contrast * a
    np.fill_diagonal(estimate, .25)
    return risk(K, estimate), a


def test(d, t, seed=2718):
    rng = np.random.Generator(np.random.PCG64(seed))
    U = hadamard(N)[:, 1:d+1].astype(float)
    K = .25 * U @ U.T / d
    train = 7*t // 8
    m = N * (t - train)
    values, weights = [], []
    for _ in range(REPS):
        # Independent checks on random off-diagonal pairs, fresh workers.
        i = rng.integers(N, size=m)
        j = (i + rng.integers(1, N, size=m)) % N
        products = sign(rng, K[i, j])
        # W = D Y has mean .5, independent of the two grades.
        Z = products - rng.choice([-1., 1.], m) * sign(rng, np.full(m, .5))
        fitted = [balanced(K, train, d, rng)]
        for b in (8, 32, 64):
            fitted.extend(experiment(U, K, train, b, rng, matrices=True))
        result = [check(K, fit, i, j, products if h == 0 else Z)
                  for h, fit in enumerate(fitted)]
        costs, factors = zip(*result)
        values.append(costs)
        weights.append(factors)
    print("d,t,diag", d, t, round(risk(K, .25 * np.eye(N)), 5))
    print("costs", np.mean(values, axis=0).round(4))
    print("s.e.", (np.std(values, axis=0, ddof=1) / np.sqrt(REPS)).round(4))
    print("weight", np.mean(weights, axis=0).round(3))


if __name__ == "__main__":
    print("fresh all grades, then pairs common bit and varying signed on 8,32,64")
    for dimension in (2, 8):
        for load in (64, 256, 1024):
            test(dimension, load)

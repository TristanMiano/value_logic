"""Changing workers. See aging_plan.md. P5-C001, Codex (GPT-6.3 Astra)."""
from panel_market import np, hadamard, sign, risk, clean


N, D, REP = 32, 2, 80
LENGTHS = (2, 4, 8, 16, 32)
A, B = np.split(hadamard(N)[:, 1:5].astype(float), 2, axis=1)
K = .25 * A @ A.T / D
SUPPORTS = ((np.arange(32)[:, None] >> np.arange(5)) & 1).astype(float)
assert np.allclose(A.T @ B, 0.) and np.allclose(np.diag(K), .25)


def balanced(K, t, d, rng):
    i, j = np.triu_indices(N, 1)
    q, extra = divmod(N * t, len(i))
    m = np.full(len(i), q)
    m[rng.choice(len(i), extra, replace=False)] += 1
    assert m.sum() == N*t and m.min() >= 1
    products = 2 * rng.binomial(m, (K[i, j] + 1) / 2) / m - 1
    raw = np.zeros_like(K)
    raw[i, j] = raw[j, i] = products
    return np.clip(clean(raw, d), -.25, .25)


def surveyed(rng, mode, size, t):
    """One coupling for the pilot, mixture, chosen second stage, and fixed size."""
    w = t * N // size
    jobs = np.argsort(rng.random((t, N)), axis=1).reshape(w, size)
    jobs_next = np.zeros((w, 1), dtype=int)
    all_jobs = np.column_stack([jobs, jobs_next])
    pos = np.arange(1, size + 2)
    if mode == "fade":
        moved = np.clip((pos - 2) / 22, 0., 1.)
    else:
        moved = pos > {"stable": N+2, "swap": 8, "half": 8, "early": 2}[mode]
        if mode == "half":
            moved = moved & (all_jobs < N // 2)

    def draw(basis):
        idx = rng.integers(0, D, (w, 1))
        return basis[all_jobs, idx] * rng.choice([-.5, .5], (w, 1))

    first, later = draw(A), draw(B)
    grades = sign(rng, (1-moved) * first + moved * later)
    old, test = grades[:, :-1], grades[:, -1:]
    desk = test * sign(rng, np.full((w, 1), .5))
    role = rng.choice([-1., 1.], (w, size))
    changed = desk != (role * old)
    seen = role * (1. - 2 * changed)
    assert np.array_equal(seen, old * desk)
    key = (N * jobs[:, :, None] + jobs[:, None, :]).ravel()
    values = (seen[:, :, None] * seen[:, None, :]).ravel()

    counts, sums = np.zeros(N*N), np.zeros(N*N)
    fits, prev = [], 0
    for stop in (t//20, 7*t//40, 27*t//40, t):
        sl = slice(prev * N * size, stop * N * size)
        counts += np.bincount(key[sl], minlength=N*N)
        sums += np.bincount(key[sl], weights=values[sl], minlength=N*N)
        raw = (sums/np.maximum(counts, 1)).reshape(N, N)
        fits.append(np.clip(clean(raw, D), -.25, .25))
        prev = stop
    return fits


def weights(fits, audit):
    """Minimize known quadratic term less twice an independent linear estimate."""
    V = fits.copy()
    V[:, np.arange(N), np.arange(N)] = 0.
    i, j, y = audit
    linear = (V[:, i, j] @ y) / len(y)
    X = V.reshape(5, N*N)
    gram = (X @ X.T) / (N * (N-1))
    # Enumerate faces. A tiny ridge handles coincident estimates.
    m = SUPPORTS
    H = m[:, :, None] * (gram + np.eye(5)*1e-12) * m[:, None, :]
    H += (1. - m)[:, :, None] * np.eye(5)
    opt = np.linalg.solve(H, np.stack([m*linear, m], axis=2))
    fit, direction = opt[:, :, 0], opt[:, :, 1]
    multiplier = np.maximum(fit.sum(1)-1., 0.) / np.maximum(direction.sum(1), 1e-12)
    fit -= multiplier[:, None] * direction
    fit = fit[np.min(fit, axis=1) >= -1e-9]
    x = fit[np.argmin(((fit @ gram - 2*linear) * fit).sum(1))].clip(0., 1.)
    x = x/max(x.sum(), 1.)
    g = gram @ x - linear
    assert g @ x - min(0., g.min()) < 1e-7
    return x


def combined(fits, x):
    estimate = np.tensordot(x, fits, axes=1)
    np.fill_diagonal(estimate, .25)
    return risk(K, estimate)


def replicate(rng, mode, t):
    assert t % 40 == 0
    # Validation on fresh workers. For two changes on one extra assessment
    # the product recovered is exactly the raw first-pair product. Draw directly.
    m = N * t // 8
    i = rng.integers(N, size=m)
    j = (i + rng.integers(1, N, size=m)) % N
    y = sign(rng, K[i, j])
    pilot, mixed, grown, fixed = np.array(
        [surveyed(rng, mode, h, t) for h in LENGTHS]).transpose(1, 0, 2, 3)
    # Each charge assigned to a different worker in this stronger baseline.
    out = [risk(K, balanced(K, t, D, rng))] + [risk(K, f) for f in fixed]
    choices = []
    assert 5 * (7*t//40) + t//8 == 4 * (t//20) + 27*t//40 + t//8 == t
    for count in [m//2, m]:
        audit = i[:count], j[:count], y[:count]
        out.append(combined(mixed, weights(mixed, audit)))
        idx = np.argmax(weights(pilot, audit))
        final = pilot.copy()
        final[idx] = grown[idx]
        out.append(combined(final, weights(final, audit)))
        choices.append(idx)
    return out, choices


def main():
    rng = np.random.Generator(np.random.PCG64(7729))
    print("ignore", risk(K, np.eye(N)*.25))
    print("fresh, 2 4 8 16 32, mix-bit pilot-bit, mix-raw pilot-raw")
    for t in [320, 1280]:
        for mode in ["stable", "swap", "fade", "half", "early"]:
            a, b = zip(*(replicate(rng, mode, t) for _ in range(REP)))
            a, b = np.array(a), np.array(b)
            print(t, mode, "cost", a.mean(0).round(4))
            print("se", (a.std(0, ddof=1)/np.sqrt(REP)).round(4))
            diff = a[:, [6, 8, 7, 0, 3]] - a[:, [7, 9, 9, 7, 7]]
            print("paired se", (diff.std(0, ddof=1)/np.sqrt(REP)).round(4))
            print("choices", *[np.bincount(row, minlength=5) for row in b.T])


if __name__ == "__main__":
    main()

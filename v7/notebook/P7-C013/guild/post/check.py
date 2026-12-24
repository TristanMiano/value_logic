"""Private registration audit. Run after post.py as python check.py DIR."""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import beta
from post import AUTO, B, D, DISTRICTS, F, FEES, automatic, service, write

R = B/F
N = 512


def money(price, rate, left, tail, e, o):
    # e,o are joint probabilities with peer silence.
    wasted = e * left/F
    missed = o * tail/F
    return price*rate + (left*wasted+tail*missed)/2, wasted, missed


def menu_check(row, squeeze=False):
    # Independent integration by the actual grade and action rules. Split
    # each quote axis at all thresholds. Loss is affine within each cell.
    _, k, z, *rest = row
    x, theta = np.array(rest[:2]), np.array(rest[2:4])
    lo = theta*(1-x/R)
    hi = lo + F*x
    edges = [np.unique([0., lo[j], theta[j], hi[j], B, B+D, F]) for j in range(2)]
    centers = np.meshgrid(*[(v[1:] + v[:-1])/2 for v in edges], indexing="ij")
    u = np.repeat(np.stack([v.ravel() for v in centers], axis=1), 4, axis=0)
    width = np.outer(np.diff(edges[0]), np.diff(edges[1])).ravel()
    day = np.tile(np.arange(4), len(width))
    flags = ((u > lo) & (u < hi))[:, None, :]
    if squeeze:
        u = np.where(u < lo, u/2, np.where((u > hi) & (u < B), (u+B)/2, u))
        assert np.array_equal(flags[:, 0], (u > lo) & (u < hi))
    receipts, _ = service(day, u, flags, theta)
    cost = automatic(day, u) - receipts + z*flags
    p = 2. ** -k
    return np.kron(width, [p, *[(1-p)/3]*3]) @ (cost[:, 0]/F**2)


def boundary():
    p, s, z = .0625, .3125, .014
    theta = B*s/(p+s)
    x = (1+R-np.sqrt((1-R)**2+4*R*z/(p*theta)))/2
    row = [0, 4, z, x, x, theta, theta]
    base = menu_check(row)
    other = menu_check(row, squeeze=True)
    assert np.allclose(base, z*(R+x)/2) and np.allclose(other, (base+z*x)/2)
    assert (other < AUTO).all() and (base > AUTO).all()
    print("Same posted decisions, different prices", base[0], other[0])


def audit(dest):
    raw = np.loadtxt(dest / "districts.csv", delimiter=",", skiprows=1)
    boundary()
    assert max(np.max(abs(menu_check(r)-r[8:10])) for r in raw) < 1.e-9
    rows = raw.reshape(DISTRICTS, 3, 2, -1)
    assert np.array_equal(rows[:, 0, 0, 0], np.arange(DISTRICTS))
    rounds = []
    honest = np.ones(DISTRICTS, bool)
    errors = np.zeros(DISTRICTS, int)
    votes = []
    for i, k in enumerate((3, 4, 5)):
        a = rows[:, i]
        assert np.all(a[:, :, 1] == k) and np.all(a[:, :, 2] == FEES[:, 0])
        x = a[:, :, 3:5]
        theta = a[:, :, 5:7]
        y = 1 - x[:, :, ::-1]
        # Recover both tails from the saved pooled threshold and posting
        # width; valid for the learned empirical rule even out of equilibrium.
        left, tail = theta*(1-x/R), (B-theta)*(1-x/R)
        p = 2. ** -k
        s = (1-p)/3
        cost, wasted, missed = money(FEES, x, left, tail, p*y, s*y)
        assert abs(cost-a[:, :, 8:10]).max() < 1.e-9
        paired = a[:, :, 10:12]
        separate = a[:, :, 12:14]
        # Matched policy contrasts cancel the automatic sample exactly.
        assert abs(np.diff(paired, axis=1)-np.diff(separate, axis=1)).max() < 3.e-10

        quotes, days = [], []
        for b in range(DISTRICTS):
            rng = np.random.default_rng([136402, b, k])
            quotes.append(rng.uniform(0, F, (N, 1, 2)))
            days.append(rng.random((N, 1, 1)))
        u, draw = np.stack(quotes), np.stack(days)
        post = (left[:, None] < u) & (u < B-tail[:, None])
        estimate = FEES*(R + post.mean(1))/2
        wrong = (estimate > AUTO) != (cost > AUTO)
        honest &= ~wrong.any((1, 2))
        errors += wrong.sum((1, 2))
        enact = (paired > AUTO).all(-1, keepdims=True)
        for j, z in enumerate(FEES[:, 0]):
            avg = lambda a: a[:, j].mean()
            rounds.append([k, z, avg(theta), avg(x), avg(cost), avg(paired), avg(separate),
                           avg(wasted), avg(missed), avg(wasted)/p,
                           avg(wasted*~enact)/p, int(enact[:, j].sum()),
                           int((separate[:, j] > AUTO).all(-1).sum()), int(wrong[:, j].sum())])
        if k == 5:
            # Same quotes, same policies. The outside world changes.
            p, s = .125, .875/3
            truth = money(FEES, x, left, tail, p*y, s*y)[0]
            peer_quiet = ~post[:, :, :, ::-1]
            e = ((draw < p) & peer_quiet).mean(1)
            o = ((draw >= p) & (draw < p+s) & peer_quiet).mean(1)
            richer = money(FEES, x, left, tail, e, o)[0]
            changed = ((estimate <= AUTO) & (truth > AUTO) & (richer > AUTO)).all((1, 2))
            for j, z in enumerate(FEES[:, 0]):
                votes.append([z, avg(estimate), avg(truth), avg(richer),
                              int((estimate[:, j] > AUTO).sum()),
                              int((truth[:, j] > AUTO).sum()), int((richer[:, j] > AUTO).sum())])
    write(dest/"rates.csv", "k fee silent_bid post value paired separate waste miss on_empty after_vote paired_laws separate_laws count_errors", rounds)
    write(dest/"change.csv", "fee count value richer count_yes ideal_yes richer_yes", votes)
    write(dest/"checks.csv", "district stable_errors repair",
          ([b, errors[b], int(changed[b])] for b in range(DISTRICTS)))
    for verdict, margin in ((honest, .85), (changed, .90)):
        n = int(verdict.sum())
        lower = beta.ppf(.0125, n, DISTRICTS+1-n) if n else 0.
        upper = beta.isf(.0125, n+1, DISTRICTS-n) if n < DISTRICTS else 1.
        print(n, lower, upper, "threshold", margin, "pass", lower > margin)
    print((dest/"rates.csv").read_text())
    print((dest/"change.csv").read_text())


if __name__ == "__main__":
    audit(Path(sys.argv[1]))

"""C009 one independent replay audit. Does not observe training rewards in test()."""
from pathlib import Path
import sys
import numpy as np
from common import grade, table, stamp, check_finite
from clinic import MEASURES, ROLES, binary, center, papers, draw, panel, estate


def quotes(w, bits=12):
    z = binary(w, bits)
    z[:, 3] = binary(w[:, 3]+w[:, 2], bits)-z[:, 2]
    z[:, 5] = binary(w[:, 5]-.5*w[:, 3], bits)+.5*z[:, 3]
    step = 2/2**bits
    delta = step*np.array([1, 1, 1, 2, 1, 2])
    assert np.all(abs(z-w) <= delta+1e-12)  # every bisection bracketed
    return z, delta


def test(x, prices, delta, replay, alpha=.05, drift=0.):
    """Given only historical reports, prices and bounds, and a new event per row."""
    f = center(x)
    rows = (f/np.linalg.norm(f, axis=0)).T
    r = rows@f
    k = len(rows)
    a, b = prices@r.T, rows@replay
    allowance = np.sqrt(np.log(2*k/alpha))+drift*np.abs(rows).sum(1)
    err = np.abs(r)@delta
    fixed = (abs(a-b) > allowance+err).any(1)
    # For a possible multiplier t on prices, each row bounds c*t <= y.
    c = np.column_stack([a-err, -a-err])
    y = np.r_[b+allowance, -b+allowance]
    impossible = ((c == 0.) & (y < 0.)).any(1)
    v = np.divide(y, c, out=np.zeros_like(c), where=(c != 0.))
    lo = np.maximum(0, np.where(c < 0., v, -np.inf).max(1))
    hi = np.where(c > 0., v, np.inf).min(1)
    free = impossible | (hi <= 0.) | (hi < lo)
    assert (free <= fixed).all()
    return fixed, free


def row(seed, n):
    k, x, p, hp, y = papers(seed, n)
    new = 1.*(draw(seed, 327).random(n) < p)
    answers = []
    for measure in MEASURES:
        hx = panel(draw(seed, 4, measure), measure, x)
        w = estate(seed, k, x, hp, y, measure)[0]
        z, err = quotes(w)
        features = np.c_[hx, hp, k]
        a, b = test(features, z, err, new)
        c, d = test(features, z, err, new, drift=.01)
        assert (c <= a).all() and (d <= b).all()
        answers.append(np.stack([a, b, c, d], -1))
    return np.stack(answers)


def main(out, first, n, history, label):
    seeds = np.arange(first, first+n)
    z = np.stack([row(s, history) for s in seeds])
    stamp(out, label, seeds=seeds, fits=z)
    names = ('exact', 'any', 'drift', 'both')
    data = []
    for i, m in enumerate(MEASURES):
        for j, task in enumerate(ROLES):
            data.append(dict(n=n, events=history, registry=m, task=task,
                             **dict(zip(names, z[:, i, j].mean(0)))))
    table(out, label, data)
    print('mean', z.mean((0, 1)).round(3))
    return z


def pilot_summary(folder):
    with np.load(folder/'scratch'/'sealed.npz') as f:
        size = f['conditions'][:, 2]
    with np.load(folder/'scratch'/'executed.npz') as f:
        rejection = f['reject']
    table(folder, 'clinic_precision', [dict(trials=int(t), worlds=(size == t).sum(),
        **dict(zip(ROLES, rejection[size == t].mean((0, 1))))) for t in np.unique(size)])


if __name__ == '__main__':
    dest, first, n, cases, label = sys.argv[1:]
    if label == 'clinic_replay':
        pilot_summary(Path(dest))
    main(Path(dest), int(first), int(n), int(cases), label)

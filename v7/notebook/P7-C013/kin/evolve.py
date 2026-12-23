"""Matched evolutionary trials for plan.md. Codex (GPT-6), P7-C013."""
import argparse
import csv
from pathlib import Path

import numpy as np

from cases import CASES, DECK, W, outcomes

N, M, T, LAST = 384, 160, 512, 64
SEED = 731309
FLIP_LAW = np.cumsum([.004**i.bit_count()*.996**(4-i.bit_count()) for i in range(16)])
FLIP_LAW[-1] = 1.
CONTRASTS = [
    ('R', 'N', 'S', .20),
    ('R', 'N', 'D', .20),
    ('R', 'O', 'D', .20),
    ('R', 'D_split', 'D', .20),
    ('R', 'D_bonus', 'D', .40),
    ('R', 'N', 'N_cheap', .20),
    ('F', 'D', 'N', .50),
    ('A', 'D', 'D_equal', .25),
    ('X', 'D', 'N', .25),
    ('F', 'D', 'D_equal', .50),
]


def pairnames():
    return [f"{k}_{u}-{v}" for k,u,v,_ in CONTRASTS]


def save(out, name, rows):
    with (out/name).open("w", newline="", encoding="utf-8") as f:
        table = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        table.writeheader()
        for row in rows:
            table.writerow({k: round(float(v), 7) if isinstance(v, (np.floating, float)) else v
                            for k,v in row.items()})


def reproduce(a, weight, rng):
    """Use sorted uniforms and rowwise inverse CDF. Constant draw sizes for pairing."""
    n, m = a.shape
    cdf = np.cumsum(weight[a], axis=1)
    cdf /= cdf[:, -1:]
    # Sorted uniforms made from exponential spacings. Applies independently to rows.
    spacings = np.cumsum(rng.exponential(size=(n, m+1)), axis=1)
    starts = np.arange(n)[:, None]
    targets = np.minimum(starts + spacings[:, :-1]/spacings[:, -1:],
                         np.nextafter(starts + 1., -np.inf))
    indices = np.searchsorted((cdf + starts).ravel(), targets, side='right')
    parents = a.ravel()[indices]
    immigrant = rng.random(a.shape) < .003
    cards = rng.integers(0, 64, size=(2, n, m))
    renew = (rng.random((2, n, m)) < .012) | immigrant
    old_read = parents // W**2
    flips = np.searchsorted(FLIP_LAW, rng.random(a.shape), side="right")
    reader = np.where(immigrant, rng.integers(0, 16, size=a.shape), old_read ^ flips)
    w0 = np.where(renew[0], DECK[cards[0]], parents % W)
    w1 = np.where(renew[1], DECK[cards[1]], (parents // W) % W)
    return (reader * W + w1)*W + w0


def simulate(name, law, n=N, m=M, seed=SEED, generations=T):
    rng = np.random.default_rng(seed)
    a = rng.integers(0, 16, (n, m))*W**2
    values = outcomes(law)
    weight = np.exp(law.selection * values["net"])
    opt = values['net'] >= values['net'].max() - 1e-12
    best = [dict(case=name, count=opt.sum(),
                 **{f"{k}_{side}": fn(v[opt]) * 1.
                    for k,v in values.items() for side,fn in [('lo',np.min),('hi',np.max)]})]
    rows = []
    counts = {k: np.zeros(n, dtype=float) for k in values}
    for t in range(generations+1):
        if t:
            a = reproduce(a, weight, rng)
        if t in (0, 8, 32, 128, 256, generations):
            rows.append(dict(case=name, generation=t, **{k: x[a].mean() for k,x in values.items()}))
        if t > generations-LAST:
            for k,x in values.items():
                counts[k] += x[a].sum(axis=1)
    means = {k: v/(m*LAST) for k,v in counts.items()}
    rows.append(dict(case=name, generation='late', **{k:x.mean() for k,x in means.items()}))
    return best, rows, means


def scores(units):
    assert units.shape == (N, len(CONTRASTS))
    radius = np.sqrt(2*np.log(len(CONTRASTS)/.05)/N)
    result = []
    for row, label, delta in zip(CONTRASTS, pairnames(), units.T):
        threshold = row[-1]
        lower = delta.mean() - radius
        result.append(dict(test=label, mean=delta.mean(), lower=lower, margin=threshold,
                           cleared=int(lower > threshold), SD=delta.std(ddof=1)))
    return result


def main(path):
    path.mkdir(parents=True, exist_ok=True)
    optima, history, final = [], [], {}
    for name, law in CASES.items():
        best, rows, final[name] = simulate(name, law)
        optima += best
        history += rows
    save(path, "best.csv", optima)
    save(path, "history.csv", history)
    units = np.stack([final[u][k]-final[v][k] for k,u,v,_ in CONTRASTS], axis=1)
    save(path, "comparisons.csv", scores(units))
    den = M * LAST * 8
    assert np.max(np.abs(units*den - np.rint(units*den))) < 1e-8
    with (path/"units.csv").open("w", newline="", encoding="utf-8") as f:
        np.savetxt(f, np.rint(units*den).astype(int), fmt="%d",
                   delimiter=",", header=",".join(pairnames()), comments="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    main(parser.parse_args().out)

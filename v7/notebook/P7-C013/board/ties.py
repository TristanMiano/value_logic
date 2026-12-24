"""P7-C013. Same panels, diagnostic tie integration for cover pupils. Codex (GPT-6)."""
import argparse
import concurrent.futures
import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import pool as P
import numpy as np
from field import table

ROOT = Path(__file__).parent / "tables"
AUDIT = P.audit
B = P.BUDGET
N = P.EXAM
K = P.SYLLABUS
UNIFORM = B / N
HIGH = np.arange(N)[:, None] < N // 2


def split(order, budget, second=None):
    """Strictly above, at, and remaining slots at cutoff by assignment."""
    if second is None:
        second = np.zeros_like(order)
    rows = np.lexsort((-second, -order), axis=0)
    last = rows[budget - 1]
    col = np.arange(order.shape[1])
    main = order[last, col]
    minor = second[last, col]
    above = (order > main) | ((order == main) & (second > minor))
    tied = (order == main) & (second == minor)
    left = budget - above.sum(0)
    assert np.all((left > 0) & (left <= tied.sum(0)))
    return above, tied, left


def resolve(cut, early=None):
    """Uniform inclusion at the boundary, optionally preferring a style."""
    above, tied, left = cut
    if early is None:
        p = above + tied * (left / tied.sum(0))
    else:
        first, later = tied & early, tied & ~early
        count = np.minimum(left, first.sum(0))
        p = (above + first * (count / np.maximum(first.sum(0), 1))
             + later * ((left - count) / np.maximum(later.sum(0), 1)))
    assert np.allclose(p.sum(0), above.sum(0) + left)
    return p


def check():
    """Compare with literal draws among all tied candidates on a toy queue."""
    from itertools import combinations
    a = np.array([1, 1, 3, 2, 1, 1, 0, 0])[:, None]
    b = np.array([1, 1, 1, 0, 1, 0, 1, 1])[:, None]
    high = np.arange(8)[:, None] < 4
    for order in (np.zeros_like(b), b):
        for budget in range(1, 9):
            cut = split(a, budget, order)
            for style in (None, high, ~high):
                pref = np.zeros_like(a) if style is None else style
                cards = list(zip(a[:, 0], order[:, 0], pref[:, 0]))
                draws = list(combinations(range(8), budget))
                ranked = [sorted((cards[j] for j in d), reverse=True) for d in draws]
                hits = [np.isin(np.arange(8), d) for d, rank in zip(draws, ranked)
                        if rank == max(ranked)]
                assert np.allclose(np.mean(hits, axis=0), resolve(cut, style)[:, 0])


def score(h, acts, committee, votes, v, y, original):
    """One cover committee. Apply priority rules before reading the marks."""
    # Shape of the ballot is member x board x move x assignment.
    valid = (v != 0)[:, :, None]
    chosen = acts[K]
    pred = np.where(valid[None], committee[:, K], -np.inf)
    best = pred.max(2)
    at_choice = np.take_along_axis(pred, chosen[None, :, None, :], axis=2)[:, :, 0]
    gap = best - at_choice
    objects = votes[:, K] != chosen
    assert np.all(gap >= 0) and np.all(gap[~objects] == 0)
    count = objects.mean(0)
    loss = gap.mean(0)
    own = np.where(valid, h[K], -np.inf)
    close = np.partition(own, -2, axis=1)[:, -2] - own.max(1)
    spread = np.where(valid, np.ptp(committee[:, K], axis=0), -np.inf).max(1)
    weak = (P.T.blocks(v)[:, :, None] * h[K]).sum(1) - own.max(1)
    head = split(count, B)
    p = resolve(head)
    first, last = resolve(head, HIGH), resolve(head, ~HIGH)
    style_count = (p * HIGH).sum(0)
    matched = np.where(HIGH, style_count, B - style_count) / (N // 2)
    policies = dict(head=p, many=first, few=last, matched=matched,
                    within=resolve(split(count, B, loss)), loss=resolve(split(loss, B)),
                    close=resolve(split(close, B)), spread=resolve(split(spread, B)),
                    weak=resolve(split(weak, B)))
    orig_scores = dict(disagree=count, alternate=loss, tie=close, spread=spread, weak=weak)
    marks = (y.max(1) - P.T.play(chosen, y)).astype(float)
    assert np.isin(marks, [0., 1.]).all() and marks.sum() > 0

    def caught(w):
        return (w * marks).sum() / marks.sum()

    row = {name: caught(w) for name, w in policies.items()}
    for name, rank in orig_scores.items():
        above, tied, left = split(rank, B)
        stable = above | (tied & (tied.cumsum(0) <= left))
        assert (stable.sum(0) == B).all()
        assert np.isclose(caught(stable), original[name][K], atol=3e-8, rtol=0.)
        row["old_" + name] = float(original[name][K])
    # The style effect is shifted checks times a difference in error rates.
    def rate(mask):
        return (mask * marks).sum(0) / np.maximum(mask.sum(0), 1)

    difference = rate(head[1] & HIGH) - rate(head[1] & ~HIGH)
    delta = ((first - p) * HIGH).sum(0)
    assert np.isclose(caught(first) - caught(p), delta @ difference / marks.sum())
    row["high_if_ordered"] = (first * HIGH).sum(0).mean() / B
    row["high_if_random"] = style_count.mean() / B
    row["boundary_share"] = np.where(head[1].sum(0) > head[2], head[2], 0).mean() / B
    row["unopposed"] = (p * (count == 0)).sum(0).mean() / B
    return row


def replay(args):
    n, i, folder = args
    rows = []

    def collect(*args):
        original = AUDIT(*args)
        rows.append(score(*args, original))
        return original

    # Run the original panel unchanged, reading scores as they pass through.
    with patch.object(P, "audit", collect):
        P.trial((n, i, Path(folder) / f"{n}_{i}.bin"))
    assert len(rows) == 2
    return dict(n=n, i=i, **{key: np.mean([r[key] for r in rows]) for key in rows[0]})


def verify(rows):
    with (ROOT / "pool_blocks.csv").open(newline="") as f:
        ref = {(int(r["n"]), int(r["i"])): r for r in csv.DictReader(f)}
    err = []
    for row in rows:
        r = ref[row["n"], row["i"]]
        d, a, c = (row[k] for k in ("old_disagree", "old_alternate", "old_tie"))
        for key, gap in [("disagreement above random", d - UNIFORM),
                         ("predicted regret vs tie", a - c),
                         ("predicted regret vs disagreement", a - d)]:
            err.append(abs(float(r[key]) - gap))
    print("Largest saved panel contrast error", max(err))
    assert max(err) < 1e-7
    if len(rows) == len(ref):
        with (ROOT / "pool.csv").open(newline="") as f:
            for r in csv.DictReader(f):
                if r["teacher"] == "cover":
                    for key in ("disagree", "alternate", "tie", "weak", "spread"):
                        mean = np.mean([x["old_" + key] for x in rows if x["n"] == int(r["n"])])
                        assert abs(mean - float(r[key])) < 1e-7


def review(path):
    """Post-replay diagnostics. Read the saved table and regenerate only labels."""
    from scipy.stats import t
    rows = np.genfromtxt(path, delimiter=",", names=True)
    pairs = [("head", "old_disagree"), ("many", "few"), ("head", "matched"),
             ("loss", "head"), ("within", "head"), ("loss", "within")]
    total = np.zeros((2, 4))
    for n in P.PIECES:
        data = rows[rows["n"] == n]
        assert len(data) == 64
        print(n, {k: round(100 * data[k].mean(), 5) for k in rows.dtype.names[2:]})
        for a, b in pairs:
            x = 100 * (data[a] - data[b])
            err = t.isf(.025/12, 63) * x.std(ddof=1) / 8
            print(a, "-", b, x.mean(), x.mean() - err, x.mean() + err, "positive", sum(x > 0))
        for row in data:
            i = int(row["i"])

            def draw(k, size, style):
                key = int(np.random.SeedSequence([113245, int(n), i, k]).generate_state(1)[0])
                z = P.generate(int(n), size, 7, key, style)[2]
                return z, P.A.read(z, P.TASKS)

            word, labels = draw(84, P.ENROLL, 0)
            silent = np.all(P.T.centered(labels, P.T.blocks(word)) == 0, axis=(0, 1))
            assert np.isclose(row["unopposed"], silent.mean())
            for k, old in [("loss", "alternate"), ("close", "tie"),
                           ("weak", "weak"), ("spread", "spread")]:
                assert (abs(row[k] - row["old_" + old]) > 1e-7) == silent.any()
            for j in np.flatnonzero(silent):
                print("Zero target", n, i, P.TASKS[j])
                assert n == 26 and P.TASKS[j] == 4 and not labels[:, :, j].any()
                for ix, style in enumerate([1, -1]):
                    test, y = draw(85 + ix, N // 2, style)
                    good = y[:, :, j]
                    best = good.max(1)
                    varied = best > np.where(test != 0, good, np.inf).min(1)
                    regret = best - good[:, 0]
                    total[ix] += [best.sum(), varied.sum(), regret.sum(), len(good)]
    print("Forceable, informative, first-move errors, decisions. Many then few", total)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path, help="new output CSV, or a saved one for review")
    parser.add_argument("--review", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    check()
    if args.review:
        return review(args.output)
    if args.output.exists():
        raise FileExistsError(args.output)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as folder:
        todo = [(n, i, folder) for i in range(3040, 3041 if args.smoke else 3104)
                for n in P.PIECES]
        with concurrent.futures.ProcessPoolExecutor(args.workers) as executor:
            rows = list(executor.map(replay, todo))
    verify(rows)
    table(args.output, rows)


if __name__ == "__main__":
    main()

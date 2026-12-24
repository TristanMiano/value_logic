"""Disclosure before inspection. P7-C013, Codex (GPT-6). Run: python post.py DIR"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.stats import beta

B, F, D = .48, 1.60, .60
FEES = np.array([.014, .009])[:, None]
AUTO = .0025
DISTRICTS, ROUNDS, DAYS, REVIEW = 256, 12, 16384, 32768
STEPS = (0, 1, 2, 4, 8, 12)


def world(rng, n, k):
    # 0 = empty, 1 = ordinary, 2 and 3 = specialties.
    p = 2. ** -k
    draws = rng.random(n)
    day = (draws >= p).astype(int) + (draws >= p + (1-p)/3) + (draws >= p + 2*(1-p)/3)
    return day, F * rng.random((n, 2))


def rules(empty, ordinary):
    # Empirical masses include the condition that the other worker did
    # not post. Relevant gross scores at quote u, up to a common amount:
    # post: ordinary*(B-u)-z, silent/buy: ordinary*(B-u)-empty*u, skip: 0.
    assert np.all(empty > 0) and np.all(ordinary > 0)
    theta = B * ordinary / (ordinary + empty)
    return FEES / empty, B - FEES / ordinary, theta


def post_rate(policy):
    lo, hi, _ = policy
    return np.maximum(hi-lo, 0.) / F


def registers(u, policy):
    lo, hi, _ = policy
    return (lo < u) & (u < hi)


def develop(rng, k):
    # Columns are private buyers. Rows are matched fee regimes.
    trials = np.zeros((2, 2, 2), int)  # kind of day, fee, buyer
    all_days = np.zeros(2, int)
    trace = [np.tile([B/F, 0.], (2, 1))]
    for step in range(1, ROUNDS+1):
        day, price = world(rng, DAYS, k)
        if step == 1:
            post = np.zeros((DAYS, 2, 2), bool)
            post[:, :, 0] = (price[:, :1] < B)
        else:
            post = registers(price[:, None, :], rule)
        for i in range(2):
            mask = day == i
            # Re-price all transactions after settlement. When the peer
            # posted, our own post incurs the fee without changing earnings.
            trials[i] += (~post[mask, :, ::-1]).sum(axis=0)
            all_days[i] += mask.sum()
        rule = rules(*(trials / (step * DAYS)))
        if step in STEPS:
            trace.append(post_rate(rule))
    # Rivals misperceive their peers as never disclosing.
    alone = rules(*(all_days / (ROUNDS * DAYS)))
    return rule, np.stack(trace), post_rate(alone)[:, 0]


def service(day, price, flags, theta):
    # Only the inspector sees the day. If both register, use the first.
    # flags is (date, fee arm, participant). Automatic uses low quotes.
    ordinary_grade = np.where(flags[:, :, 0], 1, np.where(flags[:, :, 1], 2, 0))
    grade = np.where(day[:, None] == 1, ordinary_grade,
                     np.maximum(day[:, None]-1, 0))[:, :, None]
    notified = flags.any(-1, keepdims=True)
    own = grade == np.array([1, 2])
    u = price[:, None, :]
    low_buy = (grade > 0) | ((~notified) & (u < theta))
    buy = np.where(u < B, low_buy, own & (u < B+D))
    value = B * (day[:, None] > 0) + D * (day[:, None] == np.array([2, 3]))
    return np.where(buy, value[:, None, :]-u, 0.), value


def automatic(day, price):
    income, value = service(day, price, price[:, None, :] < B, 0.)
    assert np.array_equal(income[:, 0], np.maximum(0, value-price))
    return income


def vote(rng, k, rule):
    day, price = world(rng, REVIEW, k)
    post = registers(price[:, None, :], rule)
    receipts, _ = service(day, price, post, rule[2])
    actual = receipts - FEES * post
    paired = automatic(day, price) - actual
    assert paired.min() >= -1.e-14
    separate = automatic(*world(rng, REVIEW, k)) - actual
    return paired.mean(0), separate.mean(0)


def deploy(k, rule):
    # Exact loss under the true law, outside the learner. The registration
    # interval, if nonempty, straddles the pooled bid. Remaining error tails
    # have lengths bottom and top. Each error grows linearly from an end.
    p = 2. ** -k
    s = (1-p)/3
    lo, hi, theta = rule
    bottom = np.minimum(lo, theta)
    top = B - np.maximum(hi, theta)
    x = post_rate(rule)
    return FEES*x + (1-x[:, ::-1]) * (p*bottom**2+s*top**2)/(2*F)


def reversal(v):
    return bool((v[0] > AUTO).all() and (v[1] <= AUTO).all())


def district(d):
    cells, rows, path = {}, [], []
    for k in (3, 4, 5):
        rule, track, naive = develop(np.random.default_rng([136401, d, k, 0]), k)
        paired, separate = vote(np.random.default_rng([136401, d, k, 1]), k, rule)
        loss = deploy(k, rule)
        rate = post_rate(rule)
        cells[k] = (rule, rate, naive, paired, separate)
        for j, z in enumerate(FEES[:, 0]):
            rows.append([d, k, z, *rate[j], *rule[2][j], naive[j], *loss[j],
                         *paired[j], *separate[j]])
        path.append(track)
    r4, x4, alone, v4, i4 = cells[4]
    r5, x5, _, v5, _ = cells[5]
    four = (~registers(.20, r4) & registers(.30, r4))[0].all()
    five = ((~registers(.30, r5)) & (r5[2] > .30))[0].all()
    results = [reversal(cells[3][3]), reversal(v4),
               (v5 <= AUTO).all() and (x5[1] > .04).all(),
               four and five, (x4[0] <= alone[0]-.01).all(),
               reversal(v4) and not reversal(i4)]
    return rows, np.stack(path), results, reversal(i4)


def write(path, header, rows):
    with path.open("w", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(header.split())
        for row in rows:
            writer.writerow([f"{x:.10f}" if isinstance(x, (float, np.floating)) else x for x in row])


def run(dest):
    dest.mkdir(parents=True, exist_ok=True)
    panels = [district(d) for d in range(DISTRICTS)]
    allrows = [row for rows, _, _, _ in panels for row in rows]
    write(dest / "districts.csv", "district k fee x0 x1 bid0 bid1 alone loss0 loss1 paired0 paired1 ind0 ind1", allrows)
    trace = np.mean([t for _, t, _, _ in panels], axis=0)
    write(dest / "training.csv", "k round fee x0 x1",
          ([k, t, z, *trace[i, h, j]] for i, k in enumerate((3, 4, 5))
           for h, t in enumerate(STEPS) for j, z in enumerate(FEES[:, 0])))
    tests = np.array([r for _, _, r, _ in panels])
    forecasts = []
    for i, (col, margin) in enumerate(zip(tests.T, (.75, .85, .90, .65, .85, .50)), start=1):
        n, a = int(col.sum()), .025/6
        lo = beta.ppf(a, n, DISTRICTS-n+1) if n else 0.
        hi = beta.isf(a, n+1, DISTRICTS-n) if n < DISTRICTS else 1.
        forecasts.append([i, n, n/DISTRICTS, lo, hi, margin, int(lo > margin)])
    write(dest / "tests.csv", "test districts fraction lower upper margin pass", forecasts)
    other = np.array([v for _, _, _, v in panels])
    print("Full reversal at four uses. Paired rows, independent columns, no then yes.")
    print(np.bincount(2*tests[:, 1]+other, minlength=4).reshape(2, 2))
    print((dest / "tests.csv").read_text())


if __name__ == "__main__":
    run(Path(sys.argv[1]))

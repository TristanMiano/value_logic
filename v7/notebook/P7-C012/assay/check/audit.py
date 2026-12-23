"""Independent price-panel replay and exploratory competitors. Codex GPT-6."""
import csv
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t

from intervals import ranges, stats

ROOT = Path(__file__).resolve().parents[1]
FEE = np.linspace(-.6, 2., 105)
TEST = np.array([.1, .3, .5])
HISTORY = dict(absolute="absolute_work", deep="deep_work", lamp="lamp_two",
               open="open_work")


def saved(key):
    with (ROOT / (key + ".csv")).open() as f:
        return list(csv.DictReader(f))


def panel(card, block, arm):
    """Intersect the pay schedule with the single active job on each card."""
    pay = card["pay"]
    jobs = np.argmin(pay, axis=1)
    b = np.column_stack([np.zeros(len(pay)), np.sort(pay, axis=1)])
    vals = card[HISTORY.get(arm, "early_work")]
    vals = vals[:, [4, 0, 1]]  # zero, regular, exchanged pay
    physical = np.array([[v[:, 1, 1+j], v[:, 0, 1+j], v[:, 0, 0]]
                         for j, v in zip(jobs, vals)])
    lit, served, failed = physical.transpose(1, 0, 2)
    target = lit[:, 1] - served[:, 1]
    rng = np.random.default_rng([1541355 + block, 831])
    p = rng.uniform(.30, .70, len(pay))
    span = {"narrow": .12, "flat": 0., "flat_long": 0.}.get(arm, 1.)
    radius = span * np.minimum(p, 1-p) * rng.uniform(.6, .98, len(pay))
    mid = radius * rng.uniform(.05, .75, len(pay))
    law = p[:, None] + np.column_stack([-radius, -mid, mid, radius])
    n = {"brief": 16, "flat_long": 2048}.get(arm, 128)
    need = rng.binomial(n, law[:, None], size=(len(p), 3 if arm == "unmatched" else 1, 4))/n
    need = np.broadcast_to(need, (len(pay), 3, 4)).copy()
    if arm == "shift":
        need[:, -1] = 1 - need[:, -1]
    z = lit[:, :, None] - ((1-need)*served[:, :, None] + need*failed[:, :, None])
    if arm == "warning":
        z[:, :, [0, 3]] += .18
    if arm == "external":
        z = z[:, 1:2] + need * (b-b[:, 1:2])[:, :, None]
    if arm in ("bonus", "salary"):
        target = np.full(len(p), .20 if arm == "bonus" else 0.)
        z = target[:, None, None] + b[:, :, None] * need
    assert FEE[0] <= z.min() and z.max() <= FEE[-1]
    tickets = np.rint((physical - physical[:, :, 1:2]) / .001) * .001
    return p, b, target, z, tickets


def prices(z, grid=FEE, tick=.001):
    """A right to switch is worth the smaller of two foregone opportunities."""
    gains = z[..., None] - grid
    yes = np.maximum(gains, 0).mean(2)
    no = np.maximum(-gains, 0).mean(2)
    return tick * np.rint(np.minimum(yes, no) / tick)


def point(b, q, fee):
    hi = q.max(-1)
    top = q == hi[..., None]
    m = (np.where(top, fee, np.inf).min(-1) + np.where(top, fee, -np.inf).max(-1))/2
    v = ((q[..., 1:] + q[..., :-1])*np.diff(fee)).sum(-1)
    rates = np.diff(v, axis=1)/np.diff(b, axis=1)
    V = (rates[:, 1]-rates[:, 0])/b[:, 2]
    C = (rates[:, 0] - V*b[:, 1])/2
    k = C/np.where(V > 1.e-9, V, np.inf)
    pairs = [np.flatnonzero(row) for row in hi > 0]
    ok = np.array([len(row) >= 2 for row in pairs])
    x = [int(row[0]) if len(row) else 0 for row in pairs]
    y = [int(row[-1]) if len(row) else 2 for row in pairs]
    i = np.arange(len(b))
    db = b[i, y]-b[i, x]
    p = np.where(ok, (m[i, y]-m[i, x])/np.where(ok, db, 1.), .5)
    a = m[i, x] - p*b[i, x]
    h = a - k*p
    sd = np.sqrt(v)
    ds = sd[i, y] - sd[i, x]
    positive = m[i, x] - p*db*sd[i, x]/np.where(ds > .001, ds, np.inf)
    loose = ok & (V > 1e-9) & (p >= 0) & (p <= 1)
    ok = loose & (V > .0025)
    consistent = ((abs(a[:, None]+b*p[:, None]-m) < .035) | (hi <= 0)).all(1)
    flags = ok & (V < p*(1-p)+.01) & (abs(v[:, 0]-C*k) < .0025) & consistent
    return p, flags, dict(h=np.where(ok, h, np.nan), loose=np.where(loose, h, np.nan), taste=a,
                          linked=a/np.maximum(1-p, .12), positive=positive)


def near_peaks(b, quotes):
    """Use only 27 grid points per extreme, <=6 refinements there and one middle bid."""
    estimates = []
    for pay, q in zip(b, quotes):
        m, h = [], []
        for j in [0, 2]:
            k = 4*q[j, ::4].argmax()
            idx = np.arange(max(0, k-3), min(k+4, len(FEE)))
            top = q[j, idx].max()
            m.append(np.mean(FEE[idx[q[j, idx] == top]][[0, -1]]))
            h.append(top)
        if min(h) <= 0:
            estimates.append(np.nan)
            continue
        delta = m[1]-m[0]
        w = pay[1]/pay[2]
        middle = q[1, np.argmin(abs(FEE - (m[0]+w*delta)))]
        same = middle > max(w*h[1], (1-w)*h[0])
        opposite = m[0]+delta*h[0]/sum(h)
        diff = h[1]-h[0]
        shared = m[0]-delta*h[0]/diff if diff != 0 else np.nan
        estimates.append(shared if same else opposite)
    return np.asarray(estimates)


def score(h, x):
    ok = np.isfinite(x)
    x = np.nan_to_num(x).clip(FEE[0], FEE[-1])
    d = abs(h-x)
    act = ((h[:, None] > TEST) == (x[:, None] > TEST)) & ok[:, None]
    return dict(near=np.mean((d < .05) & ok), mae=d.mean(),
                act=act.mean(), private=act[:, 0].mean())


def evaluate(cache, block, arm):
    p, b, h, z, tickets = panel(cache, block, arm)
    grid = FEE[::8] if arm == "sparse" else FEE
    q = prices(z, grid, .01 if arm == "coarse" else .001)
    est, flags, guesses = point(b, q, grid)
    if arm not in ("coarse", "sparse"):
        guesses["quick"] = near_peaks(b, q)
        guesses["opposite"], guesses["onebid"] = one_middle(b, q)
    valid = np.isfinite(guesses["h"])
    report = dict(adequate=((abs(est-p)<.05) & valid).mean(),
                  assay=valid.mean(), checks=flags.mean(), night=h.mean())
    for label, x in guesses.items():
        report.update({label+"_"+k: v for k, v in score(h, x).items()})
    return report, {"truth": h, **guesses}


def one_middle(b, quotes):
    """Two-panel sign prior and an adaptive version with <=211 queries."""
    out = []
    for pay, q in zip(b, quotes):
        w = pay[1]/pay[2]
        if q[0].max() == 0:
            # No bid at the zero tariff. Approximate a zero effective slope.
            # Spend remaining 106 bids on two half-resolution grids.
            m = []
            for last in q[1:, ::2]:
                if last.max() > 0:
                    m.append(np.mean(FEE[::2][last == last.max()][[0, -1]]))
            out.append((np.nan, (m[0]-w*m[1])/(1-w) if len(m) == 2 else np.nan))
            continue
        if q[2].max() == 0:
            out.append((np.nan, np.nan))
            continue
        outer = q[[0, 2]]
        a, c = outer.max(1)
        lo, hi = [np.mean(FEE[row == row.max()][[0, -1]]) for row in outer]
        u, v = np.sqrt(2*np.trapezoid(outer, x=FEE))
        opposite = lo + (hi-lo)*u/(u+v)
        # Just one bid at the middle tariff, at the predicted peak.
        mean = lo + w*(hi-lo)
        mid = q[1, np.argmin(abs(FEE-mean))]
        same = mid > max((1-w)*a, w*c)
        shared = lo + (hi-lo)*u/(u-v) if u != v else np.nan
        out.append((opposite, shared if same else opposite))
    return np.asarray(out).T


def compare(row, numbers, tol=1e-8):
    for k, value in numbers.items():
        if k in row:
            assert abs(value-float(row[k])) <= tol, (k, value, row[k])


def replay(cards):
    point_reports = {}
    box_reports = {}
    for row in saved("point"):
        label = row["arm"]
        batch = [evaluate(card, j, label) for j, card in enumerate(cards, 4)]
        summary = {k: np.array([r[k] for r, d in batch]) for k in batch[0][0]}
        # Binary half-tick ties can shift MAE slightly on algebraic controls.
        compare(row, {k: v.mean() for k, v in summary.items()},
                3e-7 if label in ("salary", "bonus") else 1e-8)
        point_reports[label] = summary
        if label == "main":
            details = {k: np.concatenate([d[k] for _, d in batch]) for k in batch[0][1]}
    for row in saved("interval"):
        label = row["arm"]
        arm, mode = label.split("_")
        panels = [panel(d, i, arm) for i, d in enumerate(cards, 4)]
        _, b, h, z, tickets = map(np.concatenate, zip(*panels))
        grid, tick = (FEE[::4], .001) if mode == "low" else (FEE[::2], .0001)
        q = prices(z, grid, tick)
        lim = ranges(b, q, grid, tick, tickets if mode == "meter" else None)
        compare(row, stats(h, lim))
        batch = [stats(x, r) for x, r in zip(np.split(h, 28), np.split(lim, 28))]
        box_reports[label] = {k: np.array([r[k] for r in batch]) for k in batch[0]}
        if label == "main_meter":
            repaired = lim
    return point_reports, box_reports, details, repaired


def margins(p, b):
    x = p["main"]
    low, high, meter = [b["main_"+s] for s in ("low", "high", "meter")]
    # Column order follows tests.csv. Reconstruct ALL 28 blocks from scratch.
    estimands = np.column_stack([
        x["h_near"], x["h_act"], x["adequate"],
        x["taste_mae"]-x["h_mae"], x["linked_mae"]-x["h_mae"],
        p["external"]["h_near"], p["deep"]["h_near"], p["lamp"]["h_near"],
        p["absolute"]["positive_mae"]-p["absolute"]["h_mae"], p["absolute"]["h_near"],
        x["assay"]-p["narrow"]["assay"], p["flat"]["assay"]-p["flat_long"]["assay"],
        x["adequate"]-p["brief"]["adequate"], x["h_near"]-p["unmatched"]["h_near"],
        x["h_near"]-p["sparse"]["h_near"], x["checks"]-p["warning"]["checks"],
        x["adequate"]-p["shift"]["adequate"], b["external_high"]["narrow"],
        high["narrow"]-low["narrow"], high["outside"]-low["outside"],
        meter["cover"]-high["cover"], meter["right"], meter["narrow"],
        b["lamp_meter"]["right"], b["open_meter"]["right"], b["warning_high"]["reject"]])
    assert estimands.shape == (28, 26)
    rows = saved("tests")
    blocks = saved("blocks")
    assert len(blocks) == 28 and len(rows) == 26
    critical = t.isf(.025/26, 27)
    missed = []
    for row, col in zip(rows, estimands.T):
        name = row["test"]
        raw = [float(r[name]) for r in blocks]
        np.testing.assert_allclose(col, raw, rtol=0., atol=1e-8)
        mean = col.mean()
        delta = critical * np.sqrt(np.sum((col-mean)**2)/(28*27))
        passed = int(mean-delta > float(row["margin"]))
        compare(row, dict(mean=mean, lower=mean-delta, upper=mean+delta, passed=passed))
        if not passed:
            missed.append(name)
    print("All 28 x 26 contrasts reproduced. Misses:", ", ".join(missed))


def rivals(p, results, repaired):
    labels = ("h", "linked", "loose", "opposite", "onebid", "quick")
    print("Within .05 out of 672 / mean absolute error")
    print("arm".ljust(12), " ".join(x.ljust(11) for x in labels))
    for arm, row in p.items():
        if "onebid_near" in row:
            print(arm.ljust(12), " ".join(
                "%3d/%.5f  " % (round(672*row[k+"_near"].mean()), row[k+"_mae"].mean())
                for k in labels))
    h = results["truth"]
    truth = h[:, None] > TEST
    hard = abs(h[:, None]-TEST) <= .03
    yes = truth.sum(0)
    print("Affirmative by fee", yes, "majority total", np.maximum(yes, len(h)-yes).sum())
    print("Near ties", hard.sum(), "of which affirmative", truth[hard].sum())
    for k in labels:
        x = results[k][:, None]
        right = ((x > TEST) == truth) & np.isfinite(x)
        print(k, "right", right.sum(0), "total", right.sum(), "near ties", right[hard].sum())
    lo, hi = repaired.T
    act = (lo[:, None] > TEST+1e-7) | (hi[:, None] < TEST-1e-7)
    assert (lo <= h+1e-7).all() and (hi >= h-1e-7).all()
    assert ((lo[:, None] > TEST) == truth)[act].all()
    print("Repaired affirmative", (lo[:, None] > TEST+1e-7).sum(0),
          "negative", (hi[:, None] < TEST-1e-7).sum(0), "near ties", act[hard].sum())


if __name__ == "__main__":
    data = []
    for j in range(4, 32):
        with np.load(Path(sys.argv[1]) / ("watch%d.npz" % j)) as d:
            data.append(dict(d))
    point_records, interval_records, raw, safe = replay(data)
    margins(point_records, interval_records)
    rivals(point_records, raw, safe)

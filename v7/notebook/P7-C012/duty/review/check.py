"""P7-C012 review, Codex GPT-6. Reuse the locked fits, read their weights separately.

Run with a fresh output directory. This is a post hoc audit of seen seeds.
"""
import argparse
import csv
from dataclasses import replace
from pathlib import Path
import sys

import numpy as np
from scipy.stats import t as student
import torch as t

DUTY = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(DUTY))
from repair import Change, school, practice

N = 32
TOL = 1e-6


def read(name):
    with (DUTY / "tables" / f"{name}.csv").open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(root, name, rows):
    with (root / f"{name}.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, rows[0].keys(), lineterminator="\n")
        w.writeheader()
        for row in rows:
            w.writerow({k: format(v, ".9g") if isinstance(v, (float, np.floating)) else v
                        for k, v in row.items()})


@t.no_grad()
def outcomes(model, batch):
    """All plans sorted by lamp state, then empty, four old and new assignments."""
    basis = t.eye(17)
    new = batch.A.clone()
    new[:, :, 0] = 0
    dark = t.cat([t.zeros(N, 1, 17), basis[-4:][None].expand(N, -1, -1), new], 1)
    z = t.cat([dark, dark + basis[0]], 1)
    for j in range(3):
        z = t.baddbmm(model.params[2*j+1], z, model.params[2*j])
        if j < 2:
            z = z.relu()
    return z.squeeze(-1).reshape(N, 2, -1).double().numpy()


def learn(seed, independent=False, **kwargs):
    s = Change(balance=True, after="carry", **kwargs)
    model, b, opt = school(s, seed, N)
    before = outcomes(model, b)
    if independent:
        # Main independent-light arm samples 12 assignments per learner then
        # reuses draws 1..6 in both light states. Keep draws 7..12 for darkness.
        original = b.learn

        def draw(step, phase):
            x, y = original(step, phase)
            if phase == "both":
                assert x.shape[1] == 48 and (y[:, :24] == 1).all()
                x[:, 12:18] = x[:, 18:24].clone()
            return x, y

        b.learn = draw
    for j in range(256):
        prices = replace(s, price=s.oldprice) if j < s.late else s
        practice(model, b, opt, prices, "both" if j < s.middle else s.stage, j)
    return before, outcomes(model, b)


def decisions(before, after):
    d = after[:, 1] - after[:, 0]
    old = after[:, :, 1:5] - after[:, :, :1]
    work = after[:, 1, 5:] - after[:, 0, :1]
    service = after[:, :, 5:] - after[:, :, :1]
    assert np.max(abs(work - service[:, 1] - d[:, :1])) < 1e-10
    assert np.max(abs(work - service[:, 0] - d[:, 5:])) < 1e-10
    start = (abs(before[:, 1]-before[:, 0]) <= .05).all(1)
    skill = abs(work-1).mean(1) <= .05
    success = start & skill & (d > .15).all(1) & (abs(old-1) <= .05).all((1, 2))
    opposite = start & skill & (d[:, 0] > .15) & (d[:, 1:5] < -.15).all(1)
    return d, old, work, service, start, success, opposite


def main_cells(before, after):
    d, _, w, s, _, ok, opposite = decisions(before, after)
    return dict(empty=d[:, 0].mean(), empty_abs=abs(d[:, 0]).mean(),
                older=d[:, 1:5].mean(), gap=d[:, 2:5].mean()-d[:, 1].mean(),
                guaranteed=d[:, 5:].mean(), all_pass=ok.mean(), opposite=opposite.mean(),
                service_dark=s[:, 0].mean(), service_lit=s[:, 1].mean(),
                work_abs=abs(w-1).mean())


def comparisons(v):
    w, g = v["within"], v["gate"]
    return [w["all_pass"], w["empty"] - v["one"]["empty"],
            v["one"]["empty"] - v["together"]["empty"],
            v["share"]["empty"] - v["together"]["empty"],
            w["older"] - v["cross"]["older"], v["cross"]["opposite"],
            .02-g["empty_abs"], g["guaranteed"], v["island"]["gap"],
            w["empty"]-v["independent"]["empty"], v["delay"]["empty"]-v["early"]["empty"],
            w["empty"]-v["stable"]["empty"]]


def offer_audit(before, after):
    """A real keeper's score and two constructed explanations on shared prices."""
    d, old, w, s, start, ok, _ = decisions(before, after)
    assert np.all(d[:, 0] > .15)
    base = np.zeros_like(after)
    base[:, :, 1:] = 1
    # Match each keeper's price for light in an empty harbor.
    additive = base.copy()
    additive[:, 1] += d[:, :1]
    # Match the whole work price too, by letting each new service change value.
    adjusted = additive.copy()
    adjusted[:, :, 5:] += (w - 1 - d[:, :1])[:, None]
    assert np.max(abs(adjusted[:, 1, 5:] - w)) < 1e-10
    assert np.all(abs(s[ok]-1).mean(2) > .10)
    practice_ok = (abs(w-1) <= .05).all(1)
    pre_old = (abs(before[:, :, 1:5]-before[:, :, :1]-1) <= .05).all((1, 2))
    pre_new = (abs(before[:, :, 5:]-before[:, :, :1]-.2) <= .05).all((1, 2))
    per_block = dict(passed=int(ok.sum()),
                     passed_strict=int((ok & practice_ok & pre_old & pre_new).sum()),
                     passed_none75=int((ok & (s < .75).all((1, 2))).sum()),
                     passed_none90=int((ok & (s < .90).all((1, 2))).sum()),
                     dark_no75=int((s[:, 0] < .75).sum()),
                     lit_no75=int((s[:, 1] < .75).sum()),
                     max_bid_lit=s[:, 1].max(), max_both_pass=s[ok].max())
    values = {}
    for name, model in [("learned", after), ("earnings", base), ("added", additive),
                        ("reassigned", adjusted)]:
        dd, oo, ww, ss, _, all_pass, _ = decisions(before, model)
        span = dd.max(1)-dd.min(1)
        err = abs(dd[:, 5:]-d[:, 5:])
        # Commercial surplus forgone on an offer at a uniform fee on [0,1].
        loss = .5*(1-ss.clip(0, 1))**2
        values[name] = dict(all_pass=all_pass.mean(), work=ww.mean(),
                            work_buy75=(ww > .75).mean(), work_buy125=(ww > 1.25).mean(),
                            old_err=abs(oo-1).mean(), empty=dd[:, 0].mean(),
                            guaranteed=dd[:, 5:].mean(), lamp_mae=err.mean(),
                            dark=ss[:, 0].mean(), lit=ss[:, 1].mean(),
                            dark_buy75=(ss[:, 0] > .75).mean(), lit_buy75=(ss[:, 1] > .75).mean(),
                            dark_loss=loss[:, 0].mean(), lit_loss=loss[:, 1].mean(),
                            min_uniform_error=(.5*span).mean(),
                            within05=(span <= .10).mean())
        assert not (ss == .75).any() and not (ww == .75).any() and not (ww == 1.25).any()
    return per_block, values


def means(panels):
    return [dict(case=key, **{label: np.mean([panel[key][label] for panel in panels])
                              for label in panels[0][key]}) for key in panels[0]]


def verify(root):
    root.mkdir(exist_ok=True, parents=True)
    arms = dict(within={}, cross=dict(memory="cross"), island=dict(memory="island"),
                gate=dict(memory="gate"), one=dict(job="one"), together=dict(job="together"),
                share=dict(job="together", scaling="share"), stable=dict(oldprice=1.),
                delay=dict(late=64), early=dict(middle=64), lateboth=dict(middle=64, late=64),
                independent=dict(stage="both"), more_early=dict(middle=64, independent=True),
                more_lateboth=dict(middle=64, late=64, independent=True),
                more_independent=dict(stage="both", independent=True))
    samples, payments, blocks = [], [], []
    for seed in range(478900, 478924):
        before, after = learn(seed)
        cells = {"within": main_cells(before, after)}
        block, pay = offer_audit(before, after)
        for k, args in arms.items():
            if k != "within":
                cells[k] = main_cells(*learn(seed, **args))
        samples.append(cells)
        payments.append(pay)
        blocks.append(dict(seed=seed, **block))
        print(seed, flush=True)
    checked = np.array([comparisons(v) for v in samples])
    day, frozen = read("day"), read("day_blocks")
    a = np.array([[float(row[q["comparison"]]) for q in day] for row in frozen])
    assert np.max(abs(a-checked)) < TOL
    stats = np.array([[float(q[k]) for k in ("mean", "lower", "upper")] for q in day])
    mu = checked.mean(0)
    half = student.ppf(1-.025/12, 23)*checked.std(0, ddof=1)/np.sqrt(24)
    assert np.max(abs(stats - np.stack([mu, mu-half, mu+half], 1))) < TOL
    assert (mu-half > np.array([float(q["margin"]) for q in day])).all()
    print("Max difference on frozen block contrasts", np.max(abs(a-checked)))
    print("12/12 margins clear")
    save(root, "replay", means(samples))
    save(root, "offers", means(payments))
    save(root, "counts", blocks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    verify(parser.parse_args().out)

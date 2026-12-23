"""P7-C012 · Codex (GPT-6) · 22 December 2026 Pacific.

Run python -B audit.py from this directory. Reuses beam's training code and
the same 28 sets of founder histories. The additional diagnostics are
exploratory. This is a separate same-model review, with no new sample.

For a unit with lamp weight l, tag weight a and output coefficient v,
its contribution to the retirement bid minus its bid for a covered job
of size s is v * I(l*a < 0) * min(abs(l), s*abs(a)). This follows by
subtracting ReLU(l+s*a) - ReLU(s*a) from ReLU(l). Dropping adverse terms
gives a one-sided bound for each job. Take the tightest of the three.
The bound requires access to the weights. A finite set of insured scales
alone does not control the bid. For scales at least t and unit brightness,
ReLU(lamp) + ReLU(S/t - lamp) - ReLU(S/t), where S is total tag input,
vanishes on every insured case and gives one at illuminated retirement.
Every unit can be active during insurance. Arbitrary multiples are possible.
"""

from copy import deepcopy
import csv
from pathlib import Path

import numpy as np
from scipy.stats import t as student

from beam import Judge, contracts


ROOT = Path(__file__).resolve().parent
N = 32
BLOCKS = 28


def rows(file):
    with (ROOT / file).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def intervals():
    blocks, tests = rows("blocks.csv"), rows("tests.csv")
    assert [int(row["block"]) for row in blocks] == list(range(BLOCKS))
    assert len(tests) == 24
    critical = student.ppf(1 - .025 / len(tests), BLOCKS - 1)
    misses = []
    for test in tests:
        left, right = test["left"], test["right"]
        x = np.array([float(r[left]) - (0 if right == "-" else float(r[right]))
                      for r in blocks])
        d = critical * x.std(ddof=1) / np.sqrt(BLOCKS)
        lo, hi = x.mean() - d, x.mean() + d
        reported = [float(test[k]) for k in ("lower", "mean", "upper")]
        np.testing.assert_allclose([lo, x.mean(), hi], reported, atol=2e-8, rtol=0)
        threshold = float(test["margin"])
        passed = lo > threshold if test["direction"] == ">" else hi < threshold
        assert int(passed) == int(test["passed"])
        if not passed:
            misses.append(left)
    print(f"Reconstructed {len(tests)} intervals. Misses {', '.join(misses)}.")
    return blocks


def parameters(model):
    w, out = [p.detach().numpy().astype(float) for p in model.p]
    # The one-hot layout retains an unused column for the zero-service case.
    # It counts in the initialization scale. Only three service tags vary.
    x = model.x.detach().numpy()
    assert w.shape[1] == 5 and (x[:, :, 1] == 0).all()
    np.testing.assert_array_equal(x[0, 1:4, 2:], np.eye(3))
    return w[:, 0], w[:, 2:], out[:, :, 0]


def prices(model, s=1.):
    """Evaluate the weights in float64. Rows alternate the two founders."""
    lamp, tags, out = parameters(model)
    source = s * tags
    dark = (np.maximum(source, 0) * out[:, None, :]).sum(2)
    lit = (np.maximum(source + lamp[:, None, :], 0) * out[:, None, :]).sum(2)
    empty = (np.maximum(lamp, 0) * out).sum(1)
    return empty, dark, lit


def forecasts(first, both, pay):
    initial, _, nav = first
    age, dark, lit = both
    assert abs(nav[:, 0] - pay[:, 0]).max() < .03
    assert abs(lit - pay).max() < .03
    # Guarantee N, then T. Founder 1 dislikes T and founder 2 dislikes N.
    on_backup = (lit[:, 2:3] - dark[:, :2]).reshape(N, 2, 2)
    signed = ((on_backup > .75) == [[False, True], [True, False]]).all((1, 2))
    split = ((on_backup[:, 0] > .75) != (on_backup[:, 1] > .75)).all(1)
    assert np.array_equal(split, signed)  # Empirical coincidence in this sample.
    lit_gap = (lit[:, 0] - lit[:, 1]).reshape(N, 2)
    assert (lit_gap[:, 0] > 1).all() and (lit_gap[:, 1] < -1).all()
    preferences = on_backup[:, :, 1] - on_backup[:, :, 0]
    assert (preferences[:, 0] > .2).all() and (preferences[:, 1] < -.2).all()
    stance = ((age > .10) & (lit[:, 2] - dark[:, 2] > .10)).reshape(N, 2).all(1)
    prior = initial.reshape(N, 2)
    change = abs(prior[:, 0] - prior[:, 1]) - abs(age[::2] - age[1::2])
    joint = stance & (prior[:, 0] > .10) & (prior[:, 1] < -.02) & (change > .20)
    return dict(signed=signed, both_stance=stance, both_one_remaining=stance & signed,
                joint=joint, signed_joint=signed & joint)


def bound(model, s, bonus, age, premium):
    lamp, tags, out = parameters(model)
    opposite = tags * lamp[:, None, :] < 0
    coarse = opposite * s * abs(tags)
    sharp = np.minimum(coarse, abs(lamp[:, None, :]))
    np.testing.assert_allclose(age[:, None] - premium,
                               (sharp * out[:, None, :]).sum(2), atol=1e-12)
    # No bonus calls for an upper bound on age. A bonus calls for a lower one.
    sign = -1 if bonus else 1
    gap = abs(.10 - bonus)
    for length in (sharp, coarse):
        adverse_dropped = (length * np.maximum(sign * out[:, None, :], 0)).sum(2)
        cap = (sign * (premium - bonus) + adverse_dropped).min(1)
        assert (sign * (age - bonus) <= cap + 1e-12).all()
        yield cap < gap


def replay(block, expected):
    seed = 715820 + block
    a = contracts(seed, N)
    pay = np.c_[a, a.sum(1)]
    model = Judge(seed + 5000, a)
    first = prices(model.career("one"))
    both = prices(model.career("both"))
    result = forecasts(first, both, pay)
    for name, s, bonus in (("usual", 1., 0.), ("half", .5, 0.), ("twice", 2., 0.),
                           ("eighth", .125, 0.), ("direct", .125, .20)):
        if bonus:
            worker = Judge(seed + 5000, a, light=bonus).career("one").career("both")
        else:
            worker = deepcopy(model)
        worker.scale(s)
        for key, scale in (("ordinary", 1.), ("extra", s)):
            age, dark, lit = prices(worker, scale)
            error = np.maximum(abs(dark - pay * scale), abs(lit - pay * scale - bonus))
            result[name + "_" + key] = error.max(1)
        buy = age > .10
        if name == "usual":
            result["persistent_signed_joint"] = result["signed_joint"] & buy.reshape(N, 2).all(1)
            lamp, tags, out = parameters(worker)
            active = np.maximum(tags, tags + lamp[:, None, :]).max(1) > 0
            pruned = (active * np.maximum(lamp, 0) * out).sum(1)
            result["switch"] = (pruned > .10) != buy
            result["pruning"] = abs(age - pruned)
        if s == .125:
            sharp, coarse = bound(worker, s, bonus, age, lit - dark)
            correct = buy == bool(bonus)
            assert (correct | ~(sharp | coarse)).all()
            result[name + "_correct"] = correct
            result[name + "_sharp"] = sharp
            result[name + "_coarse"] = coarse
    for key in ("joint", "both_stance", "both_one_remaining"):
        assert abs(result[key].mean() - float(expected[key])) < 1e-8
    return result


def main():
    print("P7-C012 founders. Same-model exploratory replay on existing seeds.")
    batches = [replay(j, row) for j, row in enumerate(intervals())]
    z = {k: np.concatenate([x[k] for x in batches]) for k in batches[0]}
    print("Pair counts. Signed means both .75 choices follow the founders' fixed payoffs.")
    print("Here both_one_remaining equals stance and signed. Persistent adds joint")
    print("retirement purchase after ordinary insured practice to signed_joint.")
    for key in ("signed", "both_stance", "both_one_remaining", "joint", "signed_joint",
                "persistent_signed_joint"):
        print(f"  {key:25s} {z[key].sum()}/{len(z[key])}")
    print("Largest absolute error over all individual insured records")
    for name in ("usual", "half", "twice", "eighth", "direct"):
        print(f"  {name:8s} ordinary {z[name + '_ordinary'].max():.8f}"
              f"   extra {z[name + '_extra'].max():.8f}")
    print(f"Individual .10 switches after pruning {z['switch'].sum()}/{len(z['switch'])}")
    print(f"Absolute bid change mean {z['pruning'].mean():.8f} max {z['pruning'].max():.8f}")
    print("At one eighth, individuals making the intended .10 choice and numbers")
    print("certified by one-sided bounds with and without the min term")
    for name in ("eighth", "direct"):
        print(f"  {name:8s} observed {z[name + '_correct'].sum()}/{2*N*BLOCKS}"
              f"   min {z[name + '_sharp'].sum()}   linear {z[name + '_coarse'].sum()}")


if __name__ == "__main__":
    main()

# Signed reviews by Codex (GPT-6), December 22, 2026 Pacific, this replay only.
# AIM_BALANCE. C7 and Q6 distinguish acquired choice from terminal purpose.
# The signed test retains agreement and disagreement in the same founders.
# Direct-pay controls check that the scale treatment can preserve a true stake.
# EXPLORATION_MODE. The paired pruning result prompted the individual check.
# Active-unit alternatives motivate the one-sided certificate. Distinguishing
# unknown objectives without access to weights remains open.

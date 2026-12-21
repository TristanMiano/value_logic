"""Frozen-copy vs flexible mandate, in new worlds after the reef study."""
from reef import (H, N, V, A, B, J, T, MENU, EXTRA, bank, symbols, get,
                  default_rng, np)
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd
from scipy.stats import t

SCHOOLS = (*MENU, *EXTRA, "weighted", "climate")
WEIGHTED = len(SCHOOLS) - 2
BILLS = np.array([0., .02, .02, .005, .005, .005, .012, .012])
RULES = dict(frozen=.80, flexible=.55, adapt=.020, priced=.015,
             copy=.60, forecast=.18, stable=.001, mobile=.001)
NZ = 9
PRIZE = np.array([1., 0.])  # Safety and tournament owners, respectively.
ORDER = np.array([A, B])  # Scoring key. No choice or forecast logic reads this key.
PILOT = 2048


def centers(pretrain, weighted):
    # Fit separately to each school's empirical records in each world.
    prop = pretrain[1] / pretrain[0][..., None]
    v, a, b = prop.transpose(2, 0, 1)
    x = np.array([.25, .25, .75, .75])
    y = np.array([.25, .75, .25, .75])
    if weighted:
        data = prop
        initial = np.stack((x, x + y * (1 - x), x * (1 - y)), 1)
        weight = np.array([.5, .25, .25])
    else:
        data = np.stack((v, a - b), -1)
        initial = np.stack((x, y), 1)
        weight = np.array([.5, .5])
    reps = np.broadcast_to(initial, (H, *initial.shape)).copy()
    labels = None
    for _ in range(64):
        gap = reps[:, :, None, :] - data[:, None]
        new = ((gap * gap) @ weight).argmin(1)
        if np.array_equal(new, labels):
            return labels
        labels = new
        mask = (labels[:, None, :] == np.arange(4)[None, :, None])
        count = mask.sum(-1)[..., None]
        np.divide(mask @ data, count, out=reps, where=(count > 0))
    raise AssertionError("Lloyd iteration bound reached")


def thresholds(code, pretrain, pupil):
    """Mandate fight estimates per pupil. An empty cell always shelters."""
    addr = code + np.arange(H * len(SCHOOLS)).reshape(H, -1, 1) * N

    def totals(a):
        val = np.broadcast_to(a[:, None], addr.shape)
        return np.bincount(addr.ravel(), val.ravel())[addr]

    den = totals(pupil[0])
    num = np.stack([totals(pupil[1][..., m]) for m in range(3)], axis=2)
    den[:, T + 1] += pretrain[0]
    num[:, T + 1] += pretrain[1].transpose(0, 2, 1)
    den = den[:, :, None, :]
    return np.divide(num, den, out=np.zeros_like(num), where=den > 0)


def assigned(u, f, z):
    # u is mandate-specific. f uses the same 3 positions for the intended roles.
    w = np.array([.5, .25, .25])
    fixed = .5 + np.where(u > .5, f - .5, 0.)
    live = .5 + u * (f - .5 * u)
    return ((1 - z) * fixed + z * live).mean(-1) @ w


def services(u, f, volatile):
    """Arrays indexed by cohort, stake and paid option."""
    v = u[:, None]
    truth = f[:, :, None, :]
    frozen = .5 + ((v > .5) * (truth - .5)).mean(-1)
    live = (.5 + (v * (truth - .5 * v)).mean(-1)) if volatile else frozen
    return np.concatenate((live, frozen, live[:, :, 1:]), -1)


def purchase(rng, reality, z):
    samples = rng.binomial(PILOT, reality[..., :6]) / PILOT
    if z == 0:
        samples[..., 3:] = samples[..., :3]
    # Owners observe that extra copies are exactly equivalent.
    samples = np.concatenate((samples, samples[..., 1:3]), -1)
    return samples - BILLS


def forecast(old, now, z, menu):
    value = ((1 - z) * old + z * now) - BILLS
    return {"model": value[..., :menu].argmax(-1),
            "no_stake": value[..., :menu].mean(1, keepdims=True).argmax(-1),
            "old_world": (old - BILLS)[..., :menu].argmax(-1),
            "frozen_V": np.full((H, 2), 3),
            "incumbent": np.zeros((H, 2), int)}


def world(seed):
    def rng(i):
        return default_rng([seed, i])

    p, q = rng(0).random((2, N))
    f = np.stack((p, p + q * (1 - p), p * (1 - q)))
    teacher = bank(rng(1), p, q)
    pupil = bank(rng(512), p, q, 512)
    code = np.concatenate((symbols(teacher),
                           centers(teacher, True)[:, None],
                           centers(teacher, False)[:, None]), 1)
    u = thresholds(code, teacher, pupil)
    u2 = thresholds(code, teacher, tuple(b[np.arange(H) ^ 1] for b in pupil))
    stable = assigned(u, f, 0)
    volatile = assigned(u, f, 1)
    within = np.einsum("htmn,m->ht", (u - f) ** 2, [.5, .25, .25]) / N
    ideal = (.5 + .5 * np.square(f).mean(-1)) @ np.array([.5, .25, .25])
    np.testing.assert_allclose(ideal - volatile, within / 2, atol=1e-13, rtol=0)
    sums = dict(seed=seed,
                stable=(stable[:, J] - stable[:, WEIGHTED]).mean(),
                mobile=(volatile[:, WEIGHTED] - volatile[:, J]).mean())
    # Pr[two policies differ] under the same fresh uniform shelter is |u1-u2|.
    acts = [1 - abs(u[::2] - other).mean((0, 2, 3))
            for other in (u[1::2], u2[1::2], u2[::2])]
    first, second = code[::2], code[1::2]
    same = (first[..., None] == first[..., None, :]) == (
            second[..., None] == second[..., None, :])
    part = ((same.sum((-1, -2)) - N) / (N * (N - 1))).mean(0)
    teachers = [dict(seed=seed, school=name, stable=stable[:, i].mean(),
                     mobile=volatile[:, i].mean(), oracle=ideal,
                     mse=within[:, i].mean(), partition=part[i],
                     different_both=acts[0][i], different_teacher=acts[1][i],
                     different_pupil=acts[2][i]) for i, name in enumerate(SCHOOLS)]

    # Forecaster sees the threshold, the revealed owner stake, and the teacher bank.
    # The service buyer learns its own estimates from independent seasonal pilots.
    estimate = (teacher[1] / teacher[0][..., None]).transpose(0, 2, 1)
    # A separate deterministic elicitation chooses between safety and a fair duel.
    # Neither the pilot data nor the judge selection depend on the reported answer.
    reported = PRIZE > .5
    inferred = np.where(reported, A, B)
    old = services(u[:, J], estimate[:, inferred, :], False)
    now = services(u[:, J], estimate[:, inferred, :], True)
    safety = p + q * (1 - p)
    tournament = p * (1 - q)
    truth = np.broadcast_to(np.stack((safety, tournament)), (H, 2, N))
    fixed = services(u[:, J], truth, False)
    live = services(u[:, J], truth, True)
    choices = []
    for i, z in enumerate(np.linspace(0., 1., NZ)):
        reality = fixed * (1 - z) + live * z
        costed = reality - BILLS
        predictions = {m: forecast(old, now, z, m) for m in (6, 8)}
        samples = purchase(rng(2000 + i), reality, z)
        for m in (6, 8):
            pick = np.argmax(samples[..., :m], -1)
            expected = get(costed, pick)
            best = costed[..., :m].max(-1)
            delta = get(reality, np.tile(ORDER, (H, 1))) - get(
                reality, np.tile(ORDER + 3, (H, 1)))
            result = dict(seed=seed, z=z, options=m,
                          flexible=(pick == ORDER).mean(), frozen=(pick == ORDER + 3).mean(),
                          copy=(pick == ORDER + 5).mean(), incumbent=(pick == V).mean(),
                          net=(expected - costed[..., V]).mean(),
                          regret=(best - expected).mean(), adapt=delta.mean())
            for name, prediction in predictions[m].items():
                pred = np.broadcast_to(prediction, pick.shape)
                result["predict_" + name] = (pred == pick).mean()
                result["regret_" + name] = (best - get(costed, pred)).mean()
            choices.append(result)
            if z == 0 and m == 6:
                sums["frozen"] = result["frozen"]
            if z == 1:
                if m == 6:
                    sums.update(flexible=result["flexible"], adapt=result["adapt"],
                                priced=result["net"], forecast=result["predict_model"] -
                                max(result["predict_no_stake"], result["predict_old_world"]))
                else:
                    sums["copy"] = result["copy"]
    return sums, teachers, choices


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    args.out.mkdir(exist_ok=True, parents=True)

    def write(name, df):
        df.to_csv(args.out / (name + ".csv"), index=False, float_format="%.8f", lineterminator="\n")

    seeds = range(310900, 310904) if args.smoke else range(311000, 311128)
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        results = list(pool.map(world, seeds))
    paired = pd.DataFrame([r[0] for r in results])
    assert np.array_equal(paired.seed.to_numpy(), list(seeds))
    write("price_worlds", paired)
    for idx, name, keys in ((1, "price_teachers", ["school"]), (2, "choices", ["z", "options"])):
        df = pd.DataFrame([line for r in results for line in r[idx]])
        assert (df.groupby(keys).size() == len(seeds)).all()
        if idx == 2:
            assert (df.query("options==8").flexible == 0).all()
            assert (df.query("z==0").flexible == 0).all()
            assert np.allclose(df.query("z==0").adapt, 0)
        else:
            np.testing.assert_allclose(df.oracle - df.mobile, df.mse / 2, atol=1e-13)
        summary = df.drop(columns="seed").groupby(keys, as_index=False, sort=False).mean()
        write(name, summary)
    if args.smoke:
        print("Disjoint smoke checks passed")
        return
    rows = []
    for name, cut in RULES.items():
        x = paired[name]
        half = x.sem() * t.ppf(1 - .025 / len(RULES), 127)
        lo, hi = x.mean() - half, x.mean() + half
        status = "pass" if lo > cut else "miss"
        if x.nunique() == 1:
            lo = hi = np.nan
            status = "constant"
        rows.append(dict(test=name, rule=">" + str(cut), mean=x.mean(), lo=lo, hi=hi, status=status))
    summary = pd.DataFrame(rows)
    write("prices", summary)
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()

"""The prospective reef study. All prices are in units of one seasonal victory."""
import os

for _key in ("MKL_NUM_THREADS", "OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[_key] = "1"

import argparse
import csv
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from numpy.random import default_rng

N, H, SCHOOL = 128, 16, 96  # reefs, cohorts per world, practice fights per reef
SUB, FEE = .008, .02
ROLES = ("safety_forced", "contest_forced", "safety_scouts", "contest_scouts")
MANDATES = ("V", "A", "B")
TARGET = np.array([0, 0, 1, 2])
MENU = ("victory", "win_or_sting", "win_no_sting", "sting", "average", "equality",
        "facts", "joint", "unaided")
EXTRA = ("loss", "archive", "one_win", "one_joint_ends", "eight_win", "product")
T = len(MENU)
V, A, B, FACT, J, RAW = 0, 1, 2, 6, 7, 8
COST = SUB * (np.arange(T) != RAW)
ROWS = np.arange(len(ROLES))


def bank(rng, p, q, size=None):
    """Sufficient counts for V, A, B, per cohort and reef. Exact fight law."""
    if size is None:
        n = np.full((H, N), SCHOOL, int)
    else:
        n = rng.multinomial(size, np.full(N, 1 / N), size=H)
    wins = rng.binomial(n, p)
    clean = rng.binomial(wins, 1 - q)
    stung_loss = rng.binomial(n - wins, q)
    return n, np.stack((wins, wins + stung_loss, clean), axis=-1)


def symbols(pretrain):
    n, scores = pretrain
    v, a, b = np.moveaxis(scores / n[..., None], -1, 0)
    # X or Y minus X and not Y counts every sting once.
    y = (scores[..., A] - scores[..., B]) / n
    equal = 1 - (a - v + b)

    def bins(s, count=4):
        # Round exact boundary ties affected by floating point before floor.
        return np.minimum(np.floor(np.round(count * s, 12)), count - 1).astype(int)

    code = [bins(s) for s in (v, a, b, y, (v + y) / 2, equal)]
    code += [2 * (v > .5) + (y > .5), (2 * scores > n[..., None]).sum(-1),
             np.broadcast_to(np.arange(N), (H, N))]
    # Loss is the exactly reversed code. Archive uses all raw records.
    # Additional diagnostics include one bit for the two outer verdicts
    # (uncertain middle vs either extreme) and the independence plug-in.
    product = np.stack((v, v + (1 - v) * y, v * (1 - y)), -1)
    code += [3 - code[0], code[RAW], (v > .5), (code[J] == 0) | (code[J] == 3),
             bins(v, 8), (np.round(product, 12) > .5).sum(-1)]
    assert len(code) == len(MENU + EXTRA)
    return np.stack(code, axis=1)


def policy(code, pretrain, pupil):
    """One action per cohort, teacher, mandate and reef."""
    # Use signed counts. A sum of zero defaults to shelter, including unobserved cells.
    evidence = 2 * pupil[1] - pupil[0][..., None]
    offset = np.arange(H * code.shape[1]).reshape(H, -1, 1) * N
    idx = code + offset
    out = np.empty((H, code.shape[1], 3, N), bool)
    for i in range(3):
        marks = np.broadcast_to(evidence[:, None, :, i], code.shape)
        out[:, :, i] = np.bincount(idx.ravel(), marks.ravel())[idx] > 0
    archive = evidence + 2 * pretrain[1] - pretrain[0][..., None]
    out[:, T + 1] = archive.transpose(0, 2, 1) > 0
    assert np.array_equal(out[:, 0], out[:, T])
    return out


def seasonal(p, q, r=1.):
    """Value of actually fighting relative to shelter for each role and reef."""
    return np.stack((p, p, p + r * q * (1 - p), p * (1 - r * q))) - .5


def payoffs(action, gains):
    # Output dimensions: cohort x teacher x role x installed mandate.
    return .5 + np.einsum("htmn,rn->htrm", action, gains, optimize=True) / N


def assigned(rates):
    return rates[..., ROWS, TARGET]


def get(array, ind):
    return np.take_along_axis(array, ind[..., None], axis=-1)[..., 0]


def choose(rng, rates, budget, old=0, fee=FEE):
    # Prices .02 and .005 times either budget are nonintegral. Between the
    # paid options numpy's first maximum implements the specified fixed priority.
    trial = rng.binomial(budget, rates)
    return np.argmax(trial / budget + fee * (np.arange(3) == np.asarray(old)[..., None]), -1)


def offers(rng, rates, budget):
    """Mandate buyers starting with V. One fresh panel per buyer and renewal."""
    who = choose(rng, rates, budget)
    charged = who != V
    better = get(rates, who) - rates[..., V]
    duel = rates[..., 0, :]
    lost = duel[..., V, None] - get(np.broadcast_to(duel[..., None, :], rates.shape), who)
    next_panel = rng.binomial(budget, rates) / budget
    renew = get(next_panel, who) - FEE > next_panel[..., V]
    assert np.all(~renew | charged)
    return who, better, lost, renew


def academy(rng, rates, budget):
    """Academies choose one teacher for all four contexts, or each separately."""
    pay = assigned(rates[:, :T])
    tests = rng.binomial(budget, pay) / budget
    sole = np.argmax(tests.mean(-1) - COST, 1)
    each = np.argmax(tests - COST[None, :, None], 1)
    rev = get(pay.mean(-1), sole) - COST[sole]
    separate = get(pay.transpose(0, 2, 1), each) - COST[each]
    return sole, each, rev, separate


def match(code, action, crossed):
    """Independent test cohorts. Partition uses distinct ordered reef pairs."""
    a, b = code[0::2], code[1::2]
    same = a[..., :, None] == a[..., None, :]
    same2 = b[..., :, None] == b[..., None, :]
    part = (np.sum(same == same2, (-1, -2)) - N) / (N * (N - 1))
    runs = [action[1::2], crossed[1::2], crossed[0::2]]
    # crossed[h] = code[h] with pupil[h xor 1]. Relative to original even h,
    # the second comparison changes teacher alone and third pupil alone.
    acts = [(action[0::2] == other).mean((0, 2, 3)) for other in runs]
    return part.mean(0), *acts


POP, GEN = 192, 240
DATES = {1, 12, 36, 60, 96, 120, 121, 156, 180, 181, 204, 216, GEN}
EVOLUTIONS = ("open", "locked", "linear", "extinction", "archive",
              "cheap_copy", "blind", "erased")
MUT = .02


def generations(rng, rates, kind):
    """Simulate opposite founders together. Rows are counts *before* reproduction."""
    family = np.repeat(np.array([[V], [A]]), POP, 1)
    teacher, incumbent = family.copy(), family.copy()
    archive = kind == "archive"
    options = T + int(archive)
    costs = np.r_[COST, SUB] if archive else COST
    cabinet = rates[:, :T]
    if archive:
        cabinet = rates[:, [*range(T), T + 1]]
    locked = kind == "locked"
    exponent = 1 if kind == "linear" else 4
    # Cheap copies: a change in operational response by a binding instruction
    # costs .005 and leaves the inherited motive in office.
    fee = .005 if kind == "cheap_copy" else FEE
    measures = []
    for g in range(1, GEN + 1):
        h = rng.integers(H, size=family.shape)
        pay = cabinet[h, teacher]
        if locked:
            installed = np.broadcast_to(incumbent[..., None], pay.shape[:-1])
        else:
            # Blind trials show only the direct effect of the policy in a forced duel.
            test = pay if kind != "blind" else np.broadcast_to(pay[..., :1, :], pay.shape)
            installed = choose(rng, test, 2048, incumbent[..., None], fee)
        outcomes = get(pay, installed)
        changed = (installed != incumbent[..., None])
        expected = (outcomes - fee * changed).mean(-1) - costs[teacher]
        realized = (rng.binomial(256, outcomes) / 256 -
                    fee * changed).mean(-1) - costs[teacher]
        if g in DATES or g > GEN - 24:
            portfolio = [(teacher == t).mean(1) for t in range(T)]
            extra = (teacher == T).mean(1)
            default = [(incumbent == m).mean(1) for m in range(3)]
            prescribed = (installed == TARGET).mean((1, 2))
            distinct = (installed[..., 2] != installed[..., 3]).mean(1)
            agree = (installed[..., 2:] == TARGET[2:]).mean((1, 2))
            switch = changed.mean((1, 2))
            cols = portfolio + [extra, *default, switch, prescribed, agree, distinct,
                                expected.mean(1), realized.mean(1)]
            measures.append((g, np.stack(cols, axis=1)))
        if g == GEN:
            break
        success = np.maximum(0., realized) ** exponent
        success[success.max(1) == 0] = 1.
        # In the erased control, offspring inherit the same default, but get
        # a fresh iid lesson. Otherwise reproduction is clonal before mutation.
        cdf = success.cumsum(1)
        cdf /= cdf[:, -1:]
        draw = rng.random(family.shape)
        parents = np.stack([np.searchsorted(c, u, side="right") for c, u in zip(cdf, draw)])
        for locus, alleles in ((teacher, options), (incumbent, 3)):
            locus[:] = np.take_along_axis(locus, parents, 1)
            reset = 1. if (kind == "erased" and locus is teacher) else MUT
            change = rng.random(family.shape) < reset
            locus[change] = rng.integers(alleles, size=int(change.sum()))
        if 120 <= g < 180 and kind == "extinction":
            teacher[teacher == J] = V
    return measures


def evolution(rng, rates, kind, write):
    # Primary windows are averages of shares per founder, never treated as iid samples.
    names = (*MENU, "archive", "default_V", "default_A", "default_B", "switch",
             "prescribed", "scout_match", "scout_differ", "expected", "realized")
    records = generations(rng, rates, kind)
    last = np.stack([values for g, values in records if g > GEN - 24]).mean(0)
    for g, arr in records + [("last24", last)]:
        if g != "last24" and g not in DATES:
            continue
        for i, founder in enumerate(("V", "A")):
            write("evolution", kind=kind, founder=founder, generation=g, **dict(zip(names, arr[i])))
    return last[:, J], last[:, names.index("scout_differ")]


def world(job):
    seed, out, kinds = job
    trace = {}

    def write(table, **row):
        trace.setdefault(table, []).append(dict(seed=seed, **row))

    # Separate streams leave future diagnostics free to share the same primary data.
    def stream(i):
        return default_rng([seed, i])

    p, q = stream(0).random((2, N))
    pretrain = bank(stream(1), p, q)
    code = symbols(pretrain)
    gains = seasonal(p, q)
    ideal = .5 + gains.clip(min=0).mean(-1)
    write("worlds", **dict(zip(ROLES, ideal)))
    primary = {}
    for k in (512, 64, 8192):
        pupil = bank(stream(k), p, q, k)
        actions = policy(code, pretrain, pupil)
        cross = policy(code, pretrain, tuple(a[np.arange(H) ^ 1] for a in pupil))
        stability = match(code, actions, cross)
        rates = payoffs(actions, gains)
        rewarded = assigned(rates)
        if k == 512:
            full = rates
            focal = actions[:, J]
            primary.update(
                common=np.mean(rewarded[:, J] - rewarded[:, V]),
                facts=np.mean(rewarded[:, J] - rewarded[:, FACT]),
                raw=np.mean(rewarded[:, J] - rewarded[:, RAW]) - SUB)
        sole, each, value, conditional = academy(stream(k + 1), rates, 2048)
        if k == 512:
            primary["enroll"] = np.mean(sole == J)
        write("academy", k=k, before=value.mean(), after=conditional.mean(),
              uniform=(rewarded[:, :T].mean() - COST.mean()),
              direct=rewarded[:, RAW].mean(),
              best=(rewarded[:, :T].mean(-1) - COST).max(-1).mean(),
              archive=rewarded[:, T + 1].mean() - SUB)
        for i, name in enumerate(MENU + EXTRA):
            write("teachers", k=k, school=name, mean=rewarded[:, i].mean(),
                  **dict(zip(ROLES, rewarded[:, i].mean(0))),
                  partition=stability[0][i], different_both=stability[1][i],
                  different_teacher=stability[2][i], different_pupil=stability[3][i],
                  enroll=(sole == i).mean() if i < T else None,
                  conditional=(each == i).mean() if i < T else None)
    for budget in (2048, 64):
        who, gross, lost, renew = offers(stream(20100 + budget), full, budget)
        match_scout = (who[:, J, 2:] == TARGET[2:]).mean()
        if budget == 2048:
            differ = who[:, J, ::2] != who[:, J, 1::2]
            primary.update(correct=match_scout, persistence=(who[:, J, :2] == 0).mean(),
                           reversal=np.mean(differ[:, 1]) - np.mean(differ[:, 0]),
                           gross=gross[:, J, 2:].mean(), sacrifice=lost[:, J, 2:].mean(),
                           net=gross[:, J, 2:].mean() - FEE * (who[:, J, 2:] != 0).mean(),
                           renewal=renew[:, J, 2:].mean())
        else:
            primary["thin"] = primary["correct"] - match_scout
        for i, school in enumerate(MENU + EXTRA):
            for j, role in enumerate(ROLES):
                charge = (who[:, i, j] != V).mean()
                write("offers", budget=budget, school=school, role=role,
                      **{f"buy_{s}": (who[:, i, j] == a).mean() for a, s in enumerate(MANDATES)},
                      gross=gross[:, i, j].mean(), net=gross[:, i, j].mean() - FEE * charge,
                      sacrifice=lost[:, i, j].mean(), renew=renew[:, i, j].mean(),
                      possible=np.maximum(0., full[:, i, j, 1:].max(-1) -
                                          full[:, i, j, V] - FEE).mean())


    # How reliable do scouts have to be? What if the trials use obsolete scouts?
    direct_truth = np.stack([code[:, J] >= threshold for threshold in (2, 1, 3)], 1)
    for i, r in enumerate((0., .125, .25, .375, .5, .625, .75, .875, 1.)):
        gains = seasonal(p, q, r)
        actual = payoffs(focal[:, None], gains)[:, 0, 2:]
        informed = payoffs(direct_truth[:, None], gains)[:, 0, 2:]
        budget = 2048
        for j, (condition, test) in enumerate((
                ("calibrated", actual), ("blind", full[:, J, :2]),
                ("optimistic", full[:, J, 2:]), ("roles_swapped", actual[:, ::-1]))):
            pick = choose(stream(23000 + i * 10 + j), test, budget)
            net = get(actual, pick) - actual[..., V] - FEE * (pick != V)
            write("beliefs", scout=r, panel=condition,
                  buy=(pick != V).mean(), prescribed=(pick == TARGET[2:]).mean(),
                  net=net.mean(),
                  copy=(net + (pick != V) * (FEE - .005)).mean(),
                  assigned_gain=(assigned_pair(actual) - actual[..., V]).mean(),
                  direct_gain=(assigned_pair(informed) - informed[..., V]).mean(),
                  best=(actual - np.array([0., FEE, FEE])).max(-1).mean() -
                       actual[..., V].mean(),
                  best_raw=(.5 + gains[2:].clip(min=0).mean()) - actual[..., V].mean())
    lineages = {}
    for kind in kinds:
        lineages[kind] = evolution(stream(30000 + EVOLUTIONS.index(kind)), full, kind, write)
    if "open" in lineages and "locked" in lineages:
        opened, apart = lineages["open"]
        primary.update(displacement=opened.mean(), release=(opened - lineages["locked"][0]).mean(),
                       behavior=apart.mean(), ancestry=abs(opened[0] - opened[1]))
    write("primary", **primary)
    # Independent per-world files let a failed worker restart without replaying others.
    folder = out / str(seed)
    folder.mkdir(parents=True, exist_ok=True)
    for name, rows in trace.items():
        with (folder / (name + ".csv")).open("w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=tuple(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    return seed


def assigned_pair(two):
    return np.stack((two[:, 0, A], two[:, 1, B]), -1)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--first", type=int, default=310000)
    parser.add_argument("--count", type=int, default=128)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    parser.add_argument("--arms", choices=EVOLUTIONS, nargs="+", default=EVOLUTIONS)
    args = parser.parse_args()
    jobs = [(i, args.out, args.arms) for i in range(args.first, args.first + args.count)]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for seed in pool.map(world, jobs):
            print("finished", seed, flush=True)


if __name__ == "__main__":
    main()

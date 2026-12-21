"""C009 reef addendum. Read the saved tables, replay pairings and evaluate symbol costs.

Run from the checkout with Python 3.13 and NumPy 2.2.5, as in method.md.
No new independent worlds, file writes or additional inferential tests.
"""
from pathlib import Path
import csv
from fractions import Fraction as Q
from itertools import combinations, product
from math import log

from emergence import evolve
from reef import bank, default_rng, H, N, np

HOME = Path(__file__).resolve().parent


def read(name):
    with (HOME / "tables" / (name + ".csv")).open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def verify_grid():
    # Payoff gains from each action in units of 1/256. Two forced buyers.
    gains = np.array([(16*i+(16-i)*j-128, 2*(16*i-128), i*(16-j)-128)
                      for i, j in product(range(1, 16, 2), repeat=2)])
    denominator = 64*256
    a, v, b = gains.T
    outer = int(np.maximum(0, -a).sum())
    inner = int(np.minimum(np.maximum(0, a), np.maximum(0, -v)).sum())
    assert outer == int(np.maximum(0, b).sum()) == 390
    assert inner == int(np.minimum(np.maximum(0, -b), np.maximum(0, v)).sum()) == 1138
    assert (a.sum(), v.sum(), b.sum()) == (4096, 0, -4096)
    assert 4096 == np.maximum(0, v).sum()
    # Arbitrary weights on a small lattice, computed in integers.
    # Enumerate attainable response subsets, independently of the price formula.
    for x, y in product(range(9), repeat=2):
        values = np.c_[np.zeros(64, int), (gains * [x, 8, y]).cumsum(1)]
        best = []
        for count in (1, 2, 3, 4):
            best.append(max(int(values[:, subset].max(1).sum())
                            for subset in combinations(range(4), count)))
        increments = (4096*x, 4096*8, outer*max(x, y), outer*min(x, y))
        assert np.array_equal(np.diff([0, *best]), increments)
        if x == y == 8:
            print("Balanced exact values", [str(Q(1, 2)+Q(z, denominator*32)) for z in best])
    print("Balanced 4-to-2 price, grid", Q(outer, denominator*4))
    print("Balanced 4-to-2 price, population", (log(2)/8-1/16)/4)


def histories(seed):
    p, q = default_rng([seed, 0]).random((2, N))
    pretrain = bank(default_rng([seed, 1]), p, q)
    pupil = bank(default_rng([seed, 512]), p, q, 512)
    return p, q, pretrain, pupil


def estimate(code, pupil):
    # Directly pool by matching names in each cohort.
    n, labels = pupil
    totals = np.zeros_like(labels, dtype=float)
    for j in range(4):
        here = code == j
        den = np.maximum(1, (here*n).sum(1))
        num = (here[:, :, None]*labels).sum(1)
        totals += here[:, :, None] * (num/den[:, None])[:, None]
    return totals


def owners():
    pair = np.zeros((6, 6), int)
    for seed in range(311000, 311128):
        p, q, pretrain, pupil = histories(seed)
        code = (2*pretrain[1] > pretrain[0][:, :, None]).sum(-1)
        u = estimate(code, pupil).transpose(0, 2, 1)[:, None]
        score = np.stack([p+q*(1-p), p*(1-q)])[None, :, None]
        live = .5+(u*(score-.5*u)).mean(-1)
        static = .5+((u > .5)*(score-.5)).mean(-1)
        rates = np.concatenate([live, static], -1)
        trials = default_rng([seed, 2008]).binomial(2048, rates)
        choice = np.argmax(trials/2048 - [0., .02, .02, .005, .005, .005], axis=-1)
        np.add.at(pair, (choice[:, 0], choice[:, 1]), 1)
    count = pair.sum()
    assert count == 128*H
    row, col = pair.sum(1), pair.sum(0)
    assert row[0]+col[0]+row[1]+col[2]+row[4]+col[5] == 2*count
    saved, = [r for r in read("choices") if int(r["options"]) == 6 and float(r["z"]) == 1]
    for key, total in (("flexible", row[1]+col[2]), ("frozen", row[4]+col[5]),
                       ("incumbent", row[0]+col[0])):
        assert abs(float(saved[key])-total/(2*count)) < 1e-8
    print("Safety rows V,A,frozen A vs contest columns V,B,frozen B")
    print(pair[np.ix_([0, 1, 4], [0, 2, 5])])
    print("Equal choices", pair.trace(), "of", count)
    print("Ceiling with a common prediction", (count+pair.trace())/(2*count))


def levels():
    results = read("repair_worlds")
    assert len(results) == 128 and all(float(r["typical"]) == 1 for r in results)
    # Every Use code from this block is the canonical code up to a renaming.
    vgrid = np.repeat(np.arange(1, 16, 2), 8)
    qgrid = np.tile(np.arange(1, 16, 2), 8)
    labels = (np.stack([vgrid*16, vgrid*16+(16-vgrid)*qgrid, vgrid*(16-qgrid)]) > 128).sum(0)
    baselines = []
    for seed in range(313000, 313128):
        p, q, (n, marks), pupil = histories(seed)
        victory, a, b = marks.transpose(2, 0, 1)
        cell = 8*np.minimum(7, (8*victory)//n)+np.minimum(7, (8*(a-b))//n)
        open_codes = evolve(seed)[-1][1][:2]

        def default_value(lesson):
            fight = estimate(lesson[cell], pupil)[..., 0] > .5
            return .5+(fight*(p-.5)*(1-q)).mean()

        baselines.append([default_value(labels), np.mean([default_value(z) for z in open_codes])])
    base = np.mean(baselines, 0)
    records = read("repair_use")
    gains = np.array([np.mean([float(r["replace"]) for r in records if r["arm"] == choice])
                      for choice in ("use", "open")])
    assert abs(np.mean([float(r["deploy"]) for r in results])-(gains[0]-gains[1])) < 2e-8
    print("Order: Use, original Open")
    print("Scouted performance of incumbent V", base)
    print("Net change from buying", gains)
    print("Net acquired performance", base+gains)
    print("Use advantage after the buyer's choice", (base+gains) @ [1., -1.])


if __name__ == "__main__":
    verify_grid()
    owners()
    levels()

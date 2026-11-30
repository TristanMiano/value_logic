"""Verify a screened paid preference on new lottery blocks and actual fees."""

from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path

import numpy as np

from posted_prices import trial_table


def marks(train, threshold):
    prob = train.pivot_table(index="person", columns="price", values="info")
    paid = train.groupby("person").charge.sum()
    return {"seek": prob.index[(prob[5] >= threshold) & (paid > 0)],
            "avoid": prob.index[prob[0] <= 1 - threshold + 1e-12],
            "priced": prob.index[(prob[0] >= threshold) & (prob[5] <= 1 - threshold + 1e-12)]}


def direction(p):
    return .5 if abs(p - .5) < 1e-12 else float(p > .5)


def summarize(data, threshold):
    screen, later = data[data.block <= 3], data[data.block > 3]
    groups = marks(screen, threshold)
    overlap = set(groups["seek"]) & set(groups["avoid"])
    print("criterion", threshold, "seek and avoid overlap", len(overlap))
    for name, ids in groups.items():
        z = later[later.person.isin(ids)]
        if not len(z):
            print(name, "no screened people")
            continue
        endpoints = z.pivot_table(index="person",columns="price",values="info")
        by_delay = z[z.price == 5].pivot_table(index="person",columns="rate",values="info").dropna()
        print(name, "n", len(ids), "free / costly", endpoints[[0,5]].mean().round(4).tolist(),
              "paid cents", int(z.charge.sum()), "later costly above threshold",
              int((endpoints[5] >= threshold).sum()),
              "all costly delay cells", int((by_delay >= threshold).all(axis=1).sum()), "/",len(by_delay),
              "later free below threshold", int((endpoints[0] <= 1-threshold+1e-12).sum()))
    train = screen.pivot_table(index="person",columns="price",values="info")
    test = later.pivot_table(index="person",columns="price",values="info")
    for price in [0,5]:
        common, own = [], []
        for person, x in test[price].items():
            for agg, rule in [(common, direction(train.loc[train.index != person,price].mean())),
                              (own, direction(train.loc[person,price]))]:
                agg.append(rule*x + (1-rule)*(1-x))
        print("predict at price",price,"public, personal",round(np.mean(common),4),round(np.mean(own),4))


def schedule_permutation(data, later, ids, threshold):
    """Compare whole late profiles within the original counterbalancing schedules."""
    costly = later[later.price == 5]
    profile = costly.pivot_table(index="person", columns="rate", values="info")
    repetitions = costly.pivot_table(index="person", columns="rate", values="info", aggfunc="size")
    assert profile.notna().all().all()
    success = (profile >= threshold).all(axis=1)
    selected = profile.index.isin(ids)
    distribution = {0: Fraction(1)}
    sequences = data.groupby("person").sequence.first()
    for _, indices in sequences.groupby(sequences).groups.items():
        size = len(indices)
        hits = int(success.loc[indices].sum())
        draws = int(indices.isin(ids).sum())
        updated = defaultdict(Fraction)
        for k in range(max(0, draws - size + hits), min(hits, draws) + 1):
            probability = Fraction(comb(hits, k)*comb(size-hits, draws-k), comb(size, draws))
            for past, weight in distribution.items():
                updated[past+k] += weight*probability
        distribution = updated
    observed = int(success[selected].sum())
    tail = sum(weight for k, weight in distribution.items() if k >= observed)
    print("all-speed successes screened / other, within-schedule reassignment tail",
          observed, int(success[~selected].sum()), tail)
    enough = repetitions.min(axis=1) >= 2
    print("screened n and successes with 2+ later offers at every speed",
          int(sum(selected & enough)), int(sum(selected & enough & success)))


def delay_tests(data, threshold):
    """Hold out a second block at each speed, then a whole unseen speed."""
    by_speed = data.groupby(["person", "rate"]).block
    assert by_speed.nunique().eq(2).all()
    early = data.block == by_speed.transform("min")
    train, test = data[early], data[~early]
    selected = marks(train, threshold)["seek"]
    expensive = test[(test.price == 5) & test.person.isin(selected)]
    successes = expensive.pivot_table(index="person", columns="rate", values="info", aggfunc="sum")
    trials = expensive.pivot_table(index="person", columns="rate", values="info", aggfunc="size")
    all_rates = (successes / trials >= threshold).all(axis=1)
    assert list(trials.columns) == [1, 3, 5] and trials.notna().all().all()
    heldout = test[test.person.isin(selected)]
    print("matched blocks: selected, repeated at every speed, held-out charges, cell sizes",
          len(selected), sum(all_rates), heldout.charge.sum(),
          (int(trials.min().min()), int(trials.max().max())))
    print("individual held-out counts by speed",
          [[f"{int(a)}/{int(b)}" for a, b in zip(successes.loc[i], trials.loc[i])]
           for i in trials.index])
    schedule_permutation(data, test, selected, threshold)
    for speed in sorted(data.rate.unique()):
        selected = marks(data[data.rate != speed], threshold)["seek"]
        unseen = data[(data.rate == speed) & data.person.isin(selected)]
        late = unseen[unseen.price == 5].groupby("person").info.mean()
        print("unseen speed, selected, pass, mean uptake, charges", speed, len(selected),
              sum(late >= threshold), round(late.mean(), 4), unseen.charge.sum())


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("directory",type=Path)
    root = parser.parse_args().directory
    for experiment in ["exp1","exp2"]:
        d, _ = trial_table(root/experiment)
        print(experiment, "participants", d.person.nunique())
        for t in [2/3,.5]:
            summarize(d,t)
        if experiment == "exp2":
            delay_tests(d, 2/3)

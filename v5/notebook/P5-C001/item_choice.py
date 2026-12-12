"""Exploratory test of the right to choose a precedent. P5-C001.
Codex (GPT-6.3 Astra). Run python item_choice.py [ability.csv].
"""
import sys

import numpy as np

from item_tasks import (OFF, agreement, cost, data, difference, empirical, pooled, solve)


def report(k, ref, target):
    groups, ties = solve(k, extra=True)
    result = []
    for group in groups + [ref]:
        price = pooled(k, group)
        within = OFF & (group[:, None] == group)
        offer = .5 - price
        # For comparisons with voluntary selection, roles may reverse the old sign.
        # Both therefore attain the same payoff given the trusted precedent.
        total = target + offer * (.5 - target - offer/2)
        baseline = target + .5 * (.5 - target - .25)
        ari = agreement(group, ref)[0]
        result.append([ari, cost(price, target), 1000*target[within].mean(),
                       1000 * total[within].mean(), 1000 * (total - baseline)[within].mean()])
    return np.array(result), ties


def varied(train, ref, target, rng, runs, fresh):
    out = []
    for _ in range(runs):
        values = rng.permutation(train) if not fresh else rng.permutation(
            train[rng.integers(len(train), size=len(train))])
        d = difference(values)
        k = d.T @ d / len(d)
        np.fill_diagonal(k, 0.)
        result, _ = report(k, ref, target)
        out.append(result)
    x = np.stack(out)
    print("draws", runs, "bootstrap" if fresh else "re-pair")
    print("average rows", np.round(x.mean(0), 5))
    print("perfect groups", (x[:,:,0] == 1).sum(0))
    print("direct or choice group beats random-price grouping on exogenous test, ties",
          (x[:,1:3,1] < x[:,0:1,1] - 1e-10).sum(0), (np.abs(x[:,1:3,1] - x[:,0:1,1])<1e-10).sum(0))
    print("choice beats exog. grouping on chosen-previous case", (x[:,2,3] > x[:,0,3]+1e-10).sum())


def main(path, runs=24):
    train, evaluation, ref, _ = data(path)
    test = empirical(evaluation)
    d = difference(train)
    train1 = d.T @ d / len(d)
    np.fill_diagonal(train1, 0.)
    train2 = empirical(train) * len(train) / (len(train)-1)
    print("rows prices / direct / choose and review / official")
    print("columns ARI, random loss, within gross, within after review, upgrade over .5 price")
    for k, target, title in ((train1,train1,"fit"), (train1,test,"first test"),
                             (train2,test,"all pairings"), (test,test,"hindsight")):
        x, t = report(k,ref,target)
        print(title, t, x.round(6),flush=True)
    rng = np.random.Generator(np.random.PCG64(5548))
    for boot in (False, True):
        varied(train, ref, test, rng, runs, boot)

    # Conditional variation over test subjects for one fixed set of trained partitions.
    groups, _ = solve(train1, extra=True)
    fits = [pooled(train1,g) for g in groups]
    if np.array_equal(groups[1], groups[2]):
        assert np.array_equal(fits[1], fits[2])
    gaps = []
    for _ in range(2000):
        target = empirical(evaluation[rng.integers(len(evaluation),size=len(evaluation))])
        gaps.append([cost(fits[0],target)-cost(fits[i],target) for i in (1,2)])
    print("test resampling 5%,50%,95% for price versus direct then choice", np.round(
          np.percentile(gaps,[5,50,95],axis=0),5))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv)>1 else None)

"""Forecast held-out information purchases with a private price distribution."""

from argparse import ArgumentParser
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import isotonic_regression

from posted_prices import trial_table


def cutoff(rates):
    rules = (np.arange(4)[None, :] < np.arange(5)[:, None]).astype(float)
    scores = (rules*rates + (1-rules)*(1-rates)).mean(axis=1)
    return rules[np.isclose(scores, scores.max(), rtol=0, atol=1e-12)].mean(axis=0)


def score(actual, guess):
    return np.mean(actual*guess + (1-actual)*(1-guess))


def bits(actual, p):
    return -np.mean(actual*np.log2(p)+(1-actual)*np.log2(1-p))


def analyze(data):
    train = data[data.block <= 3]
    test = data[data.block > 3]
    grouped = train.groupby(["person", "price"]).info
    n = grouped.size().unstack()
    ones = grouped.sum().unstack().reindex_like(n)
    held = test.pivot_table(index="person", columns="price", values="info").reindex_like(n)
    assert list(n.columns) == [0,1,3,5] and n.notna().all().all() and held.notna().all().all()
    rows = []
    for person in n.index:
        x = held.loc[person].to_numpy()
        size, y = n.loc[person].to_numpy(), ones.loc[person].to_numpy()
        share = y/size
        prob = (y+.5)/(size+1)
        mono = isotonic_regression(prob, weights=size+1, increasing=False).x
        other_y, other_n = ones.drop(person).sum(), n.drop(person).sum()
        peer_prob = ((other_y+.5)/(other_n+1)).to_numpy()
        peer_rate = (ones.drop(person)/n.drop(person)).mean().to_numpy()
        # Exploratory strong common control: other subjects in the target
        # block at the same speed and offered price, including later records.
        held_person = test[test.person == person].copy()
        peers = test[test.person != person].groupby(["block","rate","price"]).info.agg(["sum","size"])
        held_person = held_person.merge(peers.reset_index(), on=["block","rate","price"],
                                        how="left", validate="many_to_one")
        assert held_person["size"].notna().all()
        held_person["public"] = (held_person["sum"]+.5)/(held_person["size"]+1)
        held_person["combined"] = (held_person.price.map(ones.loc[person])+4*held_person.public) / (
                                    held_person.price.map(n.loc[person])+4)
        conditional = {}
        for name in ("public","combined"):
            p = held_person[name].to_numpy()
            outcomes = held_person["info"].to_numpy()
            held_person["loss"] = -np.log2(np.where(outcomes, p, 1-p))
            predicted = np.sign(p-.5)/2+.5
            held_person["correct"] = np.where(outcomes, predicted, 1-predicted)
            average = held_person.groupby("price")[["loss","correct"]].mean().mean()
            conditional[name+"_bits"], conditional[name+"_accuracy"] = average
        rows.append(dict(common=score(x, cutoff(peer_rate)), own=score(x, np.sign(share-.5)/2+.5),
                         threshold=score(x, cutoff(share)), best=score(x, cutoff(x)),
                         common_bits=bits(x, peer_prob), own_bits=bits(x, prob), monotone_bits=bits(x, mono),
                         **conditional))
    table = pd.DataFrame(rows)
    print("equal-person/price averages", table.mean().round(4).to_dict())
    for metric, base in (("threshold","common"), ("threshold","own"), ("own_bits","monotone_bits"),
                         ("common_bits", "monotone_bits")):
        gain = table[metric]-table[base]
        print(metric, "minus", base, "better/tie/worse and smallest leave-one-out gain",
              (gain>1e-10).sum(), (gain.abs()<=1e-10).sum(), (gain < -1e-10).sum(),
              round(float((gain.sum()-gain.max())/(len(gain)-1)), 4))
    print("perfect with a hindsight cutoff", np.isclose(table.best, 1).sum(), "of", len(table))


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("directory", type=Path)
    root = parser.parse_args().directory
    for name in ("exp1", "exp2"):
        print(name)
        data, _ = trial_table(root/name)
        analyze(data)

"""Spend a fixed archive budget on overlap or on independently checked histories."""
from math import comb

import numpy as np
from numba import njit

from sparse_readers import NCLASS, load_data


def fold_arrays(frame):
    index = frame.image.to_numpy() // 2
    size = np.bincount(index)
    starts = np.r_[0, np.cumsum(size[:-1])]
    within = np.arange(len(frame)) - starts[index]
    shape = (len(size), max(size))
    names = np.full(shape, -1, dtype=np.int32)
    votes = np.full(shape, -1, dtype=np.int32)
    names[index, within] = frame.worker
    votes[index, within] = frame.label
    return names, votes, frame.gold.to_numpy()[starts], size


def shortlist_lookup(max_size, k):
    choose = [comb(n, k) if n >= k else 0 for n in range(max_size+1)]
    table = np.zeros((max_size+1, max_size+1, max_size+1))
    for n in range(k, max_size+1):
        for lower in range(n):
            for equal in range(1, n-lower+1):
                table[n, lower, equal] = (choose[lower+equal] - choose[lower]) / (equal*choose[n])
    return table


@njit(cache=False)
def expected_accuracy(scores, names, size, wrong_i, wrong_j, table):
    """Only an actually incorrect ballot can contribute to the error of a hire."""
    loss = 0.
    for h in range(len(wrong_i)):
        i,j = wrong_i[h], wrong_j[h]
        point = scores[names[i,j]]
        n = size[i]
        lower = equal = 0
        for other in names[i,:n]:
            v = scores[other]
            lower += v < point
            equal += v == point
        loss += table[n,lower,equal]
    return 1-loss/len(size)


def make_archive(args, seed):
    names, labels, gold, size = args
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(size))
    keys = rng.random(names.shape)
    keys[names < 0] = 2.
    order = np.argsort(keys, axis=1)
    return (np.take_along_axis(names, order, axis=1)[perm],
            np.take_along_axis(labels, order, axis=1)[perm], gold[perm])


def training_totals(archive, budget, m, fee, nw):
    names, labels, gold = archive
    n = min(len(gold), budget//(m+fee))
    workers = names[:n,:m].reshape(-1)
    votes = labels[:n,:m].reshape(-1)
    assert min(workers) >= 0
    counts = np.bincount(workers, minlength=nw)
    if fee:
        correct = votes == np.repeat(gold[:n], m)
    elif m == 1:
        return np.zeros(nw), np.zeros(nw), n
    else:
        image = np.repeat(np.arange(n), m)
        total = np.bincount(image*NCLASS+votes, minlength=n*NCLASS).reshape(n,NCLASS)
        other = total[image].copy()
        other[np.arange(len(image)), votes] -= 1
        tied = other == other.max(axis=1, keepdims=True)
        correct = tied[np.arange(len(image)), votes] / tied.sum(axis=1)
    return np.bincount(workers, weights=correct, minlength=nw), counts, n


def main():
    data = load_data()
    nw = data.worker.max()+1
    folds = [fold_arrays(data[data.image % 2 == f]) for f in (0,1)]
    table = shortlist_lookup(max(x[3].max() for x in folds), 5)
    sample = {}
    for f in (0,1):
        names, votes, gold, size = folds[f]
        errors = np.nonzero((names>=0) & (votes != gold[:,None]))
        uniform = expected_accuracy(np.zeros(nw), names, size, *errors, table)
        assert abs(uniform - np.mean(((votes == gold[:,None]).sum(axis=1))/size)) < 1e-11
        for repeat in range(16):
            archive = make_archive(folds[1-f], 781556 + 900*f + repeat)
            for budget in (5000, 10000):
                for m in (1,2,5,10,25,50):
                    for fee in (0,1,10):
                        win, count, n = training_totals(archive, budget,m,fee,nw)
                        mean = win.sum()/max(count.sum(),1)
                        for prior, strength in ((.5,2), (mean,2), (mean,10)):
                            scores = np.round((win+prior*strength)/(count+strength), 12)
                            rate = expected_accuracy(scores, names, size, *errors, table)
                            key = (budget,m,fee,strength,prior == .5)
                            sample.setdefault(key, np.zeros((2,16)))[f,repeat] = rate
    # Show paired archives averaged over folds. One-vote peer archives supply
    # identically zero usable comparisons in all smoothing conventions.
    print("budget m fee | percent correct on five-name shortlist: (uniform prior 2, empirical prior 2, empirical prior 10); archive SD for last")
    for budget in (5000,10000):
        for m in (1,2,5,10,25,50):
            for fee in (0,1,10):
                rates = [sample[budget,m,fee,strength,neutral].mean(axis=0)
                         for strength,neutral in ((2,True),(2,False),(10,False))]
                print(budget,m,fee, *[round(100*v.mean(),4) for v in rates], round(100*rates[-1].std(ddof=1),4))


if __name__ == "__main__":
    main()

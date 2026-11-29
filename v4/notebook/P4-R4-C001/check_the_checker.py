"""Choose one live classification using ten sentinel or ten ordinary historical judgments."""
from io import BytesIO
from zipfile import ZipFile

import numpy as np
import pandas as pd

from buy_overlap import expected_accuracy, fold_arrays, shortlist_lookup
from sparse_readers import DIGEST, NCLASS, URL, load_data, read_source


def sentinel_counts(nw):
    with ZipFile(BytesIO(read_source("w4_cifar_raw.zip", URL, DIGEST))) as source:
        with source.open("cifar10h-raw.csv") as stream:
            data = pd.read_csv(stream, usecols=["annotator_id", "is_attn_check", "correct_guess", "image_filename", "trial_index"])
    selected = data[data.is_attn_check == 1].sort_values(["annotator_id","trial_index"])
    assert (selected.groupby("annotator_id").size() == 10).all()
    scores = selected.correct_guess.to_numpy().reshape(nw,10)
    print("sentinel trials, distinct sentinel stimuli", len(selected), selected.image_filename.nunique())
    return scores


def packet(train, nw):
    names = train.worker.to_numpy()
    item = train.image.to_numpy()//2
    label = train.label.to_numpy()
    count = np.bincount(item*NCLASS+label, minlength=(max(item)+1)*NCLASS).reshape(-1,NCLASS)
    peers = count[item].copy()
    peers[np.arange(len(label)),label] -= 1
    tied = peers == peers.max(axis=1,keepdims=True)
    agreement = tied[np.arange(len(label)),label] / tied.sum(axis=1)
    by_name = np.argsort(names, kind="stable")
    number = np.bincount(names, minlength=nw)
    assert min(number) >= 10
    split = np.r_[0, np.cumsum(number)]
    return by_name, split, label == train.gold.to_numpy(), agreement


def ordinary_sample(packed, nw, rng):
    order, edges, correct, agreement = packed
    chosen = np.stack([rng.choice(order[edges[i]:edges[i+1]],10,replace=False) for i in range(nw)])
    return correct[chosen], agreement[chosen]


def main():
    real = load_data()
    nw = real.worker.max()+1
    sentinel = sentinel_counts(nw)
    full = sentinel.sum(axis=1)
    real["correct"] = real.label == real.gold
    print("number correct on sentinels, people, ordinary accuracy")
    for low, high in ((0,7),(8,8),(9,9),(10,10)):
        inside = (low <= full) & (full <= high)
        print(low, high, inside.sum(), real.loc[inside[real.worker], "correct"].mean())
    samples = {}
    for fold in (0,1):
        train = real[real.image%2 != fold]
        test = real[real.image%2 == fold]
        data = packet(train,nw)
        for subset, selected in [("all",test), ("passed",test[full[test.worker] >= 8])]:
            names, votes, gold, size = fold_arrays(selected)
            wrong = np.nonzero((names>=0) & (votes != gold[:,None]))
            lookup = shortlist_lookup(max(size),5)
            def accuracy(score):
                return expected_accuracy(np.round(score.astype(float),10),names,size,*wrong,lookup)
            for rep in range(16):
                rng = np.random.default_rng(34995 + 1000*fold + rep)
                checked, consensus = ordinary_sample(data,nw,rng)
                first_five = rng.permutation(10)[:5]
                for tag, score in {
                    "uniform":np.zeros(nw),
                    "cutoff":full>=8,
                    "sentinel10":full,
                    "ordinary10":checked.sum(axis=1),
                    "peers10":consensus.sum(axis=1),
                    "sentinel5+ordinary5":sentinel[:,first_five].sum(axis=1)+checked[:,:5].sum(axis=1),
                    "sentinel10+ordinary10":full+checked.sum(axis=1),
                }.items():
                    rates = samples.setdefault((subset,tag),np.zeros((2,16)))
                    rates[fold,rep] = accuracy(score)
    for (subset,tag), arr in samples.items():
        rates = arr.mean(axis=0)
        print(subset,tag,"mean, SD among 16 archives",round(rates.mean(),7),round(rates.std(ddof=1),7))


if __name__ == "__main__":
    main()

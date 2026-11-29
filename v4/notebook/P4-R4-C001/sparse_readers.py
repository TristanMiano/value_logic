"""Choose one CIFAR-10H reader from a prospective shortlist using historical votes."""
from functools import lru_cache
from io import BytesIO
from math import comb
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np
import pandas as pd
from scipy.special import softmax

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "P4-R3-C001"))
from source_cache import read_source

REV = "389f22d9d300ec71a4c44735d46f550c94b957ab"
URL = f"https://raw.githubusercontent.com/jcpeterson/cifar-10h/{REV}/data/cifar10h-raw.zip"
DIGEST = "4b0283f9b2ae72a616eeb4a2a38474cc2a238eb041bfb8df5ead3a8a47f35aa3"
COLS = ["cifar10_test_test_idx", "annotator_id", "chosen_label", "true_label"]
NCLASS = 10
KLIST = (2, 5, 10, 0)  # zero denotes every available reader


def load_data():
    with ZipFile(BytesIO(read_source("w4_cifar_raw.zip", URL, DIGEST))) as archive:
        with archive.open("cifar10h-raw.csv") as stream:
            table = pd.read_csv(stream, usecols=COLS + ["is_attn_check"])
    normal = table.loc[table.is_attn_check == 0, COLS].dropna()
    normal.columns = ["image", "worker", "label", "gold"]
    normal = normal.sort_values(["image", "worker"]).reset_index(drop=True)
    assert len(normal) == 514200 and normal.worker.nunique() == 2571
    assert not normal.duplicated(["image", "worker"]).any()
    assert (normal.groupby("image").gold.nunique() == 1).all()
    return normal


def fit_scores(worker, item, label, nw, gold=None):
    """Train three ranking rules. Gold is used only in the separate verified rule."""
    nr = len(label)
    ni = max(item) + 1
    rows = np.arange(nr)
    votes = np.bincount(item * NCLASS + label, minlength=ni * NCLASS).reshape(ni, NCLASS)
    history = np.bincount(worker, minlength=nw)
    others = votes[item].copy()
    others[rows, label] -= 1
    winners = others == others.max(axis=1, keepdims=True)
    loo_hit = winners[rows, label] / winners.sum(axis=1)
    # A singleton has no peer. Give it the symmetric ten-class baseline and
    # exclude it from the empirical agreement history for this ranking.
    usable = others.sum(axis=1) > 0
    n_overlap = np.bincount(worker[usable], minlength=nw)
    agreement = (1 + np.bincount(worker[usable], weights=loo_hit[usable], minlength=nw)) / (2 + n_overlap)

    observed = worker * NCLASS + label
    posterior = (votes + 0.1) / (votes.sum(axis=1, keepdims=True) + 1)
    for iteration in range(60):
        counts = np.stack([np.bincount(observed, weights=posterior[item, z],
                                        minlength=nw * NCLASS).reshape(nw, NCLASS)
                           for z in range(NCLASS)], axis=1)
        pooled = counts.sum(axis=0) + 1
        pooled /= pooled.sum(axis=1, keepdims=True)
        confusion = counts + 10 * pooled
        confusion /= confusion.sum(axis=2, keepdims=True)
        log_vote = np.log(confusion[worker, :, label])
        log_joint = np.stack([np.bincount(item, weights=log_vote[:, z], minlength=ni)
                              for z in range(NCLASS)], axis=1)
        log_joint += np.log((posterior.sum(axis=0) + 1) / (ni + NCLASS))
        updated = softmax(log_joint, axis=1)
        residual = float(abs(updated - posterior).max())
        posterior = updated
        if residual < 1e-6:
            break
    # Remove this vote's likelihood from its image. Its training observation still
    # contributed to fitting the population/worker parameters, as in empirical Bayes.
    loo_prob = softmax(log_joint[item] - log_vote, axis=1)[rows, label]
    latent = (1 + np.bincount(worker, weights=loo_prob, minlength=nw)) / (2 + history)
    scores = {"uniform": np.zeros(nw), "peers": agreement, "latent": latent}
    if gold is not None:
        scores["verified"] = (1 + np.bincount(worker, weights=label == gold, minlength=nw)) / (2 + history)
    diagnostics = (iteration+1, residual, np.mean(posterior.max(axis=1)),
                   np.mean(votes.argmax(axis=1) != posterior.argmax(axis=1)))
    return scores, diagnostics


@lru_cache(maxsize=None)
def rank_weights(n, choices):
    """Probability a rank is first in a uniformly sampled subset without replacement."""
    k = choices or n
    return np.array([comb(n-r-1, k-1)/comb(n, k) if n-r >= k else 0 for r in range(n)])


def ranked_outcomes(scores, correct):
    order = np.argsort(-np.round(scores, 12), kind="stable")
    ordered = np.round(scores[order], 12)
    start = np.flatnonzero(np.r_[True, ordered[1:] != ordered[:-1]])
    length = np.diff(np.r_[start, len(order)])
    # Break tied scores uniformly over the people, including all tied at rank one.
    mean_correct = np.add.reduceat(correct[order].astype(float), start) / length
    return [np.add.reduceat(rank_weights(len(order), k), start) @ mean_correct for k in KLIST]


def evaluate(test, models):
    rows = []
    for image, group in test.groupby("image", sort=False):
        names = group.worker.to_numpy()
        labels = group.label.to_numpy()
        gold = group.gold.iat[0]
        correct = labels == gold
        count = np.bincount(labels, minlength=NCLASS)
        plurality = (count[gold] == max(count)) / np.sum(count == max(count))
        row = {"image": image, "gold": gold, "panel": plurality, "available": len(names)}
        for name, score in models.items():
            for k, value in zip(KLIST, ranked_outcomes(score[names], correct)):
                row[f"{name}{k}"] = value
        rows.append(row)
    return pd.DataFrame(rows)


def paired_interval(values, seed=92645):
    # Descriptive variability across held-out images conditional on the two fitted
    # lists and this reader pool. Do not infer independent reader populations.
    rng = np.random.default_rng(seed)
    estimates = [values[rng.integers(len(values), size=(40, len(values)))].mean(axis=1)
                 for _ in range(50)]
    return np.quantile(np.concatenate(estimates), [.025, .975])


def main():
    data = load_data()
    nw = data.worker.max()+1
    held = []
    for fold in range(2):
        train = data[data.image % 2 != fold]
        test = data[data.image % 2 == fold]
        item = train.image.to_numpy() // 2
        scores, diag = fit_scores(train.worker.to_numpy(), item, train.label.to_numpy(), nw, train.gold.to_numpy())
        print("fold, EM iterations, max change, mean modal probability, disagreement with plurality",
              fold, *diag, flush=True)
        held.append(evaluate(test, scores))
    result = pd.concat(held, ignore_index=True).sort_values("image")
    for name, group in [("all", result), ("cat", result[result.gold == 3]), ("dog", result[result.gold == 5])]:
        print(name, len(group), "mean panel size and accuracy", group[["available","panel"]].mean().to_dict())
        for rule in ("uniform", "peers", "latent", "verified"):
            print(rule, group[[f"{rule}{k}" for k in KLIST]].mean().round(7).to_list())
        for a,b in (("peers5","uniform5"), ("latent5","peers5"), ("verified5","peers5")):
            d = (group[a] - group[b]).to_numpy()
            print(a, "minus", b, d.mean(), paired_interval(d))


if __name__ == "__main__":
    main()

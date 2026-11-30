"""Choosing a shared reference when either generation of a color code may be in use."""
from argparse import ArgumentParser
from collections import Counter
from pathlib import Path
from statistics import mean
import runpy

from labels import cohorts, trained_decoder, transpositions


def maxima(scores):
    return [i for i, v in enumerate(scores) if abs(v - max(scores)) < 1e-10]


def success(train, test, swap, prior_weight, true_version):
    """Use two nonnegative version weights and the training corpus to decode test words."""
    good = 0
    for original, targets in test.items():
        word = swap.get(original, original) if true_version else original
        opposite = swap.get(word, word)
        best = maxima([prior_weight[0] * train.get(word, {}).get(i, 0)
                       + prior_weight[1] * train.get(opposite, {}).get(i, 0) for i in range(4)])
        good += sum(targets[i] for i in best) / len(best)
    return good / sum(t.total() for t in test.values())


def anchor_score(train, test, swap, new_rate, ref):
    # Independent calibration and test transactions with replacement and a common version.
    # Only the two exchanged tokens can change the posterior under this intervention.
    prior = (1-new_rate, new_rate)
    total = sum(c[ref] for c in test.values())
    correct = 0
    for actual, p in enumerate(prior):
        for word, counts in test.items():
            if not counts[ref]:
                continue
            seen = swap.get(word, word) if actual else word
            other = swap.get(seen, seen)
            weights = (prior[0]*train.get(seen, {}).get(ref,0),
                       prior[1]*train.get(other, {}).get(ref,0))
            if sum(weights) == 0:
                weights = prior
            correct += p*counts[ref]/total * success(train, test, swap, weights, actual)
    return correct


def compare(responses, terms, row, offset, rate):
    groups, enrolled = cohorts(responses, terms, row, offset)
    results = []
    for lang in sorted(enrolled):
        if not groups[lang,0] or not groups[lang,1]:
            continue
        sums = Counter()
        people = 0
        for fold in (0, 1):
            train, acts = trained_decoder(groups[lang,fold])
            test, _ = trained_decoder(groups[lang,1-fold])
            swaps = transpositions(train, acts, len(groups[lang,fold]), .05)
            chosen = swaps[0][1] if swaps else ()
            swap = dict(zip(chosen, chosen[::-1]))
            prior = (1-rate, rate)
            n = len(groups[lang,1-fold])
            informed = sum(p*success(train, test, swap, (1-v,v), v) for v,p in enumerate(prior))
            untagged = sum(p*success(train, test, swap, prior, v) for v,p in enumerate(prior))
            fixed = sum(p*success(train, test, swap, (1,0), v) for v,p in enumerate(prior))
            candidates = [anchor_score(train, train, swap, rate, ref) for ref in range(4)]
            selected = candidates.index(max(candidates))
            matched = [anchor_score(train, test, swap, rate, ref) for ref in range(4)]
            for k, score in (("tag", informed), ("fixed", fixed), ("mixture", untagged),
                             ("random anchor", mean(matched)), ("selected anchor", matched[selected])):
                sums[k] += score*n
            people += n
        results.append({k: v/people for k,v in sums.items()})
    print(row.decode(), offset, rate, len(results),
          {k: round(mean(r[k] for r in results),6) for k in results[0]})
    print("   Languages helped by selected vs no anchor / random anchor",
          sum(r["selected anchor"] > r["mixture"] + 1e-10 for r in results),
          sum(r["selected anchor"] > r["random anchor"] + 1e-10 for r in results))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    reader = Path(__file__).resolve().parents[1] / "P4-R7-C001" / "color_data.py"
    responses, terms = runpy.run_path(str(reader))["read"](args.archive)
    for row, offset in ((b"E",1), (b"D",1), (b"E",6)):
        for rate in (.1,.5):
            compare(responses, terms, row, offset, rate)


if __name__ == "__main__":
    main()

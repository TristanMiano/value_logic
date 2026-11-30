"""World Color Survey: communicating four targets after a two-word recoding."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import runpy
from statistics import mean, median


def trained_decoder(examples):
    counts = defaultdict(Counter)
    for names in examples:
        for target, word in enumerate(names):
            counts[word][target] += 1
    actions = {}
    for word, count in counts.items():
        actions[word] = tuple(k for k in range(4) if count[k] == max(count.values()))
    return counts, actions


def correct_twelfths(count, actions):
    # All four-way tie shares (one, half, third or quarter) are exact in these units.
    return sum(count[k] for k in actions) * (12 // len(actions))


def value(count, actions):
    return correct_twelfths(count, actions) / 12


def change(counts, actions, swap):
    """Difference in expected correct counts versus an unchanged transaction."""
    delta = mass = 0
    for a, b in (swap, swap[::-1]):
        own = actions.get(a, range(4))
        other = actions.get(b, range(4))
        delta += correct_twelfths(counts[a], other) - correct_twelfths(counts[a], own)
        mass += counts[a].total()
    return delta / 12, mass


def cohorts(responses, terms, row, offset):
    columns = tuple(offset + 10*k for k in range(4))
    individuals = sorted({(lang, person) for lang, person, _ in responses})
    groups = defaultdict(list)
    for lang, person in individuals:
        words = tuple(responses[lang, person, col][row] for col in columns)
        if all((lang, word) in terms for word in words):
            groups[lang, person % 2].append(words)
    return groups, Counter(lang for lang, _ in individuals)


def transpositions(counts, actions, size, cutoff):
    common = sorted(w for w, c in counts.items() if c.total() >= 4*size*cutoff)
    return sorted((change(counts, actions, pair)[0], pair) for pair in combinations(common, 2))


def score_panel(responses, terms, row, offset, cutoff):
    groups, enrolled = cohorts(responses, terms, row, offset)
    languages = sorted(lang for lang in enrolled if groups[lang, 0] and groups[lang, 1])
    values = defaultdict(Counter)
    empty = same_role = folds = 0
    for lang in languages:
        out = values[lang]
        for half in (0, 1):
            train = groups[lang, half]
            test = groups[lang, 1-half]
            assert train and test
            counts, actions = trained_decoder(train)
            held, _ = trained_decoder(test)
            correct = sum(value(count, actions.get(word, range(4)))
                          for word, count in held.items())
            out["correct"] += correct
            out["total"] += 4 * len(test)
            swaps = transpositions(counts, actions, len(train), cutoff)
            folds += 1
            if not swaps:
                empty += 1
                continue
            for key, best in (("low_loss", swaps[-1][0]), ("high_loss", swaps[0][0])):
                swap = min(pair for delta, pair in swaps if delta == best)
                delta, mass = change(held, actions, swap)
                out[key] += delta
                out[key + "_mass"] += mass
                if key == "low_loss" and actions[swap[0]] == actions[swap[1]]:
                    same_role += 1
                # Rename BOTH encoder output and receiver's dictionary, then directly rescore.
                rename = dict(zip(swap, swap[::-1]))
                relabeled = {rename.get(w,w): act for w,act in actions.items()}
                paired = sum(value(c, relabeled.get(rename.get(w,w),range(4)))
                             for w,c in held.items())
                assert abs(correct - paired) < 1e-9

    def average(key):
        return mean(v[key]/v["total"] for v in values.values())

    high_loss = [-v["high_loss"]/v["total"] for v in values.values()]
    low_loss = [-v["low_loss"]/v["total"] for v in values.values()]
    print(row.decode(), offset, cutoff, "people", sum(v["total"] for v in values.values())//4,
          "of", sum(enrolled.values()), "languages", len(values),
          "eligible folds", folds-empty, "of", folds, "same decoder action (least loss)", same_role)
    print("   mean accuracy unchanged, low loss, high loss, both adopt")
    baseline = average("correct")
    print("  ", *(round(n,6) for n in (baseline, baseline+average("low_loss"),
                                         baseline+average("high_loss"), baseline)))
    print("   mean fraction of tokens swapped, low/high", round(average("low_loss_mass"),6),
          round(average("high_loss_mass"),6))
    print("   low loss below 0.01 / high loss above 0.1 (languages)",
          sum(v < .01 for v in low_loss), sum(v > .1 for v in high_loss))
    print("   median and range of high losses", *(round(n,6) for n in
                                                   (median(high_loss),min(high_loss),max(high_loss))))
    # Fill each missing person's paired difference with -1 or +1.
    bounds = []
    for fill in (-1, 1):
        loss = 0
        for lang, people in enrolled.items():
            v = values.get(lang, Counter())
            absent = 4*people - v["total"]
            loss += (-v["high_loss"] + fill*absent)/(4*people)
        bounds.append(loss/len(enrolled))
    print("   worst-case bounds completing all enrolled speakers (high loss)",
          *(round(x,6) for x in bounds))
    return values


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    earlier = Path(__file__).resolve().parents[1] / "P4-R7-C001" / "color_data.py"
    responses, terms = runpy.run_path(str(earlier))["read"](args.archive)
    for row, offset in ((b"E", 1), (b"D", 1), (b"E", 6)):
        for cutoff in (.05, .10):
            score_panel(responses, terms, row, offset, cutoff)


if __name__ == "__main__":
    main()

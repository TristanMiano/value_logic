"""Pre-specified comparisons of civic codes. Codex (GPT-6), P7-C013."""
import argparse
from pathlib import Path

import numpy as np

from evolve import save
from town import follow

N = 384
SEED = 399521
TESTS = [
    ('sold', 'early', 'A', 'V', .20),
    ('sold', 'late', 'A', 'I', .18),
    ('sold', 'early', 'C', 'A', .15),
    ('sold', 'early', 'T', 'A', .10),
    ('raw', 'early', 'V', 'A', .025),
    ('raw', 'early', 'C', 'A', .02),
]


def paths(name):
    return [(length, 'choice' if name == 'C' or (block > 0 and name == 'T') else 'archive',
             1 if name == 'I' and block == 2 else 8, block == 0 and name != 'V')
            for block,length in enumerate([64,128,128,128])]


PILOT = {
    'A': paths('I'),
    'B': paths('C')[:2],
    'C': [(192,'archive',8,False)],
}


def main(out):
    out.mkdir(parents=True, exist_ok=True)
    table = []
    roll = {}
    for name in 'AVCIT':
        hist,means = follow(name, N, SEED, paths(name))
        table.extend(hist)
        for tag,values in [('early',means[1]),('late',means[-1])]:
            table.append(dict(name=name, generation=tag, **{k:v.mean() for k,v in values.items()}))
            roll[name,tag] = values
    save(out, 'town_history.csv', table)
    contrasts = []
    labels, values = [], []
    for metric,tag,u,v,margin in TESTS:
        delta = roll[u,tag][metric] - roll[v,tag][metric]
        width = .375 if metric == 'raw' else 1.
        assert abs(delta).max() <= width
        lower = delta.mean()-width*np.sqrt(2*np.log(len(TESTS)/.05)/N)
        test = f'{tag}_{metric}_{u}-{v}'
        labels.append(test)
        contrasts.append(dict(test=test, mean=delta.mean(), lower=lower, margin=margin,
                              cleared=int(lower>margin), SD=delta.std(ddof=1)))
        values.append(delta)
    save(out, 'town_bounds.csv', contrasts)
    # Conditional raw hits are multiples of 1/(4*192), averaged over 32 dates.
    array = np.array(values).T * (4 * 192 * 32)
    assert np.max(np.abs(array - np.rint(array))) < 1e-8
    with (out/'town_pairs.csv').open("w", encoding="utf8", newline="") as f:
        np.savetxt(f,np.rint(array).astype(int),fmt="%d",delimiter=",",
                   header=",".join(labels),comments="")


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)

"""Aggregate the independently invented signals and compare the prizes they earn."""
import numpy as np
from pathlib import Path
import sys
from summary import table, interval
from search import ALL, METHODS, COMPARISONS, SECTORS, FAMILIES, get, grade
from prizes import BASIS


def data(work):
    return [dict(np.load(Path(work)/'outer'/f'{j}.npz')) for j in range(12)]


def principal(z):
    x = z.reshape(-1, z.shape[-1]).astype(float)
    v = np.linalg.eigh(x.T@x)[1][:, -1]
    # Orientation arbitrary. No discovery effect is ascribed to this sign.
    return (v*np.sign(v[np.argmax(abs(v))])).astype(np.float32)


def findings(work):
    groups = data(work)
    costs, align, coeff, path, checks = [], [], [], [], []
    for label, sectors in SECTORS.items():
        def stack(key):
            return np.stack([g[label+key] for g in groups]).astype(float)
        rules = stack('w')
        grade_set = stack('grade')
        stats = stack('diagnostics')
        new = principal(rules[:, :, 0])
        for j, basis in enumerate(BASIS):
            coeff.append(dict(search=label, term=basis, consensus=new[j],
                              mean_abs=np.abs(rules[:, :, 0, j]).mean()))
        variants = [
            principal(rules[:, :, m]) for m in (0, 1, 2, 3, 9)]
        # All search validation outcomes preceded the goal of testing a consensus.
        # Held-out outcomes below have been opened. Treat as development throughout.
        for i, n in enumerate((8, 12)):
            for budget, examples in enumerate((32, 256)):
                shared = np.stack([grade(np.stack(variants), get(work, 'paired', n, 44+j), examples)[:5]
                                   for j in range(24)]).reshape(12, 2, 5, 9)
                world = np.concatenate([grade_set[:, i, :, budget], shared], 2).mean(1)
                for j, name in enumerate((*ALL, 'combined', 'blind_group', 'one_group',
                                           'broken_group', 'factual_group')):
                    val = world[:, j]
                    average = val[:, :8].mean(-1)
                    adjusted = val[:, list(sectors)].mean(-1)
                    costs.append(dict(search=label, board=n, count=examples, method=name,
                                      **interval(average), own=adjusted.mean(),
                                      **dict(zip(FAMILIES, val.mean(0)))))
                    if budget == 1 and name in ('selected', 'combined'):
                        for z, contest in enumerate(ALL):
                            gap = (val-world[:, z])[:, list(sectors)].mean(-1)
                            checks.append(dict(search=label, board=n, method=name, rival=contest,
                                               **interval(gap)))
            for j, name in enumerate(METHODS):
                v = stats[:, i, :, j]
                means = v.mean((0, 1))
                abs_val = abs(v).mean((0, 1))
                align.append(dict(search=label, board=n, method=name,
                                  train=stack('train')[:, :, j].mean(),
                                  **dict(zip(COMPARISONS, means)),
                                  abs_genes=abs_val[0], abs_stakes=abs_val[1],
                                  abs_prediction=abs_val[2], abs_success=abs_val[9]))
            for j, val in enumerate(stack('old')[:, i].mean((0, 1))):
                path.append(dict(search=label, board=n, age=j, grade=val))
    table(work, 'outer', costs)
    table(work, 'alignment', align)
    table(work, 'consensus', coeff)
    table(work, 'outer_curve', path)
    table(work, 'outer_gaps', checks)


if __name__ == '__main__':
    findings(Path(sys.argv[1]))

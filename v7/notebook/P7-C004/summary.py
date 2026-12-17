"""Compact measurement, indexed data and paired comparisons. P7-C004."""
import csv
from pathlib import Path
import numpy as np
from scipy.stats import t


def table(work, name, rows):
    dest = Path(work)/'tables'
    dest.mkdir(exist_ok=True, parents=True)
    def value(x):
        if isinstance(x, (float, np.floating)):
            return '' if np.isnan(x) else format(x, '.10g')
        return x
    with (dest/(name+'.csv')).open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        for row in rows:
            assert row.keys() == rows[0].keys()
            w.writerow({k: value(v) for k, v in row.items()})


def interval(v, family=1):
    x = np.array(v, dtype=float)
    assert x.ndim == 1 and len(x) >= 2 and np.isfinite(x).all()
    mean = x.mean()
    se = x.std(ddof=1)/np.sqrt(len(x))
    half = se*t.ppf(1-.025/family, len(x)-1)
    return dict(n=len(x), mean=mean, se=se, lower=mean-half, upper=mean+half)


def contrasts(work, name, tests, units=False):
    result = []
    for label, x, how, size in tests:
        assert how in ('>', '<')
        iv = interval(x, len(tests))
        ok = iv['lower'] > size if how == '>' else iv['upper'] < size
        result.append(dict(test=label, **iv, direction=how, target=size, cleared=int(ok)))
    table(work, name, result)
    if units:
        assert len({len(x) for _, x, _, _ in tests}) == 1
        table(work, name+'_units', [dict(index=i, **{tag: v[i] for tag, v, _, _ in tests})
                                    for i in range(len(tests[0][1]))])
    return result

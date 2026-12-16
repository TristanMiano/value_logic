"""Shared small table and interval utilities. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import csv
import numpy as np
from scipy.stats import t


def table(work, name, rows):
    dest = Path(work) / 'tables'
    dest.mkdir(exist_ok=True, parents=True)
    def value(x):
        if isinstance(x, (float, np.floating)):
            if np.isnan(x):
                return ''
            return format(x, '.11g')
        return x
    with (dest / (name+'.csv')).open('w', newline='', encoding='utf-8') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        for row in rows:
            assert row.keys() == rows[0].keys()
            writer.writerow({k: value(v) for k, v in row.items()})


def interval(x, family=1):
    x = np.asarray(x, dtype=np.float64)
    assert x.ndim == 1 and len(x) > 1 and np.isfinite(x).all()
    mu = x.mean()
    se = x.std(ddof=1)/np.sqrt(len(x))
    half = se*t.ppf(1-.025/family, len(x)-1)
    return dict(n=len(x), mean=mu, se=se, lower=mu-half, upper=mu+half)


def contrasts(work, name, tests):
    results = []
    for label, x, relation, cutoff in tests:
        val = interval(x, len(tests))
        ok = val['lower'] > cutoff if relation == '>' else val['upper'] < cutoff
        results.append(dict(test=label, **val, direction=relation, target=cutoff,
                            cleared=int(ok)))
    table(work, name, results)
    return results

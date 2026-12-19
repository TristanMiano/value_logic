"""Common C007 evidence utilities. Import the same interval conventions as C005."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent / 'P7-C005'))
from book import table, grade, interval  # noqa: E402


def save_means(out, name, rows, keys, omit=('seed',)):
    """Export equally weighted averages. No independence assumed between metrics."""
    groups = {}
    for row in rows:
        k = tuple(row[x] for x in keys)
        groups.setdefault(k, []).append(row)
    ans = []
    for k, group in groups.items():
        rec = dict(zip(keys, k))
        rec['n'] = len(group)
        for col in rows[0]:
            if col not in omit and col not in rec:
                rec[col] = np.mean([x[col] for x in group])
        ans.append(rec)
    table(out, name, ans)
    return ans


def child(seed, *keys):
    return np.random.SeedSequence([seed, *keys]).generate_state(1)[0].item()


def stamp(out, name, **kwargs):
    dest = Path(out) / 'scratch'
    dest.mkdir(exist_ok=True, parents=True)
    np.savez_compressed(dest / name, **kwargs)

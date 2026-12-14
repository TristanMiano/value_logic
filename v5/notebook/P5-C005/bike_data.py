"""P5-C005 by Codex (GPT-6). Predeclared UCI Bike Sharing day table.

H. Fanaee-T (2013) https://doi.org/10.24432/C5W894, CC BY 4.0.
Derived service reliabilities, classes, replay decisions and timing splits.
"""
from csv import DictReader
from collections import Counter, defaultdict
from datetime import date
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO, StringIO
from pathlib import Path
from typing import NamedTuple
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np

SOURCE = "https://archive.ics.uci.edu/static/public/275/bike+sharing+dataset.zip"
SHA = "e03de4ee4ef4dc376ac6e04bf829673c6269e8eba5c60fa121640fa2f829504f"


class Day(NamedTuple):
    when: date
    work: int
    peak: int
    level: Q
    reg: Q
    casual: Q
    nreg: int
    ncas: int


def days(archive, year, verbose=True):
    assert __debug__
    buf = Path(archive).read_bytes() if archive else urlopen(SOURCE, timeout=35).read()
    with ZipFile(BytesIO(buf)) as z:
        data = z.read("hour.csv")
    assert sha256(data).hexdigest() == SHA
    group = defaultdict(dict)
    needed = [*range(6, 14), 17, 18]
    for row in DictReader(StringIO(data.decode())):
        if not row["dteday"].startswith(str(year)+"-"):
            continue
        d = date.fromisoformat(row["dteday"])
        h = int(row["hr"])
        assert h not in group[d]
        assert int(row["cnt"]) == int(row["casual"])+int(row["registered"])
        assert int(row["workingday"]) == int(d.weekday() < 5 and not int(row["holiday"]))
        group[d][h] = row
    skip = Counter()
    kept = []
    for d in sorted(group):
        rows = group[d]
        if not set(needed).issubset(rows):
            skip["missing"] += 1
            continue
        def total(col, first, stop):
            return sum(int(rows[h][col]) for h in range(first, stop))
        assert len({r["workingday"] for r in rows.values()}) == 1
        reg = total("registered", 6, 12)
        cas = total("casual", 6, 12)
        evening = total("cnt", 17, 19)
        noon = total("cnt", 12, 14)
        if not (reg and cas and noon+evening):
            skip["empty"] += 1
            continue
        kept.append(Day(d, int(rows[6]["workingday"]), int(2*evening >= 3*noon),
                        Q(evening, noon+evening),
                        Q(total("registered", 9, 12), reg),
                        Q(total("casual", 6, 9), cas), reg, cas))
    if verbose:
        print(year, "observed dates", len(group), "excluded", dict(skip), "eligible", len(kept))
    return kept


def col(days, name):
    return np.array([getattr(d, name) for d in days], dtype=float)


def overview(d):
    a = np.array([col(d, key) for key in Day._fields[1:]])
    print(Day._fields[1:])
    print("means", a.mean(axis=1).round(6))
    print("sd", a.std(axis=1).round(6))
    print("correlation", np.corrcoef(a).round(4))
    for label in ("work", "peak"):
        print(label)
        for y in (0, 1):
            z = a[:, col(d, label) == y]
            print(y, z.shape[1], z[:5].mean(axis=1).round(4), z[:5].std(axis=1).round(4))


if __name__ == "__main__":
    import sys
    overview(days(sys.argv[1] if len(sys.argv) > 1 else None, 2011))

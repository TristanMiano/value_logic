"""Recheck the outside review of da9febce. Independent code for its instances.

Data from R. Quinlan, UCI Auto MPG (1993), CC BY 4.0, doi 10.24432/C5859H.
New reference scores, verification and filing decisions are modeled.
"""
from bisect import bisect_left, bisect_right
from decimal import Decimal
from fractions import Fraction as F
from hashlib import sha256
from heapq import heapify, heappop, heappush
from io import BytesIO
from itertools import product
from pathlib import Path
import sys
from urllib.request import urlopen
from zipfile import ZipFile

URL = "https://archive.ics.uci.edu/static/public/9/auto+mpg.zip"
DIGEST = "48b830e11feee5572525f8f1691ddb9d38d3d7b7063edcd8fca672c2a5e17d8d"


def partitions(n):
    if n == 0:
        yield ()
    else:
        for start in partitions(n-1):
            for c in range(max(start, default=-1)+2):
                yield start+(c,)


def length(code):
    weights = [code.count(i) for i in set(code)]
    heapify(weights)
    cost = 0
    while len(weights) > 1:
        size = heappop(weights)+heappop(weights)
        cost += size
        heappush(weights, size)
    return F(cost, len(code))


def cube():
    data = list(product((-1, 1), repeat=2))
    found = {}
    for codes in partitions(len(data)):
        spent = length(codes)
        r = []
        for col in zip(*data):
            r.append(sum(F(sum(x for x, c in zip(col, codes) if c == a)**2,
                           codes.count(a)*len(codes)) for a in set(codes)))
        assert sum(r) <= spent
        found.setdefault(len(set(codes)), []).append((spent, sum(r)))
    assert sum(map(len, found.values())) == 15
    for k, a in found.items():
        print("number of cells, partitions, min length, max explained, attainable together",
              k, len(a), min(a)[0], max(x[1] for x in a), any(x == y for x, y in a))
        assert min(a)[0] == max(x[1] for x in a)


def raw(archive):
    buf = Path(archive).read_bytes() if archive else urlopen(URL, timeout=45).read()
    with ZipFile(BytesIO(buf)) as z:
        text = z.read("auto-mpg.data")
    assert sha256(text).hexdigest() == DIGEST
    table = [tuple(F(Decimal(x)) for x in row.split()[:8]) for row in
             text.decode().splitlines() if row.strip() and "?" not in row.split()[:8]]
    old, new = [[row for row in table if a <= row[6] < b]
                for a, b in [(70, 77), (77, 83)]]
    assert (len(old), len(new)) == (214, 178)
    labels = []
    for j in (2, 3, 1):
        ref = sorted(row[j] for row in old)
        labels.append([F(5, 8)+F(bisect_left(ref, row[j])+bisect_right(ref, row[j]),
                                    len(ref)*8) for row in new])
    return old, new, labels


def variance(col):
    n = len(col)
    return (n*sum(x*x for x in col)-sum(col)**2)/(n*n)


def explained(col, mask):
    # Regression on a binary regressor has explained variance cov^2 / var.
    n, k = len(col), sum(mask)
    cross = n*sum(x*b for x, b in zip(col, mask))-sum(col)*k
    return cross*cross/(n*n*k*(n-k))


def vehicles(archive=None):
    _, new, p = raw(archive)
    cash = sum(map(variance, p))/3
    print("common unit", cash, float(cash))
    cyl = [r[1] for r in new]
    fuel = [r[0] for r in new]
    masks = [[c == 8 or (c == 6 and y >= 23) or (c == 5 and y >= 35) or y >= 42
              for c, y in zip(cyl, fuel)], [c >= 6 for c in cyl],
             [sum(row)*1712 >= 3750 for row in zip(*p)]]
    for i, mask in enumerate(masks):
        gross = [explained(x, mask)/cash for x in p]
        single = gross[2]-F(2, 5)
        joint = sum(gross)/3-F(2, 5)
        saved = explained(fuel, mask)/variance(fuel)
        print(i, sum(mask), [round(float(g), 8) for g in gross],
              "net one, three and fuel", *map(float, (single, joint, saved)))
        if not i:
            assert sum(mask) == 41 and single > F(1, 10) > joint
            assert saved == F(25953, 474157)
            print("increase", float(F(12, 100)-saved))
            # Demand where this particular seller stops clearing .10 net.
            print("share replaced at .10", float((single-F(1, 10))/(single-joint)))


if __name__ == "__main__":
    assert __debug__
    cube()
    vehicles(*sys.argv[1:])

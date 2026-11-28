"""Replay the instrument comparison on Hippke et al.'s archived measurements."""

import argparse
import csv
import hashlib
import io
from collections import Counter
from fractions import Fraction as F
from itertools import chain, product
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile


URL = ("https://raw.githubusercontent.com/hippke/sonneberg/"
       "ccf37dcea8134eef5e1f547de104876344254d7f/data.zip")
DIGEST = "eb5827dbd5ebf55f780fd6f37fb046a4416528f6b04b05e749b3f95dcb833b0f"


def line_fit(groups):
    """Common magnitude slope, allowing a separate intercept for each group."""
    xy = xx = F(0)
    for group in groups:
        n = len(group)
        sx = sum(t for t, _ in group)
        sy = sum(y for _, y in group)
        xx += sum(t*t for t, _ in group) - sx*sx/n
        xy += sum(t*y for t, y in group) - sx*sy/n
    return 100*xy/xx, xx


def rows(archive, name):
    with archive.open(name) as raw:
        return [(F(t), F(mag)) for t, mag, _ in csv.reader(io.TextIOWrapper(raw))
                if t.strip()]


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("zipfile", type=Path, nargs="?", help="optional pinned data.zip")
    path = ap.parse_args().zipfile
    if path is None:
        with urlopen(URL, timeout=20) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError("Unexpected archive checksum")
    with ZipFile(io.BytesIO(data)) as archive:
        groups = {aperture: rows(archive, f"sternberg_{aperture}cm.csv")
                  for aperture in (10, 16, 40)}
        published_pool = rows(archive, "sternberg_all.csv")
    all_rows = list(chain.from_iterable(groups.values()))
    assert Counter(all_rows) == Counter(published_pool)
    print("individual groups vs released pooled file:", len(all_rows), len(published_pool),
          "same multiset:", Counter(all_rows) == Counter(published_pool))
    for scope in ((10,), (16,), (40,), (10, 16), (10, 40), (16, 40), (10, 16, 40)):
        members = [groups[key] for key in scope]
        pooled, total_xx = line_fit([list(chain.from_iterable(members))])
        within, within_xx = line_fit(members)
        print(scope, "N:", sum(map(len, members)), "pooled, within, time leverage retained:",
              f"{float(pooled):+.5f} {float(within):+.5f} {float(within_xx/total_xx):.3f}")
    shifted = [[(t, y + F(aperture, 100)) for t, y in group]
               for aperture, group in groups.items()]
    assert line_fit(groups.values()) == line_fit(shifted)
    assert line_fit([all_rows])[0] != line_fit([list(chain.from_iterable(shifted))])[0]
    pooled, total_xx = line_fit([all_rows])
    mean_time = sum(t for t, _ in all_rows) / len(all_rows)
    sensitivity = 100 * sum(abs(sum(t - mean_time for t, _ in group))
                            for group in groups.values()) / total_xx
    allowance = F(1, 20)
    slopes = []
    for signs in product((-1, 1), repeat=len(groups)):
        rows_with_offsets = [(t, y + sign*allowance)
                             for sign, group in zip(signs, groups.values()) for t, y in group]
        slopes.append(line_fit([rows_with_offsets])[0])
    assert (min(slopes), max(slopes)) == (pooled - allowance*sensitivity,
                                          pooled + allowance*sensitivity)
    print("per-mag slope sensitivity, offsets to hit zero / +0.164:",
          *(f"{float(x):.5f}" for x in (sensitivity, pooled/sensitivity,
                                        (F(164, 1000) - pooled)/sensitivity)))


if __name__ == "__main__":
    main()

"""Reconstruct two fiber loop comparisons on common one-second epochs (ROCIT 2022)."""

import io
import re
import zipfile
from fractions import Fraction

import numpy as np

from source_cache import read_source


def series(archive, node_pair):
    members = [n for n in archive.namelist() if n.startswith(node_pair + "/")]
    meta, = [n for n in members if n.endswith(".yml")]
    yaml = archive.read(meta).decode()
    num, den = [Fraction(re.search(field + r": '([.0-9]+)'", yaml).group(1))
                for field in ("numrhoBA", "denrhoBA")]
    nominal = num / den
    parts = []
    for name in members:
        if name.endswith(".dat"):
            with archive.open(name) as f:
                data = np.loadtxt(f, usecols=(0, 1, 2), ndmin=2)
            parts.append(data[data[:, 2] != 0, :2])
    data = np.vstack(parts)
    epoch = data[:, 0] * 86400
    tick = np.rint(epoch).astype(np.int64)
    assert np.max(np.abs(tick-epoch)) < 0.05
    assert np.all(np.isfinite(data[:, 1])) and len(np.unique(tick)) == len(tick)
    index = np.argsort(tick)
    return nominal, tick[index], data[index, 1]


def aligned(trio, shift=0):
    (nom1, t1, v1), (nom2, t2, v2), (nom3, t3, v3) = trio
    assert nom1 * nom3 == nom2
    times = np.intersect1d(np.intersect1d(t1, t2), t3-shift)
    first, second, third = [a[np.searchsorted(t, times + step)]
                            for t, a, step in ((t1, v1, 0), (t2, v2, 0), (t3, v3, shift))]
    # All three are fractional comparator outputs. The matching references are
    # transitive. Their first-order additive contrast avoids rounding away e-18.
    return times, (second - first - third)*1e18


def main():
    data = read_source("rocit_fibre.zip",
                       "https://zenodo.org/records/17107693/files/ROCIT%20campaign%20results.zip",
                       "6168e24a0c29ce0929e9651460f11ea77f151176e1ba3d0fe3428e1e08bd56bd")
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        sr = "PTB_Sr3_CombKnoten"
        syrte = "SYRTE_Sr2"
        common = series(archive, sr+"-"+syrte)
        for pivot in ("PTB_In_CombKnoten", "PTB_Yb_CombKnoten"):
            first = series(archive, pivot+"-"+sr)
            second = series(archive, pivot+"-"+syrte)
            trio = (first, second, common)
            print(pivot, "number of available seconds per edge", [len(t) for _, t, _ in trio])
            for shift in (0, 1):
                times, delta = aligned(trio, shift=shift)
                print(f"direct leg shifted by {shift}s: {len(times)} triples; |closure| median, "
                      f"95th percentile, max (e-18)", np.quantile(abs(delta), [0.5, 0.95, 1]))
            all_time_contrast = (np.mean(second[2])-np.mean(first[2])-np.mean(common[2]))*1e18
            print(f"unmatched all-available arithmetic means: contrast {all_time_contrast:.5f} e-18")
            assert len(aligned(trio)[0]) <= min(len(t) for _, t, _ in trio)


if __name__ == "__main__":
    main()

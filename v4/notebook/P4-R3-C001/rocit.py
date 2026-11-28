"""Compare clock, transition and link descriptions on ROCIT's published 38 ratios."""

import io
import re
import tarfile
from dataclasses import dataclass, replace
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import groupby, product

import numpy as np
from scipy.optimize import linprog

from clock_ratios import Comparison, network, reported
from source_cache import read_source


@dataclass(frozen=True)
class Row:
    number: int
    link: str
    ratio: Comparison


def source_tables():
    data = read_source("rocit_source.tgz", "https://arxiv.org/src/2505.06763v1",
                       "d7ec142523b8a443fe52d1ad084883c5291d8a46e869d1a429137b242cde1e0b")
    # Read the one text member in memory. All figures and third-party style
    # files in the source archive stay outside the repository.
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        tex = archive.extractfile("ARXIV.tex").read().decode("utf-8")
    rows = []
    for line in tex.splitlines():
        fields = [v.strip() for v in line.removesuffix(r"\\").split("&")]
        if len(fields) != 6 or not fields[0].isdigit() or fields[3] not in ("Local", "Fiber", "GNSS"):
            continue
        number, digits, _, link, numerator, denominator = fields
        val, width = re.fullmatch(r"([.\d]+)\((\d+)\)", digits.replace("~", "")).groups()
        clean = lambda name: name.replace("$^+$", "+")
        r = reported(number, clean(numerator), clean(denominator), val, int(width))
        rows.append(Row(int(number), link, r))
    assert [r.number for r in rows] == list(range(1, 39))

    corr = np.eye(38)
    pattern = r"\$r\(\\text\{(\d+),(\d+)\}\)\$ +&\s*([-.\d]+)"
    entries = re.findall(pattern, tex)
    assert len({(a, b) for a, b, _ in entries}) == len(entries) == 242
    for a, b, val in entries:
        i, j = int(a)-1, int(b)-1
        corr[i, j] = corr[j, i] = float(val)
    return rows, corr


def transition(instrument):
    return instrument.split(" ", 1)[1]


def project(rows, model):
    def node(instrument, channel):
        if model == "transition":
            return transition(instrument)
        if model == "instrument":
            return instrument
        if model == "INRIM channel":
            return instrument + (" GNSS" if instrument == "INRIM Yb" and channel == "GNSS" else "")
        raise ValueError(model)
    return [replace(r.ratio, numerator=node(r.ratio.numerator, r.link),
                    denominator=node(r.ratio.denominator, r.link)) for r in rows]


def log18(value):
    with localcontext() as ctx:
        ctx.prec = 70
        return float((Decimal(value.numerator)/Decimal(value.denominator)).ln() * 10**18)


def nominal_frequency(rows):
    # Choose arbitrary reference frequencies once per transition so main
    # computations need only the small residuals. Never subtract close doubles.
    base = {}
    todo = [(transition(r.ratio.denominator), transition(r.ratio.numerator), r.ratio.value)
            for r in rows]
    while todo:
        if not any(u in base or v in base for u, v, _ in todo):
            base[todo[0][0]] = F(1)
        pending = []
        for u, v, ratio in todo:
            if u in base and v not in base:
                base[v] = base[u]*ratio
            if v in base and u not in base:
                base[u] = base[v]/ratio
            if v not in base:
                pending.append((u, v, ratio))
        todo = pending
    return base


def observations(rows, base):
    residuals = [log18(r.ratio.value * base[transition(r.ratio.denominator)]
                       / base[transition(r.ratio.numerator)]) for r in rows]
    widths = [float(10**18*r.ratio.width/r.ratio.value) for r in rows]
    return np.array(residuals), np.array(widths)


def approximate_fit(projected, y, widths):
    nodes = sorted({n for r in projected for n in (r.numerator, r.denominator)})
    A = np.zeros((len(projected), len(nodes)))
    for ix, r in enumerate(projected):
        A[ix, nodes.index(r.numerator)] += 1
        A[ix, nodes.index(r.denominator)] -= 1
    W = A / widths[:, None]
    matrix = np.c_[np.r_[W, -W], -np.ones(2*len(y))]
    result = linprog(np.r_[np.zeros(len(nodes)), 1], A_ub=matrix, b_ub=np.r_[y, -y]/np.tile(widths, 2),
                     bounds=[(None, None)]*len(nodes) + [(0, None)])
    assert result.success
    return result.fun


def certified_fit(rows, model, base):
    projected = project(rows, model)
    y, widths = observations(rows, base)
    approx = approximate_fit(projected, y, widths)
    # The linearized fit locates the answer. Exact multiplicative rational
    # interval feasibility certifies each printed bracket independently of it.
    scaled = int(approx * 100000)
    lo = F(max(0, scaled-1), 100000)
    hi = F(scaled+2, 100000)
    assert network(projected, hi) is not None
    assert lo == 0 or network(projected, lo) is None
    return lo, hi


def holdout(rows):
    # Hold out BOTH direct measurements of this pair (fiber no. 12, GNSS no. 38).
    # From the local/fiber subset derive the interval only through other clocks.
    train = [r for r in rows if r.number <= 11]
    raw = [r.ratio for r in train]
    bounds = network(raw, F(1))
    assert bounds is not None
    src, dst = ("SYRTE Sr", ""), ("PTB Sr", "")
    lo, hi = 1/bounds[dst, src], bounds[src, dst]
    print("Inferred PTB Sr/SYRTE Sr fractional offset, e-18:",
          f"[{float((lo-1)*10**18):.3f}, {float((hi-1)*10**18):.3f}]")
    for j in (12, 38):
        direct = rows[j-1].ratio
        interval = (direct.value-direct.width, direct.value+direct.width)
        print(f"row {j}: {float((direct.value-1)*10**18):.1f} +/- "
              f"{float(direct.width*10**18):.1f}, interval overlap:",
              max(interval[0], lo) <= min(interval[1], hi))


def contrasts(rows, corr, base):
    y, widths = observations(rows, base)
    covariance = corr * widths[:, None] * widths[None, :]
    print("printed correlation matrix eigenvalue range:", np.linalg.eigvalsh(corr)[[0, -1]])
    for label, coeffs in (("common In path vs direct Sr", {4: 1, 3: -1, 12: -1}),
                          ("common Yb+(E3) path vs direct Sr", {9: 1, 8: -1, 12: -1}),
                          ("same Yb path via GNSS vs fiber", {16: 1, 6: -1})):
        v = np.zeros(len(rows))
        for row, sign in coeffs.items():
            v[row-1] = sign
        std = np.sqrt(v @ covariance @ v)
        independent = np.linalg.norm(v * widths)
        print(f"{label}: log contrast {v@y:.3f}, propagated std {std:.3f}, "
              f"diagonal-only {independent:.3f} (all e-18)")


def channel_diagnostic(rows):
    # Direct disagreements nominate candidate endpoints without a station label.
    conflicts = []
    for r in rows:
        for s in rows:
            if r.link != "Fiber" or s.link != "GNSS":
                continue
            a, b = r.ratio, s.ratio
            if (a.numerator, a.denominator) == (b.numerator, b.denominator):
                if abs(a.value-b.value) > a.width+b.width:
                    conflicts.append((r.number, s.number, {a.numerator, a.denominator}))
    suspects = set.intersection(*(pair for _, _, pair in conflicts))
    assert suspects == {"INRIM Yb"}
    print("Direct one-width conflicts", [(a, b) for a, b, _ in conflicts], "intersection", suspects)

    def involves_station(r):
        return r.link == "GNSS" and "INRIM Yb" in (r.ratio.numerator, r.ratio.denominator)

    # Freeze the diagnosis and calibrate the channel using only no. 16.
    held = [r for r in rows if involves_station(r) and r.number != 16]
    base = [r for r in rows if not involves_station(r)]
    for model, train in (("instrument", base), ("INRIM channel", base+[rows[15]])):
        bounds = network(project(train, model), F(1))
        assert bounds is not None
        predictions = []
        for row, r in zip(held, project(held, model)):
            n, d = (r.numerator, ""), (r.denominator, "")
            lo, hi = 1/bounds[n,d], bounds[d,n]
            # Some held-out boxes only overlap part of the extrapolated box.
            success = max(lo, r.value-r.width) <= min(hi, r.value+r.width)
            predictions.append((row.number, success, float((hi/lo-1)*10**18)))
        print(model, "held INRIM/GNSS (row, box overlap, full predicted width e-18)",
              [(i, ok, round(width, 1)) for i, ok, width in predictions])
    full = network(project(rows, "INRIM channel"), F(1))
    n, d = ("INRIM Yb GNSS", ""), ("INRIM Yb", "")
    print("Conditional effective INRIM GNSS/fiber offset e-18:",
          [round(float((v-1)*10**18), 3) for v in (1/full[n,d], full[d,n])])


def partitions(names):
    """All set partitions of the named realizations of one transition."""
    if not names:
        yield ()
        return
    name = names[0]
    for groups in partitions(names[1:]):
        yield ((name,), *groups)
        for j, group in enumerate(groups):
            yield (*groups[:j], (name, *group), *groups[j+1:])


def smallest_descriptions(rows):
    instruments = {n for r in rows for n in (r.ratio.numerator, r.ratio.denominator)}
    ordered = sorted(instruments, key=lambda n: (transition(n), n))
    options = [list(partitions(tuple(names))) for _, names in groupby(ordered, key=transition)]
    candidates = []
    for choice in product(*options):
        groups = [group for part in choice for group in part]
        mapping = {n: group[0] for group in groups for n in group}
        for split in (False, True):
            def name(n, channel):
                if split and n == "INRIM Yb" and channel == "GNSS":
                    return "INRIM on GNSS"
                return mapping[n]

            projected = [replace(r.ratio, numerator=name(r.ratio.numerator, r.link),
                                 denominator=name(r.ratio.denominator, r.link)) for r in rows]
            bounds = network(projected, F(1))
            candidates.append((len(groups)+int(split), groups, split, bounds, mapping))
    viable = [c for c in candidates if c[3] is not None]
    fewest = min(size for size, *_ in viable)
    minimal = [c for c in viable if c[0] == fewest]
    assert (len(candidates), len(viable), fewest, len(minimal)) == (40, 6, 9, 2)
    print("One-width descriptions:", len(viable), "feasible out of", len(candidates),
          "with", len(minimal), "minimal at", fewest, "effective nodes")
    for _, groups, split, bounds, mapping in minimal:
        assert split
        print("Pooled instruments:", [g for g in groups if len(g) > 1])
        for species in ("Sr", "Yb+(E3)"):
            n, d = [(mapping[lab+" "+species], "") for lab in ("NPL", "PTB")]
            interval = (1/bounds[n, d], bounds[d, n])
            print(" NPL/PTB", species, "offset in e-18:",
                  [round(float((v-1)*10**18), 4) for v in interval])


def main():
    rows, corr = source_tables()
    base = nominal_frequency(rows)
    print("primary ratio rows", len(rows), "printed off-diagonal nonzero correlations",
          np.count_nonzero(np.triu(corr, 1)))
    for label, subset in (("local and fiber", rows[:12]), ("GNSS", rows[12:]), ("all", rows)):
        for model in ("transition", "instrument", "INRIM channel"):
            lo, hi = certified_fit(subset, model, base)
            print(f"{label:<15} {model:<15}: [{float(lo):.5f}, {float(hi):.5f}]")
    holdout(rows)
    contrasts(rows, corr, base)
    channel_diagnostic(rows)
    smallest_descriptions(rows)


if __name__ == "__main__":
    main()

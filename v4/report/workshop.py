"""Reproduce the paper's joint result for geometry and complementary ends."""

import argparse
from fractions import Fraction as F
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "notebook" / "P4-R8-C001"))
from recursive_prices import call, files, mean, middle_laws, option_values
from routing_from_reservations import PAIRS, ring_panel


def audit():
    starts, prices, ranks, physical_edges, controls = ring_panel()
    light_values, dark_values = [], []
    extreme_values = {strike: [] for strike in (F(1, 5), F(4, 5))}
    compared = 0
    for record in files("everyone wins"):
        light = middle_laws(record)
        dark = [tuple((1 - p, mass) for p, mass in law) for law in light]
        for first, other in zip(light, dark):
            for strike in (F(1, 5), F(1, 2), F(4, 5)):
                light_gain = call(first, strike) - max(mean(first) - strike, 0)
                dark_gain = call(other, 1 - strike) - max(mean(other) - (1 - strike), 0)
                assert light_gain == dark_gain
            compared += 1
        light_values.append(option_values(light, F(1, 2), F(1, 25))[1])
        dark_values.append(option_values(dark, F(1, 2), F(1, 25))[1])
        for strike, values in extreme_values.items():
            values.append(option_values(light, strike, F(1, 25))[1])
    assert light_values == dark_values == [prices[k] for k in ranks[0]]
    assert all(max(values) < F(67, 1000) for values in extreme_values.values())
    cutoff = sum(price < F(67, 1000) for price in prices)
    binary = ranks >= cutoff
    differences = np.count_nonzero(binary != binary[0], axis=1)
    assert len(starts) == 35 and compared == 4410 and binary[0].sum() == 17
    assert len(np.unique(binary, axis=0)) == 2520 and min(differences[differences > 0]) == 8
    sold_starts = [board for board, sold in zip(starts, binary[0]) if sold]
    degrees = [sum((board >> site) & 1 for board in sold_starts) for site in range(7)]
    assert degrees == [5, 7, 7, 9, 9, 7, 7]
    high = ranks == len(prices) - 1
    archives, groups, sizes = np.unique(high, axis=0, return_inverse=True, return_counts=True)
    assert len(archives) == 840 and np.all(sizes == 3) and np.all(archives.sum(axis=1) == 8)
    for group in range(len(archives)):
        members = groups == group
        assert len(set(controls[members])) == 1
        assert np.all(physical_edges[members].sum(axis=0) == 1)
    matching = np.all(high == high[0], axis=1)
    rings = physical_edges[matching]
    assert np.all(controls[matching] == 0) and np.all(rings.sum(axis=0) == 1)
    print(f"{compared} conditional jobs, three complementary strike pairs, equal premiums")
    print("35 reservation decisions, 17 purchases, 2520 distinct moderate-fee archives")
    print("No purchases at the .067 fee for either extreme light strike")
    print("840 high-fee archives of size 3, one shared control and each edge in one ring per archive")
    return rings


def draw(rings):
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "DejaVu Sans", "pdf.fonttype": 42})
    angles = np.pi / 2 - 2 * np.pi * np.arange(7) / 7
    points = np.column_stack((np.cos(angles), np.sin(angles)))
    figure, axes = plt.subplots(1, 3, figsize=(6.05, 2.18))
    for row in rings:
        pairs = [pair for pair, present in zip(PAIRS, row) if present]
        distances = {min(j - i, 7 - (j - i)) for i, j in pairs}
        assert len(distances) == 1
        step = distances.pop()
        axis = axes[step - 1]
        for i, j in pairs:
            chosen = (i, j) == (0, 1)
            axis.plot(*points[[i, j]].T, color="#9b431d" if chosen else "#415465",
                      linewidth=3.1 if chosen else 1.45, zorder=1)
        for i, (x, y) in enumerate(points):
            axis.scatter(x, y, s=132, facecolor="#203b4a" if i == 0 else "white",
                         edgecolor="#203b4a", linewidth=1.1, zorder=2)
            axis.text(x, y, str(i), ha="center", va="center", fontsize=8.1,
                      color="white" if i == 0 else "#203b4a", zorder=3)
        axis.set(xlim=(-1.27, 1.27), ylim=(-1.19, 1.23), aspect="equal")
        axis.set_axis_off()
        axis.set_title(f"Step {step}", fontsize=9.8, pad=2)
    figure.subplots_adjust(left=.01, right=.99, top=.87, bottom=.03, wspace=.07)
    figure.savefig(HERE / "rings.png", dpi=260, facecolor="white")
    figure.savefig(HERE / "rings.pdf", facecolor="white",
                   metadata={"CreationDate": None, "ModDate": None})
    plt.close(figure)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--figure", action="store_true", help="also write the two figure formats")
    if parser.parse_args().figure:
        draw(audit())
    else:
        audit()

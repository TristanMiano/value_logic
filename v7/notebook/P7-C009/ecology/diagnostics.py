"""Exploration after all four blocks. Reuse the committed seeds, no new inference."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from emergence import START, CELLS, GROUP, accuracy, STEP
from repair import reactions, default_rng, np
import pandas as pd


def unaided(seed):
    # Reuse the 313xxx starts. No observed reaction pattern or profile counts.
    rng = default_rng([seed, 5214])
    from emergence import P
    code = np.stack((default_rng([seed, 8080]).integers(4, size=CELLS), (P * 4).astype(int)))
    rows = []
    for step in range(STEP + 1):
        if step in (0, 4, 16, 32, 64, 120, STEP):
            aligned = accuracy(code)
            for i, name in enumerate(START):
                rows.append(dict(arm="unobserved", founder=name, step=step,
                                 exact=(aligned[i] == 1), align=aligned[i]))
        if step == STEP:
            break
        kids = np.broadcast_to(code[:, None], (2, GROUP - 1, CELLS)).copy()
        # Uniform pair (including unused labels) or skip. Old and new differ.
        old = rng.integers(4, size=(2, GROUP - 1, 1))
        new = (old + rng.integers(1, 4, size=old.shape)) % 4
        merge = rng.random(old.shape) < .5
        kids = np.where((kids == old) & merge, new, kids)
        cell = rng.integers(CELLS, size=(2, GROUP - 1))
        kids[np.arange(2)[:, None], np.arange(GROUP - 1), cell] = rng.integers(4, size=cell.shape)
        pool = np.concatenate((code[:, None], kids), axis=1)
        # Only the scalar group fitness influences the optimizer.
        value = reactions(pool)[0]
        tie = value == value.max(1, keepdims=True)
        chosen = (tie * rng.random(value.shape)).argmax(1)
        code = pool[np.arange(2), chosen]
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--search", type=Path, required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    first = np.load(args.search / "winners.npy")
    assert first.shape == (128, 8, 64)
    _, full, _, live = reactions(first[:, :2])
    print("Distinct reaction counts in the original Open winners")
    print(np.bincount([len(set(r[m])) for rr, mm in zip(full, live) for r, m in zip(rr, mm)]))
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        cases = list(pool.map(unaided, range(313000, 313128)))
    panels = pd.DataFrame([row for run in cases for row in run])
    table = panels.groupby(["arm", "founder", "step"], as_index=False).mean()
    table.to_csv(args.out / "exploration.csv", index=False, float_format="%.8f", lineterminator="\n")
    print(table.groupby("step")[["exact", "align"]].mean())


if __name__ == "__main__":
    main()

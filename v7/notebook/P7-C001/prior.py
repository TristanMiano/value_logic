"""Read the archived Phase IX extension groups, without running its code."""
import csv
from io import BytesIO
from pathlib import Path
import sys
from zipfile import ZipFile
import numpy as np

GAMES = ("tictactoe", "connect4", "reversi4")
ARMS = [(g, "sampled") for g in GAMES] + [(GAMES[0], "exact")]


def extract(repo, dest):
    base = Path(repo) / "experiments" / "phase_ix_extension"
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    with open(base / "summary" / "per_target.tsv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    teachers = list(dict.fromkeys(r["teacher"] for r in rows))
    targets = list(dict.fromkeys(r["target"] for r in rows))
    assert (len(teachers), len(targets)) == (37, 44)
    assert teachers[:32] == targets[:32]
    for game, arm in ARMS:
        scores = []
        for start in range(100, 372, 16):
            path = base / "records" / game / f"{start}-{start+15}.zip"
            with ZipFile(path) as z:
                for i in range(start, start+16):
                    name = f"b{i:03d}/{arm}/group.npz"
                    raw = z.read(name) if name in z.namelist() else (base / game / name).read_bytes()
                    with np.load(BytesIO(raw), allow_pickle=False) as group:
                        assert list(group["sources"]) == teachers
                        data = group["direct"]
                        assert data.shape == (37, 44, 8, 5)
                        # Six strata of 16 held positions. Last two are opening starts.
                        scores.append(data[..., :6, 0].sum(axis=-1) / 96)
        score = np.stack(scores)
        target = {(r["teacher"], r["target"]): float(r["score"]) for r in rows
                  if (r["game"], r["arm"]) == (game, arm)}
        reference = [[target[t, u] for u in targets] for t in teachers]
        np.testing.assert_allclose(score.mean(0), reference, atol=2e-12, rtol=0)
        print(game, arm, score.shape, "all 1,628 means reproduced", flush=True)
        np.savez_compressed(dest / f"{game}_{arm}.npz", scores=score, teachers=teachers,
                            targets=targets)


if __name__ == "__main__":
    extract(*sys.argv[1:])

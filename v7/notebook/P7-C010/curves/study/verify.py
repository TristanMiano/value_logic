"""Secondary verification of the stored board receipts and solver outputs."""

from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import sys

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"

from teach import ALL, BITS, COUNT, MASKS, SITES, demonstrate, openings

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import openings as full_minimax

FOLDER = Path(os.environ.get("TEMP", "/tmp")) / "vl7c10" / "curves" / "study"


def verify_table(side, blank, red, f):
    # Independent per-coloring breadth-first search.
    assert len(blank) == len(set(blank)) == 9
    assert len(red) == len(set(red)) == (side**2 - 9) // 2
    assert not set(blank) & set(red)
    graph = {}
    for k in range(side**2):
        r, c = divmod(k, side)
        graph[k] = {i * side + j for i, j in
                    ((r-1, c), (r, c-1), (r-1, c+1), (r+1, c-1), (r+1, c), (r, c+1))
                    if 0 <= i < side and 0 <= j < side}
    for state in MASKS:
        available = set(red)
        available.update(blank[i] for i in SITES if state & BITS[i])
        reached = available & set(range(side))
        stack = list(reached)
        while stack:
            new = (graph[stack.pop()] & available) - reached
            reached.update(new)
            stack.extend(new)
        assert any(k // side == side-1 for k in reached) == ((f >> state) & 1)
    assert sum(1 << i for i in full_minimax(9, f)) == openings(f)


def verify_records(f, opposed):
    rec = demonstrate(f, opposed)
    wins = {s for s in MASKS if (f >> s) & 1}
    counts = Counter(zip(rec.actions.tolist(), rec.length.tolist(), rec.win.tolist()))
    for (code, depth, won), count in counts.items():
        assert count == COUNT >> depth
        actions = []
        while code:
            code, action = divmod(code, 20)
            actions.append(action)
        possible = set(MASKS)
        free = set(SITES)
        assert len(actions) == depth
        for action in reversed(actions):
            red = action >= 10
            i = action-10 if red else action-1
            assert possible & wins and possible - wins
            scores = {v: sum(bool(s & BITS[v]) for s in possible & wins) for v in free}
            best = {v for v in free if scores[v] == max(scores.values())}
            assert i == (max(best) if opposed and not red else min(best))
            possible = {s for s in possible if bool(s & BITS[i]) == red}
            free.remove(i)
        assert (possible <= wins) if won else not (possible & wins)
    for color, witness, won in zip(rec.color.tolist(), rec.witness.tolist(), rec.win.tolist()):
        assert won == ((f >> color) & 1) == ((f >> witness) & 1)
        assert color & witness == (witness if won else color)


def verify(folder, filename, key):
    info = json.loads((folder / filename).read_bytes())
    release = json.loads(Path(__file__).with_name(filename).read_bytes())
    if info != release:
        raise ValueError(f"Different {filename}. Compare versions, records and results.")
    for name, expected in info[key].items():
        content = (folder / (name + ".json")).read_bytes()
        assert hashlib.sha256(content).hexdigest() == expected
        if name.startswith("groups") or name == "rows":
            continue
        boards = json.loads(content)
        for board in boards:
            verify_table(**board)
        for board in boards[::17]:
            for opposed in (True, False):
                verify_records(board["f"], opposed)
        print(name, len(boards), "truth tables and minimax checks,", len(boards[::17]),
              "paired transcript checks")


if __name__ == "__main__":
    verify(FOLDER, "summary.json", "sha256")
    verify(FOLDER.with_name("stress"), "stress.json", "hashes")

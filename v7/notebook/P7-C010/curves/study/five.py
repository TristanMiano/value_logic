"""Small exact counterpart of the opposed-priority observation."""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from check import games_from_sets, openings, profile

GRIDS = """
BBBBBBBBB0BRB  BBBBBBBRB0BBB
BBBBBBBBRBRBB  BBBBBBBRBRBBB
RRRRRRBRBRBRR  RRRRRRBRBRBRR
RRRRRBRBRBRRR  RRRRRRBRBRBRR
RRRRRBR1BRRRR  RRRRRRB1RBRRR
RRRRBRBRBRRRR  RRRRRBRBRBRRR
RRRBRBRBRRRRR  RRRRRBRBRBRRR
RRBRBRBBBBRRR  RRBBBBRBRBRRR
RBRBB3RRRBRRR  RBRRR3BBRBRRR
RBRBRBBBRBRRR  BRBBBRBRBRRRR
BB2RRR4BRBBBB  RB2RRR4BBBBBB
BBBBBBRRBBBBB  RRBBBBBBBBBBB
BBBBBBRBBBBBB  RBBBBBBBBBBBB
"""


def solve(board):
    cells = {(i, j): v for i, row in enumerate(board) for j, v in enumerate(row)}
    assert len(board) == 13 and all(len(row) == 13 for row in board)
    red, blue = [{x for x in cells if cells[x] == c} for c in "RB"]
    blank = {int(v): x for x, v in cells.items() if v.isdigit()}
    assert len(red) == len(blue) == 82 and set(blank) == set(range(5))

    def connected(pieces, axis):
        marked = {v for v in pieces if v[axis] == 0}
        todo = list(marked)
        while todo:
            i, j = todo.pop()
            for di, dj in [(1, 0), (0, 1), (-1, 0), (0, -1), (1, -1), (-1, 1)]:
                v = i + di, j + dj
                if v in pieces and v not in marked:
                    marked.add(v)
                    todo.append(v)
        return any(v[axis] == 12 for v in marked)

    assert not connected(red, 0) and not connected(blue, 1)
    f = 0
    for s in range(32):
        r = red | {x for k, x in blank.items() if (s >> k) & 1}
        success = connected(r, 0)
        assert success != connected(cells.keys() - r, 1)
        f |= int(success) << s
    return f, blank


if __name__ == "__main__":
    (f, a), (g, b) = map(solve, zip(*(r.split() for r in GRIDS.strip().splitlines())))
    assert a == b
    assert f == games_from_sets(5, "13 023 024 124")
    assert g == games_from_sets(5, "13 034 024 124")
    assert openings(5, f) == [2] and openings(5, g) == [4]
    assert f ^ g == (1 << 13) | (1 << 25)
    for h in (f, g):
        rows = profile(5, h)
        assert rows[1] == rows[3] == (0, 0, 1, 4, 4, 1)
        for i in (0, 2, 4):
            assert rows[i] != rows[1] and all(x <= y for x, y in zip(rows[i], rows[1]))
    for s in range(32):
        if s & 2 or not s & 8:  # Red 1 or Blue 3
            assert (f >> s) & 1 == (g >> s) & 1
    print("Both 13 x 13 boards, same five legal moves, unique wins 2 and 4.")

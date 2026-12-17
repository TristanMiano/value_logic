"""Independent game and sampling checks. Run from any checkout."""
import sys
from itertools import product
from pathlib import Path
import numpy as np
from disc import setup, candidates, place, sample, play_one


def alternatives(state):
    n = len(state)
    out = {}
    for i, j in zip(*np.where(state == 0)):
        take = []
        for dx, dy in product((-1, 0, 1), repeat=2):
            a, b = i+dx, j+dy
            ray = []
            while 0 <= a < n and 0 <= b < n:
                if state[a, b] == 1:
                    take.extend(ray)
                if state[a, b] != -1:
                    break
                ray.append((a, b))
                a += dx
                b += dy
        if take:
            new = state.copy()
            new[tuple(zip(*take))] = 1
            new[i, j] = 1
            out[i*n+j] = new
    return out


def unpack(b, n):
    return b.reshape(n+2, n+2)[1:-1, 1:-1]


def replay(n, seed, count):
    rng = np.random.default_rng(seed)
    passes = states = transitions = 0
    w = n + 2
    for run in range(count):
        board, directions = setup(n)
        p = 1
        skipped = False
        moves = np.empty(n*n, np.int32)
        while True:
            current = unpack(board, n)*p
            check = alternatives(current)
            m = candidates(board, p, directions, moves)
            assert set(check) == set((moves[:m]//w-1)*n + moves[:m]%w-1)
            states += 1
            if m:
                for j in range(m):
                    z = moves[j]
                    key = (z//w-1)*n + z%w-1
                    after = board.copy()
                    place(after, z, p, directions)
                    assert np.array_equal(unpack(after, n)*p, check[key])
                    transitions += 1
                i = moves[rng.integers(m)]
                place(board, i, p, directions)
                skipped = False
            elif skipped:
                break
            else:
                passes += 1
                skipped = True
            p = -p
    return states, transitions, passes


def inspect(n):
    # Check independent alternative set, outcome accounting and terminality.
    x, a, y, z, t, pref = sample(n, 500, 3, 2, min(n*n-4, int(.8*n*n)), 8922+n, 1, 2)
    assert (a[:, 0] != a[:, 1]).all()
    for state, moves, arms in zip(x, a, y):
        check = alternatives(state)
        for i, after in zip(moves, arms):
            assert np.array_equal(check[i], after)
    for out in z.reshape(-1, n, n):
        assert not alternatives(out) and not alternatives(-out)
    start = x.sum((-1, -2))[:, None, None]
    assert np.array_equal(z.sum((-1, -2)), start+t[..., 3]+2*t[..., 4])
    assert np.all(t[..., 1] >= t[..., 2])
    assert np.all(t[..., 0]+t[..., 3] == (t[..., 5]+1)//2)
    assert (t[..., 6] >= 1).all()
    board, directions = setup(n)
    moves = np.empty(n*n, np.int32)
    assert candidates(board, 1, directions, moves) == 4
    return replay(n, n*555, 50)


if __name__ == '__main__':
    for n in (4, 6, 8, 10, 12):
        print(n, *inspect(n), flush=True)

"""Disc reversal experiments. P7-C004, Codex (GPT-6).

Columns use row-major order. The sentinel border allows bounded direction
scans without wraparound. A pass changes the player. Two passes end a game.
"""
import numpy as np
from numba import njit


@njit(cache=True)
def setup(n):
    assert n >= 4 and n % 2 == 0
    w = n + 2
    m = n//2 * w + n//2
    b = np.empty(w*w, np.int8)
    for i in range(w*w):
        b[i] = 2 if i//w in (0, w-1) or i%w in (0, w-1) else 0
    b[m] = b[m+w+1] = -1
    b[m+1] = b[m+w] = 1
    return b, (-w-1, -w, -w+1, -1, 1, w-1, w, w+1)


@njit(cache=True)
def capture(b, i, p, step):
    j = i + step
    if b[j] != -p:
        return 0
    length = 1
    j += step
    while b[j] == -p:
        j += step
        length += 1
    return length if b[j] == p else 0


@njit(cache=True)
def legal(b, i, p, dirs):
    if b[i] == 0:
        for d in dirs:
            if capture(b, i, p, d):
                return True
    return False


@njit(cache=True)
def place(b, i, p, dirs):
    assert b[i] == 0
    b[i] = p
    total = 0
    for d in dirs:
        k = capture(b, i, p, d)
        for h in range(1, k+1):
            b[i+h*d] = p
        total += k
    assert total
    return total


@njit(cache=True)
def candidates(b, p, dirs, moves):
    size = 0
    w = dirs[-1]-1
    for i in range(w+1, len(b)-w-1):
        if legal(b, i, p, dirs):
            moves[size] = i
            size += 1
    return size


@njit(cache=True)
def index(i, w):
    return (i//w-1)*(w-2) + i%w-1


@njit(cache=True)
def play_one(b, p, dirs, moves, style):
    """Uniform, corner/edge oriented, or capture oriented."""
    w = dirs[-1]-1
    n = w-2
    if style == 0 or np.random.random() < .20:
        # Early exit without listing moves. Uniform even on fallback.
        for _ in range(12):
            z = np.random.randint(n*n)
            i = w+1 + z + 2*(z//n)
            if legal(b, i, p, dirs):
                return i
        m = candidates(b, p, dirs, moves)
        return -1 if m == 0 else moves[np.random.randint(m)]
    m = candidates(b, p, dirs, moves)
    best = -1
    hi = -1e6
    for j in range(m):
        i = moves[j]
        if style == 1:
            r = min(i//w - 1, n - i//w)
            c = min(i%w - 1, n - i%w)
            score = 5*(r+c == 0) + (r*c == 0) - 3*(max(r, c) == 1)
        else:
            score = 0
            for d in dirs:
                score += capture(b, i, p, d)
            if style == 3:
                score = -score
        s = score + np.random.random()
        if s > hi:
            hi = s
            best = i
    return best


@njit(cache=True)
def emit(b, dst, w, sign):
    n = w-2
    for r in range(n):
        for c in range(n):
            dst[r, c] = b[(r+1)*w+1+c]*sign


@njit(cache=True)
def finish(b, p, dirs, moves, own, other, scratch, stats):
    """Complete and record path features from the initial mover's perspective."""
    w = dirs[-1]-1
    passes = 0
    ply = 1
    high = 1
    swing = stats[4]
    while passes < 2:
        i = play_one(b, p, dirs, moves, own if p == 1 else other)
        if i < 0:
            passes += 1
            stats[0] += p
        else:
            passes = 0
            ply += 1
            # Count how often an occupied site changes possession.
            for d in dirs:
                k = capture(b, i, p, d)
                for h in range(1, k+1):
                    j = i+h*d
                    scratch[j] += 1
                    high = max(high, scratch[j])
            k = place(b, i, p, dirs)
            stats[1] += k
            stats[2] = max(stats[2], k)
            stats[3] += p
            stats[4] += p*k
            stats[5] = p
            swing += k * ply * p
        p = -p
    stats[6] = high
    stats[7] = swing


@njit(cache=True)
def sample(n, size, repeats, low, high, seed, own=0, other=0, prior=-1):
    """One two-way decision per independent prefix, no reuse of games.

    low..high inclusive are vacant-cell counts, before making the choice.
    Condition on reaching this phase and a genuine choice.
    """
    assert 2 <= low <= high <= n*n-4
    np.random.seed(seed)
    w = n+2
    moves = np.empty(n*n, np.int32)
    scratch = np.empty(w*w, np.int16)
    x = np.empty((size, n, n), np.int8)
    a = np.empty((size, 2), np.int16)
    y = np.empty((size, 2, n, n), np.int8)
    z = np.empty((size, 2, repeats, n, n), np.int8)
    t = np.zeros((size, 2, repeats, 8), np.int32)
    pref = np.empty((size, 4), np.int16)
    row = 0
    while row < size:
        b, dirs = setup(n)
        p = 1
        passes = 0
        steps = n*n-4 - np.random.randint(low, high+1)
        i1 = np.random.randint(4) if prior < 0 else prior
        i2 = np.random.randint(4) if prior < 0 else prior
        for _ in range(steps):
            i = play_one(b, p, dirs, moves, i1 if p == 1 else i2)
            if i < 0:
                p = -p
                passes += 1
                i = play_one(b, p, dirs, moves, i1 if p == 1 else i2)
                if i < 0:
                    break
            place(b, i, p, dirs)
            p = -p
        else:
            m = candidates(b, p, dirs, moves)
            if m < 2:
                continue
            emit(b, x[row], w, p)
            pref[row] = (p, i1, i2, passes)
            for arm in range(2):
                j = arm + np.random.randint(m-arm)
                moves[j], moves[arm] = moves[arm], moves[j]
            choices = (moves[0], moves[1])
            for arm in range(2):
                i = choices[arm]
                a[row, arm] = index(i, w)
                board = b.copy()
                for j in range(len(board)):
                    if board[j] != 2:
                        board[j] *= p
                captured = place(board, i, 1, dirs)
                emit(board, y[row, arm], w, 1)
                for r in range(repeats):
                    s = board.copy()
                    stat = t[row, arm, r]
                    stat[1] = stat[2] = stat[4] = captured
                    stat[3] = stat[5] = 1
                    for v in range(len(board)):
                        scratch[v] = int(board[v] == 1 and b[v] == -p)
                    finish(s, -1, dirs, moves, own, other, scratch, stat)
                    emit(s, z[row, arm, r], w, 1)
            row += 1
    return x, a, y, z, t, pref

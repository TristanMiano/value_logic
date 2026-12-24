"""Othello endgames at every legal choice. P7-C013, Codex (GPT-6).

The game engine advances reachable random prefixes from C004's opening.
The solver represents the ability to force any of 32 sets as a single word.
"""
from pathlib import Path
import sys
import numpy as np
from numba import njit

sys.path.append(str(Path(__file__).resolve().parents[2] / 'P7-C004'))
from disc import setup, legal, capture, place, emit

K = 5
WIDTH = 1 << K
END = np.array([sum(1 << j for j in range(WIDTH) if (j >> i) & 1)
                for i in range(K)], dtype=np.uint32)
NFEATURES = 24


@njit(cache=True)
def opening(n, left, style, vac, trace):
    """Uniform legal draws, or prefer a large or small flip among up to 3."""
    board, dirs = setup(n)
    w = n + 2
    z = 0
    for i in range(1, n+1):
        for j in range(1, n+1):
            a = w*i+j
            if board[a] == 0:
                vac[z] = a
                z += 1
    p, passes, moves = 1, 0, 0
    while z > left and passes < 2:
        best = -1
        high = -1e9
        found = 0
        for j in range(z):
            take = np.random.randint(j, z)
            vac[j], vac[take] = vac[take], vac[j]
            a = vac[j]
            if legal(board, a, p, dirs):
                if style == 0:
                    best = j
                    break
                count = 0
                for d in dirs:
                    count += capture(board, a, p, d)
                if style*count > high:
                    best = j
                    high = style*count
                found += 1
                if found == 3:
                    break
        trace[moves] = vac[best] if best >= 0 else -1
        moves += 1
        if best >= 0:
            place(board, vac[best], p, dirs)
            z -= 1
            vac[best] = vac[z]
            passes = 0
        else:
            passes += 1
        p = -p
    if z != left:
        return board, 0, moves
    # Stop after exactly the prescribed placements. Keep only decisions
    # for the player currently to move. A forced pass here is not a test.
    return board, p, moves


@njit(cache=True)
def group(m, n):
    if m <= -n:
        return 0
    if m < 0:
        return 1
    if m == 0:
        return 2
    if m < n:
        return 3
    return 4


@njit(cache=True)
def push(b, a, p, dirs, undo):
    b[a] = p
    cnt = 0
    for d in dirs:
        size = capture(b, a, p, d)
        for t in range(1, size+1):
            h = a+t*d
            undo[cnt] = h
            b[h] = p
            cnt += 1
    assert cnt > 0
    return cnt


@njit(cache=True)
def solve(b, vac, n, dirs, init, undo, stack, merge, scores, mass):
    """Iterative depth-first traversal starting after the opener's move.

    The opponent (-1) acts first and intersects forceable families. The
    opener (+1) unions. Keep the initial mover's signed margin throughout.
    """
    depth = 0
    stack[0, 0] = 0  # next vacancy to visit
    stack[0, 1] = 0  # children so far
    stack[0, 2] = 0  # consecutive passes
    stack[0, 3] = init
    nodes, finals = 1, 0
    while True:
        p = 1 if depth & 1 else -1
        row = stack[depth]
        nxt = -1
        if row[2] < 2:
            for i in range(row[0], len(vac)):
                if legal(b, vac[i], p, dirs):
                    nxt = vac[i]
                    row[0] = i+1
                    break
            if nxt >= 0 or row[1] == 0:
                if nxt < 0:
                    row[0] = len(vac)
                    stack[depth+1, 2] = row[2]+1
                    stack[depth+1, 3] = row[3]
                else:
                    cnt = push(b, nxt, p, dirs, undo[depth])
                    row[5] = cnt
                    stack[depth+1, 2] = 0
                    stack[depth+1, 3] = row[3]+p*(2*cnt+1)
                row[4] = nxt
                depth += 1
                nodes += 1
                stack[depth, 0] = 0
                stack[depth, 1] = 0
                continue
            value = merge[depth]
        else:
            value = END[group(row[3], n)]
            finals += 1
        if depth == 0:
            scores[0] = value
            mass[0], mass[1] = nodes, finals
            return
        depth -= 1
        row = stack[depth]
        if row[4] >= 0:
            b[row[4]] = 0
            for idx in range(row[5]):
                b[undo[depth, idx]] = p
        if row[1] == 0:
            merge[depth] = value
        elif p == -1:  # opener was at the parent
            merge[depth] |= value
        else:
            merge[depth] &= value
        row[1] += 1


@njit(cache=True)
def situation(b, a, m, cnt, dirs, vac, n, x):
    """Local and one-ply descriptors, never a solved continuation."""
    w = n+2
    r, c = a//w, a%w
    edge = 0
    for i in range(1, n+1):
        edge += b[w+i] + b[w*n+i]
    for i in range(2, n):
        edge += b[w*i+1] + b[w*i+n]
    x[0] = m / n
    x[1] = abs(m) / n
    x[2] = m-(2*cnt+1)
    x[3] = cnt
    x[4] = (r == 1 or r == n) and (c == 1 or c == n)
    x[5] = r == 1 or r == n or c == 1 or c == n
    x[6] = edge
    x[7] = b[w+1]+b[w+n]+b[n*w+1]+b[n*w+n]
    for k in range(2):
        p = k*2-1
        base = 8+k*8
        hi, lo = 0, n*n
        for u in vac:
            if b[u] != 0:
                continue
            flips = 0
            for d in dirs:
                ray = capture(b, u, p, d)
                flips += ray
                x[base+1] += ray > 0
            if flips:
                x[base] += 1
                x[base+2] += flips
                hi = max(hi, flips)
                lo = min(lo, flips)
                side = (u//w == 1 or u//w == n)
                top = (u%w == 1 or u%w == n)
                x[base+5] += side and top
                x[base+6] += side or top
        x[base+3] = hi
        x[base+4] = lo if hi else 0
        x[base+7] = x[base+2]/max(1., x[base])


@njit(cache=True)
def generate(n, size, left, seed, style=0):
    np.random.seed(seed)
    assert left >= 2 and left < n*n-4
    src = np.empty((size, n, n), np.int8)
    loc = np.full((size, left), -1, np.int32)
    labels = np.zeros((size, left), np.uint32)
    feat = np.zeros((size, left, NFEATURES), np.float32)
    tree = np.zeros((size, left, 2), np.int64)
    b, dirs = setup(n)
    w = n+2
    vac = np.empty(n*n, np.int32)
    undo = np.empty((2*left+4, n*n), np.int32)
    stack = np.empty((2*left+4, 6), np.int32)
    merge = np.empty(2*left+4, np.uint32)
    trace = np.empty(2*n*n, np.int32)
    j = 0
    while j < size:
        board, p, _ = opening(n, left, style, vac, trace)
        if p == 0:
            continue
        vals = vac[:left]
        np.random.shuffle(vals)
        m = 0
        for i in range(1, n+1):
            for k in range(1, n+1):
                h = w*i+k
                b[h] = board[h]*p
                m += b[h]
        count = 0
        for a in vals:
            count += legal(b, a, 1, dirs)
        if count < 2:
            continue
        emit(b, src[j], w, 1)
        i = 0
        for a in vals:
            if legal(b, a, 1, dirs):
                cnt = push(b, a, 1, dirs, undo[-1])
                after = m+1+2*cnt
                loc[j, i] = (a//w-1)*n+a%w-1
                situation(b, a, after, cnt, dirs, vals, n, feat[j, i])
                solve(b, vals, n, dirs, after, undo, stack, merge,
                      labels[j, i:i+1], tree[j, i])
                b[a] = 0
                for k in range(cnt):
                    b[undo[-1, k]] = -1
                i += 1
        assert i == count
        j += 1
    return src, loc, labels, feat, tree


if __name__ == '__main__':
    import time
    for n, left, size in [(8, 5, 1), (8, 6, 2048), (8, 7, 1024),
                          (26, 6, 2048), (26, 7, 512), (26, 8, 128)]:
        t = time.time()
        src, loc, labels, feat, tree = generate(n, size, left, seed=31415, style=0)
        print(n, left, size, round(time.time()-t, 3), (loc >= 0).sum()/size,
              len(np.unique(labels)), tree.sum((0,1))/size, flush=True)

"""Policy-level tests using all legal moves and a structured linear evaluator."""
import numpy as np
from numba import njit
from disc import setup, play_one, place, candidates, capture, emit
from motifs import orbits, motifs


@njit(cache=True)
def evaluate(b, w, p, weight, cells, regions, canon, count):
    """Specialized evaluator. Exactly dot(motifs.local(board), weight)."""
    n = w-2
    score = 0.
    for i in range(n):
        for j in range(n):
            h = (i+1)*w+j+1
            u = p*b[h]
            key = cells[i,j]
            if u != 0:
                score += weight[key]*u
            else:
                score += weight[key+regions]
                for d in (1, w, w+1, w-1, -1, -w, -w+1, -w-1):
                    v = b[h+d]
                    if v != 1 and v != -1:
                        continue
                    offset = 2*regions+count+5*(p*v > 0)
                    length = 1
                    q = h+2*d
                    while b[q] == v:
                        q += d
                        length += 1
                    score += weight[offset+min(length-1,3)]
                    if b[q] == -v:
                        score += weight[offset+4]
            if i+1 < n and j+1 < n:
                key2 = p*(b[h]+3*b[h+w]+9*b[h+1]+27*b[h+w+1])+40
                score += weight[2*regions+canon[key2]]
    return score


@njit(cache=True)
def select(b, p, dirs, moves, weights, cells, regions, canon, count):
    m = candidates(b, p, dirs, moves)
    if m == 0:
        return -1
    if m == 1:
        return moves[0]
    top = -1.e200
    best = -1
    ties = 0
    # Randomize numerical ties in evaluation order, including symmetric moves.
    for j in range(m):
        z = b.copy()
        place(z, moves[j], p, dirs)
        v = evaluate(z, dirs[-1]-1, p, weights, cells, regions, canon, count)
        if v > top+1.e-9:
            top = v
            best = moves[j]
            ties = 1
        elif v >= top-1.e-9:
            ties += 1
            if np.random.randint(ties) == 0:
                best = moves[j]
    return best


@njit(cache=True)
def match(n, seed, weight, op, own, side, cells, regions, canon, count,
          prefix=None, first=-1):
    """Play from the true opening. Positive pieces belong to the tested policy.
    op/own < 0 invokes the fitted policy. Other values select disc.play_one.
    """
    w = n+2
    b, dirs = setup(n)
    # When the agent plays second, invert the initial four colors first.
    if side < 0:
        for h in range(len(b)):
            if b[h] != 2:
                b[h] *= -1
    if prefix is not None:
        for i in range(n):
            for j in range(n):
                b[(i+1)*w+j+1] = prefix[i,j]
        assert side == 1 and first >= 0
    p = side
    moves = np.empty(n*n, np.int32)
    path = np.zeros(8, np.int32)
    scratch = np.zeros(len(b), np.int32)
    fliptime = np.zeros(len(b), np.int32)
    longest_lead = 0
    reversals = 0
    start = 0 if prefix is None else prefix.sum()
    lead = start
    last = start
    ahead = 0
    ply = skipped = 0
    while skipped < 2:
        style = own if p == 1 else op
        # Draw independent shocks by turn number for matched rollouts.
        np.random.seed((seed+12343*(p+1)+82091*ply+97*skipped) % 4294967291)
        if ply == 0 and first >= 0:
            i = (first//n+1)*w+1+first%n
        elif style >= 0:
            i = play_one(b, p, dirs, moves, style)
        else:
            i = select(b, p, dirs, moves, weight, cells, regions, canon, count)
        if i < 0:
            skipped += 1
            path[0] += p
        else:
            skipped = 0
            ply += 1
            for d in dirs:
                k = capture(b, i, p, d)
                for z in range(1, k+1):
                    q = i+d*z
                    scratch[q] += 1
                    fliptime[q] = ply
                    path[6] = max(path[6], scratch[q])
            k = place(b, i, p, dirs)
            lead += p*(1+2*k)
            longest_lead = max(longest_lead, lead)
            ahead += lead
            if lead:
                if lead*last < 0:
                    reversals += 1
                last = lead
            path[1] += k
            path[2] = max(path[2], k)
            path[3] += p
            path[4] += p*k
            path[5] = p
            path[7] += p*k*ply
        p = -p
    final = np.empty((n,n), np.int8)
    emit(b, final, w, 1)
    assert final.sum() == lead == start+path[3]+2*path[4]
    assert path[0]+path[3] == (path[5]+side)//2
    # Measures absent from the discovery language.
    touched = 0
    virgin = 0
    late = 0
    for j in range(len(b)):
        if b[j] in (1,-1):
            if scratch[j]:
                touched += 1
                if 3*fliptime[j] >= 2*ply:
                    late += 1
            else:
                virgin += b[j]
    return final, path, (reversals, longest_lead, ahead, touched, virgin, late)


@njit(cache=True)
def session(n, weights, own, op, games, seed, cells, regions, canon, count):
    """Each row is one policy. Both seats and openings have matched seeds."""
    x = np.empty((len(weights), games, n, n), np.int8)
    t = np.empty((len(weights), games, 8), np.int32)
    novel = np.empty((len(weights), games, 6), np.int32)
    np.random.seed(seed)
    seeds = np.empty(games, np.int64)
    for j in range(games):
        seeds[j] = np.random.randint(1, 2**31)
    for i in range(len(weights)):
        for j in range(games):
            player = 1 if j%2 == 0 else -1
            end, path, extra = match(n, seeds[j], weights[i], op, own[i],
                                     player, cells, regions, canon, count)
            x[i,j] = end
            t[i,j] = path
            novel[i,j] = extra
    return x, t, novel


def play(n, weights, own, op, games, seed):
    assert games % 2 == 0 and len(weights) == len(own) and op >= 0
    return session(n, np.ascontiguousarray(weights, dtype=float),
                   np.array(own, int), op, games, int(seed), *orbits(n), *motifs())


@njit(cache=True)
def future(x, a, op, seed, repeats, cells, regions, canon, count):
    n = x.shape[-1]
    z = np.empty((len(x), 2, repeats, n, n), np.int8)
    t = np.empty((len(x), 2, repeats, 8), np.int32)
    e = np.empty((len(x), 2, repeats, 6), np.int32)
    np.random.seed(seed)
    shocks = np.empty((len(x),2,repeats), np.int64)
    for i in range(shocks.size):
        shocks.flat[i] = np.random.randint(1, 2**31)
    h = np.zeros(2*regions+count+10)
    for i in range(len(x)):
        for j in range(2):
            for k in range(repeats):
                f, v, u = match(n, shocks[i,j,k], h, op, 0, 1, cells, regions,
                                canon, count, x[i], a[i,j])
                z[i,j,k] = f
                t[i,j,k] = v
                e[i,j,k] = u
    return z, t, e

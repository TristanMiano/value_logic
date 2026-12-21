"""P7-C010. Check Hex labels independently by physical flood fill and game recursion."""
from collections import deque
from functools import cache
from itertools import combinations
from math import factorial

import numpy as np

import contest
import economy
import stone

same = np.testing.assert_array_equal


@cache
def lattice(n, color):
    # Hex distance one. Wire the two banks separately to virtual cells.
    graph = [set() for _ in range(n*n + 2)]
    for i in range(n*n):
        r, c = divmod(i, n)
        for j in range(i):
            a, b = divmod(j, n)
            if max(abs(r-a), abs(c-b), abs(r+c-a-b)) == 1:
                graph[i].add(j)
                graph[j].add(i)
        for end, coord in enumerate((0, n-1)):
            if (r, c)[color] == coord:
                graph[n*n+end].add(i)
                graph[i].add(n*n+end)
    return graph


def physical(order, n, k, color):
    # Each Python int carries one bit per completion. No graph contraction.
    graph = lattice(n, color)
    full = (1 << (1 << k)) - 1
    allowed = [0]*(n*n) + [full, full]
    for i, x in enumerate(order):
        if i < k:
            a = 1 << (1 << i)
            reds = (full // (1+a))*a
        else:
            reds = full if i < (n*n+k)//2 else 0
        allowed[x] = full ^ reds if color else reds

    def flood(src):
        reached = [0]*len(graph)
        reached[src] = full
        queue = deque([src])
        while queue:
            i = queue.popleft()
            for j in graph[i]:
                new = reached[i] & allowed[j] & ~reached[j]
                if new:
                    reached[j] |= new
                    queue.append(j)
        return reached

    return flood(n*n), flood(n*n+1)


def bits(x, k):
    return np.unpackbits(np.frombuffer(x.to_bytes(1 << (k-3), "little"), np.uint8),
                         bitorder="little").astype(int)


@cache
def lut(k):
    return np.array([i.bit_length()-1 for i in range(1 << k)], np.int32)


def verify_graph(h, f, k):
    same(stone.crossings(h[0], k, lut(k)), f)
    same(stone.crossings(h[1], k, lut(k)), 1-f[::-1])


def small():
    legal = total = 0
    near = stone.grid(3)
    for k in (3, 5, 7, 9):
        graph = np.empty((2, k+2), np.int32)
        for holes in combinations(range(9), k):
            fixed = set(range(9)).difference(holes)
            for red in combinations(sorted(fixed), (9-k)//2):
                order = np.array(holes+red+tuple(sorted(fixed.difference(red))), np.int32)
                f, blue = (bits(physical(order, 3, k, side)[0][-1], k) for side in (0, 1))
                same(f+blue, 1)
                ok = stone.contract(order, 3, k, near, graph)
                assert ok == (f[0] == 0 and f[-1] == 1)
                total += 1
                if ok:
                    verify_graph(graph, f, k)
                    legal += 1
    print("3x3 balanced setups, legal", total, legal)


def distance(f, k):
    # Minimize Hamming distance over *all* ways to reverse the winner.
    def nearest(side):
        d = np.where(f == side, 0, k+1)
        for i in range(k):
            d = np.minimum(d, 1+d[np.arange(len(d)) ^ (1 << i)])
        return d
    return nearest(0)-nearest(1)


def recurse(d, k):
    # Direct recursion on free sites. Integers scaled by r! at r moves left.
    @cache
    def alternate(red, free):
        m = len(free)
        if not m:
            x = int(d[red])
            w = 1 if x > 0 else -1
            return x, -x, -abs(x), abs(x), w, w, x, -x, w, -w
        red_turn = m % 2 == 1
        children = [alternate(red | i if red_turn else red, free-{i}) for i in free]
        random = (5,) if red_turn else (4, 6, 7)
        best = max if red_turn else min
        return tuple(sum(v) if j in random else m*best(v)
                     for j, v in enumerate(zip(*children)))

    sites = frozenset(1 << i for i in range(k))
    v = np.array([alternate(i, sites-{i}) for i in sorted(sites)])/factorial(k-1)
    same(np.sign(v[:, :2]), v[:, 8:])
    alternate.cache_clear()

    @cache
    def coin(red, free):
        # No iid-completion assumption. Optimize after seeing whose turn it is.
        if not free:
            x = int(d[red])
            return ((1 if x > 0 else -1, x),)*3
        a = [coin(red | i, free-{i}) for i in free]
        b = [coin(red, free-{i}) for i in free]
        out = []
        for p in (1, 2, 3):
            row = []
            for j in (0, 1):
                u = [child[p-1][j] for child in a]
                w = [child[p-1][j] for child in b]
                value = p*max(u)+(4-p)*min(w)
                assert all(p*x+(4-p)*y == value for x, y in zip(u, w))
                row.append(value)
            out.append(row)
        return out

    z = np.array([coin(i, sites-{i}) for i in sorted(sites)])/4**(k-1)
    coin.cache_clear()
    return v[:, :8], np.concatenate([z[:, :, 0], z[:, :, 1]], axis=1)


def targets(order, n, k, data, index, v, turn):
    (a, b), (c, e) = [physical(order, n, k, color) for color in (0, 1)]
    f = bits(a[-1], k)
    same(bits(c[-1], k), 1-f)
    same(f, data["truth"][index])
    verify_graph(data["graph"][index], f, k)
    assert f[0] == 0 and f[-1] == 1

    d = distance(f, k)
    same(d, data["distance"][index])
    if k <= 9:
        v_ref, z_ref = recurse(d, k)
        same(v, v_ref.astype("f"))
        same(turn, z_ref)

    def territory(start, end):
        return sum(bits(start[x] | end[x], k) for x in order[:k])

    north, both, blue = territory(a, a), territory(a, b), territory(c, e)
    s = np.arange(1 << k)
    sites = 1 << np.arange(k)
    take = (s[:, None] & sites) != 0
    pivotal = f[:, None] != f[s[:, None] ^ sites]
    count = pivotal.sum(1)
    single = np.abs(d) == 1
    same(single, count > 0)
    clipped = np.clip(d, -4, 4)

    def fair(x):
        return (take.T @ x)/(1 << (k-1))

    even = fair(2*f-1)
    influence = pivotal.mean(0)
    same(influence, even-(2*f.mean()-1))
    grades = np.r_[-4:0, 1:5]
    histogram = fair((clipped[:, None] == grades).astype(int))
    same(histogram, data["histogram"][index])
    y = np.column_stack((np.sign(v[:, :2]), v[:, 0], v[:, 2], even, fair(clipped),
                         -fair(abs(clipped)), fair(count), fair(single.astype(int)), influence))
    same(y.astype("f"), data["targets"][index])

    z = []
    for x in (np.sign(d), d):
        for p in (1, 2, 3):
            # Exact integer numerator for each forced opening.
            weights = np.array([p**j*(4-p)**(k-1-j) for j in range(k)])
            w = weights[take.sum(1)-1]  # Empty set never contributes.
            z.append((take.T @ (w*x))/4**(k-1))
    same(np.column_stack(z), turn)

    kills, saves = count*f, count*(1-f)
    demand = np.column_stack((v[:, 4:6], z[0], z[2], v[:, 1], v[:, 6:8],
                              fair(k*f-kills)/k, v[:, 2:4], fair(saves), -fair(kills),
                              fair(north), fair(both), -fair(blue), fair(both-blue)))
    same(demand.astype("f"), data["demand"][index])
    same(np.column_stack([np.sign(v[:, :2]), v[:, 0], even]), data["extra"][index])
    exact = demand[:, 7]
    old = np.cumsum(take*(f-kills/k)[:, None], axis=0, dtype="f")[-1]/(1 << (k-1))
    return abs(old-exact).max(), abs(data["demand"][index, :, 7]-exact).max()


def precision_demo(d, turn, k):
    # Replay the previous single-precision intermediate sums for comparison.
    s = np.arange(1 << k)
    take = (s[:, None] & (1 << np.arange(k))) != 0
    counts = take.sum(1)-1
    for i, p in enumerate((1, 2, 3)):
        weights = np.array([p**j*(4-p)**(k-1-j) for j in range(k)])
        weighted = take*weights[counts, None]
        old = np.array([np.cumsum(x[:, None]*weighted, axis=0, dtype="f")[-1]
                        for x in d])/float(4**(k-1))
        now = turn[:, :, i+3]
        split = (now[:, :, None] == now[:, None, :]) & (old[:, :, None] != old[:, None, :])
        bad = now[np.arange(len(d)), old.argmax(1)] < now.max(1)
        print("Red chance, max old error, changed entries, split pairs, suboptimal",
              p/4, f"{abs(old-now).max():.3g}", (old != now).sum(), split.sum()//2, bad.sum())


def check(seed, n, k, count, pocket):
    data = economy.boards(seed, n, k, count, pocket, raw=True)
    h, o, f, hist = stone.deal(seed, n, k, count, pocket=k if pocket else 0)
    for field, expected in zip(("graph", "orders", "truth", "attempts"), (h, o, f, hist)):
        same(data[field], expected)
    same(economy.boards(seed, n, k, count, pocket, extra=False)["targets"], data["targets"])
    _, values, _, turns = contest.standard(f, k)
    errors = []
    active = []
    q = (n*n+k)//2
    for i, order in enumerate(o.astype(np.int32)):
        same(np.sort(order), np.arange(n*n))
        if pocket:
            holes = set(order[:k])
            cluster = {order[0]}
            for _ in range(k):
                cluster |= holes.intersection(set.union(*(lattice(n, 0)[x] for x in cluster)))
            assert cluster == holes
        # Transpose plus color exchange, half turn and reversed hole names.
        trans = np.r_[order[:k], order[q:], order[k:q]]
        for transformed, expected in (
                (trans % n*n+trans//n, 1-f[i, ::-1]), (n*n-1-order, f[i]),
                (np.r_[order[:k][::-1], order[k:]], f[i].reshape([2]*k).T.ravel())):
            graph = np.empty_like(h[i])
            assert stone.contract(transformed, n, k, stone.grid(n), graph)
            verify_graph(graph, expected, k)
        changes = f[i, np.arange(1 << k)[:, None] ^ (1 << np.arange(k))] != f[i, :, None]
        active.append(changes.any(0).sum())
        errors.append(targets(order, n, k, data, i, values[i], turns[i]))
    same(np.bincount(active, minlength=k+1)[1:], hist[1:])
    old, err = np.max(errors, 0)
    print("n, k, pocket, attempts, accepted, all relevant, max insurance error (old, now)",
          n, k, pocket, hist.sum(), count, hist[-1], f"{old:.3g}", f"{err:.3g}", flush=True)
    assert err < 3e-8
    if k == 13 and pocket:
        precision_demo(data["distance"], turns, k)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    small()
    for n, k in [(11, 5), (13, 7), (13, 9), (19, 9), (19, 11), (25, 13)]:
        for pocket in (False, True):
            check(6556 if k == 13 and pocket else 8870+n*10+k+pocket, n, k,
                  16 if k == 13 and pocket else 4, pocket)

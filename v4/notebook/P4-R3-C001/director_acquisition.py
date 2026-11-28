"""Compare prospective and retrospective purchases of optical-axis readings."""

from collections import Counter

import numpy as np

from director_data import SCALE, first_frame, perimeter, possible

M = 64
V = 16
ERROR = SCALE//40


def gap_score(g, first, last):
    # In integer angle units, < SCALE makes the lifted increment unambiguous
    # if the endpoints admit the contract. Equal half-turns fail this test.
    d = abs(int(first)-int(last))
    return V*g*(SCALE//M) + 2*ERROR + min(d, SCALE-d)


def online_sites(y):
    # Start at the mesh-size lower bound, distributed as evenly as possible.
    # Only acquire values at selected locations. Split an unresolved gap using
    # its length and the angular difference at its already observed endpoints.
    seen = {j*M//22: y[j*M//22] for j in range(22)}
    while True:
        sites = sorted(seen)
        vals = np.array([seen[i] for i in sites])
        wind = possible(vals, V, ERROR, sites)
        if len(wind) <= 1:
            return sites, wind
        unresolved = []
        for i, j in zip(sites, [*sites[1:], M+sites[0]]):
            g = j-i
            score = gap_score(g, seen[i], seen[j%M])
            if g > 1 and score >= SCALE:
                unresolved.append((score, -i, g))
        if not unresolved:
            return sites, wind
        _, neg_i, g = max(unresolved)
        new = (-neg_i+g//2) % M
        seen[new] = y[new]


def online(y):
    sites, wind = online_sites(y)
    return len(sites), wind


def safe_oracle(y):
    # Retrospective shortest cycle of individually unambiguous forward edges.
    # Global feasibility is inherited from the dense license.
    best = M+1
    for start in range(M):
        length = [M+1]*(M+1)
        length[0] = 0
        for rel in range(M):
            i = (start+rel) % M
            for g in range(1, min((M-1)//V, M-rel)+1):
                if gap_score(g, y[i], y[(i+g)%M]) < SCALE:
                    length[rel+g] = min(length[rel+g], length[rel]+1)
        best = min(best, length[M])
    return best


def lower_bound_designs():
    # A unique winding requires every gap < 1/V, hence <= 3 pixels. At
    # 22 positions the total slack from all-threes is just two pixels.
    options = set()
    for a in range(22):
        for b in range(a, 22):
            gaps = [3]*22
            gaps[a] -= 1
            gaps[b] -= 1
            for start in range(3):
                pos = start
                sites = []
                for g in gaps:
                    sites.append(pos % M)
                    pos += g
                options.add(tuple(sorted(sites)))
    assert len(options) == 736
    return sorted(options)


def main():
    field = first_frame()
    counts = Counter()
    options = lower_bound_designs()
    for r in range(8,105,16):
        for c in range(8,105,16):
            y = perimeter(field, r, c)
            target = possible(y, V, ERROR)
            assert len(target) == 1
            initial = [j*M//22 for j in range(22)]
            counts["22 fixed", len(possible(y[initial], V, ERROR, initial)) == 1] += 1
            used, wind = online(y)
            assert wind == target
            counts["online", used] += 1
            upper = safe_oracle(y)
            assert 22 <= upper <= M
            counts["edge oracle", upper] += 1
            if upper == 22:
                counts["exactly 22", True] += 1
            else:
                can = any(possible(y[list(p)], V, ERROR, p) == target for p in options)
                counts["exactly 22", can] += 1
    for label in ("22 fixed", "online", "edge oracle", "exactly 22"):
        print(label, sorted((stat, n) for (name, stat), n in counts.items() if name == label))


if __name__ == "__main__":
    main()

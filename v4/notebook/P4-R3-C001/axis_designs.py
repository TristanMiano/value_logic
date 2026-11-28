"""Select a common sampling geometry on the first frame, then freeze it."""

import argparse
from collections import Counter

import numpy as np

from director_acquisition import ERROR, M, V, gap_score, lower_bound_designs, online
from director_data import SCALE, first_frame, nearest, perimeter, possible, tensor_frames


def all_subsets_feasible(y, options, w):
    """Test each selection at the same winding using integer shortest paths."""
    t = np.arange(M)*(SCALE//M)
    delta = t[None,:]-t[:,None]
    q = np.array([-1,0,1])[:,None,None]
    weights = (V*abs(delta+q*SCALE)+2*ERROR+y[:,None]-y[None,:])//SCALE-q*w
    dense = weights.min(axis=0)
    edges = dense[options[:,:,None], options[:,None,:]]
    k = np.zeros(options.shape, dtype=np.int64)
    for _ in range(options.shape[1]):
        new = np.minimum(k,(k[:,:,None]+edges).min(axis=1))
        fixed = np.all(new == k,axis=1)
        if fixed.all():
            break
        k = new
    return fixed


def evaluate_patterns(loops, options):
    options = np.array(options)
    coverage = np.zeros(len(options), dtype=int)
    for y in loops:
        (target,) = possible(y,V,ERROR)
        # Windings are consecutive and the dense solution survives restriction.
        ok = ~(all_subsets_feasible(y,options,target-1) | all_subsets_feasible(y,options,target+1))
        coverage += ok
        for j in (0, len(options)//2, len(options)-1):
            sites = options[j]
            assert ok[j] == (possible(y[sites],V,ERROR,sites) == (target,))
    winner = int(coverage.argmax())  # lexicographically first in a tie
    return list(options[winner]), int(coverage[winner]), int((coverage == coverage.max()).sum())


def evenly_spaced(n):
    return [i*M//n for i in range(n)]


def loops_of(field):
    return [perimeter(field,r,c) for r in range(8,105,16) for c in range(8,105,16)]


def shortest_cycle(edges):
    """A circular selection meeting the permitted forward-gap condition."""
    best = None
    for start in range(M):
        paths = {0: []}
        for step in range(M):
            if step not in paths:
                continue
            i = (start+step) % M
            for g in (1, 2, 3):
                dest = step+g
                if dest <= M and edges[i,g]:
                    if dest not in paths or len(paths[step])+1 < len(paths[dest]):
                        paths[dest] = paths[step]+[i]
        if M in paths and (best is None or len(paths[M]) < len(best)):
            best = paths[M]
    return sorted(best) if best is not None else None


def common_geometry(loops):
    enough, necessary = {}, {}
    target = [nearest(y) for y in loops]
    assert all(possible(y,V,ERROR) == (w,) for y,w in zip(loops,target))
    for g in (1, 2, 3):
        for i in range(M):
            enough[i,g] = all(gap_score(g,y[i],y[(i+g)%M]) < SCALE for y in loops)
            necessary[i,g] = True
            if not enough[i,g]:
                inside = {(i+h) % M for h in range(1,g)}
                others = sorted(set(range(M))-inside)
                # If all the OTHER readings already allow another winding,
                # every selection omitting the interior of this gap does too.
                necessary[i,g] = all(possible(y[others], V, ERROR, others) == (w,)
                                     for y,w in zip(loops,target))
    cheap, certified = shortest_cycle(necessary), shortest_cycle(enough)
    assert cheap is not None and certified is not None
    print("common geometry lower and upper sizes:", len(cheap), len(certified), certified, flush=True)
    assert len(cheap) == len(certified) == 24
    return certified


def train():
    loops = loops_of(first_frame())
    grid22 = lower_bound_designs()
    grid23 = sorted({tuple(sorted((i+s)%M for i in evenly_spaced(23))) for s in range(M)})
    selections = []
    for options in (grid22,grid23):
        pick, count, ties = evaluate_patterns(loops, options)
        selections.append(pick)
        print(f"best fixed {len(pick)} geometry: {count}/49, {ties}/{len(options)} maximizing,",
              [int(v) for v in pick], flush=True)
    selections.append(common_geometry(loops))
    return selections


def temporal(selections):
    best22, best23, common = selections
    designs = {"fixed22": evenly_spaced(22), "learned22": best22, "fixed23": evenly_spaced(23),
               "learned23": best23, "learned24": common, "fixed32": evenly_spaced(32)}
    indices = list(range(53,530,53))
    cubes = tensor_frames(indices)
    totals, fees = Counter(), Counter()
    for j, frame in enumerate(indices):
        counts = Counter()
        for y in loops_of(cubes[:,:,j]):
            dense = possible(y,V,ERROR)
            assert len(dense) <= 1  # design-wide bound for 64 locations
            counts["dense"] += bool(dense)
            costs, answer = online(y)
            fees["dense fits" if dense else "dense fails", costs] += 1
            reports = {label: possible(y[sites],V,ERROR,sites) for label, sites in designs.items()}
            reports["adaptive"] = answer
            for label, result in reports.items():
                if dense:
                    assert set(dense).issubset(result)
                    counts[label] += result == dense
                else:
                    counts[label+" unique on rejected dense model"] += len(result) == 1
        totals.update(counts)
        print("frame",frame+1,"dense fits",counts["dense"],"adaptive matches",
              counts["adaptive"],"learned common matches",counts["learned24"], flush=True)
    print("Nine later frames", dict(sorted(totals.items())))
    print("Actual adaptive purchases per loop", sorted(fees.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--later", action="store_true")
    args = parser.parse_args()
    picks = train()
    if args.later:
        temporal(picks)

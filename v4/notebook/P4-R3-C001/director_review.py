"""Predeclared dense-review choices on a chronological held-out nematic sequence."""
from collections import Counter, defaultdict
from dataclasses import dataclass

import numpy as np

from director_acquisition import ERROR, M, V, online_sites
from director_data import SCALE, perimeter, possible, tensor_measurements

POSITIONS = [(r,c) for r in range(8,105,16) for c in range(8,105,16)]
PRIOR = [0, *range(53,530,53)]
LATER = list(range(478,530))


@dataclass(frozen=True)
class Loop:
    position: int
    nread: int
    licensed: bool
    ruled_out: bool
    rejected: bool
    weak: float
    swing: float


def assess(angles, strength, positions=POSITIONS):
    result = []
    for pos,(r,c) in enumerate(positions):
        y = perimeter(angles,r,c)
        sites, answer = online_sites(y)
        dense = possible(y,V,ERROR)
        assert len(dense) <= 1 and set(dense).issubset(answer)
        amp = perimeter(strength,r,c)[sites]
        diffs = np.abs(np.diff(np.r_[y[sites],y[sites[0]]]))
        gaps = np.diff([*sites, M+sites[0]])
        swing = np.max(np.minimum(diffs, SCALE-diffs) / (SCALE * gaps))
        result.append(Loop(pos, len(sites), len(answer)==1, not answer, not dense,
                           float(np.round(np.min(amp),6)), float(swing)))
    return result


def main():
    indices = PRIOR + LATER
    angles, strengths = tensor_measurements(indices)
    # The fixed-location policy can learn only from the earlier full records.
    prior_bad = Counter()
    total = Counter()
    score = defaultdict(lambda:np.zeros(3))
    weak_values = []
    for j,frame in enumerate(indices):
        data = assess(angles[:,:,j], strengths[:,:,j])
        eligible = [z for z in data if z.licensed]
        false = sum(z.rejected for z in eligible)
        if frame in PRIOR:
            prior_bad.update(z.position for z in eligible if z.rejected)
            continue
        total["loops"] += len(data)
        total["coarse readouts"] += sum(z.nread for z in data)
        total["admitted"] += len(eligible)
        total["dense failures"] += sum(z.rejected for z in data)
        total["unwarranted admissions"] += false
        total["frames with unwarranted admissions"] += false>0
        weak_values.extend(z.weak for z in eligible)
        # A fixed position order breaks score ties. Never select on the dense answer.
        order = {
            "weakest observed order": lambda z:(z.weak,z.position),
            "largest observed swing":lambda z:(-z.swing,z.position),
            "most readings needed":lambda z:(-z.nread,z.position),
            "earlier failure position":lambda z:(-prior_bad[z.position],z.position),
        }
        for key,rank in order.items():
            selected = sorted(eligible,key=rank)[:5]
            score[key] += [len(selected),sum(M-z.nread for z in selected),
                           sum(z.rejected for z in selected)]
        if eligible:
            all_checks = np.array([len(eligible),sum(M-z.nread for z in eligible),false])
            score["random five (expectation)"] += all_checks*min(1,5/len(eligible))
            score["all admitted"] += all_checks
    print("last chronological frames (one-based)", LATER[0]+1, LATER[-1]+1)
    print(dict(total), "earlier known unwarranted positions",dict(prior_bad))
    print("min, median, max observed minimum order over admitted loops",np.quantile(weak_values,[0,.5,1]))
    for name,values in score.items():
        print(name, "audits, extra readouts, corrected admissions", np.round(values,5),
              "break-even missed-admission penalty", values[1]/values[2] if values[2] else "infinite")


if __name__ == "__main__":
    main()

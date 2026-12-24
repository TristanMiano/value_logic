"""P7-C014, Codex (GPT-6). Reprice existing pilot panels. python survival.py DEST"""
from itertools import combinations
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'teacher'))
import regatta as race


def sale(i, coef):
    pupil, features, order = race.river(2, i)
    msgs = np.vstack((race.recommend(features, order),
                      race.recommend(features, order, coef[None]),
                      np.arange(race.T)))
    # River known. The assignment precedes the uniform draw of an action
    # menu of the contracted size and the draw of the tide.
    gain = race.gross(pupil, msgs, race.MENUS)
    assert all(v.min() >= -1e-10 for v in gain)
    return np.stack([v.mean(-1) for v in gain]).clip(min=0)


def price(x):
    # One row per river, one column per possible post.
    mean = x.mean(0)
    assert np.all(mean > 0)
    worst = x.min(1)
    best = x.max(1)
    total = 0.
    for k in range(1, len(mean)+1):
        for s in combinations(range(len(mean)), k):
            total += (-1)**(k+1) * x[:, s].max(1).mean()
    assert np.isclose(total, worst.mean(), atol=1e-12, rtol=0)
    rel = x/mean
    return [mean.min(), mean.max(), worst.mean(), best.mean(),
            np.count_nonzero(worst > 1e-10),
            rel.min(1).mean(), rel.max(1).mean()]


def run(dest):
    dest.mkdir(parents=True, exist_ok=True)
    cube = np.stack([sale(i, race.mixtures()[35]) for i in range(race.N)])
    assert np.allclose(cube[:, 0, 0], cube[:, 0, 1])
    panels = []
    for p, pilot in enumerate((*race.PILOTS, 'tide')):
        for b, boats in enumerate((2, 3, 6)):
            for n in (2, 4, 8):
                panels.append([pilot, boats, n, *price(cube[:, b, :n, p])])
    race.dump(dest/'posts.csv',
              'pilot boats clients least greatest common flexible positive scaled_common scaled_flexible',
              panels)


if __name__ == '__main__':
    run(Path(sys.argv[1]))

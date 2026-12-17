"""Matched comparisons across the score, back-projection and remainder."""
import sys
import numpy as np
from pathlib import Path
from summary import table, interval

PARTS = ('hidden','output','predictable','residual','random','excess')


def summarize(work):
    rows = []
    for n in (8,12):
        study = np.stack([np.load(Path(work)/'paired'/str(n)/str(k)/'parts.npy')
                          for k in range(40,72)])
        for i, mode in enumerate(('raw', 'local')):
            for j, teacher in enumerate(('all','victory')):
                for l, r in enumerate((.15, 18.75)):
                    group = study[:, i, j, :, l]
                    for t, part in enumerate(PARTS):
                        raw = group[:, t]
                        gap = interval(raw[:, 3]-group[:, 0, 3])
                        rows.append(dict(size=n, mode=mode, signal=teacher, reg=r,
                                         component=part, board=raw[:, 0].mean(),
                                         move=raw[:, 1].mean(), agreement=raw[:, 2].mean(),
                                         price=raw[:, 3].mean(), **gap))
    table(work, 'parts', rows)


if __name__ == '__main__':
    summarize(sys.argv[1])

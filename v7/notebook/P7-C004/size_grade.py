"""Fixed forecasts and supplementary summaries on both new samples."""
import sys
from pathlib import Path
import numpy as np
from prizes import FAMILIES
from summary import table, interval, contrasts


def load(work):
    packets, metadata = [], None
    for n in (8, 12):
        for k in range(40, 72):
            with np.load(Path(work)/'paired'/str(n)/str(k)/'symmetry.npz') as z:
                packet = [z[tag] for tag in ('data', 'by', 'control', 'dropped')]
                note = [z[tag].tolist() for tag in ('names', 'options', 'd', 'r', 'axes')]
                if metadata is None:
                    metadata = note
                assert note == metadata
                packets.append(packet)
    return [np.stack(v).reshape(2, 32, *v[0].shape).astype(float) for v in zip(*packets)], metadata


def analyze(work):
    (data, by, control, dropped), (names, options, widths, penalties, axes) = load(work)
    # n, k, mode, w, teacher, layer, penalty, metric
    assert data.shape == (2, 32, 2, 2, 4, 3, 2, len(axes))
    assert axes[:2] == ['gain', 'agreement']
    np.testing.assert_allclose(data[..., 0], by[..., :-1].mean(-1), atol=1.e-7)
    np.testing.assert_allclose(data[..., 0], data[..., 8:10].mean(-1), atol=1.e-7)
    tests, profiles, banks = [], [], []
    for i, n in enumerate((8, 12)):
        v = data[i, :, 0, :, 0, 2]
        # block × width × penalty × metric for the predeclared joint comparison
        tests.extend([
            (f'narrow_{n}', v[:, 0, 0, 0]-v[:, 1, 0, 0], '>', .00015),
            (f'wide_{n}', v[:, 1, 1, 0]-v[:, 0, 1, 0], '>', .00010),
            (f'agreement_{n}', v[:, 0, 1, 1]-v[:, 1, 1, 1], '>', .025)])
        for j, mode in enumerate(('raw', 'local')):
            for u, w in enumerate(widths):
                for t, teacher in enumerate(names):
                    for l in range(3):
                        for h, penalty in enumerate(penalties):
                            ix = (i, slice(None), j, u, t, l, h)
                            p = dict(size=n, input=mode, width=w, teacher=teacher,
                                     layer=l+1, reg=penalty)
                            vec = data[ix]
                            info = dict(zip(axes, vec.mean(0)))
                            profiles.append(dict(**p, **info, **interval(vec[:, 0]),
                                                 joint_pass=((vec[:, 3:5] >= .75).all(1)&
                                                             (vec[:, 1] >= .80)).sum()))
                            banks.append(dict(**p, **dict(zip(FAMILIES, by[ix].mean(0)))))
        for j, op in enumerate(options):
            for h, penalty in enumerate(penalties):
                family = control[i, :, j, h]
                banks.append(dict(size=n, input='direct', width=0, teacher=op,
                                  layer=0, reg=penalty, **dict(zip(FAMILIES, family.mean(0)))))
    contrasts(work, 'size', tests, True)
    table(work, 'size_profile', profiles)
    table(work, 'size_families', banks)
    print('removed before reading', dropped.sum(1))


if __name__ == '__main__':
    analyze(sys.argv[1])

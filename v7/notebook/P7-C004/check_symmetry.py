"""Verify axes, charge of the reader, and known geometry under a permutation."""
import os
os.environ['P7_CPU'] = '1'
from symmetry import measure
from learn import tensor
from motifs import check
from check_geometry import slow
import numpy as np


def verify():
    check()
    rng = np.random.default_rng(104)
    size = 256 + 329
    x, y = [rng.normal(size=(1, size, 2, 15)).astype(np.float32) for _ in range(2)]
    jobs = rng.normal(size=(size, 108)).astype(np.float32)
    metric, task = measure([tensor(x), tensor(y)], [tensor(x), tensor(x)],
                           [tensor(x[..., :1]), tensor(y[..., :1])],
                           tensor(jobs), tensor(np.ones((329, 96))), rng.permutation(329))
    assert metric.shape == (1, 2, 13)
    assert task.shape == (1, 2, 9)
    arm = slow(x[0, 256:, 0].astype(float), y[0, 256:, 0].astype(float))
    a, b = ((c[0, :, 0]-c[0, :, 1]).astype(float) for c in (x, y))
    change = slow(a[256:], b[256:])
    np.testing.assert_allclose(metric[0, :, 3], arm, atol=.00001)
    np.testing.assert_allclose(metric[0, :, 4], change, atol=.00001)
    np.testing.assert_allclose(metric[0, :, 6:8], 1., atol=.00001)
    for j, factor in enumerate((.15, 18.75)):
        gains = []
        decisions = []
        for c in (a, b):
            matrix = c[:256].T@c[:256]
            penalty = factor*np.trace(matrix)/15
            coef = np.linalg.solve(matrix+np.eye(15)*penalty, c[:256].T@jobs[:256])
            move = np.sign(c[256:]@coef)
            decisions.append(move[:, :96])
            gains.append((.5*move*jobs[256:]).reshape(-1, 9, 12).mean((0, 2)))
        np.testing.assert_allclose(task[0, j], np.mean(gains, 0), atol=.0001)
        assert abs(metric[0, j, 1]-np.mean(decisions[0] == decisions[1])) < .0001
    print('geometry, invariance and reader checks passed')


if __name__ == '__main__':
    verify()

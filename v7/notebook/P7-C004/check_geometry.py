"""Independent matrix and endpoint checks for the stability study."""
import numpy as np
from stability import tensor, moments, cka, compare, cosine, torch, learner, transplant
from stability import Q, NTEST, DEVICE


def ucenter(x):
    m = len(x)
    a = x @ x.T
    np.fill_diagonal(a, 0.)
    sums = a.sum(1)
    a -= (sums[:, None]+sums)/(m-2)
    a += sums.sum()/((m-1)*(m-2))
    np.fill_diagonal(a, 0.)
    assert np.abs(a.sum(1)).max() < 1.e-7
    return a


def slow(x, y):
    a, b = ucenter(x), ucenter(y)
    return (a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum())


def check():
    random = np.random.default_rng(125611)
    for m, d in [(10, 16), (20, 128), (100, 17), (1024, 64)]:
        x = random.normal(size=(m, d))
        rot = np.linalg.qr(random.standard_normal((d, d)))[0]
        for y in (x*7+10, x@rot, x[random.permutation(m)],
                  x + random.normal(size=x.shape)*.6):
            result = cka(moments(tensor(x[None])), moments(tensor(y[None]))).item()
            assert abs(result-slow(x, y)) < 3.e-5
    x = tensor(random.normal(size=(2, Q+NTEST, 2, 24)))
    z = tensor(random.normal(size=(Q+NTEST, 9)))
    a, b = learner(x, z), learner(x.flip(-1), z)
    mapped = transplant(a, b, z)
    assert (mapped[:, 2] > .98).all()
    assert (mapped[:, 3] > .97).all()
    assert (compare(a[3], b[3]).mean() > .999).item()
    print('passed', DEVICE, mapped.cpu().numpy())


if __name__ == '__main__':
    check()

"""Independent enumeration of worst and mean grade error for very small panels."""
from itertools import permutations
import numpy as np
from scipy.optimize import isotonic_regression
from compress import envelope, price_bound


def enumerate_risk(profile):
    e = np.inf
    risk = np.inf
    for p in permutations(range(len(profile))):
        z = profile[list(p)]
        width = np.max(np.maximum.accumulate(z,axis=0)-z)/2
        e = min(e,width)
        total = 0.
        for column in z.T:
            fit = isotonic_regression(column).x
            total += ((fit-column)**2).sum()
        risk = min(risk,total/(2*z.size))
    return e,risk


def check(seed=730):
    rng = np.random.default_rng(seed)
    rotation = np.array([[0.,.5,1.],[1.,0.,.5],[.5,1.,0.]])
    assert envelope(rotation)[0]==.5
    for d in (1,2,5):
        for n in range(2,7):
            for _ in range(6):
                y = rng.random((n,d))
                low = price_bound(y)
                e,risk = enumerate_risk(y)
                assert abs(envelope(y)[0]-e)<1.e-12 and risk>=low-1.e-12
    print('permutation checks passed')


if __name__ == '__main__':
    check()

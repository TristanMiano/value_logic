"""Summaries across independent training seeds, after paired contrasts."""
import numpy as np
from scipy.stats import t, norm


def ci(y, alpha=.05, digits=3):
    y = np.asarray(y, dtype=float)
    n = len(y)
    assert y.shape == (n,) and np.isfinite(y).all()
    m = y.mean()
    half = t.ppf(1-alpha/2, n-1)*y.std(ddof=1)/np.sqrt(n)
    return f'{m:.{digits}f} [{m-half:.{digits}f}, {m+half:.{digits}f}]'


def wilson(y, alpha=.05):
    a = np.asarray(y, bool)
    s, n = a.sum(), len(a)
    z = norm.ppf(1-alpha/2)
    p = s/n
    m = (p+z*z/(2*n))/(1+z*z/n)
    half = z*np.sqrt((p*(1-p)+z*z/(4*n))/n)/(1+z*z/n)
    return f'{s}/{n} [{m-half:.3f}, {m+half:.3f}]'


def boot(y, fn=np.mean, alpha=.05, seed=1166, size=20000):
    a = np.asarray(y)
    r = np.random.default_rng(seed)
    x = fn(a[r.integers(len(a), size=(size, len(a)))], axis=1)
    return np.quantile(x, [alpha/2, 1-alpha/2])

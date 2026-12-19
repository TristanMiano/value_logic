"""Shared evidence utilities. Keep intermediate arrays external to this checkout."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent/'P7-C005'))
from book import table, grade, interval


def center(x):
    return x - x.mean(-1, keepdims=True)


def rms(x):
    return np.sqrt((x*x).mean(-1))


def unit(x):
    return x / np.maximum(1e-12, rms(x)[..., None])


def cos(x, y):
    return (unit(x)*unit(y)).mean(-1)


def gather(x, idx):
    # One final state dimension, then any number of successor axes on the index.
    k = len(idx.shape) - len(x.shape) + 1
    return np.take_along_axis(x[(...,)+(None,)*(k-1)], idx, axis=-k)


def cka(a, b):
    # Compare hidden state geometry on an exhaustive or fixed panel.
    def gram(h):
        h = h.astype(float)
        h = h - h.mean(-2, keepdims=True)
        g = h @ h.swapaxes(-2, -1)
        return g.reshape(*g.shape[:-2], -1)
    return cos(gram(a), gram(b))


def meanrow(d, **tags):
    return dict(**tags, **{k:np.asarray(v).mean() for k,v in d.items()})

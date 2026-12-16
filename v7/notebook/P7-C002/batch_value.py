"""Value of sorting provisional commitments on a single continuing history."""
from math import comb
import numpy as np


def factors(w, n):
    """Per-use saving as a fraction of the ideal stationary saving, and memory."""
    w = np.asarray(w, dtype=float)
    independent, inherited, memory = np.zeros_like(w), np.zeros_like(w), w**n
    for d in range(2, n+1):
        # d/(n*w) Bin(n, w)[d] = Bin(n-1, w)[d-1] including the limit at zero.
        part = comb(n-1, d-1)*w**(d-1)*(1-w)**(n-d)*(d-1)/(d+1)
        independent = independent + part
        inherited = inherited + part*(n-d)/(n-d+2)
        if d < n:
            memory = memory + part*w*(d+1)/(d*(n-d+1))
    return independent, inherited, memory


def settle(prices, low, high, start):
    """Provisional and final binary decisions. Run along the last axis."""
    disputed = (prices >= low[..., None]) & (prices <= high[..., None])
    provision = np.empty_like(prices, dtype=bool)
    state = start
    for i in range(prices.shape[-1]):
        state = np.where(disputed[..., i], state, prices[..., i] < low)
        provision[..., i] = state
    ranked = prices.argsort(axis=-1, kind="stable").argsort(axis=-1)
    final = ranked < provision.sum(axis=-1, keepdims=True)
    return provision, final

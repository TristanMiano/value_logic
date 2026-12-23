"""Selecting and paying for a record of judgments on previously reached cases."""
from itertools import combinations
import numpy as np
import archive as A
import league as L

SINGLE = np.arange(1, 31)
PAIRS = np.array(list(combinations(range(len(A.ORDERS)), 2)))
REVERSE = np.array([j for j,(a,b) in enumerate(PAIRS) if A.ORDERS[a][::-1] == A.ORDERS[b]])
AIM = next(j for j in REVERSE if A.ORDERS[PAIRS[j,0]] == A.DESC)


def profile(bits, count):
    """Rows are unordered strict teaching reward pairs and columns are later goals.

    Keep the sufficient statistic of public judgments. Return probability
    of having to pay one extra unit to get a certified binary answer.
    """
    k = np.stack([np.bitwise_or(*A.implications(bits, A.chain(o))) for o in A.ORDERS])
    mask = A.read(~k, SINGLE).transpose(2,1,0).copy()
    z = mask.transpose(0,2,1) @ (mask * count[None,:,None].astype(np.float32))
    q = z[:,PAIRS[:,0],PAIRS[:,1]].T.astype(float) / float(count.sum())
    single = np.diagonal(z, axis1=1, axis2=2).T.astype(float) / float(count.sum())
    return q.astype(float),single.astype(float)


def profile_sample(bits):
    return profile(*np.unique(bits[bits != 0], return_counts=True))


def line():
    """Five hidden labels, edge weight 2/20, vertices 3/20 or 2/20."""
    v = [L.END[i] for i in range(5)]
    w = [3, 2, 2, 2, 3]
    for a,b in zip(L.END, L.END[1:]):
        v.extend([a | b, a & b])
        w.extend([1, 1])
    assert sum(w)==20
    return np.array(v), np.array(w)


def margin(x):
    return float(min(np.delete(x,AIM))-x[AIM])


def resistance(q):
    d = q - q[AIM]
    assert d.shape == (7140, 30)
    v = np.delete(d,AIM,axis=0)
    shifts = np.sort(v,axis=1)[:,::-1]
    residuals = np.c_[np.zeros(len(v)), np.cumsum(shifts,1)[:,:-1]]
    worst = (v.sum(1,keepdims=True)-residuals).min(0) / np.arange(30,0,-1)
    single = ((v.sum(1,keepdims=True)-v)/29).min(0)
    return worst,single


def winrates(q, rng, trials=160):
    sets = rng.random((trials,30)).argsort(1)
    rates = []
    for m in (1,3,8,15,24,28,29):
        h = (sets<m).astype(float)
        cost = q@h.T/m
        fees = np.delete(cost,AIM,axis=0).min(0)-cost[AIM]
        rates.append([m,(fees>1e-8).mean(),(fees>.001).mean(),fees.mean()])
    return np.array(rates)


from numba import njit


@njit(cache=True)
def countbit(z):
    z = z - ((z >> 1) & 0x55555555)
    z = ((z & 0x33333333) + ((z >> 2) & 0x33333333))
    z = (z + (z >> 4)) & 0x0f0f0f0f
    return ((z*0x01010101) >> 24) & 63


@njit(cache=True)
def _menus(y, z, index, pairs):
    total = np.zeros(len(pairs),np.int64)
    m = index.shape[1]
    for t in range(len(index)):
        maybe = np.empty((len(y), m),np.uint32)
        for j in range(len(y)):
            got = np.uint32(0)
            for i in range(m):
                got |= y[j,index[t,i]]
            for i in range(m):
                maybe[j,i] = ~(z[j,index[t,i]] | got)
        for r in range(len(pairs)):
            a,b = pairs[r]
            one = np.uint32(0)
            many = np.uint32(0)
            for i in range(m):
                uncertain = maybe[a,i] & maybe[b,i]
                many |= one & uncertain
                one |= uncertain
            total[r] += countbit(many)
    return total


def menus(bits):
    val,idx=np.unique(bits,return_inverse=True)
    y,z=map(np.stack,zip(*(A.implications(val,A.chain(o)) for o in A.ORDERS)))
    return _menus(y,z,idx.reshape(bits.shape),PAIRS)/(30*len(bits))

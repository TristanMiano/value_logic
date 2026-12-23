"""P7-C013. Three advisers and privately named tasks. Codex (GPT-6).

X[a,s] = z[s] + c[a] + error, up to an arbitrary revision per row
and per site. The first two sites A,B are common. Anonymous slots have
their own order in each row. Exact interval hulls (floating point)
are practical on small panels. No prior bound on within-group spread.
"""
from functools import lru_cache
from itertools import permutations, product
import numpy as np


@lru_cache(maxsize=None)
def choices(sizes):
    """Remaining permutations fix row 0. Changed sets can be padded to three."""
    count = sum(sizes) + 2
    if count < 3 or any(k < 1 for k in sizes):
        raise ValueError("at least one auxiliary, positive group sizes")
    slots = np.arange(count)
    groups = np.split(slots[2:], np.cumsum(sizes)[:-1])
    order = [np.r_[0, 1, np.concatenate(p)]
             for p in product(*(permutations(g) for g in groups))]
    ix = np.array([[slots, i, j] for i, j in product(order, repeat=2)])
    bad = np.array(list(permutations(slots, 3)))[:, :, None] == slots
    return ix, bad


def hull(x, sizes, eps):
    """Return outer endpoints of all feasible A−B changes in a batch.

    Input shape (batch, 3, n). At most ~100 million array cells of work
    memory recommended. For K=3 and no anchors, batches of 64 work well.
    """
    ix, bad = choices(tuple(sizes))
    if x.shape[1:] != ix.shape[1:] or eps < 0:
        raise ValueError("size or tolerance mismatch")
    # Row offsets are the only intermediary nodes needed. Constraint
    # D[i,j] is an upper bound on c_i - c_j. A cycle of negative length
    # rejects the alignment. Path closure then gives the target bounds.
    y = x[:, np.arange(3)[None, :, None], ix][:, :, None, :, :]
    shape = (len(x), len(ix), len(bad))
    dist = np.zeros((*shape, 3, 3))
    for i, j in permutations(range(3), 2):
        shared = ~(bad[:, i] | bad[:, j])
        gap = y[..., i, :] - y[..., j, :]
        dist[..., i, j] = np.min(np.where(shared, gap, np.inf), -1) + 2 * eps
    for k in range(3):
        dist = np.minimum(dist, dist[..., :, k, None] + dist[..., None, k, :])
    valid = (np.diagonal(dist, axis1=-2, axis2=-1) >= -1e-10).all(-1)
    lower = np.full(shape, -np.inf)
    upper = np.full(shape, np.inf)
    for i, j in product(range(3), repeat=2):
        good = ~(bad[:, i, 0] | bad[:, j, 1])
        gap = y[..., i, 0] - y[..., j, 1]
        lower = np.where(good, np.maximum(lower, gap-dist[..., i,j]-2*eps), lower)
        upper = np.where(good, np.minimum(upper, gap+dist[..., j,i]+2*eps), upper)
    lo = np.where(valid, lower, np.inf).min((1, 2))
    hi = np.where(valid, upper, -np.inf).max((1, 2))
    if np.any(hi+1e-9 < lo):
        raise ValueError("inconsistent reports")
    return lo, hi


def ask(x):
    """Return the slot to connect to the other advisers (third column = 2)."""
    k = x.shape[-1] - 2
    assert k >= 3
    spread = np.ptp(x[..., 0] - x[..., 1], axis=1)
    slots = np.arange(k) + 2
    keep = np.stack([slots[slots != q] for q in slots])
    rest = np.sort(x[:, 0, keep], axis=-1)
    score = np.abs(np.diff(rest, axis=-1) - spread[:, None, None]).max(-1)
    return 2 + score.argmax(-1)


def link(x, labels, q):
    """Name just one slot. Return matched triples followed by anonymous values.

    labels only enters here, when the purchased query is answered.
    """
    world = np.arange(len(x))
    target = labels[world, 0, q]
    selected = labels == target[:, None, None]
    key = np.where(selected, 2, np.arange(x.shape[-1])+1)
    key[..., :2] = [0, 1]
    idx = key.argsort(axis=-1)
    return np.take_along_axis(x, idx, axis=-1)


def grouped(x):
    """C012 nested medians on A, B and at least three common group means."""
    gaps = x[:, :, None, :] - x[:, None, :, :]
    offset = np.median(gaps, axis=-1)
    batch = x[:, :, None, 0] - x[:, None, :, 1] - offset
    return np.median(np.median(batch, axis=-1), axis=-1)
def match_count(u, v, tol):
    """Maximum size of a partial match on two sorted real lists per panel.

    If the first elements are compatible some optimum uses this pair.
    Swap crossed pairs or the partner of a single matched endpoint.
    Else the smaller element has no possible partner.
    """
    n, k = u.shape
    ix = np.arange(n)
    a = np.zeros(n, int)
    b = a.copy()
    total = a.copy()
    for _ in range(2*k-1):
        live = (a < k) & (b < k)
        gap = u[ix,a.clip(max=k-1)] - v[ix,b.clip(max=k-1)]
        total += (np.abs(gap) <= tol) & live
        a += (gap <= tol) & live
        b += (gap >= -tol) & live
    return total


def screen(x, eps):
    """Cheap outer interval with all references anonymous.

    Nominate a direct comparison i, and two additional clean target
    quotes jA,kB. Check consistency across reference sites. This is
    necessary for the chosen witnesses. Joint consistency can be stricter.
    """
    d = x[:,:,0] - x[:,:,1]
    rows = np.sort(x[:,:,2:],axis=-1)
    m = rows.shape[-1]
    possible = np.zeros_like(d,bool)
    for i,j,k in permutations(range(3)):
        ij = x[:,j,0] - x[:,i,0]
        ik = x[:,k,1] - x[:,i,1]
        a = rows[:,i]
        b = rows[:,j] - ij[:,None]
        c = rows[:,k] - ik[:,None]
        cj = np.abs(d[:,j]-d[:,i]) > 4*eps + 1e-9
        ck = np.abs(d[:,k]-d[:,i]) > 4*eps + 1e-9
        possible[:,i] |= (
            (match_count(a,b,4*eps+1e-9) >= m-2+cj) &
            (match_count(a,c,4*eps+1e-9) >= m-2+ck) &
            (match_count(b,c,6*eps+1e-9) >= m-2+cj+ck))
    assert possible.any(axis=1).all()
    lo = np.where(possible,d,np.inf).min(1) - 2*eps
    hi = np.where(possible,d,-np.inf).max(1) + 2*eps
    return lo, hi

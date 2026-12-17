"""What is rewarded? All final features use the initial mover's sign.

The teacher basis includes local incentives and unanticipated path summaries.
Student rewards have fresh parameters at the level of the panel. Both
orientations are tested. The all-play use case has its own scoring routine.
"""
import numpy as np
from numba import njit
from disc import setup, candidates

BASIS = ('victory', 'margin', 'closeness', 'draw', 'border', 'corner',
         'centre', 'danger', 'columns', 'alignment', 'fronts', 'islands',
         'parity', 'quadrants', 'territory', 'passes', 'flips', 'burst',
         'tempo', 'finish', 'churn', 'swing', 'immediate', 'refusal',
         'own_options', 'contact', 'perimeter', 'balance', 'security',
         'potential', 'reach', 'distance')
FAMILIES = ('regions', 'tiles', 'contests', 'deal', 'sequences',
            'quota', 'coupled', 'stakes', 'lottery')
ZERO = 1e-9


def masks(n):
    i, j = np.indices((n, n))
    u, v = np.minimum(i, n-i-1), np.minimum(j, n-j-1)
    edge = (u*v == 0)
    corner = (u+v == 0)
    centre = np.minimum(u, v) >= (n+1)//3
    danger = np.maximum(u, v) == 1
    region = np.maximum(u, v) * n + np.minimum(u, v)
    return edge, corner, centre, danger, region


def mat(x):
    return x.reshape(len(x), -1).astype(np.float32)


@njit(cache=True)
def options(post):
    bcount, n, _ = post.shape
    moves = np.empty(n*n, np.int32)
    out = np.zeros((bcount, 5), np.float32)
    b, dirs = setup(n)
    w = n+2
    for row in range(bcount):
        for i in range(n):
            for j in range(n):
                b[(1+i)*w+1+j] = post[row, i, j]
        for k in range(2):
            p = 2*k-1
            count = candidates(b, p, dirs, moves)
            out[row, k] = count
            for j in range(count):
                x, y = moves[j]//w-1, moves[j]%w-1
                if x in (0, n-1) and y in (0, n-1):
                    out[row, 2] += p
        for i in range(n):
            for j in range(n):
                z = (1+i)*w+1+j
                if b[z] == 0:
                    continue
                for d in dirs:
                    if b[z+d] == 0:
                        out[row, 3] += b[z]
                        break
                if b[z] == 1:
                    for d in dirs:
                        if b[z+d] == -1:
                            out[row, 4] += 1
    return out


def board_summary(z):
    n = z.shape[-1]
    edge, corner, centre, danger, _ = masks(n)
    mass = z.sum((1, 2))
    yields = [np.sign(mass), mass, -abs(mass), (mass == 0)]
    yields.extend(z[:, h].sum(1) for h in (edge, corner, centre, danger))
    majority = np.sign(z.sum(1)).sum(1) + np.sign(z.sum(2)).sum(1)
    bonds = z[:, 1:]*z[:, :-1]
    links = z[:, :, 1:]*z[:, :, :-1]
    pairs = (bonds*(z[:, 1:]+z[:, :-1])).sum((1, 2))
    pairs += (links*(z[:, :, 1:]+z[:, :, :-1])).sum((1, 2))
    cuts = (bonds < 0).sum((1, 2))+(links < 0).sum((1, 2))
    # Isolated interior discs without like orthogonal neighbors.
    iso = (bonds[:, 1:, 1:-1] < 0) & (bonds[:, :-1, 1:-1] < 0)
    iso &= (links[:, 1:-1, 1:] < 0) & (links[:, 1:-1, :-1] < 0)
    checker = z[:, ::2, ::2].sum((1, 2)) + z[:, 1::2, 1::2].sum((1, 2))
    q = z.reshape(-1, 2, n//2, 2, n//2).sum((2, 4)).reshape(-1, 4)
    yields.extend([majority, pairs//2, cuts, iso.sum((1, 2)),
                   abs(2*checker-mass), np.sign(q).sum(1), q.min(1)])
    return np.column_stack(yields).astype(np.float32)


def forecast(y):
    """Immediate consequences that do not require rolling out future play."""
    opt = options(y)
    edge, corner, _, danger, _ = masks(y.shape[1])
    gap = y.sum((1, 2))
    div = y[:, edge].sum(1)
    secure = y[:, corner].sum(1)
    near = y[:, danger].sum(1)
    return np.column_stack([gap, -opt[:, 0], opt[:, 1], opt[:, 4], div,
                            -abs(gap), secure, opt[:, 2], opt[:, 3], near]).astype(np.float32)


def basis(x, y, z, t):
    n = x.shape[-1]
    end = board_summary(z.reshape(-1, n, n))
    path = t.reshape(-1, t.shape[-1])[:, [0, 1, 2, 3, 5, 6, 7]]
    aux = forecast(y.reshape(-1, n, n))
    terminal = np.column_stack((end, path)).astype(np.float32)
    out = np.column_stack([terminal.reshape(len(aux), -1, terminal.shape[-1]).mean(1), aux])
    assert out.shape == (len(x)*2, len(BASIS))
    return out.reshape(len(x), 2, -1)


def isotropic(rng, d, count):
    w = rng.standard_normal((d, count))
    return (w/np.linalg.norm(w, axis=0)).astype(np.float32)


def standard(w, x):
    m = (x-w[0])/np.maximum(1.e-6, w[1])
    return m


def schedules(n, block, count, trial=741):
    rng = np.random.default_rng([trial, n, block, count])
    _, _, _, _, group = masks(n)
    region = np.unique(group)
    return dict(
        regions=isotropic(rng, len(region), count),
        tiles=isotropic(rng, n*n, count),
        contests=isotropic(rng, 2*n, count),
        deal=isotropic(rng, 15, count),
        sequences=isotropic(rng, 8, count),
        quota=isotropic(rng, 15, count),
        close=rng.uniform(-1, 1, count).astype(np.float32),
        coupled=isotropic(rng, 15, 2*count),
        stakes=isotropic(rng, 14, count),
        salt=rng.integers(0, 2**64-1, size=count, dtype=np.uint64))


def lotteries(z, salt):
    # Same terminal board gets the same prize for a given job.
    n = z.shape[1]
    powers = np.power(np.uint64(99787), np.arange(n*n, dtype=np.uint64))
    code = (z.reshape(len(z), -1)+1).astype(np.uint64) @ powers
    u = code[:, None] ^ salt
    u = (u ^ (u >> 30))*np.uint64(0xbf58476d1ce4e5b9)
    u = (u ^ (u >> 27))*np.uint64(0x94d049bb133111eb)
    return ((u >> 63).astype(np.float32)*2-1)


def beneficiaries(final, path, price, units=None):
    """Use calibration from *school* outcomes only for units of later prizes."""
    n = final.shape[-1]
    z = final.reshape(-1, n, n)
    t = path.reshape(-1, 8)
    group = masks(n)[-1]
    region = np.column_stack([z[:, group == k].sum(1) for k in np.unique(group)])
    vote = np.hstack((np.sign(z.sum(1)), np.sign(z.sum(2))))
    d = board_summary(z)
    if units is None:
        return [(h.mean(0, dtype=np.float64).astype(np.float32),
                 h.std(0, dtype=np.float64).astype(np.float32)) for h in (region, vote, d, t)]
    r, v, h, u = (standard(w, j.astype(np.float32)) for w, j in zip(units, (region, vote, d, t)))
    ad = len(price['salt'])
    combination = h @ price['coupled']
    prize = np.hstack([r @ price['regions'], mat(z) @ price['tiles'],
                      v @ price['contests'], h @ price['deal'], u @ price['sequences'],
                      1-abs(h @ price['quota']-price['close']),
                      combination[:, :ad]*combination[:, ad:],
                      d[:, :1] + .55*(h[:, 1:] @ price['stakes'])])
    return np.hstack((np.tanh(prize), lotteries(z, price['salt'])))


def targets(z, t, price, units):
    # Avoid a large temporary when completion counts grow.
    out = []
    for i in range(0, len(z), 1024):
        j = i+1024
        shape = z[i:j].shape[:3]
        a = beneficiaries(z[i:j], t[i:j], price, units)
        out.append(a.reshape(*shape, -1).mean(2))
    return np.concatenate(out)

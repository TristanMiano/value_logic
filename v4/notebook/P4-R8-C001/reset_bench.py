"""One-step physical resets at the two ends of a changing W9 apparatus."""

from dataclasses import dataclass
from itertools import permutations

import numpy as np
from scipy.optimize import linear_sum_assignment


LEFT = (-3, 0, 2)
RIGHT = (-2, 1, 4)
RADIUS = 15
PORTS = tuple(range(-RADIUS, RADIUS+1))
NOISE = .01
CODE = (3, 0, 6, 4, 1, 7, 2, 5)


def bit_ports(positions):
    return sum(1 << (i+RADIUS) for i in positions)


def local(reset, positions):
    index = 0
    for i in positions:
        index = 2*index + ((reset >> (RADIUS+i)) & 1)
    return index


def settings(positions):
    return tuple(bit_ports([i for k, i in enumerate(positions) if j & (1 << (len(positions)-k-1))])
                 for j in range(1 << len(positions)))


def coord_codes(k):
    """All coordinate permutations and independently complemented input bits."""
    for perm in permutations(range(k)):
        for shift in range(1 << k):
            code = []
            for j in range(1 << k):
                index = 0
                for i in perm:
                    index = 2*index + (((j ^ shift) >> (k-i-1)) & 1)
                code.append(index)
            yield tuple(code)


SORTED = tuple(range(8))
ROTATED = next(c for c in coord_codes(3) if c[0] == 0 and c[1] == 4 and c[2] == 1)
assert CODE not in set(coord_codes(3))


def source_tables(kind):
    n = 16 if kind == "counts" else 256
    values = np.arange(n)[:, None]
    addresses = np.array([i.bit_count() for i in range(8)]) if kind == "counts" else np.arange(8)
    return ((values >> addresses) & 1).astype(np.int8)


class Rig:
    """Learners can commission readings. Truth tables and the bridge remain private."""
    def __init__(self, kind, code, shared, seed):
        self._bank = source_tables(kind)
        self._code = np.asarray(code)
        self._shared = shared
        self._rng = np.random.default_rng(seed)
        self.reads = 0

    def repeat(self, side, mask):
        """Random original reset and independent resampling inside the proposed group."""
        rng = self._rng
        a, fresh = rng.integers(1 << len(PORTS), size=2)
        b = (a & ~mask) | (fresh & mask)
        positions = (LEFT, RIGHT)[side]
        i, j = local(a, positions), local(b, positions)
        if side:
            i, j = self._code[i], self._code[j]
        table = self._bank[rng.integers(len(self._bank))]
        self.reads += 2
        flips = rng.random(2) < NOISE
        return (table[i] ^ flips[0]) != (table[j] ^ flips[1])

    def panels(self, old, new, n):
        """All requested resets in one row use the same local table on each machine."""
        rng = self._rng
        l = rng.integers(len(self._bank), size=n)
        r = np.where(rng.random(n) < self._shared, l, rng.integers(len(self._bank), size=n))
        i = [local(s, LEFT) for s in old]
        j = self._code[[local(s, RIGHT) for s in new]]
        a = self._bank[l[:,None], i]
        b = self._bank[r[:,None], j]
        self.reads += n*(len(i)+len(j))
        return a ^ (rng.random(a.shape) < NOISE), b ^ (rng.random(b.shape) < NOISE)


def discover_support(rig, side, error=.01):
    noise_mismatch = 2*NOISE*(1-NOISE)
    affected = noise_mismatch + (1-2*noise_mismatch)/4
    threshold = np.log(2*(2*len(PORTS)-1)/error)
    rates = (np.log((1-affected)/(1-noise_mismatch)), np.log(affected/noise_mismatch))
    found = []
    groups = 0

    def visit(ports):
        nonlocal groups
        groups += 1
        score = 0.
        mask = bit_ports(ports)
        while abs(score) < threshold:
            score += rates[int(rig.repeat(side, mask))]
        if score < 0:
            return
        if len(ports) == 1:
            found.extend(ports)
        else:
            middle = len(ports)//2
            visit(ports[:middle])
            visit(ports[middle:])

    visit(PORTS)
    return tuple(found), groups


def source_classes(panels):
    """Merge empirically equal output addresses under a separated equality model."""
    cost = np.mean(panels[:,:,None] != panels[:,None,:], axis=0)
    connected = cost < .2
    for i in range(len(cost)):
        connected |= connected[:,i,None] & connected[None,i,:]
    if np.any(cost[connected] >= .2):
        return np.arange(len(cost))
    keys = np.argmax(connected, axis=1)
    return np.searchsorted(np.unique(keys), keys)


def fit_source(panels, classes):
    """EM for a general distribution of local rules, with a half-count per possible rule."""
    count = int(max(classes))+1
    if count > 12:
        raise ValueError("Table enumeration is bounded to 12 independent response addresses.")
    tables = ((np.arange(1 << count)[:,None] >> classes) & 1).astype(np.int8)
    observed, counts = np.unique(panels, axis=0, return_counts=True)
    errors = np.sum(observed[:,None,:] != tables[None,:,:], axis=2)
    likelihood = np.exp((errors-errors.min(axis=1,keepdims=True))*np.log(NOISE/(1-NOISE)))
    p = np.full(len(tables),1/len(tables))
    for _ in range(80):
        joint = likelihood * p
        fitted = .5 + (counts/(joint.sum(axis=1))) @ joint
        fitted /= fitted.sum()
        if max(abs(fitted-p)) < 1e-10:
            p = fitted
            break
        p = fitted
    return tables, p


@dataclass
class Inference:
    left: tuple
    right: tuple
    code: tuple
    tables: np.ndarray
    prior: np.ndarray
    shared: float
    classes: np.ndarray
    support_reads: int
    all_reads: int


def learn(rig, train=512, calibrate=256):
    left, _ = discover_support(rig, 0)
    right, _ = discover_support(rig, 1)
    support_reads = rig.reads
    if len(left) != len(right) or len(left)>3:
        raise ValueError("This finite bridge requires equally many ports and at most eight addresses.")
    a, b = rig.panels(settings(left), settings(right), train)
    disagreement = np.mean(a[:,:,None] != b[:,None,:], axis=0)
    i, j = linear_sum_assignment(disagreement)
    code = np.empty(len(j), dtype=int)
    code[j] = i
    classes = source_classes(a)
    tables, prior = fit_source(a, classes)
    val_l, val_r = rig.panels(settings(left), settings(right), calibrate)
    # Both physical populations have fair marginal outputs at every reset. With
    # unbalanced sources the independent covariance baseline must also be fitted.
    agreement = np.mean(val_l[:,code] == val_r)
    shared = float(np.clip((2*agreement-1)/(1-2*NOISE)**2,0,1))
    return Inference(left, right, tuple(code.tolist()), tables, prior, shared, classes, support_reads, rig.reads)

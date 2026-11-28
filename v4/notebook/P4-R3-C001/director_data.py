"""A finite winding archive on 49 interior loops of one deposited nematic field."""

import argparse
import struct
import zlib
from collections import Counter
from fractions import Fraction as F

import numpy as np

from axis_lifts import winding_witnesses
from source_cache import read_source

SCALE = 6400  # divisible by every sample count and error denominator used here
TOTAL = 3228548733
LENGTH = 160 * 1024
FIELDS = {
    "Q_11": (395830705, "882f56d2c46c937e36404a37fa76b9a5c9486d6fa5c1ae466b07aa5df1dd0303"),
    "Q_12": (726204330, "8b8fbec0273c2ac14311fa98edcc98e3729226ad1bb9838037c8a8f328f578ec"),
}
FULL_FIELDS = {
    "Q_11": (65863150, "1f57af60523ef41fb6d6a85348ee0a498f2fb68b1b99e92189891ca23b2b1639"),
    "Q_12": (65999388, "6b51241a716f3661d922dd1d07ba6a8550c1a4bac03ef42cad3853ae0ec3de08"),
}


def tensor_measurements(indices):
    """Load only the two measured tensor components, in MATLAB storage order."""
    fields = []
    for name, (p, sha) in FIELDS.items():
        # Full-file MD5 61100942dbffa20c18b12c60ef63efb8. Two compressed
        # prefixes suffice for frame one. Later frames require the two members.
        length = LENGTH
        suffix = "_frame_prefix.matpart"
        if max(indices) > 0:
            length, sha = FULL_FIELDS[name]
            suffix = "_frames.matpart"
        url = f"https://zenodo.org/records/7249653/files/observables.mat?offset={p}&length={length}"
        key = name.lower().replace("_", "")+suffix
        data = read_source(key, url, sha, byte_range=(p, p+length-1, TOTAL))
        assert struct.unpack_from("<I", data)[0] == 15  # miCOMPRESSED
        count = 128*128*(1+max(indices))
        raw = zlib.decompressobj().decompress(data[8:], 64+count*8)
        assert struct.unpack_from("<III", raw, 32) == (128, 128, 530)
        assert raw[52:56].decode() == name
        assert struct.unpack_from("<II", raw, 56) == (9, 128*128*530*8)  # miDOUBLE
        cube = np.frombuffer(raw, "<f8", offset=64, count=count).reshape((128,128,-1), order="F")
        fields.append(cube[:,:,indices])
    q11, q12 = fields
    amp = np.hypot(q11, q12)
    assert np.all(np.isfinite(amp)) and np.min(amp) > 0
    angles = np.rint(SCALE*np.arctan2(q12, q11)/(2*np.pi)).astype(np.int64) % SCALE
    return angles, amp


def tensor_frames(indices):
    return tensor_measurements(indices)[0]


def first_frame():
    return tensor_frames([0])[:,:,0]


def perimeter(field, row, col):
    side = 16
    points = [*( (row, col+j) for j in range(side)),
              *( (row+j, col+side) for j in range(side)),
              *( (row+side, col+side-j) for j in range(side)),
              *( (row+side-j, col) for j in range(side))]
    assert len(set(points)) == 4*side
    return field[tuple(np.array(points).T)]


def possible(readings, speed, error, positions=None):
    """Vectorize Proposition 1 in small exact integers on the specified mesh."""
    n = len(readings)
    if positions is None:
        assert SCALE % n == 0
        coordinates = np.arange(n)*(SCALE//n)
    else:
        coordinates = np.array(positions)*(SCALE//64)
    delta = coordinates[None, :]-coordinates[:, None]
    shift = np.array([-1, 0, 1])[:, None, None]
    costs = (speed * abs(delta[None, :, :]+SCALE*shift) + 2*error
             + readings[:, None]-readings[None, :]) // SCALE
    good = []
    for w in range(-speed, speed+1):
        edges = (costs-shift*w).min(axis=0)
        if (edges + edges.T < 0).any():
            continue
        k = np.zeros(n, dtype=np.int64)
        for _ in range(n):
            candidate = np.minimum(k, (k[:, None]+edges).min(axis=0))
            if np.array_equal(candidate, k):
                good.append(w)
                break
            k = candidate
    assert not good or good == list(range(good[0], good[-1]+1))
    return tuple(good)


def nearest(readings):
    diff = np.diff(np.r_[readings, readings[0]])
    wrapped = (diff + SCALE//2) % SCALE - SCALE//2
    if np.any(abs(wrapped) == SCALE//2):
        return None  # tied half-turn increment
    assert wrapped.sum() % SCALE == 0
    return int(wrapped.sum()//SCALE)


def assess(full=False):
    field = first_frame()
    loops = {(r, c): perimeter(field,r,c) for r in range(8,105,16) for c in range(8,105,16)}
    reference = {p: nearest(y) for p, y in loops.items()}
    print("64-reading nearest-neighbor signed winding counts:", sorted(Counter(reference.values()).items()))
    assert None not in reference
    for speed in (2, 4, 8, 16):
        for error in (0, SCALE//100, SCALE//40):
            prev = {}
            metrics = []
            for n in (64, 32, 16, 8, 4):
                count = Counter()
                for p, y in loops.items():
                    sub = y[::64//n]
                    wind = possible(sub, speed, error)
                    if n <= 16 and p == (8,8):
                        exact = winding_witnesses([F(i,n) for i in range(n)],
                                                  [F(int(v),SCALE) for v in sub],
                                                  [F(error,SCALE)]*n, F(speed))
                        assert wind == tuple(exact)
                    if p in prev:
                        assert set(prev[p]).issubset(wind)
                    prev[p] = wind
                    count["empty" if not wind else "unique" if len(wind)==1 else "ambig"] += 1
                    if len(wind) == 1:
                        count["odd"] += wind[0] % 2
                        count["differs"] += wind[0] != reference[p]
                    single = nearest(sub)
                    count["alias"] += single is not None and single != reference[p]
                    count["ties"] += single is None
                metrics.append(tuple(count[k] for k in ("empty", "unique", "ambig", "odd", "differs",
                                                        "alias", "ties")))
            if full or error == SCALE//40:
                print(f"V={speed} e={error}/{SCALE}, n=64/32/16/8/4; "
                      "(empty,unique,ambiguous,odd unique,unique differs,direct unwrap differs,ties):",
                      metrics)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true")
    assess(parser.parse_args().full)

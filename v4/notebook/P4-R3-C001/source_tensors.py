"""Frame changes, two scalar moment definitions, and aggregation in Global CMT."""
from dataclasses import dataclass
from math import log10, sqrt

import numpy as np

from source_cache import read_source

ROOT = "https://www.ldeo.columbia.edu/~gcmt/projects/CMT/catalog/NEW_MONTHLY/"
FILES = {
    "2011/mar11": "6d812495050dd4523a1acd43229a46d9ceb3c5224215fd438d22a8233e2566be",
    "2011/apr11": "0236ce66e9bbcfcfeb1accc062da9861ef51df7ee5b164032b9557fb3e049c14",
    "2012/apr12": "35ab47f835a465d8a6cc9b69a2b5b6273f57e98f22bd9025da2d57e0944a6f64",
    "2012/may12": "eb8d87681a0bdb5cb066000283585b34eb9eebaf11b7a5d1b0384c7d459667d3",
    "2023/feb23": "2ec7588633ebe8d6f198fc86324e3849bd1148b2bfaabc2d7d5fbfc1673c23f1",
    "2023/mar23": "d3fce9a711fbfdd3266dae832151a508ea17a9a3055b61e8fda79c4d094d4d2d",
}
BOXES = [("2011", 32, 43, 138, 147), ("2012", -2, 8, 88, 99), ("2023", 34, 41, 32, 43)]


def frame(lat, lon):
    p, l = np.radians([lat, lon])
    cp, sp, cl, sl = np.cos(p), np.sin(p), np.cos(l), np.sin(l)
    return np.array([[cp*cl, sp*cl, -sl], [cp*sl, sp*sl, cl], [sp, -cp, 0]])


def size(x):
    return np.linalg.norm(x) / sqrt(2)


@dataclass
class Event:
    identifier: str
    date: str
    lat: float
    lon: float
    local: np.ndarray
    earth: np.ndarray
    spectrum: np.ndarray
    scalar_relative_error: float


def files():
    events = []
    for key, digest in FILES.items():
        leaf = key.split("/")[1] + ".ndk"
        raw = read_source(leaf, ROOT + key + ".ndk", digest)
        lines = raw.decode("ascii").splitlines()
        assert len(lines) % 5 == 0
        for a,b,c,d,e in zip(*(lines[i::5] for i in range(5))):
            assert b[62:68] == "CMT: 1"   # fitted under a zero-trace constraint
            lat, lon = map(float, c.split()[3:6:2])
            x = list(map(float, d.split()))
            rr,tt,pp,rt,rp,tp = x[1::2]
            tensor = np.array([[rr,rt,rp],[rt,tt,tp],[rp,tp,pp]])
            tensor -= np.eye(3) * np.trace(tensor)/3  # undo small nonzero printed traces
            eig = np.linalg.eigvalsh(tensor)
            reported = float(e[49:56])
            residual = abs((eig[-1]-eig[0])/2/reported-1)
            # NDK units are 10**exponent dyne-cm; use 10**20 N m throughout.
            scale = 10.**(x[0]-27)
            tensor *= scale
            rot = frame(lat,lon)
            assert np.allclose(rot.T @ rot, np.eye(3)) and np.linalg.det(rot)>0
            earth = rot @ tensor @ rot.T
            assert np.isclose(size(earth),size(tensor))
            events.append(Event(b[:16].strip(),a[5:26].strip(),lat,lon,tensor,earth,eig*scale,residual))
    assert len(events) == len({e.identifier for e in events})
    return events


def increasing_fit(w):
    """Euclidean projection of a three-vector onto ordered coordinates."""
    blocks = [(z, 1) for z in w]
    j = 0
    while j+1 < len(blocks):
        a,m = blocks[j]
        b,n = blocks[j+1]
        if a <= b:
            j += 1
        else:
            blocks[j:j+2] = [((m*a+n*b)/(m+n),m+n)]
            j = max(0,j-1)
    return np.array([x for x,n in blocks for _ in range(n)])


def envelope(known, unknown):
    """Bounds with all spectra available and only some relative frames known."""
    a = np.linalg.eigvalsh(known)
    if not unknown:
        return size(a), size(a)
    spectra = np.stack(unknown)
    radius = sum(size(b) for b in spectra)
    lo = max(0.,size(a)-radius)
    hi = size(a+spectra.sum(axis=0))  # exact by ordered alignment
    # A support-function lower bound with a common separating tensor.
    lo = max(lo, size(increasing_fit(a+spectra[:,::-1].sum(axis=0))))
    # Two known spectra can attain their antiparallel eigenframe bound exactly.
    first = spectra[0]
    lo = max(lo,size(a+first[::-1])-(radius-size(first)))
    return lo,hi


def region_analysis(events, threshold=.8):
    events = sorted(events,key=lambda e:-size(e.spectrum))
    total = sum(size(e.spectrum) for e in events)
    result = size(sum(e.earth for e in events))/total
    unregistered = size(sum(e.local for e in events))/total
    scalar_lo = max(0.,2*size(events[0].spectrum)/total-1)
    co_aligned = size(sum(e.spectrum for e in events))/total
    reversed_rest = size(events[0].spectrum+sum(e.spectrum[::-1] for e in events[1:]))/total
    # One can choose the largest record as the basis. The common Earth coordinates
    # here implement the same relative-frame calculation without that extra rotation.
    known = events[0].earth.copy()
    first = {}
    for i in range(len(events)):
        unknown = [e.spectrum for e in events[i+1:]]
        left,right = [s/total for s in envelope(known,unknown)]
        assert left-1e-10 <= result <= right+1e-10
        r = sum(size(e) for e in unknown) / total
        t_left,t_right = max(0,size(known)/total-r),size(known)/total+r
        for name,lo,hi in (("spectrum",left,right),("triangle",t_left,t_right)):
            if name not in first and (lo>=threshold or hi<threshold):
                first[name] = (i,round(lo,6),round(hi,6))
        if i+1<len(events):
            known += events[i+1].earth
    previous = [e.identifier for e in events[:2]]
    print(len(events),previous,"largest-only lower",round(scalar_lo,6),
          "two attainable spectrum-only coherences",round(reversed_rest,6),round(co_aligned,6),
          "common / unregistered",round(result,6),round(unregistered,6),"orientation reads",first,
          "uniform perturbation allowance",round(abs(result-threshold)/(1+threshold),6))


def analyze():
    events = files()
    ratios = np.array([size(e.spectrum)/((e.spectrum[-1]-e.spectrum[0])/2) for e in events])
    assert min(ratios)>=1-1e-12 and max(ratios)<2/sqrt(3)+1e-12
    print("global events",len(events),"median, 95%, maximum F/D",np.quantile(ratios,[.5,.95,1]),
          "median/max printed scalar reconstruction discrepancies",
          np.quantile([e.scalar_relative_error for e in events],[.5,1]),
          "universal magnitude discrepancy",2*log10(2/sqrt(3))/3)
    for year,s,n,w,east in BOXES:
        group = [e for e in events if e.date.startswith(year) and s<=e.lat<=n and w<=e.lon<=east]
        print(year,"complete / largest removed")
        region_analysis(group)
        region_analysis(sorted(group,key=lambda e:-size(e.spectrum))[1:])


if __name__ == "__main__":
    analyze()

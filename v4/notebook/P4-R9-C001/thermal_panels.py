"""Time-dependent two-reservoir pressure on separately insulated or coupled lanes."""

import numpy as np

from patterns import signature
from worst_viewer import WORDS


LANE = "110000001111"


def matrices(panel, cross, ratio):
    lane_g = np.array([[ratio if c=="1" else 1. for c in (LANE if orient=="0" else LANE[::-1])]
                       for orient in panel])
    rows, length = lane_g.shape
    size = rows*(length-1)
    lap = np.zeros((size,size))
    boundary = np.zeros((size,2))
    for row, g in enumerate(lane_g):
        indices = np.arange(length-1)+row*(length-1)
        lap[np.ix_(indices,indices)] += np.diag(g[:-1]+g[1:])-np.diag(g[1:-1],1)-np.diag(g[1:-1],-1)
        boundary[indices[0],0] = g[0]
        boundary[indices[-1],1] = g[-1]
        if row:
            previous = indices-(length-1)
            lap[indices,indices] += cross
            lap[previous,previous] += cross
            lap[indices,previous] -= cross
            lap[previous,indices] -= cross
    feed = np.diag(boundary.sum(axis=0))
    return lap, boundary, feed


def responses(panel, cross, ratio, times):
    lap, boundary, feed = matrices(panel, cross, ratio)
    values,basis = np.linalg.eigh(lap)
    coupling = basis.T @ boundary
    def output(t):
        weights = 1/values if np.isinf(t) else -np.expm1(-values*t)/values
        # Flux supplied into the device at each boundary after a unit step
        # at one reservoir. Other reservoir stays at its original temperature.
        return feed - coupling.T @ (weights[:,None]*coupling)
    return np.array([output(t) for t in times])


def leakage_bounds(panel, ratio):
    axial, boundary, feed = matrices(panel, 0., ratio)
    connected, _, _ = matrices(panel, 1., ratio)
    lateral = connected-axial
    source = boundary[:,0]
    temp = np.linalg.solve(axial,source)
    left = lateral @ temp
    y = np.linalg.solve(axial,left)
    return np.array([feed[0,0]-temp @ source, temp @ left, left @ y, y @ lateral @ y])


if __name__ == "__main__":
    assert signature(LANE,3) == signature(LANE[::-1],3)
    assert len({signature(panel,3) for panel in WORDS}) == 1
    times = [1.,3.,10.,30.,100.,float("inf")]
    for r in (2.,4.,10.):
        bounds = np.array([leakage_bounds(w,r) for w in WORDS])
        assert np.ptp(bounds[:,:3],axis=0).max() < 1e-11
        print("ratio, common DC coefficients, cubic error caps",
              r, bounds[0,:3].round(7), bounds[:,3].round(7))
        for lateral in (0., .02, .20, 2.):
            outputs = [responses(w,lateral,r,times) for w in WORDS]
            span = np.ptp(outputs, axis=0)
            if lateral == 0:
                assert span.max() < 2e-12
            for result, (base,slope,quad,cubic) in zip(outputs,bounds):
                rest = -result[-1,1,0] - (base+lateral*slope-lateral**2*quad)
                assert -1e-11 <= rest <= lateral**3*cubic+1e-11
            print("ratio, lateral, peak span over six times/ports, DC throughputs",
                  r,lateral,round(float(span.max()),9),[round(float(-v[-1,1,0]),8) for v in outputs])
    first, reverse = (responses(w,0.,2.,times) for w in ("0","1"))
    assert np.allclose(first[:,0,1], reverse[:,0,1], atol=1e-12)
    print("single-lane source current at 10", round(first[2,0,0],6),round(reverse[2,0,0],6))

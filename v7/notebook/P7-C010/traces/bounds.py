"""C010. Exploratory sharp horizons for calibration sets and the drift rival."""
from pathlib import Path
import sys
import numpy as np
from scipy.stats import binom
from academy import HOME, H, Q, P, table

N = 1024
X = np.arange(-N//2,N//2+1)*2/N
Z = X[N//2:]
U = np.minimum(Z/H,1.)
K = np.arange(N+1)
HOLD = np.arange(N//2+1)
CUTOFF = np.searchsorted(Z,H)


def matrix(retain):
    p = .5+.5*Q*U*retain
    m = binom.pmf(K,N,p[:CUTOFF+1,None])
    a = m[:,N//2:].copy()
    a[:,1:] += m[:,:N//2][:,::-1]
    np.testing.assert_allclose(a.sum(1),1.,atol=1e-12,rtol=0)
    return a,m


def result(pulse,mat):
    z = pulse[N//2:].copy()
    z[1:] += pulse[:N//2][::-1]
    for _ in range(32):
        a = z[:CUTOFF+1].copy()
        a[-1] = z[CUTOFF:].sum()
        z = a@mat
    return dict(neutral=z[Z<.1].sum(),allegiance=z[Z>H].sum(),
                magnitude=z@Z, cost=z@(Z**2/4))


def accuracy(dose,m1,m2):
    # Every model used here behaves identically at a saturated founder.
    # With a former A favorite, condition here on x >= H.
    pul = binom.pmf(K,N,.5+.5*Q*(1-dose))
    common = np.minimum(m1,m2).sum(1)
    r = common[np.minimum(np.abs(K-N//2),CUTOFF)]
    return 1.-.5*pul@r


def run(out):
    pulse = binom.pmf(K,N,.6)
    anchors = [(0,), (64,), (104,), (120,), (104,128), (64,104,128),
               (64,96,112,120,128,136,144), tuple(range(0,CUTOFF))]
    rows=[]
    for ii,probes in enumerate(anchors):
        lo = (Z>=H)*1.
        hi = np.ones_like(Z)
        for j in probes:
            if not j:
                continue
            lo[j:] = np.maximum(lo[j:],U[j])
            hi[:j+1] = np.minimum(hi[:j+1],U[j])
        assert np.all(lo<=U) and np.all(U<=hi)
        a,b = matrix(lo)[0],matrix(hi)[0]
        # Larger absolute next prices under b in the sense of first-order dominance.
        assert (np.cumsum(a,axis=-1)>=np.cumsum(b,axis=-1)-1.e-12).all()
        label = '/'.join(map(str,probes)) if ii<len(anchors)-1 else 'all'
        for k,m in (('min',a),('max',b)):
            rows.append(dict(indices=label, pressure=k, **result(pulse,m)))
    table(out,'calibrate',rows)
    alt = [('ordinary',np.ones_like(Z)),('review',U),
           ('drift',np.where(Z<.125,H/Q,U)), ('skip',np.where(Z<.125,1.,U))]
    base,bs = matrix(U)
    lines = []
    for label,rule in alt:
        mat, signed = matrix(rule)
        lines.append(dict(strategy=label,three=accuracy(2/3,bs,signed),
                          six=accuracy(5/6,bs,signed), full=accuracy(1.,bs,signed),
                          **result(pulse,mat)))
    table(out,'rivals',lines)


if __name__ == '__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)

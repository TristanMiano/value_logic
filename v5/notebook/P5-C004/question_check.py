"""Numerical checks for the T232 dialogue and hard law. No convergence claim."""
import math

import numpy as np


def converse(rng, n=8, outputs=7, alpha=.125):
    # One function on the leaves of a binary tree. Bit prefixes are ordinary
    # dyadic cells. Integrate g exactly over each leaf by its midpoint.
    k = 1 << (n+2)
    X = np.eye(outputs)[rng.integers(outputs, size=k)]
    P = [X.reshape(1<<l,-1,outputs).mean(1) for l in range(n+3)]
    phi = [((p+alpha)*np.log1p(p/alpha)).sum(1) for p in P]
    B = np.zeros(k)
    budget = 0.
    for j in reversed(range(n+2)):
        D = phi[j+1].reshape(-1,2).mean(1)-phi[j]
        assert np.all(D+1e-12>=(((P[j+1][::2]-P[j])**2/(P[j]+alpha)).sum(1)/4))
        B = D+B.reshape(-1,2).mean(1)/2
        budget += B.mean()
        if j>=n:
            continue
        # Local change in the first moment of each answer.
        r = k >> j
        u = (np.arange(r)+.5)/r
        for z in (.375,.5,.625):
            density = 1+4*(z-.5)*np.sign(u-.5)
            assert abs(np.mean(density*(u-z)))<1e-13
            g = ((u-z)*density)@X.reshape(1<<j,r,outputs)/r
            p = P[j]
            lhs = np.where(p>=alpha,g*g/np.maximum(alpha,p),0).sum(1)
            assert np.all(lhs <= 64*B+1e-12)
    assert budget <= 2*(1+alpha)*np.log1p(1/alpha)
    # Test a worst label sequence for the small-label threshold inequality.
    for _ in range(32):
        m = rng.uniform(0,alpha,n)
        r = 2.**np.arange(n)
        assert (m@r)**2 <= 4*alpha*(m@(r*r))


def simulate(rng, n=28, draws=1024, g=2, h=2):
    # Stratify over depth. Total squared error at each depth carries the
    # same prefactor, because the draw weights cancel the dyadic scaling.
    d = np.repeat(2.**-np.arange(n), draws)
    z0 = rng.uniform(size=len(d))
    z = (np.floor(rng.random(len(d))/d)+z0)*d
    u = rng.random(len(d))
    upper = rng.random(len(d)) < .5+2*(z0-.5)
    x = np.where(abs(z0-.5)<=.125,(upper+u)/2,z0)
    t = z+(x-z0)*d
    s2 = (5/256)*n*3/(4.**n-1)
    J = math.ceil(math.log2(2/s2**.5))
    # Translate the proof literally, using one fixed random bit per cell.
    scripts = []
    for i in range(8):
        groups = list(range(i,math.ceil(J/h),8))
        scripts.extend(groups[k:k+g] for k in range(0,len(groups),g))
    means = []
    for script in scripts:
        changed = np.zeros(len(d),dtype=bool)
        estimate = z.copy()
        for j in script:
            A = 2.**(-j*h-1)
            amin = 2.**-min((j+1)*h,J)
            step = amin/4
            shift = step*rng.uniform()
            idx = lambda y: np.floor((y-shift)/step).astype(np.int64)
            i0,i1 = idx(z),idx(t)
            cells,inverse = np.unique(np.r_[i0,i1],return_inverse=True)
            marks = rng.integers(0,2,len(cells))[inverse]
            a,b = np.split(marks,2)
            response = (~changed) & (a!=b)
            changed |= response
            period = 1024*(1<<h)
            rhs = i1%period
            mid = shift+step*(rhs+.5)
            mid += step*period*np.round((z-mid)/(step*period))
            dist = abs(mid-z)
            accept = response & (dist>=amin/2) & (dist<=3*A)
            estimate[accept] = mid[accept].clip(0,1)
            well = response & (abs(t-z)<=128*A)
            assert np.all(abs(mid[well]-t[well])<=amin/8+1e-14)
        before = ((t-z)/d)**2
        after = ((t-estimate)/d)**2
        means.append(1-after.mean()/before.mean())
    return before.mean(),sum(means),max(means),J


if __name__ == '__main__':
    rng = np.random.default_rng(23269)
    for _ in range(80):
        converse(rng)
    vals = np.array([simulate(rng) for _ in range(10)])
    print('conditional variance coefficient, sum, best in sample, scales',vals.mean(0))
    assert np.isclose(vals[:,0].mean(),5/256,atol=.0005)
    assert vals[:,1].mean() > .2

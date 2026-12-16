"""Independent checks of the two-price frontier on interval files and direct cash losses."""
from math import pi, atan, sqrt
import numpy as np

k = 4**(1/3)
c = k-1
TOL = 1e-11


def partitions(n):
    if n == 1:
        yield [0]
    else:
        for p in partitions(n-1):
            for j in range(max(p)+2):
                yield p+[j]


def check_all(n=4):
    s = np.repeat([-1., 1.], n)
    u = np.tile((np.arange(n)*2+1)/n-1, 2)
    def value(a,H):
        # The conditional mean of the full intervals equals the midpoint average.
        return (np.bincount(H, weights=a)/np.bincount(H))[H]
    count = 0
    pairs = []
    for f in partitions(2*n):
        count += 1
        m = max(f)+1
        x, y = value(s, f), value(u, f)
        S, U = np.mean(x*x), np.mean(y*y)
        # Include variance within each interval, missed in a discrete-only check.
        continuous = np.mean((u-y)**2)+1/(3*n*n)
        assert abs(continuous-1/3+U)<TOL
        assert continuous >= (1+c*S)**3/(3*m*m)-TOL
        if m <= 2:
            assert sqrt(U) <= (1-S)/2+TOL
            pairs.append((S,U,np.mean(((.25*x+.5*y)/2)**2)))
    S,U,P = np.array(pairs).T
    assert abs(max(P)-(.25*.5+.5*(1-.5**2)/2)**2/4)<TOL
    for rel in np.linspace(.01,3,40):
        assert abs(max(rel*S+U)-max(rel,.25))<TOL
    print(count, 'partitions including', len(pairs), 'one-bit possibilities')


def strips(m,n):
    # Construct actual bins. Compute continuous distortion by cell integration.
    r = (n/m)/(k-c*n/m)
    bins = []
    for i in range(n//2):
        for sign in [-1,1]:
            bins.append((sign, 2*r/(n//2), r/n))
    for i in range(m-n):
        bins.append((0, 2*(1-r)/(m-n), (1-r)/(m-n)))
    d,w,p = np.array(bins).T
    assert abs(p.sum()-1)<TOL
    S = np.dot(d*d,p)
    loss = np.dot(w*w,p)/12
    assert abs(S-r)<TOL and abs(loss-(1+c*r)**3/(3*m*m))<TOL
    return r,loss


def check_integer():
    grid = np.hstack((0, np.linspace(c,c*k*k,251),10,1e4))
    tested = 0
    for m in range(2,129):
        options = [strips(m,n) for n in range(0,m+1,2)]
        if m%2:
            options.append((1, (1/(m//2)**2+1/(m//2+1)**2)/6))
        s,L = np.array(options).T
        rho = grid[:,None]
        x = np.clip((np.sqrt(rho/c)-1)/c,0,1)
        actual = (rho/m**2 * (1-s) + L).min(1,keepdims=True)
        target = rho/m**2*(1-x)+(1+c*x)**3/(3*m*m)
        err = actual-target
        assert err.min()>-TOL
        assert err[0]<TOL
        assert err[1:-2].max() <= c*c*k**3/m**4+TOL
        odd = 4*(3*m*m-1)/(3*m*m*(m*m-1)**2)
        assert err[-2:].max() <= (odd if m%2 else 0)+TOL
        tested += len(grid)
    print(tested,'pressure and file counts')


def check_update(n=2000):
    s = np.repeat([-1.,1.],n)
    u = np.tile((np.arange(n)*2+1)/n-1,2)
    a,b = .225,.48
    p = .5+(a*s+b*u)/2
    r = (a*s-b*u)/2
    cases = 0
    for t in np.arange(.01,1.01,.01):
        h = u+t*s >= 0
        cash = np.stack((p+r,p-r))
        quotes = np.stack([cash[:,h].mean(1),cash[:,~h].mean(1)],axis=1)
        for q in [.02,.24,.4,.5,.75,.98]:
            weighted = np.array([q,1-q]) @ ((cash[:,:,None]-quotes[:,None,:])**2).reshape(2,-1)
            l = weighted.reshape(-1,2)
            d = min(1, (2*q*a*a*t)/((1-q)*b*b*max(1-t*t,1.e-15)))
            diff = abs((l[:,0] < l[:,1]).astype(float)-(u+s*d>0))
            assert diff.mean() <= 1/n+TOL
            cases += 1
    print(cases,'population update grids')
    for AoverB in [.0625,.125,.24,.25,.3,.4,.5,1]:
        print(AoverB,'prob. continuous sign',2/pi*atan(sqrt(max(0,1-2*AoverB))))


if __name__ == '__main__':
    check_all()
    check_integer()
    check_update()

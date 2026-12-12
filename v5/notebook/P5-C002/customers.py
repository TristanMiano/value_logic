"""Direct checks on choosing customers, P5-C002, Codex (GPT-6).
NumPy and SciPy, no conic solver. Numerical tests are separate from the proof.
"""
import numpy as np
from itertools import product, combinations
from scipy.optimize import linprog

TOL = 2e-7


def profiles(k):
    return np.array(list(product([1., -1.], repeat=k)))


def prices(x, p):
    """Conditional on offering i, frequency of selecting i for each profile and prior."""
    k = x.shape[1]
    out = np.zeros((k, len(p), len(x)))
    for i, j in combinations(range(k), 2):
        cutoff = (p[:, i, None]*x[:, i] - p[:, j, None]*x[:, j])/2
        out[i] += (1+cutoff)/2
        out[j] += (1-cutoff)/2
    return out.reshape(-1, len(x))/(k-1)


def direct_laws(k, x):
    rng = np.random.default_rng(k)
    pairs = list(combinations(range(k), 2))
    for _ in range(8):
        pi = rng.dirichlet(np.ones(len(x)))
        p, q = rng.uniform(-1, 1, (2, k))
        # Integrate the actual forgone surplus between the two cutoff choices.
        loss = 0
        for w, s in zip(pi, x):
            for i, j in pairs:
                old = (s[i]*p[i] - s[j]*p[j])/2
                new = (s[i]*q[i] - s[j]*q[j])/2
                mid = (old+new)/2
                fee = np.array([(1+mid)/2, (1-mid)/2])
                pay = (1 + s[[i, j]]*p[[i, j]])/2-fee
                loss += w*abs(old-new)*abs(pay[0]-pay[1])/(2*len(pairs))
        v = p-q
        c = (x.T*pi) @ x
        assert abs(loss - v@(k*np.eye(k)-c)@v/(16*len(pairs))) < TOL
        mu = pi @ x
        exposure = 2*min(prices(x, 0.5*x)@pi)
        assert abs(exposure-(1-max(abs(mu)+(sum(abs(mu))-abs(mu))/(k-1))/4)) < TOL


def witness(k, f, u, x):
    """Return the proposed optimum and an actual law attaining it."""
    low = max(-k, k*(-u-f)/(1-f))
    high = min(k, k*(u-f)/(1-f))
    if high < low - TOL:
        return None
    mean = max(low, min(0., high))
    grid = np.arange(-k, k+1, 2)
    h = np.interp(mean, grid, grid**2)
    moment = f*k*k+(1-f)*h
    alpha = (k-moment)/(k*k-moment) if moment < k else 0.
    pi = np.zeros(len(x))
    for s in grid:
        mask = x.sum(axis=1) == s
        local = max(0, 1-abs(mean-s)/2)
        spread = (1+s*mean/k**2)/2 if abs(s)==k else 0
        pi[mask] = (1-f)*((1-alpha)*local+alpha*spread)/mask.sum()
    pi[0] += f
    assert abs(pi.sum()-1) < TOL and min(pi) >= -TOL
    assert abs(pi[0]-f) < TOL or pi[0] > f
    return max(1., moment/k), pi


def check_all(k):
    x = profiles(k)
    direct_laws(k, x)
    a = 0.5
    cash = 2*prices(x, a*x)
    # Relax top eigenvalue by testing all normalized sign vectors, plus trace.
    # If this optimistic LP and the constructed feasible full matrix match,
    # then untested eigenvectors cannot improve the proposed optimum.
    rayleigh = (x@x.T)**2/k
    nx = len(x)
    aub = np.vstack((np.c_[-cash, np.zeros(len(cash))],
                     np.c_[rayleigh, -np.ones(nx)]))
    eq = np.r_[np.ones(nx), 0.]
    obj = np.r_[np.zeros(nx), 1.]
    cases = good = 0
    error = 0.
    for f in [0, 1/(k+2), 1/(k+1), .25, .50, .71]:
        for u in [0, 1/k, 2/k, 3/k, .4, .62, 1]:
            threshold = 1-a*u
            rhs = np.r_[-np.full(len(cash), threshold), np.zeros(nx)]
            bounds = [(f, 1.)] + [(0.,1.)]*(nx-1) + [(1.,k)]
            lp = linprog(obj, aub, rhs, eq[None,:], [1.], bounds=bounds,
                         method="highs")
            cases += 1
            plan = witness(k, f, u, x)
            if plan is None:
                assert lp.status == 2
                continue
            good += 1
            val, pi = plan
            assert min(cash@pi) >= threshold-TOL and lp.success
            eig = np.linalg.eigvalsh((x.T*pi)@x)[-1]
            error = max(error, abs(lp.fun-val), abs(eig-val))
            assert error < TOL
            if k==7 and f==.5 and u <= 3/k and u != .4:
                print("seven", round(threshold, 7), round((k-eig)/(k-1), 7))
    # Best possible demand in the new business under all the old constraints.
    if k % 2:
        pair = np.array([x[:,i]*x[:,j] for i, j in combinations(range(k), 2)])
        eq = np.vstack([np.ones(nx), x.T, pair])
        rhs = np.r_[1., np.zeros(len(eq)-1)]
        for sign in [1,-1]:
            opt = linprog(-(sign*x.sum(axis=1)>0).astype(float), A_eq=eq, b_eq=rhs)
            assert opt.success and abs(opt.fun+k/(k+1)) < TOL
    print("k, cases, feasible, max error", k, cases, good, "%.2g" % error)


if __name__ == "__main__":
    for k in range(2, 8):
        check_all(k)

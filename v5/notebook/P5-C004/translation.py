"""Independent finite comparisons for T240, T241 and the T243 quote bound."""
from itertools import combinations
import numpy as np
from scipy.optimize import linprog, minimize

rng = np.random.default_rng(928)


def spectral():
    for n, r, s in [(6, 2, 1), (20, 5, 7), (30, 3, 2)]:
        for _ in range(12):
            x = rng.normal(size=(n, r))
            y = rng.normal(size=(n, s))
            lam = rng.uniform(.1, 3.)
            vals, v = np.linalg.eigh(x@x.T-lam*(y@y.T))
            u = v[:, :s]
            b = np.linalg.solve(lam*u.T@y, u.T@x).T
            m = np.eye(r)-lam*b@b.T
            assert np.min(np.linalg.eigvalsh(m)) > 0
            d = x-lam*y@b.T
            assert np.allclose(d@np.linalg.solve(m, d.T), (v*vals.clip(min=0))@v.T)
            p = v[:, -r:]@v[:, -r:].T
            assert np.allclose(p@x@b, p@y)
    # Deficient-rank scalar tests X=Y. The singular multiplier one
    # has optimal closed-ball translator b=1.
    for lam in (.5, 1., 2.):
        b = min(1., 1/lam)
        h = rng.normal(size=100)
        assert np.all(2*h-h*h-lam*(2*b*h-(b*h)**2) <= max(1-lam, 0)+1e-9)


def convex():
    # Two possible partitions of the same four equiprobable worlds.
    # Finite posterior grid gives an independent LP lower bound on the
    # interval minimax program, with arbitrary mixing of the two records.
    errs = []
    prior = np.array([[.5, .5, 0, 0], [0, 0, .5, .5]])
    s = np.eye(4)
    a, b = np.array(list(combinations(range(4), 2))).T
    step = np.linspace(0, 1, 201)[:, None, None]
    post = (step*s[a]+(1-step)*s[b]).reshape(-1, 4)
    eq = np.vstack((np.column_stack((post.T, -prior.T)),
                    np.r_[np.zeros(len(post)), [1., 1.]]))
    cost = np.array([.03, .07])
    for _ in range(16):
        v = rng.normal(size=(2, 3))
        x0, y0 = v[:, :2], v[:, 2]
        x = np.vstack((x0[0], -x0[0], x0[1], -x0[1]))
        y = np.array([y0[0], -y0[0], y0[1], -y0[1]])
        lam = rng.uniform(.1, 5.)
        lift = (x*x).sum(1)-lam*y*y
        need = np.sqrt((lam*(y[a]-y[b])**2-((x[a]-x[b])**2).sum(1)).clip(min=0))

        def slack(t):
            u, k = t[:-1], t[-1]
            return np.r_[k+cost-prior@(lift+u*u), u[a]+u[b]-need]

        opt = minimize(lambda t: t[-1], np.r_[np.ones(4), 10.], method="SLSQP",
                       bounds=[(0, None)]*4+[(None, None)],
                       constraints={"type": "ineq", "fun": slack},
                       options={"ftol": 1e-11, "maxiter": 2000})
        assert opt.success and slack(opt.x).min() > -1.e-7
        h = rng.normal(size=(2000, 2))
        rad = np.sqrt((((h[:, None]-x)**2).sum(2)+opt.x[:-1]**2)/lam)
        assert np.max((y-rad).max(1)-(y+rad).min(1)) < 1.e-6
        val = ((post@x)**2).sum(1)-lam*(post@y)**2
        lp = linprog(np.r_[-val, cost], A_eq=eq, b_eq=[0, 0, 0, 0, 1])
        assert lp.success
        errs.append(opt.fun+lp.fun)
    print("posterior LP gaps", min(errs), max(errs))
    assert min(errs) > -1.e-7 and max(errs) < .001


def irregular():
    # Response law constant in each of 128 consecutive equal-width price
    # bins. Integrate first two moments exactly over intervals numerically.
    n = 128
    fees = (np.arange(n)+.5)/(2*n)
    policies = rng.dirichlet([.1, .2, .3], size=(1024, n))
    for i in range(n):
        policies[i] = 0.
        policies[i, :i, 2] = 1.
        policies[i, i:, 0] = 1.
    g, h, b = policies.mean(1).T
    delta = (policies[:, :, 2]*fees).mean(1)-b*b/4
    assert delta.min() >= -1e-14
    for r in (1, 2, 4, 8, 16, 32, 64):
        p = policies.reshape(-1, r, n//r, 3).mean(2)
        var = (p[:, :, 0]+p[:, :, 2]*.25-(p[:, :, 0]+p[:, :, 2]*.5)**2).sum(1)/r**2
        upper = 1/(16*r*r)+(np.sqrt(delta.clip(min=0)/2)+np.sqrt(g*h))/r
        assert np.all(var <= upper+1.e-12)


if __name__ == "__main__":
    spectral()
    convex()
    irregular()
    print("passed")

"""Check the lamp exposure frontier against direct optimization of the actual updates.

P7-C012, Codex (GPT-6). Read-only. Requires NumPy, SciPy and harbor.py.
"""
import numpy as np
from scipy.optimize import linprog
from harbor import Routes, Buyer


def update_matrices(n, h, eta):
    """Recover each one-day map from images of basis vectors in harbor.Buyer."""
    basis = np.eye(n+1)
    world = Routes(41002, n, n+1, shape="flat")
    out = np.empty((2, n, n+1, n+1))
    for lit in (0, 1):
        for port in range(n):
            buyer = Buyer(world, eta=eta, scale=h)
            buyer.D = np.sqrt(h)*basis[:, 0]
            buyer.W = world.earn - basis[:, 1:]
            buyer.update(np.full(n+1, port), np.full(n+1, lit, bool),
                         np.ones(n+1, bool), np.ones(n+1))
            nxt = np.column_stack([buyer.D/np.sqrt(h), world.earn-buyer.W])
            out[lit, port] = nxt.T
    assert np.allclose(out, out.swapaxes(2, 3))
    assert np.linalg.eigvalsh(out).min() > -1e-12
    return out


def frontier(pi, h, eta, square, fraction):
    """Predicted maximum rate, requested fraction of that rate, cheapest design."""
    a, c = (2-eta*(1+h), 2-eta) if square else (1., 1.)
    sep = (np.sqrt(c)+np.sqrt(a))**2
    best = c*min(pi.min(), a*h/(sep+len(pi)*a*h))
    s = fraction*best
    C = c-len(pi)*s
    H = a*h*C+(c-a)*s
    disc = H**2-4*a*h*c*s*C
    assert disc > -1e-12
    b = 2*s*C/(H+np.sqrt(max(0., disc)))
    return best, s, b*(c*pi-s)/C


def optimize(pi, maps, eta, square, target=None):
    """No closed-form inputs except a requested rate for the cost problem.

    Cutting planes. Enforce the bound on a finite list of unit vectors, then add
    the worst direction of the candidate. The relaxed LP upper-bounds the best
    rate, or lower-bounds minimum cost. Stop at small worst-direction violation.
    """
    n = len(pi)
    z = maps.swapaxes(-1, -2) @ maps if square else maps
    M = (np.eye(n+1)-z)/eta
    base = np.einsum("i,ijk->jk", pi, M[0])
    delta = M[1]-M[0]
    cost = np.r_[np.zeros(n), -1.] if target is None else np.r_[np.ones(n), 0.]
    bounds = [(0., p) for p in pi]+[(0., None) if target is None else (target, target)]
    rows, rhs = [], []
    directions = np.eye(n+1)
    for _ in range(500):
        for v in directions:
            rows.append(np.r_[-(v @ delta @ v), 1.])
            rhs.append(v @ base @ v)
        sol = linprog(cost, A_ub=rows, b_ub=rhs, bounds=bounds, method="highs",
                      options={"dual_feasibility_tolerance": 1e-10,
                               "primal_feasibility_tolerance": 1e-10})
        assert sol.success, sol.message
        p, s = sol.x[:-1], sol.x[-1]
        val, vec = np.linalg.eigh(base + np.einsum("i,ijk->jk", p, delta))
        if s-val[0] < 5e-9:
            return p, s, val[0]
        directions = vec[:, val < s-1e-9].T
    raise AssertionError("No numerical convergence")


def score(pi, maps, eta, p, square):
    z = maps.swapaxes(-1, -2) @ maps if square else maps
    avg = np.einsum("li,lijk->jk", np.stack([pi-p, p]), z)
    return (1.-np.linalg.norm(avg, ord=2))/eta


def two_nights(pi, h, eta, maps):
    """Enumerate every port and lamp history from d = z_i = 1."""
    start = np.r_[1/np.sqrt(h), np.ones(len(pi))]
    p = frontier(pi, h, eta, False, 1.)[2]
    repeat = pi @ pi
    programs = {
        "mean": lambda i, j: (p[i]/pi[i], p[j]/pi[j]),
        "half": lambda i, j: (.5, .5),
        "return": lambda i, j: (0., float(i == j)),
        "thin": lambda i, j: (0., .3*float(i == j)),
    }
    result = {}
    for name, act in programs.items():
        lit, drop = 0., 0.
        for i, first in enumerate(pi):
            for j, second in enumerate(pi):
                x, y = act(i, j)
                for l, left in enumerate([1-x, x]):
                    for m, right in enumerate([1-y, y]):
                        u = maps[m, j] @ maps[l, i] @ start
                        mass = first*second*left*right
                        lit += mass*(l+m)/2
                        drop += mass*(1-np.sqrt(h)*u[0])
        result[name] = (lit, drop)
    assert abs(result["mean"][1]-eta**2*h*(p @ (pi-p))) < 1e-12
    assert abs(result["half"][1]-eta**2*h*repeat/4) < 1e-12
    for mode, chance in [("return", 1.), ("thin", .3)]:
        b = chance*repeat/2
        assert np.allclose(result[mode], (b, eta**2*h*min(2*b, repeat)),
                           atol=1e-12, rtol=0)
    return result


def check():
    cases = [
        ("single", [1.], .25, .6),
        ("uniform", [1/12]*12, 1., .5),
        ("unequal", [.12, .17, .29, .42], .65, .4),
        ("rare", [.02, .09, .18, .21, .5], 2., .3),
        ("rare_pair", [.04, .04, .3, .62], 4., .2),
    ]
    print("visits objective  max_rate  cheapest_at_max  LP_rate  LP_cost_at_max")
    for label, distribution, h, eta in cases:
        pi = np.array(distribution)
        maps = update_matrices(len(pi), h, eta)
        for sq in (False, True):
            _, upper, rate = optimize(pi, maps, eta, sq)
            best, _, p_fast = frontier(pi, h, eta, sq, 1.)
            assert abs(rate-best) < 1e-8 and abs(upper-best) < 1e-8
            for fraction in (0., .4, .8, 1.):
                _, s, p = frontier(pi, h, eta, sq, fraction)
                assert min(p) >= -1e-12 and max(p-pi) < 1e-12
                assert abs(score(pi, maps, eta, p, sq)-s) < 1e-10
                if fraction > 0:
                    found, _, achieved = optimize(pi, maps, eta, sq, target=s)
                    # At a tangency the rate gap can be quadratic in cost error.
                    tol = 2e-4 if fraction == 1. else 1e-7
                    assert abs(found.sum()-p.sum()) < tol and abs(achieved-s) < 1e-8
                    assert max(abs(found-p)) < 2e-4
            print(label, "square" if sq else "mean",
                  *(f"{x:.8f}" for x in (best, p_fast.sum(), rate, found.sum())))
        pairs = two_nights(pi, h, eta, maps)
        if label == "uniform":
            print("two nights, (lit fraction, expected price drop)", pairs)
            print("square rate at mean optimum",
                  score(pi, maps, eta, frontier(pi, h, eta, False, 1.)[2], True))


if __name__ == "__main__":
    check()

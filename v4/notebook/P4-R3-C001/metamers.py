"""Sharp bounded-error relighting of passive spectra on two declared wavelength grids."""

from itertools import combinations

import numpy as np
from scipy.optimize import linprog
from scipy.spatial.distance import pdist

from spectral_data import cie_table, munsell


def matrices(grid):
    eye = cie_table("CIE_xyz_1931_2deg.csv", grid).T

    def under(illuminant):
        raw = eye * cie_table(illuminant, grid)[:, 0]
        return raw / raw[1].sum()

    return under("CIE_std_illum_D65.csv"), under("CIE_std_illum_A_1nm.csv")


def cube_radius(readout, target, eta):
    # h is the difference of two spectra in the unit cube. They share a possible
    # noisy reading iff all their measured components differ by at most 2 eta.
    n = len(readout)
    problem = linprog(-target, A_ub=np.r_[readout, -readout], b_ub=np.full(2*n, 2*eta),
                      bounds=(-1, 1), method="highs")
    assert problem.success
    h = problem.x
    assert np.max(abs(readout @ h)) <= 2*eta + 2e-7
    # Independent upper witness: build the affine predictor from dual prices
    # and evaluate its worst error directly on the cube and the noise box.
    upper, lower = np.split(-problem.ineqlin.marginals, 2)
    beta = upper - lower
    residual = target - beta @ readout
    affine_error = .5 * np.abs(residual).sum() + eta * np.abs(beta).sum()
    assert abs(affine_error + .5*problem.fun) < 2e-7
    return affine_error, beta


def book_mixture_radius(x, y, eta):
    # Fit beta, intercept, radius and absolute-value auxiliaries. Their worst
    # residual over the convex hull equals the worst over its listed vertices.
    count, channels = x.shape
    rows = np.c_[x, np.ones(count)]
    rest = np.c_[-np.ones(count), np.zeros((count, channels))]
    signs = np.r_[np.eye(channels), -np.eye(channels)]
    matrix = np.vstack([np.c_[rows, rest], np.c_[-rows, rest],
                        np.c_[signs, np.zeros((2*channels, 2)), -np.abs(signs)]])
    obj = np.r_[np.zeros(channels+1), 1., np.full(channels, eta)]
    dual = linprog(obj, A_ub=matrix, b_ub=np.r_[y, -y, np.zeros(2*channels)],
                   bounds=[(None, None)]*(channels+1) + [(0, None)]*(channels+1))
    assert dual.success
    # Build two possibly different area mixtures which a receiver could
    # confuse. This primal uses a much larger, independent representation.
    diff = np.c_[x.T, -x.T]
    sums = np.kron(np.eye(2), np.ones((1, count)))
    primal = linprog(np.r_[-y, y], A_ub=np.r_[diff, -diff], b_ub=np.full(2*channels, 2*eta),
                     A_eq=sums, b_eq=np.ones(2))
    assert primal.success and abs(primal.fun/2 + dual.fun) < 2e-7
    return dual.fun


def finite_book_radius(x, y, eta):
    feasible = pdist(x, metric="chebyshev") <= 2*eta
    delta = pdist(y.reshape(-1, 1), metric="cityblock")
    return .5 * delta[feasible].max(initial=0.0), feasible.sum()


def best_band(grid, readout, target, eta):
    # A reading is a daylight-weighted average reflectance in three adjacent
    # sampled bands. It has the same hypothetical absolute error bound eta.
    lamp = cie_table("CIE_std_illum_D65.csv", grid)[:, 0]
    scores = []
    for j in range(len(grid)-2):
        band = np.zeros(len(grid))
        band[j:j+3] = lamp[j:j+3]
        band /= band.sum()
        err, _ = cube_radius(np.vstack([readout, band]), target, eta)
        scores.append((err, grid[j], grid[j+2]))
    return min(scores)


def main():
    grid = np.arange(400, 701, 10)
    old, new = matrices(grid)
    spectra = munsell(grid)
    x = spectra @ old.T
    y = spectra @ new[1]
    print("Y under lamp A from XYZ under D65; white has Y=1")
    print("input eta     known chips    area mixtures   arbitrary passive   overlapping chip pairs")
    for eta in (0., .001, .005, .01):
        discrete, pairs = finite_book_radius(x, y, eta)
        mixtures = book_mixture_radius(x, y, eta)
        cube, _ = cube_radius(old, new[1], eta)
        assert discrete <= mixtures + 2e-7 and mixtures <= cube + 2e-7
        print(f"{eta:9.3f}   {discrete:.7f}      {mixtures:.7f}       {cube:.7f}             {pairs}")
    for eta in (0., .001, .005):
        error, left, right = best_band(grid, old, new[1], eta)
        print(f"At eta {eta:.3f}, best three-sample band {left}-{right} nm, error {error:.7f}")
    for grid in (grid, np.arange(380, 781)):
        old, new = matrices(grid)
        assert np.allclose(old[1].sum(), 1) and np.allclose(new[1].sum(), 1)
        sigmas = np.linalg.svd(np.vstack([old, new]), compute_uv=False)
        print(f"{len(grid)} bands; six singular values", np.round(sigmas, 7))
        print("Radii for X,Y,Z in the passive cube with exact old measurements:",
              [round(cube_radius(old, t, 0.)[0], 7) for t in new])
        assert min(sigmas) > .001


if __name__ == "__main__":
    main()

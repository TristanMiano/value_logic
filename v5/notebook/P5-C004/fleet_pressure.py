"""Follow-ups after the vehicle results: concealment, level shift and reading choices."""
import sys
import numpy as np
from fractions import Fraction as Q

from fleet import load, means, normalize, labels, decoder
from fleet_proof import C, W, SLOPE


def compare(raw, p, y, n):
    a = SLOPE
    t = y[n:]
    var = t.var()
    s = p[n:].var(axis=0).sum()
    x0, y0, unit = normalize(p[:n], y[:n])
    frozen = decoder(x0, y0, float(W))*y[:n].std()/np.sqrt(3*unit)
    print("coefficients estimated on old fleet", frozen)
    for method in ["centroid", "threshold", "raw", "weight"]:
        z = labels(raw, p, n, np.ones(3)/3, method)
        h = means(p, z, n)[z[n:].astype(int)]
        predicted = t.mean()-a*(h-p[n:].mean(0)).sum(1)
        file_y = means(y, z, n)[z[n:].astype(int)]
        residual = t-predicted
        net = 1-np.mean((h-p[n:])**2, axis=0).sum()/s-float(C)
        gain = 1-(residual**2).mean()/var
        print(method, "net, fuel, difference, eight calibration cases",
              net, gain, 1-residual.var()/var, 1-1.125*residual.var()/var)
        print("difference, historical slopes or direct calibration",
              1-(h@frozen-t).var()/var, 1-(file_y-t).var()/var)
        assert gain+1.e-10 >= net/float(W)
        if method == "centroid":
            quotes(t, h, s, predicted, net)

    # Full raw inspection, no compression. Same fit as fleet.py.
    design = np.column_stack([np.ones(len(raw)), raw])
    ols = design @ np.linalg.lstsq(design[:n], y[:n], rcond=None)[0]
    print("full raw historical regression after intercept update",
          1-(ols[n:]-t).var()/var)


def quotes(t, h, s, predicted, net):
    a = SLOPE**2/t.var()
    k = 3*a/16 + (9/2)*s*a**2*float(W)/4
    # Check the conservative bound independently with rational constants.
    exact_a = SLOPE**2/Q(177455853, 3168400)
    exact_k = 3*exact_a/16 + Q(9, 2)*Q(227968489, 23216007424)*exact_a**2*W/4
    assert exact_k < Q(3605, 1000) and abs(k-float(exact_k)) < 1e-11
    print("stratification constant", float(exact_k))
    gain = 1-(predicted-t).var()/t.var()
    for r in [4, 6, 8, 16, 32]:
        # For the actual monotone rule, exactly one stratum per question
        # contributes variance, depending on its fractional check mass.
        p = (2*(1-h)*r) % 1
        gain_quotes = gain-a/4*(p*(1-p)).sum(axis=1).mean()/r**2
        bound = net/float(W)-k/r**2
        assert gain_quotes >= bound
        print(r, "any service at .10, at observed net, actual", .10/float(W)-k/r**2,
              bound, gain_quotes)


def conceal(p, target):
    # Exploratory, uses fuel outcomes. Fix eigenvector orientation by correlation.
    x, y, _ = normalize(p, target)
    lead = x@np.linalg.eigh(x.T@x)[1][:, -1]
    if lead@y < 0:
        lead *= -1
    n = len(y)
    best = (1.,)
    for step in range(1001):
        direction = lead-step*y/1000
        ix = np.argsort(direction, kind="stable")
        k = np.arange(1, n)
        denominator = k*(n-k)
        gross = (x[ix].cumsum(axis=0)[:-1]**2).sum(1)/denominator
        fuel = y[ix].cumsum()[:-1]**2/denominator
        eligible = np.flatnonzero((gross >= .5) & (np.diff(direction[ix]) > 0))
        if len(eligible):
            idx = eligible[np.argmin(fuel[eligible])]
            if fuel[idx] < best[0]:
                best = fuel[idx], gross[idx], step, idx+1
    print("deliberate concealment, fuel, gross, coefficient/1000, size", best)
    assert best[0] < .167 and best[1] > .5
    return best


def main(archive=None):
    raw, p, target, n = load(archive)
    compare(raw, p[:, 1:4], target, n)
    conceal(p[n:, 1:4], target[n:])


if __name__ == "__main__":
    main(*sys.argv[1:])

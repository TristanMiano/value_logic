"""The value of completing an odd set of privately ambiguous pair comparisons."""
from fractions import Fraction as F
from itertools import product
from math import ceil, prod

import numpy as np
from scipy.stats import binom


def marginal_laws(edges, magnitudes):
    # Marginalize over unknown fixed sensor orientations. Each observation
    # is an independent comparison from a separately reset stationary episode.
    out = {}
    for sign in (-1, 1):
        for reports in product((-1, 1), repeat=len(edges)):
            p = F(0)
            for colors in product((-1, 1), repeat=3):
                p += prod((1 + y * c * colors[i] * colors[j] * sign**lag) / 2
                          for y, c, (i, j, lag) in zip(reports, magnitudes, edges)) / 8
            out[sign, reports] = p
    return out


def break_even(magnitudes, r, fee):
    def accuracy(ns, h):
        return 1 - 2 * binom.cdf(ns//2, ns, (1+h)/2)
    # Any better design must cost less than maximum perfect-information value.
    start = np.array([41,57,87][:len(magnitudes)])
    bonus = prod(accuracy(n,h)**2 for n,h in zip(start,magnitudes))
    bound = ceil(sum(start)/bonus)
    ns = np.arange(1,bound+1,2)
    ballots = [accuracy(ns,h)**2 for h in magnitudes]
    best, choice = float("inf"), None
    if len(magnitudes) == 1:
        per_use = r**2 * ballots[0] / 8
        i = np.argmin(ns*fee/per_use)
        return ns[i]*fee/per_use[i], [int(ns[i])]
    for i, ni in enumerate(ns):
        for j, nj in enumerate(ns):
            if ni+nj >= bound:
                break
            total = ni+nj+ns
            value = r**2 * ballots[0][i]*ballots[1][j]*ballots[2] / 8
            ratios = total*fee/value
            k = np.argmin(ratios)
            if ratios[k] < best:
                best, choice = ratios[k], [int(ni),int(nj),int(ns[k])]
    return best, choice


def main():
    r = F(7,10)
    hs = F(42,125), F(7,25), F(21,100)
    edges = [(0,1,1),(1,2,1),(0,2,1)]
    for mask in range(8):
        keep = [i for i in range(3) if mask>>i&1]
        laws = marginal_laws([edges[i] for i in keep], [hs[i] for i in keep])
        gain = F(0)
        for y in product((-1,1), repeat=len(keep)):
            a,b = laws[1,y],laws[-1,y]
            mean = (a-b)/(a+b)
            predicted = prod(y)*prod(hs) if mask==7 else 0
            assert mean == predicted
            gain += (a+b)/2 * r**2 * mean**2 / 8
        print("purchased edges",mask.bit_count(),"per-use gain",float(gain))
    for label,magnitudes in (("triangle",list(map(float,hs))),("direct",[float(r)])):
        threshold, choice=break_even(magnitudes,float(r),.01)
        print(label, "best ballot sizes",choice, "break-even uses",threshold,
              "first strictly profitable integer",int(threshold)+1)


if __name__ == "__main__":
    main()

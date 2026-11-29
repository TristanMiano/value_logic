"""Independent numerical checks of the all-tariff asymptotic archive rate."""

import json
from math import asin, log, pi, sqrt
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq, linprog
from scipy.special import entr


def entropy(p):
    return (entr(p)+entr(1-np.asarray(p)))/log(2)


def factor(t):
    return 1+2*np.sqrt(t*(1-t))


def threshold(e):
    return e/(e+(1-sqrt(e))**2)


def required_rate(e):
    if e==0:
        return 1.
    p = threshold(e)
    h = -log(1-p)+e*log((1-p)/p)+e*(pi-4*asin(sqrt(p)))
    return 1-h/log(2)


def profile(e):
    p = threshold(e)
    atom = 1-e*(1-2*p)/sqrt(p*(1-p))
    def density(x):
        return e/(2*(x*(1-x))**1.5)
    mass = atom+quad(density,p,.5)[0]
    info = 1-atom*entropy(p)-quad(lambda x: entropy(x)*density(x),p,.5)[0]
    assert abs(mass-1)<1e-9 and abs(info-required_rate(e))<1e-9
    for t in np.linspace(.002,.5,40):
        val = atom*min(p,t)+quad(lambda x: min(x,t)*density(x),p,.5,points=[t] if p<t<.5 else None)[0]
        assert abs(val-min(t,e*factor(t)))<1e-9
    return atom


def discretized(e,points):
    # Maximize retained conditional entropy. All prices are covered for this finite flag grid
    # because the worst effective prior is one of its crossover probabilities or 1/2.
    p = np.linspace(0,.5,points)
    G = np.minimum(p[:,None],p[None,:])/factor(p)[:,None]
    sol = linprog(-entropy(p),A_ub=G,b_ub=np.full(len(p),e),A_eq=[np.ones(len(p))],b_eq=[1.],
                  bounds=(0,None),method="highs")
    assert sol.success
    return 1+sol.fun


def main():
    es = (.005,.01,.025,.05,.075,.1,.125,.15,.2,.24)
    rows = []
    for e in es:
        p=threshold(e)
        exact=required_rate(e)
        finite=discretized(e,257)
        assert finite>=exact-1e-7 and finite-exact<.0002
        rows.append(dict(normalized_regret=e,cash_regret_max_rate=.225*e,rate_bits_per_file=exact,
                         grid257_rate=finite,minimum_crossover=p,atom=profile(e),
                         one_unflagged_crossover_rate=1-entropy(p),erasure_rate=1-4*e))
    prices = []
    for bits in (.25,.5,.75):
        e=brentq(lambda z: required_rate(z)-bits,1e-10,.25)
        prices.append(dict(bits_per_file=bits,minimum_normalized_regret=e,maximum_cash_regret=.225*e))
    Path("confidence_rate.json").write_text(json.dumps(dict(rows=rows,inverse=prices),indent=2)+"\n",
                                            encoding="utf-8",newline="\n")


if __name__ == "__main__":
    main()

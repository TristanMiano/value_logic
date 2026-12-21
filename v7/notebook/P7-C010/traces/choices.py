"""Numerical consequences of the exact equations in proof.md."""
import sys
import numpy as np
from pathlib import Path
from scipy.stats import binom
from academy import transition, H, Q, P, DOSES, table, HOME


def summary(n):
    grid, raw = transition(n,False)
    _, rev = transition(n,True)
    k = np.arange(n+1)
    prior = binom.pmf(k,n,P)
    exit_prob = prior[abs(grid)<H].sum()
    # Diagnostic estimate after an intervention from saturation at x>h.
    # Integrating over the tiny unsaturated tail gives the exact experiment below.
    u = np.clip(grid/H,-1.,1.)
    cross = []
    forecasts = []
    for r in DOSES:
        pulse = []
        for mat, choice in ((raw,u),(rev,u*abs(u))):
            p = (1+(1-r)*Q*choice)/2
            m = prior@binom.pmf(k,n,p[:,None])
            pulse.append(m[:,None]*mat)
            v = m.copy()
            for j in range(65):
                if j in (0,1,2,4,8,16,32,64):
                    c = np.cumsum(v)[:-1]
                    g = np.cumsum(v[::-1])[:-1]
                    # E |x-x'|/2 where the other founder favored B.
                    dist = (c*(1-g)+g*(1-c)).sum()/n
                    forecasts.append(dict(n=n, dose=r, review=int(mat is rev), step=j,
                                          strong=v[grid>H].sum(), opposite=v[grid<-H].sum(),
                                          renew=v[grid>.1].sum(), neutral=v[abs(grid)<.1].sum(),
                                          cost=v@(grid**2/4), disagreement=dist))
                v = v@mat
        clean = binom.pmf(k,n,(1+(1-r)*Q)/2)
        err = .5*np.minimum(*pulse).sum()
        err_sat = .5*clean@np.minimum(raw,rev).sum(1)
        ret = np.dot(clean, raw@grid-rev@grid)
        value = dict(n=n, dose=r, pexit=exit_prob, bayes=1-err, sat=1-err_sat,
                     shift=ret, randomized=H/4, cheapest=H*(1-r)**2/4)
        cross.append(value)
    return forecasts,cross


def run(out):
    f,g=[],[]
    for n in (64,128,256,512,1024):
        a,b=summary(n)
        f.extend(a)
        g.extend(b)
    table(out,'paths',f)
    table(out,'power',g)


if __name__=='__main__':
    run(Path(sys.argv[1]) if len(sys.argv)>1 else HOME)

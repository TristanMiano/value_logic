"""Unrestricted two-point moves on a posterior grid, including reversals.
A finite Bellman LP, independent of the equal-step forecasts."""
from pathlib import Path
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from measure import table


def choices(M):
    # Grid -1,...,1 with mesh 1/M. Every interior node must eventually
    # arrive at an endpoint. No need to include a costly self-loop.
    H=2*M+1
    a,b,c=np.array([(a,b,c) for b in range(1,H-1) for a in range(b)
                    for c in range(b+1,H)]).T
    prob=(c-b)/(c-a)
    steps=2*(b-a)*(c-b)/((c-a)*M)
    n=len(a)
    A=coo_matrix((np.r_[prob,-np.ones(n),1-prob],
                  (np.tile(np.arange(n),3),np.r_[a,b,c])),shape=(n,H))
    return A.tocsr(),steps


def verify(M,ratios):
    A,h=choices(M)
    # Expected earnings in units of the per-step price. Minimize the
    # sum of all starting values over super-solutions of the DP.
    for price in ratios:
        b=1.-price*h
        sol=linprog(np.ones(2*M+1),A_ub=A,b_ub=b,
            bounds=[(0.,0.)]+[(None,None)]*(2*M-1)+[(0.,0.)],
            method='highs')
        assert sol.success
        value=sol.x[M]
        equal=max(price*l-l*l for l in range(1,M+1) if M%l==0)
        top=price**2/4
        assert equal-1.e-6<=value<=top+1.e-6
        yield dict(grid=M,ratio=price,equal=equal,grid_gain=value,
               improvement=value-equal,bound=top,slack=top-value,
               residual=np.max(A@sol.x-b))


if __name__=='__main__':
    vals=(3.,4.,6.,10.,12.5,50/3)
    out=[row for m in (12,24,40) for row in verify(m,vals)]
    table(Path(sys.argv[1]),'path_lp',out)

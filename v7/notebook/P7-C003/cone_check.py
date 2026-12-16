"""Numerical comparison by continuous local search with no rays.
P7-C003 · Codex (GPT-6)."""
import numpy as np
from pathlib import Path
import sys
from scipy.optimize import least_squares
from cones import FOUNDER,WRONG,projection,weights
from measure import table


def payoff(x):
    a=x.reshape(2,2)
    m=np.vstack([a,-a.sum(0)])
    w=np.column_stack([m,-m.sum(1)])
    return np.r_[abs(w).sum(0),abs(w[:,[1,2,0]]-w[:,[2,0,1]]).sum(0)*.5,
                 np.max(w,axis=1).sum(),-np.min(w,axis=1).sum()]


def test(work):
    rng=np.random.default_rng(6887040)
    rows=[]
    for f in [.3,.9,.95]:
        sq=np.sqrt(weights(f))
        for i in range(12):
            p=rng.uniform(.05,.45)
            x=(1-p)*payoff(rng.normal(0.,.18,4))+p*FOUNDER
            if i<3:
                x=(1-p)*WRONG+p*FOUNDER
            global_x,e,gap,room=projection(x[None],f)
            search=[]
            for j in range(12):
                attempt=least_squares(lambda a:(payoff(a)-x)*sq,rng.normal(0.,.17,4),
                                 max_nfev=160,ftol=1.e-10,xtol=1.e-10,gtol=1.e-10)
                search.append(2.*attempt.cost)
            assert min(search)>e[0]-1.e-9
            rows.append(dict(binary=f,example=i,global_loss=e[0],local=min(search),
                      within=(np.abs(np.array(search)-e[0])<1.e-7).sum(),gap=min(search)-e[0]))
        print(f,flush=True)
    table(work,'cone_check',rows)


if __name__=='__main__':
    test(Path(sys.argv[1]))

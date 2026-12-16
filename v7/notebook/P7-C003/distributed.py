"""Separate angular and radial instability in permutation dynamics.
Follow-up after the single-resident perturbation. Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from measure import table
from ring import A,C,H,chain,outcomes


@njit
def local(a,order):
    beta=2*(a-1)/a
    u=np.array([1.,.4,-.9])
    rate=0.
    for seq in order:
        for i in seq:
            u[i]=u[(i+1)%3]-beta*u[(i+2)%3]
        scale=np.sqrt(np.sum(u*u))
        rate+=np.log(scale)
        u/=scale
    return rate/len(order)


def run(work):
    rows=[]
    rng=np.random.default_rng(4210957)
    order=rng.random((256,H,3)).argsort(axis=-1)
    m=rng.random((120000,3)).argsort(axis=-1)
    err=rng.standard_normal((256,3,2))
    for a in A:
        z=np.array([[np.sqrt((a-1)*C/a),0.]]*3)
        radial=local(a,m)
        angular=4./3.*np.log(a*(a-1))
        for label,p in [('joint',[1.,1.]),('axis',[1.,0.]),('angle',[0.,1.])]:
            path=np.stack([chain(z+.001*e*p,a,u,1.) for e,u in zip(err,order)])
            out=outcomes(path,a)
            rows.append(dict(a=a,way=label,radial=radial,angular=angular,**out))
    table(work,'distributed',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

"""P7-C009. Post-test joint fit of the press and successor to received outcomes."""
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from common import table, check_finite
from overlap import SETTINGS, LESSONS, NAMES, quote

U,V=5/16,10/16
NORM=1+U+V


def radius(q):
    # Last axes index desk, then uncovered, covered, new.
    m,M=q.min(-2),q.max(-2)
    upper,lower=M[...,:],m[...,:]
    span=.5*np.max(upper-lower,axis=-1)
    minimal=M[...,2]-V*m[...,1]+U*M[...,0]
    maximal=m[...,2]-V*M[...,1]+U*m[...,0]
    return np.maximum(span,np.maximum(minimal,-maximal)/NORM)


def verify(q,status):
    # Unrestricted three parameters: bids on the two anchors and recommendation.
    # Recreate all nine offers and solve the independent minimax problem.
    a=np.array([[1.,0.,0.],[0.,1.,0.],[-U,V,0.]])
    mat=np.vstack([a,a+[0.,0.,1.],a-[0.,0.,1.]])
    right=np.r_[q[0],q[1]+status,q[1]-status]
    opt=linprog([0.,0.,0.,1.],np.c_[np.vstack((mat,-mat)),-np.ones(18)],
                np.r_[right,-right],bounds=(None,None))
    assert opt.success
    np.testing.assert_allclose(radius(q),opt.fun,atol=1e-7,rtol=1e-7)


def data(out,k):
    with np.load(out/'scratch'/f'over{k}.npz') as f:
        w,h=f['w'],f['h']
    z,old=quote(h,w)
    initial=.8*old[...,:2,:2]
    status=old[...,1,2]
    # Average of the two opposite successions cancels status.
    new=np.stack([z[...,0,:2],z[...,1:,:2].mean(-2)],-1)
    rep=2*status[...,None]
    np.testing.assert_allclose(z[...,1,:2]-z[...,2,:2],np.repeat(rep,2,-1),atol=1.e-11,rtol=0.)
    carry=np.broadcast_to(initial[...,None,:,:],new.shape+(2,))
    q=np.concatenate([carry,new[...,None]],-1)
    if k<443004:
        for j in range(3):
            for g in range(2):
                verify(q[0,j,0,0,g],status[0,j,0,0])
    fit=radius(q)
    single=radius(q[...,:1,:])
    appointment=radius(q[...,1:,:])
    same=np.max(abs(q[...,1,:]-q[...,0,:]),-1)/2
    known=abs(q[...,2]-V*q[...,1]+U*q[...,0])/NORM
    np.testing.assert_allclose(known[...,0],single,atol=1e-11)
    np.testing.assert_allclose(known[...,1],appointment,atol=1e-11)
    # With correct joint representation the only obstacle is agreement.
    np.testing.assert_allclose(fit[...,0],same[...,0],atol=1.e-11)
    checks=dict(common=fit,personal=single,appointment=appointment,split=same,
                across=np.maximum(single,appointment),
                tight=fit<=.02,loose=fit<=.05,wider=fit<=.07)
    return {k:v.mean(axis=3) for k,v in checks.items()}


def run(out):
    a=[data(out,k) for k in range(443000,443256)]
    d={k:np.stack([z[k] for z in a]) for k in a[0]}
    check_finite(*d.values())
    rows=[]
    for i,j,t,g in np.ndindex(3,3,3,2):
        rows.append(dict(history=SETTINGS[i][0],lesson=LESSONS[j],teacher=NAMES[t],
                         feature=('joint','product')[g],**{k:v[:,i,j,t,g].mean() for k,v in d.items()}))
    table(out,'fit_prices',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

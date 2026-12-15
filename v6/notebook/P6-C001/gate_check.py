"""Verification independent of the neural optimization and evaluation summaries."""
from gate import rng,Job,experience,MIX,matrix,MIRROR
from gate_cases import offer,controls
from gate_pilot import blind
import numpy as np
import csv
from pathlib import Path


def close(a,b,tol=3.e-11):
    assert np.max(abs(a-b))<tol


def cases(s):
    t=rng(s,210).uniform(0,2*np.pi,(3,2048,1))
    dollars=.9**3/(4*np.sqrt(6))*np.sin(t.sum(0)[:,0])
    m=matrix(s)
    a=Job(s,"count")
    x,y,z,y0=blind(a,n=len(dollars),source=210)
    close(y0,dollars)
    first=(x@m)*(y@m)
    # A 90-degree turn of the first two jobs preserves their joint
    # unconditional price but reverses every decision.
    rot=np.array([[0.,1.],[-1.,0.]])
    spin=MIX.T@rot@MIX
    spun=(x@m@spin)*(y@m@spin)
    close(spun.mean(1),first.mean(1))
    close((spun*(z@m)).mean(1),-dollars)
    for k in ("count","streak","tied"):
        left=Job(s,k)
        right=Job(s,k,True)
        *l,price=experience(left,128*96,0)
        *r,other=experience(right,128*96,0)
        for u,v in zip(l,r):
            close(u-v,0.)
        # Reconstruct the reflected-world labels without sharing
        # the special tied-case implementation in the sampler.
        x0,y1,j=r
        o=m@MIRROR
        mask=np.arange(len(x0))>=len(x0)//2
        risk=x0@o
        risk[mask]*=y1[mask]@o
        recompute=(risk*left.factors[j[:,0]]).sum(1)
        close(recompute,other[:,0])
        if k=="tied":
            assert np.array_equal(price,other)
            close((spun-first)@left.factors.T,0.)
        else:
            assert np.mean(abs(price-other))>.01
            close(controls(right,x,y,z),-dollars)
    p,q,d,e,f,g,dp=offer(a,768)
    for delta in [d,e]:
        assert np.max(np.linalg.norm(p+delta/q,axis=1))<1.
        close((q*(p+delta/q)-q*p).mean(1),0.)
    changed=(abs(d@a.factors.T)>1.e-10)
    assert (changed.sum(1)==1).all() and not changed[:,0].any()
    close((f*d).mean(1),dp)
    close((f*e).mean(1),0.)
    close((g*d).mean(1),0.)
    return abs(dollars).mean()


if __name__=="__main__":
    margin={i:cases(i) for i in range(87001,87025)}
    print("all paired teachers, cyclic contrasts, physical edits and matching costs verified")
    with Path(__file__).with_name("gate.csv").open() as f:
        out=list(csv.DictReader(f))
    assert len(out)==336
    for row in out:
        close(margin[int(row["seed"])],float(row["margin"]))
        for arm in ("used","card","only","true","direct"):
            close(float(row["margin"])*float(row[arm+"loss"]),float(row[arm+"cash"]))
    print("all output denominators and stake conversions verified")

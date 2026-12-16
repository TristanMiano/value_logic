"""Best fixed, common and self-selected questions under known and fitted values.

For a market of mixed goals, all utilities are quadratic in the midday weight.
For general readers use 1D interval minimization and constraint generation.
For optimal readers also solve the signed linear game and compare results.
"""
import sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from audience import at, branch, unit, curve, common_scores
from bulletin import LEVEL
from sectors import data
from school import save


def minimum(q):
    # Global minimum and a witnessing role for one or many quadratics.
    q=np.atleast_2d(q)
    vertex=-.5*q[:,1]/np.where(q[:,2]!=0,q[:,2],1.)
    vertex=vertex.clip(0.,1.)
    t=np.stack([np.zeros_like(vertex),vertex,np.ones_like(vertex)],axis=1)
    y=q[:,:1]+t*(q[:,1:2]+t*q[:,2:])
    i=np.arange(len(y))
    j=y.argmin(1)
    return y[i,j],t[i,j]


def worst(q):
    return tuple(float(u[0]) for u in minimum(q))


def choose(q):
    """Least attained value of pointwise best, over all roots and vertices."""
    m=len(q)
    i,j=np.triu_indices(m,1)
    c,b,a=(q[i]-q[j]).T
    d=b*b-4*a*c
    quadratic=(a!=0)&(d>=0)
    linear=(a==0)&(b!=0)
    # Stable quadratic roots, retain repeated roots.
    k=-.5*(b+np.copysign(np.sqrt(np.maximum(d,0)),b))
    t=np.unique(np.r_[0.,1.,minimum(q)[1],-c[linear]/b[linear],
                         k[quadratic]/a[quadratic],
                         c[quadratic&(k!=0)]/k[quadratic&(k!=0)]])
    t=t[(t>=0)&(t<=1)]
    high=at(q,t).max(0)
    return high.min(),t[high.argmin()]


def maximize(game):
    """Rows = reports, columns = constraints. Return a maximin distribution."""
    m,n=game.shape
    opt=linprog(np.r_[np.zeros(m),-1.],np.c_[-game.T,np.ones(n)],np.zeros(n),
                np.r_[np.ones(m),0.][None,:],np.ones(1),
                bounds=[(0,None)]*m+[(None,None)],
                method="highs",options={"primal_feasibility_tolerance":1.e-10,
                                        "dual_feasibility_tolerance":1.e-10})
    if not opt.success:
        raise ValueError(opt.message)
    return opt.x[:-1],opt.x[-1]


def rotation(q):
    """Bracket the continuum value by a feasible mixture and finite LP relaxation."""
    t=np.linspace(0.,1.,41)
    for _ in range(120):
        p,upper=maximize(at(q,t))
        lower,arg=worst(p@q)
        assert upper>=lower-5.e-9
        if upper-lower<=6.e-10:
            return p,lower,arg
        t=np.r_[t,arg]
    raise ArithmeticError("constraint generation failed")


def signed(y,bits,scale):
    m=bits-bits.mean(0)
    sigma=(m*m).mean(0)**.5
    standardized=m/np.where(sigma>0,sigma,1.)
    c=standardized.T@(y-y.mean(0))/len(y)/np.sqrt(2*scale)
    p,q=maximize(np.r_[c,-c])
    # Sum masses over both column signs. The value comparison is on squares.
    bet=p[:len(c)]+p[len(c):]
    lo=c[:,1]
    jump=c[:,0]-lo
    curves=np.stack([lo*lo,2*lo*jump,jump*jump],axis=1)
    return curves,bet,q*q


def palette(s):
    names=[]
    rows=[]
    bit=[]
    for name in s.names:
        if name=="public_joint":
            continue
        for i,u in enumerate(LEVEL):
            m=branch(s,name,idx=i)
            names.append(f"{name}@{u:g}")
            rows.append(curve(m["y"],m["ref"],m["act"])/unit(m))
            bit.append(m["answer"])
    names.append("none")
    rows.append(np.zeros_like(rows[0]))
    bit.append(np.zeros_like(bit[0]))
    return names,np.stack(rows),np.stack(bit,axis=1),unit(m)


def show(names,law):
    return "|".join(names[i]+" "+format(p,".5g") for i,p in enumerate(law) if p>1.e-7)


def compare(tag,names,train,test,x=None,y=None):
    ideal=x is not None
    p,u,s=rotation(train)
    r,v,t=rotation(test)
    lo,h=choose(test)
    assert v<=lo+2.e-7
    if ideal:
        assert abs(x[1]-u)<5.e-8 and abs(y[1]-v)<5.e-8
        assert abs(lo-v)<5.e-8
        p,r=x[0],y[0]
        assert abs(worst(p@train)[0]-u)<5.e-8
        assert abs(worst(r@test)[0]-v)<5.e-8
    fixed=minimum(test)[0]
    xfixed=minimum(train)[0]
    value,goal=worst(p@test)
    assert value<=v+2.e-7
    return dict(site=tag,reader="ideal" if ideal else "fitted",
        estimated_min=u,actual_min=value,least_role=goal,relearned_min=v,
        envelope=lo,envelope_role=h,best_fixed=fixed.max(),
        trained_fixed=fixed[xfixed.argmax()],uniform=worst(test[:-1].mean(0))[0],
        positive_curvature=int(sum(test[:-1,2]>0)),
        selected=show(names,p),relearned=show(names,r))


def study(tag,s):
    names,rows,bit,scale=palette(s)
    train=s.b-s.a
    q1,x,r=signed(s.y[s.a:s.b],bit[:train],scale)
    q2,y,t=signed(s.y[s.b:],bit[train:],scale)
    yield compare(tag,names,q1,q2,(x,r),(y,t))
    yield compare(tag,names,rows[:,:train].mean(1),rows[:,train:].mean(1))


def examples():
    convex=np.array([[0.,0.,1.],[1.,-2.,1.]])
    forced=np.array([[0.,2.,-1.],[1.,0.,-1.]])
    for m,x,y in ((convex,.25,.25),(forced,.5,.75)):
        assert abs(rotation(m)[1]-x)<1.e-9 and abs(choose(m)[0]-y)<1.e-9


if __name__=="__main__":
    tmp,out=map(Path,sys.argv[1:])
    examples()
    rows=[r for key,df in data(tmp).items() for r in study(key,common_scores(df))]
    save(out/"rotation.csv",rows)

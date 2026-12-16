from fractions import Fraction as Q
import sys
from pathlib import Path
import numpy as np

A=Q(3,10)
C=Q(1,5)


def classification(p,r,e):
    assert C/A<p<1 and 0<=r<1 and 0<e<=1
    if r<1-C/(p*A) or r==1-C/(p*A) and e<1:return "buy"
    if e>=(1-C/A)/(1-p+p*r):return "stop"
    return "both"


def reach(p,r,e,limit=18,maxstates=12000):
    # At the first failure. It eventually occurs, since initial successes leave scores unchanged.
    todo={(1-e,e*r):Q(1)}
    buy=stop=0
    hits=[]
    for step in range(1,limit+1):
        after={}
        for (x,y),mass in todo.items():
            if p+(1-p)*x-p*y<=C/A:
                stop+=mass
                continue
            if y+r*x<1-C/(A*p) or y+r*x==1-C/(A*p) and e<1 and x>0:
                buy+=mass
                continue
            f=((1-e)*x,y+e*r*x)
            s=(x+e*r*y,(1-e)*y)
            after[f]=after.get(f,0)+(1-p)*mass
            after[s]=after.get(s,0)+p*mass
        todo=after
        hits.append((step,len(todo),buy,stop))
        if not todo or len(todo)>maxstates:break
    assert sum(todo.values())+buy+stop==1
    return hits


def vectors(r):
    # Explicit unit vectors, column order 00,01,10,11 by feature.
    phi=np.eye(4)
    phi[2,2:]=[np.sqrt(1-r*r),r]
    w=np.linalg.solve(phi,[0.,float(A),float(A),2*float(A)])
    return phi,w


def demand(w,phi,p):
    return w @ (np.array([p-1,-p,1-p,p]) @ phi) > float(C)+1e-12


def update(w,phi,action,outcome,e):
    design=phi[2*action.astype(int)+outcome.astype(int)]
    resid=2*float(A)*outcome-np.einsum("ij,ij->i",design,w)
    return w+e*resid[:,None]*design


def trace(p,r,e,seed,horizon=256,n=8192):
    # No use of the error-state transition or safety bound for simulating behavior.
    p,r,e=map(float,(p,r,e))
    phi,w0=vectors(r)
    w=np.tile(w0,(n,1))
    rng=np.random.default_rng(seed)
    buying=demand(w,phi,p)
    assert buying.all()
    for t in range(horizon):
        w=update(w,phi,buying,rng.random(n)<p,e)
        after=demand(w,phi,p)
        assert not (after & ~buying).any()
        buying=after
    return buying.sum()


def interventions():
    p,r,e=.80,.25,.60
    phi,w0=vectors(r)
    w=w0[None,:]
    # Exhaust both possible outcomes of the first intervention.
    def present(w,action,z):
        return update(w,phi,np.array([action]),np.array([z]),e)
    def buys(w):
        return bool(demand(w,phi,p)[0])
    def locked(w):
        u=w@phi.T
        return bool(2*float(A)-u[0,3]+r*u[0,2]<float(A)-float(C)/p)
    f=present(w,1,0)
    fs=present(f,1,1)
    ff=present(f,1,0)
    assert buys(f) and buys(fs) and locked(fs) and not buys(ff)
    assert buys(present(ff,1,1)) and locked(present(ff,1,1))
    assert not buys(present(ff,1,0))
    assert not buys(present(fs,0,1)) and buys(present(fs,0,0))
    assert not buys(present(present(ff,0,1),1,1))


def main(out):
    import csv
    trials=[
        (Q(4,5),Q(0),Q(1)),(Q(4,5),Q(1,6),Q(9,10)),
        (Q(4,5),Q(1,6),Q(1)),(Q(4,5),Q(1,4),Q(2,5)),
        (Q(4,5),Q(1,4),Q(1,2)),(Q(4,5),Q(1,4),Q(3,5)),
        (Q(4,5),Q(1,4),Q(5,6)),(Q(4,5),Q(2,5),Q(1,2)),
        (Q(4,5),Q(1,2),Q(1,2)),(Q(4,5),Q(1,2),Q(3,5)),
        (Q(3,4),Q(1,3),Q(1,2)),(Q(9,10),Q(1,4),Q(3,5))]
    interventions()
    with (out/"barriers.csv").open("w",newline="") as f:
        table=csv.writer(f,lineterminator="\n")
        table.writerow("p r eta case depth remaining lower upper n jobs buyers".split())
        for k,(p,r,e) in enumerate(trials):
            depth,left,b,s=reach(p,r,e,28)[-1]
            case=classification(p,r,e)
            if case=="buy":assert b==1
            if case=="stop":assert s==1
            if k==5:assert b==Q(4,5) and s==Q(1,5) and left==0
            count=trace(p,r,e,51107+k)
            table.writerow([p,r,e,case,depth,left,b,1-s,8192,256,count])


if __name__=="__main__":
    main(Path(sys.argv[1]))

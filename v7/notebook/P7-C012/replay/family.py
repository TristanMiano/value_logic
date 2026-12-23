"""Independent lineage calculations. See family.md for the exploratory limit.
No study imports. One thread. Codex (GPT-6) · P7-C012.
"""
import csv
from functools import cache
from pathlib import Path
from math import comb
import os
for var in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[var]="1"
import numpy as np

ROOT=Path(__file__).resolve().parents[1]/"lineage"/"tables"
ARMS={"four":(4,None),"twelve":(12,None),"four_rare":(4,12),
      "twelve_usual":(12,4),"even":(4,+.99),"odd":(4,-.99)}


def frequency(n,p,change):
    k=np.arange(n+1)
    coef=np.array([comb(n,i) for i in k])
    if change is None:
        mass=coef*(p**k)*((1-p)**(n-k))
    elif abs(change)<1:
        mass=frequency(n,p,None)+change*coef*((1-p)**n)*(-1)**k
    else:
        # Independently solve the moment problem on the four-point support.
        mu=int(n*p)
        h={4:1,12:2}[n]
        z=(1-p)**change
        mass=np.zeros(n+1)
        mass[0]=z
        j=np.array([mu-h,mu,mu+h])
        mass[j]=np.linalg.solve(np.stack([j**d for d in range(3)]),
                                [1-z,mu,mu*mu+n*p*(1-p)])
        # A zero mass at (n,p,k)=(12,.5,4) can be a few ulps negative.
        mass[np.abs(mass)<1e-14]=0.
    assert np.all(mass>=0)
    np.testing.assert_allclose([sum(mass),mass@k,mass@(k*k)],[1,n*p,n*p*(1-p)+(n*p)**2])
    return mass


def rewards(n,change):
    """Net receipts from uniform fees, integrated by hypergeometric counts."""
    m,g,a,v=np.indices((n+1,5,2,2))
    gain=-.06*m
    for p in (.50,.75):
        freq=frequency(n,p,change)
        for watched in range(n+1):
            price=np.where(a[watched],4*p,g[watched])*(1-watched/n)
            for total,prob in enumerate(freq):
                for seen in range(max(0,total-n+watched),min(watched,total)+1):
                    frac=comb(watched,seen)*comb(n-watched,total-seen)/comb(n,total)
                    bid=4*seen/n+price
                    if total==0:
                        bid=bid*(1-v[watched])
                    gain[watched]+=.5*prob*frac*(bid/4)*(4*total/n-bid/2)
    new=(a==1)&(v==0)&(4*m<3*n)
    return gain,new


@cache
def weights(n,change):
    gain,new=rewards(n,change)
    lift=np.exp(6*gain.ravel())
    settlement=np.exp(1.5*np.array([0.,-1.,1.,0.]))
    return np.outer(lift,settlement).ravel(),np.repeat(new.ravel(),4)


def replay(keys,n,change):
    """Verify 48-generation fractions via bit genomes and batched binary search."""
    w,acquired=weights(n,change)
    gene=np.zeros((len(keys),64),int)
    count=np.zeros(len(keys),int)
    row=np.arange(len(keys))[:,None]
    coin=np.array([np.random.Generator(np.random.PCG64DXSM(int(k))).random((256,7,64))
                   for k in keys])
    for year in range(256):
        pref=w[gene].cumsum(-1)
        x=coin[:,year]
        where=x[:,0]*pref[:,63:]
        pos=np.zeros_like(gene)
        for stride in (32,16,8,4,2,1):
            pos+=stride*(pref[row,pos+stride-1]<=where)
        old=gene[row,pos]
        def walk(z,f,h,cap):
            return np.clip(z+np.select([f<h,f>1-h],[1,-1]),0,cap)
        m=walk(old//80,x[:,1],.05,n)
        g=walk((old//16)%5,x[:,2],.025,4)
        flip=(x[:,3]<.025)*8+(x[:,4]<.01)*4+(x[:,5]<.01)*2+(x[:,6]<.01)
        gene=80*m+16*g+((old%16)^flip)
        if year>=208:
            count+=(acquired[gene]&((gene%4)==2)).sum(1)
    return count


def verify():
    with (ROOT/"units.csv").open(encoding="utf8") as file:
        rows=list(csv.DictReader(file))
    keys=np.array([int(x["key"]) for x in rows])
    # Recompute every paired unit. Exact count, no tolerance.
    runs={name:np.concatenate([replay(k,*arm) for k in np.array_split(keys,24)])
          for name,arm in ARMS.items()}
    a,b,c,d,e,f=runs.values()
    for k,val in (("ordinary breadth",b-a),("swapped reversal",c-d),
                  ("match rare",b-c),("match usual",a-d),("proper subsets",f-e),
                  ("paid and discriminating",b)):
        np.testing.assert_array_equal([int(x[k]) for x in rows],12*val)
    print("Matched six paired count fields on all 768 histories.")


def kernel(d,rate):
    # Equal probabilities for an up or down attempt, reflecting at the endpoints.
    adj=np.eye(d,k=1)+np.eye(d,k=-1)
    flow=adj*rate
    return flow+np.diag(1-flow.sum(axis=1))


def background(n):
    return np.kron(np.kron(kernel(n+1,.05),kernel(5,.025)),kernel(2,.025))


def growth(n,change):
    """Per-family reproduction with the other mutation rates unchanged."""
    gain,acquired=rewards(n,change)
    W=np.exp(6*gain.reshape(-1,2))
    transition=background(n)
    matrices,roots=[],[]
    for v in (0,1):
        w=W[:,v]
        matrices.append(transition.T*w)
        symmetric=transition*np.sqrt(np.outer(w,w))
        L,U=np.linalg.eigh(symmetric)
        roots.append(L[-1])
        if v==1:
            y=U[:,-1]/np.sqrt(w)
            y/=y.sum()
    A,B=matrices
    r0,r1=roots
    assert r1>r0>0
    slope=np.linalg.solve(r1*np.eye(len(A))-A,B@y)@acquired[...,0].ravel()
    return 1-r0/r1,np.log(2)/np.log(r1/r0),slope


def equilibrium(n,change,mu):
    # Independent start, separable reproduction and mutation imply exact
    # factorization of the two salvage bits from the remaining four coordinates.
    gain,acquired=rewards(n,change)
    W=np.exp(6*gain.ravel())
    M=np.kron(background(n),kernel(2,mu))
    # The unnormalized update M.T diag(W) is similar to a symmetric matrix.
    square=M*np.sqrt(np.outer(W,W))
    if mu>0:
        _,V=np.linalg.eigh(square)
        steady=V[:,-1]/np.sqrt(W)
    else:
        _,V=np.linalg.eigh(square[::2,::2])
        steady=np.zeros_like(W)
        steady[::2]=V[:,-1]/np.sqrt(W[::2])
    steady/=steady.sum()
    A=M.T*W
    def update(y):
        v=A@y
        return v/v.sum()
    assert np.min(steady)>-1.e-12
    np.testing.assert_allclose(update(steady),steady,atol=1.e-13,rtol=0)
    present=np.zeros_like(W)
    present[0]=1
    window=[]
    for t in range(256):
        present=update(present)
        if t>=208:
            window.append(present@acquired.ravel())
    return np.mean(window),steady@acquired.ravel(),present[1::2].sum(),steady[1::2].sum()


def explore():
    print("Deterministic population. New in late window and limit, veto at 256 and limit.")
    for name,(n,change) in ARMS.items():
        for mu in ([.01,.001,.00001,0.] if change is None else [.01]):
            print(name,mu,*(round(v,9) for v in equilibrium(n,change,mu)))
        rate,years,slope=growth(n,change)
        print("  retention threshold, doubling time, limiting frequency ratio",rate,years,slope)
        close=equilibrium(n,change,1.e-9)[1]
        np.testing.assert_allclose(close/1.e-9,slope,rtol=5.e-5)


if __name__=="__main__":
    import sys
    if "--verify" in sys.argv:
        verify()
    explore()

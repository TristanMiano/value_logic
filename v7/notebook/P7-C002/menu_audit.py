"""Independent finite checks. The LP has no symmetry or monotonicity restrictions."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from subscriptions import VALUES, edges, measure, price, protocol
from school import save

STATES=np.array(list(product((-1.,1.),repeat=2)))


def correlations(levels):
    """All state-dependent yes probabilities on a regularly spaced grid."""
    rules=np.array(list(product(np.linspace(0.,1.,levels),repeat=4)))
    p=rules.mean(1)
    scale=(p*(1-p))**.5
    scale[scale==0]=1.
    return rules@STATES*.25/scale[:,None]


def raw_payoffs(s,b,rules):
    """Recover by posterior mean decision, without the virtual-value formula.

    Since the report is binary, for centered state payoffs the means on
    its two answers are p_joint/p and -p_joint/(1-p). Return the second moment.
    """
    value=s[:,None]*STATES[None,:,0]+b*STATES[None,:,1]
    weights=rules.T*.25
    a=weights.sum(0)
    total=np.zeros((len(s),len(a)))
    for mass,answer in ((a,weights),(1-a,.25-weights)):
        valid=(mass>1e-14)
        total[:,valid]+=((value@answer[:,valid])**2/mass[None,valid])
    return total


def option_grid(b,levels,n):
    s=(2*np.arange(n)+1)/n-1
    rules=np.array(list(product(np.linspace(0.,1.,levels),repeat=4)))
    cash=raw_payoffs(s,b,rules)
    return s,np.unique(cash.round(12),axis=1)


def discrete(b,n,levels):
    """IR, IC and probability constraints for n finite buyer types."""
    s,g=option_grid(b,levels,n)
    k=g.shape[1]
    # Allocation and price per declared type, arbitrary lotteries over channels.
    length=n*(k+1)
    row,col,data=[],[],[]
    eq_i=[]
    eq_j=[]
    offset=np.arange(k)
    for i in range(n):
        eq_i.extend([i]*k)
        eq_j.extend((i*(k+1)+offset).tolist())
        for j in range(n):
            # Use the diagonal for individual rationality.
            r=i*n+j
            rep=[(i,-1.)] if i==j else [(i,-1.),(j,1.)]
            for action,sign in rep:
                row.extend([r]*(k+1))
                col.extend((action*(k+1)+np.arange(k+1)).tolist())
                data.extend((sign*g[i]).tolist()+[-sign])
    aub=coo_matrix((data,(row,col)),shape=(n*n,length)).tocsr()
    aeq=coo_matrix((np.ones(n*k),(eq_i,eq_j)),shape=(n,length)).tocsr()
    cost=np.zeros(length)
    cost[k::k+1]=-1./n
    opt=linprog(cost,A_ub=aub,b_ub=np.zeros(n*n),A_eq=aeq,b_eq=np.ones(n),
        method="highs",bounds=([(0.,None)]*k+[(None,None)])*n)
    assert opt.success, opt.message
    assert abs(np.sum(opt.x*cost)-opt.fun)<1.e-7
    assert (aub@opt.x).max()<1.e-6
    return -opt.fun,k


def virtual_grid():
    x,z=correlations(11).T
    assert max(x*x+2*abs(x*z))<1+1.e-12
    assert max(z*z+2*abs(x*z))<1+1.e-12
    counts=0
    for b in VALUES:
        path=edges(b)
        for r in np.linspace(.5,1.,351):
            a,c=protocol(r,b,path)
            score=(r*a+b*c)**2-2*(1-r)*a*(r*a+b*c)
            actual=(r*x+b*z)**2-2*(1-r)*x*(r*x+b*z)
            assert actual.max()<=score+1.e-9
            counts+=len(x)
    print(counts,"virtual comparisons on upper half")


def deviations():
    counts=0
    for b in VALUES:
        for public in (False,True):
            path=edges(b,public)
            u,v,w=path
            r=np.unique(np.r_[np.linspace(0.,1.,301),np.linspace(u,v,61),w])
            h=np.r_[-r[1:][::-1],r]
            x,z=np.array([protocol(abs(t),b,path) for t in h]).T
            x=np.sign(h)*x
            fees=np.array([price(abs(t),b,path) for t in h])
            val=(h[:,None]*x[None,:]+b*z[None,:])**2
            surplus=val-fees[None,:]
            assert fees.min()>-1.e-8
            assert surplus.diagonal().min()>-1.e-8
            assert (surplus.max(1)-surplus.diagonal()).max()<1.e-8
            counts+=len(h)**2
    print(counts,"choice comparisons including assignment")


def finite_lp():
    for b in (.1,.2,.5,1.):
        for levels in (2,3):
            target=measure(b,edges(b,levels==2),"pay")
            for n in (9,21,41,81):
                x,k=discrete(b,n,levels)
                yield dict(b=b,types=n,probability_levels=levels,options=k,revenue=x,
                           continuum=target,difference=x-target)


if __name__=="__main__":
    virtual_grid()
    deviations()
    save(Path(sys.argv[1])/"menu_lp.csv",finite_lp())

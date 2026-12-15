"""Check the dimension, price and fixed-menu comparisons in Results 123–125.

Run from this folder with Python, NumPy and SciPy. Deterministic seed.
All payoff columns include the buyer's case weights. Pure buyer actions are
stored as rows O of shape (actions, cases). No direct access to L in test_H.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.linalg import null_space
from coverage_check import model, menu, envelope


def opt(c,A,b,Aeq,y,bounds=(0,None)):
    r=linprog(c,A_ub=A,b_ub=b,A_eq=Aeq,b_eq=y,bounds=bounds,
              method='highs',options={'primal_feasibility_tolerance':1.e-9,
                                      'dual_feasibility_tolerance':1.e-9})
    assert r.success,r.message
    return r


def game(O,L,eps):
    """Adversarial P in column-major order plus best payoffs by message."""
    n,k=L.shape
    m=len(O)
    A=np.vstack([np.c_[np.kron(np.eye(k),O),
                       -np.repeat(np.eye(k),m,axis=0)],np.r_[L.T.ravel(),np.zeros(k)]])
    Aeq=np.c_[np.tile(np.eye(n),k),np.zeros((n,k))]
    sol=opt(np.r_[np.zeros(n*k),np.ones(k)],A,np.r_[np.zeros(m*k),eps],
            Aeq,np.ones(n),[(0.,1.)]*(k*n)+[(None,None)]*k)
    mix=-sol.ineqlin.marginals[:-1].reshape(k,m)
    assert abs(mix.sum(axis=1)-1).max()<1.e-8
    return sol.fun,sol.x[:k*n].reshape(k,n).T,(mix@O).T


def test_H(O,D,W):
    n,k=D.shape
    A=np.kron(np.eye(k),O)-np.repeat(np.kron(np.eye(k),np.ones((1,n))),len(O),axis=0)*D.T.ravel()
    Aeq=np.vstack([np.tile(np.eye(n),k),D.T.ravel()])
    b=np.zeros(len(A))
    vals=[]
    for cost in np.eye(k*n):
        vals.append(opt(cost,A,b,Aeq,np.r_[np.ones(n),W]).fun)
    return np.array(vals).reshape(k,n).T


def witness(n,extra,rng):
    # Pure case labels, optionally one extra action which does well near the prior.
    L=1.-np.eye(n)
    P=.92*np.eye(n)+.08/n
    if extra:
        L=np.c_[L,np.full(n,.54*(1-1/n))]
        x=np.linspace(.33,.49,n)
        rng.shuffle(x)
        P=np.c_[P*(1-x)[:,None],x]
    else:
        # Tilt a cost slightly to break the prior tie.
        L[:,0]*=.94
    aug=np.vstack([P,(P*L).sum(0)])
    assert np.linalg.matrix_rank(aug)==L.shape[1]
    assert np.all(P>0) and np.allclose(P.sum(1),1.)
    profit=-P.T@L
    assert np.all(np.diag(profit)[:,None]>profit-np.eye(len(profit)))
    return L,P


def design(L,P,nu,z):
    n,k=L.shape
    eps=np.sum(L*P)
    M=L.sum(0).min()
    a0=L.sum(0).argmin()
    ceiling=(nu/L.max(1)).min()
    factor=z*ceiling
    c=factor*L[:,a0]
    direction=P[:,a0]-P[:,a0].mean()
    direction-=.3*(direction@P[:,a0])/P[:,a0].sum()
    # Keep outside option optimal at the prior and slack in all payoff widths.
    for size in 2.**(-np.arange(32)):
        D=c[:,None]-factor*L+size*direction[:,None]
        if ((D*P).sum(0)>0).all() and (np.ptp(np.c_[D,np.zeros(n)],axis=1)<nu).all():
            break
    assert D.sum(0).max()<0
    W=(P*D).sum()
    rows=[np.zeros(n),*D.T]
    base=np.array(rows)
    for a in range(k):
        for v in null_space(P[:,a][None,:]).T:
            for scale in 2.**(-np.arange(32)):
                pair=np.array([D[:,a]+s*scale*v for s in (-1,1)])
                candidate=np.vstack([rows,pair])
                wins=pair@P
                wins[:,a]-=1
                if (np.ptp(candidate,axis=0)<nu).all() and (wins<(P*D).sum(0)).all() and pair.sum(1).max()<0:
                    rows.extend(pair)
                    break
            else:
                raise ValueError("insufficient scale resolution")
    O=np.array(rows)
    assert len(O)==1+k*(2*n-1)
    return eps,D,W,O,base,ceiling*(M-eps)


def main():
    rng=np.random.default_rng(11431)
    reports=[]
    for n in range(2,7):
        for extra in (False,True):
            for z in (.65,.9,.975):
                L,P=witness(n,extra,rng)
                nu=rng.uniform(.9,1.1,n)
                nu/=nu.sum()
                e,D,W,O,base,bound=design(L,P,nu,z)
                assert 0<W<bound
                price,law,policy=game(O,L,e)
                H=test_H(O,policy,price)
                inv=e*(policy.max(axis=1,keepdims=True)-policy)/(policy.max(axis=1).sum()-price)
                bprice,blaw,bpolicy=game(base,L,e)
                assert abs(bprice-price)<1.e-7
                lower=test_H(base,D,W)
                # A potentially different optimal policy must still hit the bound.
                assert np.all((bpolicy*P).sum(0)>-1.e-9)
                records=[abs(W-price),abs(P-law).max(),abs(P-H).max(),
                         abs(L-inv).max(),lower.min(),W/bound,z]
                reports.append(records)
    a=np.array(reports)
    print('max errors price, P, H, L',a[:,:4].max(axis=0))
    print('deleting extra options preserved prices but allowed a zero in H',
          np.sum(a[:,4]<1.e-7),'of',len(a))
    print('attained price / bound ranges by nominal multiplier')
    for z in np.unique(a[:,6]):
        y=a[a[:,6]==z,5]
        print(z,y.min(),y.max())
    assert a[:,:4].max()<1.e-5
    # Check the limiting two-wager price while the wagers remain bounded.
    ratios=[]
    for l in (1,1.5,10,100):
        for eps in (.05,.5,.95):
            b=np.array([float(-l),1.])
            nu=np.array([.5,.5])
            kappa=eps/(100*l)
            tmp=(1-kappa)*b+kappa*(1-l)*nu
            t=.998*tmp[1]/(-tmp[0])
            g=t+(1-t)*kappa
            W,pi,x=model(b,nu,eps,t,g)
            O=menu(nu,t,g)
            assert np.ptp(O,axis=0).max()<.5+1.e-12
            w,law,policy=envelope(b,eps,O)
            assert abs(W-w)<1.e-7 and np.allclose(pi@O,policy@O,atol=1.e-7)
            ratios.append(W*2*l/(1-eps))
    print('two-wager price / bound',min(ratios),max(ratios))
    # A generic fixed finite menu. Normalize by its best uninformed value.
    for _ in range(50):
        O=rng.random((8,2))*.5
        r,e=1.,.2
        x=1-e/r
        w=(O@np.array([1,1-x])).max()+(x*O[:,1]).max()-O.sum(1).max()
        limit=r if w<1.e-12 else max(r,r*.5*x/w)
        for l in (limit,2*limit):
            W,p,pi=envelope(np.array([-l,r]),e,O)
            assert abs(W-O.sum(1).max()-w)<1.e-7
    print('50 menu saturation checks passed')


if __name__=="__main__":
    main()

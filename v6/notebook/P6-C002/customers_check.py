"""Overlapping forecasts example from Results 126–128. SciPy, NumPy."""
import numpy as np
from design_check import test_H, game


def example(k):
    q=np.linspace(0,1,k)
    L=.5*np.vstack([q**2,(1-q)**2])
    eps=.25*L[0,1]
    assert eps<min(L[0,1],L[1,-2])
    return L,eps,q


def construct(k,j):
    L,eps,q=example(k)
    d=eps/2
    p=q[j]
    w=(2*eps-2*d)/(p*(1-p)-d)
    endpoints=np.array([[1-d,d],[d,1-d]])
    central=w*np.array([1-p,p])
    P=np.zeros((2,k))
    P[:,j]=central
    P[:,[0,-1]]=endpoints*np.linalg.solve(endpoints,1-central)
    assert np.allclose(P.sum(1),1) and abs((P*L).sum()-eps)<1.e-12
    obs=[0,j,k-1]
    a0=k//2
    if a0==j:
        # Central posterior equals prior for this forecast. Nudge it and re-solve
        # the three mass equations so that the outside option can win strictly.
        Z=P[:,obs].copy()
        Z[:,1]=w*np.array([1-p-.04/(k-1),p+.04/(k-1)])
        P[:,obs]=Z*np.linalg.solve(np.vstack([Z,(Z*L[:,obs]).sum(0)]),[1.,1.,eps])
        v=P[:,j]
        tilt=v-v.mean()
        tilt-=.4*(tilt@v)/v.sum()
    else:
        tilt=np.full(2,-.002)
    assert np.all(P[:,obs]>0) and np.isclose((P*L).sum(),eps)
    assert np.isclose(P.sum(1),1).all()
    assert np.all(np.argmin(P[:,obs].T@L,axis=1)==obs)
    # Use factor .75. All actions including the outside option fit width one.
    for size in 2.**(-np.arange(40)):
        D=.75*(L[:,[a0]]-L)+size*tilt[:,None]
        if ((D*P).sum(0)[obs]>0).all() and (np.ptp(np.c_[D,np.zeros(2)],axis=1)<.5).all():
            break
    W=(D*P).sum()
    rows=[np.zeros(2),*D.T]
    for a in range(k):
        if a in obs:
            y=P[::-1,a]*[1,-1]
            directions=[y/max(abs(y)),-y/max(abs(y))]
        else:
            directions=[np.ones(2)]
        for step in 2.**(-np.arange(40)):
            extra=D[:,a]+step*np.array(directions)
            gap=(extra@P-(D*P).sum(0))[:,obs]
            if (gap<=1.e-14).all() and (extra.sum(1)<0).all() and (np.ptp(np.vstack([rows,extra]),axis=0)<.5).all():
                rows.extend(extra)
                break
        else:
            raise ValueError("scale")
    O=np.array(rows)
    assert D.sum(0).max()<0 and W>0
    wp,Q,G=game(O,L,eps)
    assert abs(W-wp)<1.e-8 and np.max(abs(Q-P))<1.e-7
    # Also observe a policy halfway between the named optimum and one LP optimum.
    # Including the named strategy is sufficient to force H as in Result 127.
    return O,W,(D+G)/2,G,P


def decode(views,eps):
    """Solve joint linear equalities on compulsory cells. No L or P argument."""
    O,W,D=views[0]
    n,k=D.shape
    m=len(views)
    # Variables are L in action order, then t_j,positive inverse scale per view.
    B=np.eye(k*n+m*(n+1))
    table=B[:k*n].reshape(k,n,-1)
    coeff=B[n*k:].reshape(m,n+1,-1)
    eq=[]
    known=[]
    for j,(O,W,D) in enumerate(views):
        lower=test_H(O,D,W)
        force=lower>1.e-8
        known.append(force)
        b=coeff[j,:n]
        f=coeff[j,n]
        for i,a in zip(*np.where(force)):
            eq.append(table[a,i]-b[i]+D[i,a]*f)
        eq.append(b.sum(0)-W*f)
    rhs=np.zeros(len(eq))
    rhs[n*3::n*3+1]=eps
    if not all(t.sum()==n*3 for t in known):
        return None,np.array(known)
    # Set just the first inverse scale to one, fit the resulting row contrasts
    # using all customers, then normalize at the global row minima. Recover
    # the common scale by applying the allowance at one witness.
    eq.append(coeff[0,n])
    rhs=np.r_[rhs,1.]
    sol,_,rank,_=np.linalg.lstsq(eq,rhs,rcond=None)
    assert rank==len(B)-n+1 and np.max(abs(np.array(eq)@sol-rhs))<1.e-8
    answer=sol[:n*k].reshape(k,n).T
    answer-=answer.min(axis=1,keepdims=True)
    costs=(answer*test_H(*[views[0][i] for i in (0,2,1)])).sum()
    answer*=eps/costs
    assert np.min(answer)>-1.e-8 and min(sol[k*n+n::n+1])>0
    return answer,np.array(known)


def main():
    for k in [5,7,9,11]:
        L,eps,q=example(k)
        records=[construct(k,j) for j in range(1,k-1)]
        mixed=[(O,W,D) for O,W,D,G,P in records]
        vertices=[(O,W,G) for O,W,D,G,P in records]
        est,obs=decode(mixed,eps)
        assert obs.any(0).all()
        assert est is not None and np.max(abs(est-L))<1.e-7
        alt,sharp=decode(vertices,eps)
        print('forecasts, menus, max error, menus with full triple at LP vertex',
              k,k-2,np.max(abs(est-L)),sum(x.all(0).sum()==3 for x in sharp))
        # If a customer is missing, at least one action is unidentified by this test.
        for j in range(k-2):
            assert (~np.delete(obs,j,0).any(0)).any()


if __name__=='__main__':
    main()

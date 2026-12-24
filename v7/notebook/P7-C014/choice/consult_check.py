"""Independent exact decision and algebra tests. Run python consult_check.py"""
from itertools import product
import numpy as np
import consult as c

def templates():
    rng = np.random.default_rng(883814)
    z = rng.integers(0,2,(8,128,10),dtype=np.int8)
    z[:,:,7] = z[:,:,0]
    for who in [0,1]:
        for config in c.CONFIG:
            model = c.fit(z,who,config)
            base,rules,best,bid = model
            row,act = c.check(model,z,who,config)
            for h,d in enumerate(z):
                y = d[:,8+who]
                f = d[:,1]
                baseacc = max(np.mean(np.array(a)[f]==y) for a in product([0,1],repeat=2))
                assert np.mean(base[h,f]==y)==baseacc
                allq = d[:,[7] if config=='archive' else [2,3,4,5,6]]
                if config in ['opposite','commandOpposite']:
                    allq = allq.copy()
                    allq[:,:3] = 1-allq[:,:3]
                scores = []
                for u in allq.T:
                    actions = [u] if config.startswith('command') else [
                        np.array(a)[2*f+u] for a in product([0,1],repeat=4)]
                    scores.append(max(np.mean(action==y) for action in actions))
                assert np.argmax(scores)==best[h]
                assert max(scores)-baseacc==bid[h]
                take = bid[h]>c.COST
                pred = rules[h,2*f+allq[:,best[h]]]
                assert np.mean(pred==y)==max(scores)
                if config.startswith('command'):
                    assert np.array_equal(pred,allq[:,best[h]])
                use = pred if take else base[h,f]
                assert np.array_equal(use,act[h])
                target = d[:,0]^who
                cash = np.where(use==target,c.R,1-c.R).mean()-c.COST*take
                assert abs(cash-row[h,c.M.index('expected')])<1e-12
                assert np.allclose(row[:,0],row[:,1]*(row[:,3]-c.COST))
        x = c.fit(z,who,'advice')
        y = c.fit(z,who,'opposite')
        for j in [0,2,3]:
            assert np.array_equal(x[j],y[j])
        for a,b in zip(c.check(x,z,who,'advice'),c.check(y,z,who,'opposite')):
            assert np.array_equal(a[...,:-1],b[...,:-1])


def gradient():
    rng = np.random.default_rng(2052380)
    # Test on small-capacity and large-scale rotated coordinates.
    for w in (3,32):
        for i in range(24):
            H = rng.normal(size=(2,w))
            M = rng.normal(size=(w,w))
            M = M.T@M+np.eye(w)
            W = np.linalg.inv(M)
            P = W.T@W
            for b in [.25,.5,.75]:
                eta = .2/max((H**2).sum(-1).max(),1.)
                def teach(U,P):
                    target = np.eye(2)
                    # two ordinary steepest steps with optional preconditioning
                    step = -(np.full((2,2),b)-target)@U@P*eta
                    pred = b+step@U.T
                    assert (pred>0).all() and (pred<1).all()
                    return np.diag(pred)-np.diag(pred[:,::-1])
                a,d = teach(H,np.eye(w))
                q = teach(H@M.T,P)
                assert np.max(abs(np.array([a,d])-q))<1e-10
                x,y = H
                assert abs(a-d-eta*(1-2*b)*(x@x-y@y))<1e-12
                assert abs(a+d-eta*((x-y)@(x-y)))<1e-12


def disjoint():
    for k,n in c.PART:
        for i in [100002,100003]:
            p,a,u,v,r,q,coins,rev = c.problem(i,k,n+4)
            assert len(set(p.ravel()))==k*2
            assert np.all(v[p]==1)
            assert np.all(u[p].sum(-1)==1)
            assert np.all(u[p[np.arange(k),a]]==1)
            assert np.all(u<=v)
            for j in [0,1]:
                assert set(r[:,8*j:8*(j+1)].ravel())==set(p[:,j])
            assert set(q.ravel())==set(range(256))
            assert len(rev)==k


if __name__=='__main__':
    templates()
    gradient()
    disjoint()
    print('Passed exhaustive choice, price, recoding, gradient and history tests.')

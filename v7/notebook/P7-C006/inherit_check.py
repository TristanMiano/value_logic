"""Independent LP and short graph checks for the appointment argument."""
from inherit import np, radius, bounds, distances, row, TOL
from scipy.optimize import linprog
from itertools import combinations


def fit(q,inputs):
    n=len(q)
    i,j=np.where(np.ones(q.shape,dtype=bool))
    use=np.isin(i,inputs)|np.isin(j,inputs)
    i,j=i[use],j[use]
    m=np.eye(n)[i]-np.eye(n)[j]
    c=np.r_[np.zeros(n),1.]
    sol=linprog(c,np.c_[m,-np.ones(len(i))],-q[i,j],
                bounds=(None,None),method='highs')
    assert sol.success
    return sol.fun


def main():
    rng=np.random.default_rng(293)
    biggest=0.
    for trial in range(180):
        n=[4,5,7,28][trial%4]
        q=rng.normal(size=(n,n))*.03
        q=q-q.T
        v=rng.normal(size=n)
        if trial%7==0:q*=0
        q+=v[None,:]-v[:,None]
        r,w=radius(q)
        self_test=row(q,TOL)
        assert abs(self_test[0]-r)<1.e-10
        indices=np.arange(n)
        biggest=max(biggest,abs(r-fit(q,indices)))
        d=distances(q)
        assert np.allclose(d,d.T)
        if n<6:
            t=TOL[int(rng.integers(5))]
            allowed=[]
            for k in range(1,n+1):
                for support in combinations(indices,k):
                    if fit(q,support)<=t+1.e-8:allowed.append(sum(2**int(i) for i in support))
            reachable={0}
            l,h=bounds(d,t)
            for k in range(1,n+1):
                reachable={a|b for a in reachable for b in allowed}
                if 2**n-1 in reachable:break
            assert l<=k<=h
    assert biggest<1.e-8
    print('180 graph LP checks, 90 complete covers',biggest)


if __name__=='__main__':
    main()

"""Check one-record order bounds by directly listing every offer on small files."""
from itertools import product
import numpy as np
from guarantee import one


rng=np.random.default_rng(5128)
records=0
for rep in range(80):
    m=6
    x=rng.integers(0,5,size=(m,3))
    x[0,1]=x[1,2]=-1
    x[2,:]=rng.integers(1,4,size=3)
    indices=np.array([np.arange(m)]*3)
    n=(x>=0).astype(int).T@(x>=0).astype(int)
    z=np.arange(15)%5
    lo=np.abs(z[:,None]-z[None,:])/4
    for permuted in [False,True]:
        fees=np.stack([rng.permutation(4)+1 if permuted else np.arange(4)+1 for _ in range(3)])
        events=np.array([fees[i]<=k for i,k in product(range(3),range(5))])
        truth=(events[:,None,:]!=events[None,:,:]).mean(axis=2)
        upper=np.minimum(1.,truth+rng.random((15,15))*.1) if permuted else lo
        upper=np.maximum(upper,upper.T)
        bound=one(x,indices,n,0,1,2,lo,upper)
        draws=np.array(list(product(range(4),repeat=m)))
        choices=x[None,:,:]>=fees[:,draws].transpose(1,2,0)
        hit=(choices[:,:,[0]]==choices[:,:,1:]) & (x[:,1:]>=0)
        diff=hit[:,:,0].sum(axis=1)*n[0,2]-hit[:,:,1].sum(axis=1)*n[0,1]
        actual=np.mean((1+np.sign(diff))/2)
        assert bound<=actual+1e-11
        if not permuted:
            assert abs(bound-actual)<1e-11
        records+=len(draws)
print("listed records",records)

"""Check P7-C009 calendar bounds including error witnesses by finite induction."""
from itertools import product
import numpy as np


def calendars(a,b):
    a,b=np.broadcast_arrays(np.asarray(a,float),np.asarray(b,float))
    assert ((0<a)&(a<b)&(b<=1)).all()
    x=np.array(list(product((0,1),repeat=len(a))))
    s=np.cumprod(np.r_[1.,1-a])
    limit=s[:-1]*(1-a/b)
    k=limit.min()
    p=np.prod(np.where(x,a,1-a),axis=1)
    q=p.copy()
    q[0]-=k
    q/=1-k
    assert min(q)>-1.e-13
    np.testing.assert_allclose(q.sum(),1.)
    for i in range(len(a)):
        still=x[:,:i].sum(1)==0
        hz=q[still&(x[:,i]==1)].sum()/q[still].sum()
        assert a[i]-1e-12<=hz<=b[i]+1e-12
    return x,k,p,q


def calc(z,a,b,sign):
    # Optimize arbitrary adaptive hazard policy by recursion on last bit.
    for l,r in zip(a[::-1],b[::-1]):
        d=z[1::2]-z[::2]
        z=z[::2]+d*np.where(d*sign>0,r,l)
    return z.item()


def check(a,b):
    x,k,p,q=calendars(a,b)
    s=np.cumprod(np.r_[1.,1-a])
    j=np.argmin(s[:-1]*(1-a/b))
    h=-1+2/k*(x[:,:j].sum(1)==0)*(1-x[:,j]/b[j])
    np.testing.assert_allclose([calc(h,a,b,i) for i in (-1,1)],[-1,1],atol=1e-10)
    np.testing.assert_allclose([h[0],p@h,q@h],[2/k-1,1,-1],atol=1e-10)
    # Reconstruct every path indicator, hence every function of the path.
    goal=np.zeros(len(x))
    goal[0]=1
    np.testing.assert_allclose((p-(1-k)*q)/k,goal,atol=1e-11)
    z=np.prod((a+b-2*x)/(b-a),axis=1)
    probs=np.where(x,b,a)
    weights=np.prod(np.where(x,-a,b)/(b-a),axis=1)
    mass=np.prod(np.where(x[None],probs[:,None],1-probs[:,None]),axis=-1)
    np.testing.assert_allclose(mass@z,(-1.)**x.sum(1),atol=1e-9)
    np.testing.assert_allclose(weights@mass,goal,atol=1e-9)
    np.testing.assert_allclose(abs(weights).sum(),z[0])
    for err in (0.,.001,.1):
        c=min(1.,(1-s[-1]+err)/s[-1])
        v=c*goal-(1-goal)
        assert calc(v,a,b,1)<=err+1.e-11
        if c<1:
            np.testing.assert_allclose(p@v,err,atol=1e-11)
    return k,2/k-1,z[0]


if __name__=='__main__':
    rng=np.random.default_rng(1930131)
    for n in range(1,9):
        for j in range(12):
            a=rng.uniform(.02,.45,n)
            b=np.ones(n) if j==0 else rng.uniform(.55,1.,n)
            check(a,b)
    print('96 schedules and 5-date example',check(np.full(5,.2),np.full(5,.65)))

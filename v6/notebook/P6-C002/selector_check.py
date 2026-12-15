"""Random, tied and extremal checks of the two-report margins in Results 155–157."""
import numpy as np


def f(a,b,u):
    return ((1-a)*(1-b)*u[...,0:1]+(1-a)*b*u[...,1:2]+
            a*(1-b)*u[...,2:3]+a*b*u[...,3:4])


def profile(q,t):
    y=np.maximum(q[:,None,:],t[:,:,None])
    return y.mean(2)-np.maximum(q.mean(1)[:,None],t)


def gap(q):
    return q[:,1]-q[:,0]


def test(n=10000):
    rng=np.random.default_rng(1381)
    a,b=rng.random((2,n,2))
    u=rng.random((n,4))
    a[:n//2,1]=a[:n//2,0]
    b[:n//2,1]=b[:n//2,0]
    u[:n//4]=0
    u[n//4:n//3]=1
    x=np.array([0,0,1,1])
    y=np.array([0,1,0,1])
    q=f(a,b,u)
    eps=10**rng.uniform(-7,-2,n)
    other=rng.random((n,2))
    t=np.c_[q,other,q.mean(1),other.mean(1)]
    exact=np.abs(profile(q,t)-profile(other,t)).max(1)
    predicted=np.minimum(np.maximum(abs(gap(q)),abs(gap(other)))/4,
              np.abs(np.sort(q)-np.sort(other)).max(1)/2)
    assert np.max(abs(exact-predicted))<1.e-12
    w=abs(u[:,2]-u[:,3])*np.maximum(1-abs(gap(q))/(4*eps),0)
    fake=q+w[:,None]*(1-q)
    t=np.c_[q,fake,q.mean(1),fake.mean(1)]
    assert np.all(abs(profile(q,t)-profile(fake,t)).max(1)<eps+1.e-12)
    d=9*np.sqrt(eps)
    towards=np.where(gap(a)[:,None]>0,[0.,1.],[1.,0.])
    A=a+(towards-a)*d[:,None]
    middle=f(A,b,u)
    sign=gap(A)*gap(middle)>=0
    V=.25+.5*np.where(sign[:,None],x,1-x)
    U=u+(V-u)*d[:,None]
    targ=f(A,b,U)
    assert np.all(abs(gap(targ))>32*eps)
    assert np.all(np.minimum(targ,1-targ)>4*eps[:,None])
    assert np.all(abs(targ-q).max(1)<=2*d)
    pick=np.where((abs(gap(A))>=abs(gap(b)))[:,None],x,y)
    reverse=(gap(f(A,b,pick))*gap(targ)<0)
    selected=.25+.5*np.where(reverse[:,None],1-pick,pick)
    z=f(A,b,selected)
    assert np.all(np.sign(gap(z))==np.sign(gap(targ)))
    assert np.all(abs(gap(z))>8*eps)
    print(n,'paired and perturbed profiles, knots, gaps and initial selector segments passed')


if __name__=='__main__':
    test()

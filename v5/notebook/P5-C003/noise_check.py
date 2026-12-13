"""Numerical verification for reporting, price scaling and finite disclosure."""
import numpy as np


def centered(n, k, r, cut):
    v=1-cut
    d0=1/r-1
    gamma=.25-d0
    u=r-v-r*gamma/50
    z=np.where(np.arange(n)%2==0,u,v)
    delta=d0+gamma/(50*np.where(np.arange(n)%2==0,v,u))
    for i in range(k,n):
        old=z[i]
        z[i]=r-(z[i-1] if i else v)
        if i and i == k:
            delta[i-1]*=old/z[i]
        delta[i]=d0
    old=z[-1]
    z[-1]=r*(1-(z[-2] if n>1 else v))
    if n>1:
        delta[-2]*=old/z[-1]
    delta[-1]=0
    return z,delta


def weights(delta,r):
    d=[1.,1/r]
    for a in delta[:-1]:
        d.append(d[-1]/r-a*d[-2])
    return np.array(d)


def solution(t,d,r,h=None):
    # t is a vector. d the predetermined schedule.
    x=np.zeros((len(d),len(t)))
    for _ in range(2000):
        u=1-np.vstack((1-t,x[:-1]))
        u[:-1]-=d[:-1,None]*x[1:]
        new=r*u
        if h is not None:
            new+=h
        y=np.clip(new,0,1)
        if abs(y-x).max()<1e-13:
            return y
        x=y
    raise AssertionError("no convergence")


def calibration_tests():
    rng=np.random.default_rng(86120)
    cases=0
    for r in [.8,.801,.825,.90,.999,1.]:
        for c in [.25,.38,.57,.75]:
            for n in [1,2,3,4,8,32,100]:
                for k in sorted(set([0,n//2,n-1])):
                    z,d=centered(n,k,r,c)
                    assert z.min()>=.04 and d.min()>=0 and d.max()<=.25+1e-15
                    u=1-np.r_[1-c,z[:-1]]
                    u[:-1]-=d[:-1]*z[1:]
                    assert np.max(abs(z-r*u))<1e-14
                    D=weights(d,r)
                    assert D.max()<3 and D.min()>0
                    # Direct expansion of tridiagonal identity on arbitrary values.
                    y=rng.uniform(-1.,1.,n+1)
                    e=y[:-1]-y[1:]/r+d*np.r_[y[2:],0.]
                    assert abs(y[0]-D[-1]*y[-1]-D[:-1]@e)<2e-14
                    # Check signs even with small systematic disturbances.
                    inputs=c+np.array([-.06,0,.06])
                    err=1e-6*rng.choice([-1,1],(n,3))
                    err[:,1]=0
                    got=solution(inputs,d,r,err)
                    assert abs(got[:,1]-z).max()<1e-10
                    assert np.all(np.diff(got[-1])*(-1)**(n-1)>0)
                    cases+=1
    print("centered tests",cases)


def price_tests():
    # Direct payoff differences against both possible observations of each
    # neighboring action. Include nonlinear changes of the cost quantile.
    rng=np.random.default_rng(5243)
    nr=8000
    r=rng.uniform(.05,1,(nr,1))
    s=r+(1-r)*rng.choice([.0,.2,1.],(nr,1))
    u,v=rng.random((2,nr,1))
    d=rng.uniform(0,.25,(nr,1))
    own,nxt=rng.choice([-1,1],(2,nr,1))
    sign=rng.choice([-1,1],(nr,1))
    x=np.maximum(0,r/s*(u-d*v))
    q=(1+own*sign*x)/2
    # Conditional gross value by incoming noisy sign.
    g=(1+own*sign*r*u)/2
    grid=(np.arange(256)+.5)/256
    L=np.sign(.5-grid)
    low=(1+nxt*L)/2
    v1=(1+nxt*v)/2
    v0=1-v1
    # E[profit | next received sign] times the probability shift r.
    y=r*d*((v1-v0)*(low-(1-s)/2)-s*(v1**2-v0**2)/2)
    basecost=(1-s)/2+s*grid
    for tau in (0,.015):
        cost=basecost+s*tau*np.sin(4*np.pi*grid)
        act=g-cost+y>0
        dev=np.mean(act!=(grid<q),axis=1)
        assert max(dev)<=2*tau+1/256
        print("price distortion",tau,"max disagreement with calibrated threshold",max(dev))


def disclosure_test():
    rng=np.random.default_rng(274)
    worst=0.
    t=np.linspace(0,1,1001)
    eps=1e-4
    for k in (1,4,16):
        for _ in range(20):
            d=np.zeros(4*k)
            d[::4]=rng.random(k)/4
            d[1::4]=.25-d[::4]
            x=solution(t,d,1.)
            alt=(1-eps)*x+eps*np.where(np.arange(4*k)[:,None]%2,1-t,t)
            assert np.all(np.diff(alt[-1])<0)
            raw=1-np.vstack((1-t,alt[:-1]))
            raw[:-1]-=d[:-1,None]*alt[1:]
            loss=(np.maximum(0,raw)**2-2*raw*alt+alt**2)/8
            worst=max(worst,loss.max())
            for H in (4,32,128):
                actual=(np.rint(alt[-1]*H)!=np.rint(x[-1]*H)).mean()
                assert actual <=2*H*eps+H/1000+1e-12
    print("strictly separating interventions",60,"worst excess",worst)


def response_examples():
    for f in [.05,.1,.125,.25]:
        r=1-2*f
        theta=(1+np.sqrt(1-r*r))/(2*r)
        n=50
        stakes=np.r_[np.full(n-1,min(.25,1/r-1)),0.]
        sensitivity=np.sum(theta**np.arange(n))/r
        inverse=weights(stakes,r)[-1]
        print("flip",f,"theta",theta,"per square root loss",sensitivity,
              "unshared slope",r**n,"regulated slope",1/inverse)
        t=np.linspace(.25,.75,11)
        if inverse<1e6:
            got=solution(t,stakes,r)
            assert np.max(abs(got[-1,0]-got[-1]-((t-t[0])/inverse)))<1e-9


if __name__=="__main__":
    response_examples()
    price_tests()
    disclosure_test()
    calibration_tests()

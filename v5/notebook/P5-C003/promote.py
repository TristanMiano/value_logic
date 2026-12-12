"""Independent quadrature, optimum checks and finite archive calibration. CPU only."""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr, ndtri
from scipy.optimize import linear_sum_assignment

pi = math.pi


def h(r):
    return np.arccos(np.clip((1+r)/2,0.,1.))/pi


def phi(z):
    return math.exp(-z*z/2)/math.sqrt(2*pi)


def inner(x,y,r):
    return quad(lambda z: phi(z)*ndtr((y-r*z)/np.sqrt(1-r*r)),
                -np.inf,x,epsabs=1e-13,epsrel=1e-12)[0]


def at_fee(u,v,r,q):
    joint = (1-q)*u*v+q*inner(ndtri(u),ndtri(v),r)
    return u+v-2*joint


def charge(r,q):
    return (1-q)/3+q*h(r)


def quadrature():
    # Integrate the actual joint demand at each fee. Separately integrate
    # the covariance derivative for the flag check.
    q = .68
    t = ndtri(.75)
    largest = 0
    for r in [-.99,-.75,-.5,-.25,0,.25,.5,.75,.99]:
        def cost(z):
            return phi(z)*at_fee(ndtr(z),ndtr(z),r,q)
        mark = quad(cost,-t,t,epsabs=1e-10)[0]
        avg = quad(cost,-7,7,epsabs=1e-10,points=[0])[0]
        def integrand(w):
            return (2*ndtr(t*math.sqrt((3+w)/(1+w)))-1)/(pi*math.sqrt((1-w)*(3+w)))
        mark2 = quad(lambda x:2*x*(1-x),.25,.75)[0]-q*quad(integrand,0,r)[0]
        largest=max(largest,abs(mark-mark2),abs(avg-charge(r,q)))
        g=(.5+np.arange(9))/9
        costs = np.array([[at_fee(u,v,r,q) for v in g] for u in g])
        _,match = linear_sum_assignment(costs)
        _,avoid = linear_sum_assignment(-costs)
        assert np.array_equal(match,np.arange(9))
        assert np.array_equal(avoid,np.arange(8,-1,-1))
        excess = costs-(costs.diagonal()[None,:]+costs.diagonal()[:,None])/2
        assert np.all(excess>=(1-q)*(g[:,None]-g[None,:])**2-1e-11)
    print("max probability error",largest)
    assert largest<5e-9


def inverse(y,q):
    z=2*np.cos(np.clip(pi/3-y/q,0,pi/2))-1
    np.fill_diagonal(z,1.)
    return z


def least(y):
    # Exact scale when singular. For noisy data we test a naive least-feasible
    # rule, returning one with a warning even if there is no exact fit.
    lo=max(0.,y.max()*3/pi,-y.min()*6/pi)
    hi=1.
    def passes(q):
        return np.linalg.eigvalsh(inverse(y,q))[0]>=0
    if lo>1.+1e-10 or not passes(hi):
        return 1.,False
    for _ in range(50):
        b=(lo+hi)/2
        if passes(b):
            hi=b
        else:
            lo=b
    return hi,True


def g(gram,q):
    y=q*pi*(1/3-h(gram))
    np.fill_diagonal(y,0.)
    return y


def exact(rng):
    mx=0.
    for n in range(3,15):
        for _ in range(10):
            q=rng.uniform(.1,.9)
            w=rng.normal(size=(n,n-1))
            w/=np.linalg.norm(w,axis=1,keepdims=True)
            y=g(w@w.T,q)
            b,ok=least(y)
            mx=max(mx,abs(b-q))
            assert ok and np.linalg.eigvalsh(inverse(y,(1+q)/2))[0]>0
    print("120 exact, max q error",mx)
    assert mx<1e-8
    for t in [.2,.1,.05,.025,.0125]:
        f=lambda x: 2*np.cos(t*pi/3+(1-t)*np.arccos((1+x)/2))-1
        d,b=f(1.),f(.75)
        w = np.array([[1,0],[1,0],[.75,np.sqrt(1-.75**2)],[.75,np.sqrt(1-.75**2)]])
        w2=w.copy()
        w2[2:,0]=2*b/(1+d)
        w2[2:,1]=np.sqrt(1-w2[2:,0]**2)
        w2=np.column_stack((w2*np.sqrt((1+d)/2),np.array([1,-1,1,-1])*np.sqrt((1-d)/2)))
        r1=w@w.T
        r2=w2@w2.T
        err=np.max(np.abs(g(r1,.5)-g(r2,.5/(1-t))))
        print(t,"delta q",.5*t/(1-t),"delta y",err,"ratio",err/t**2)


def archive(rng):
    # Four normalized feature vectors, paid tree, two reflected nodes, fixed secret labels.
    w=np.array([[1.,0.,0.],[.7,.7,0],[.2,.8,.6],[.3,.2,.8]])
    w/=np.linalg.norm(w,axis=1,keepdims=True)
    sign=np.array([1,1,-1,-1])
    flip=np.array([0,1,0,1],dtype=bool)
    true=(w@w.T)[0,-1]
    q=.64
    print("unpaid endpoints true",true)
    for n in [250,1000,4000,16000]:
        jobs=[]
        for _ in range(256):
            regular=rng.random((n,4))<np.sqrt(q)
            values=np.where(regular,ndtr(rng.normal(size=(n,3))@w.T),rng.random((n,4)))
            base=rng.random((n,1))
            sales=values>=np.where(sign==1,base,1-base)
            archive=((sales!=flip)*2.-1)
            p=.5-.5*np.abs(archive.T@archive/n)
            y=pi*(1/3-p)
            np.fill_diagonal(y,0.)
            fit,ok=least(y)
            jobs.append([float(ok),abs(fit-q),abs(abs(inverse(y,fit)[0,-1])-true),
                         abs(abs(inverse(y,q)[0,-1])-true)])
        print(n,"fit rate, q MAE, estimated and known scale endpoint MAE",np.mean(jobs,axis=0))


if __name__=='__main__':
    gen=np.random.default_rng(53124)
    quadrature()
    exact(gen)
    archive(gen)

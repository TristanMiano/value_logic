"""Enumerate all ruling, bit and outcome logs; integrate angular means independently."""
from itertools import product
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from gate_market import TS, threshold, Z


def outcomes(q,a,b,t,alternating=False):
    probs,values,scores=[],[],[]
    for c,h,d,w in product([-1,1],repeat=4):
        # Conditional means in each signed file under the two possible questions.
        l = t if not alternating else float(c==1)
        m = 1-t*t if not alternating else float(c==-1)
        mean = h*(l*a if d==1 else m*b/2)
        pc = .25*(q if d==1 else 1-q)*(.5+w*mean)
        z = (w*h/2)*(1/np.sqrt(q) if d==1 else -1/np.sqrt(1-q))
        z *= 2*(l if d==1 else m) if alternating else (1/l if d==1 else 1/m)
        probs.append(pc)
        values.append(z)
        scores.append((2*w*h*l/np.sqrt(q),0) if d==1 else (0,2*w*h*m/np.sqrt(1-q)))
    p,z,g=map(np.array,[probs,values,scores])
    assert abs(p.sum()-1)<1e-12 and p.min()>=0
    target = np.sqrt(q)*a-np.sqrt(1-q)*b/2
    assert abs(p@z-target)<1e-12
    v = 1 if alternating else .25*(1/t**2+1/(1-t*t)**2)
    assert abs(p@(z*z)-v)<1e-10
    if a==b==0:
        I=g.T@(p[:,None]*g)
        d=np.array([1,-1])
        assert np.allclose((z*p)@g,d)
        assert abs(d@np.linalg.inv(I)@d-v)<1e-10


def angular(temp,q=.45,a=.25,b=.5):
    def value(u):
        return np.tanh((np.sin(Z)+np.cos(Z)*u)/2/temp)
    def derivative(u):
        return (1-value(u)**2)*(np.cos(Z)-np.sin(Z)*u)/2/temp
    def moment(f):
        return quad(f,-1,1,epsabs=1e-12)[0]/2
    m,n=moment(value),moment(lambda x:x*value(x))
    dm,dn=moment(derivative),moment(lambda x:x*derivative(x))
    t=-n*dn/(m*dm)
    assert abs(t-threshold(temp))<1e-7
    grad=2*(q*a*a*m*dm+(1-q)*b*b*n*dn)
    se=np.sqrt(((q*(a*m)**2+(1-q)*(b*n)**2)*moment(lambda x:derivative(x)**2)-grad**2)/(256*64))
    print('temp, critical ratio, drift, SE with exact price',temp,t,grad,se)


if __name__=='__main__':
    total=0
    for pars in product([.001,.13,.5,.62,.999],[0,.01,.25,.5],[0,.21,.5],[.1,*TS,.9],[False,True]):
        outcomes(*pars)
        total+=1
    t0=np.sqrt(brentq(lambda s:(1-s)**3-2*s*s,0,1))
    assert abs(t0-TS[0])<1e-8
    print(total,'one-bit cases checked, fixed optimal t, variance',t0,.25*(1/t0**2+1/(1-t0*t0)**2))
    for temp in [.5,.05]:
        angular(temp)

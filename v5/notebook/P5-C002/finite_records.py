"""Finite certificates for records of binary checks. Codex (GPT-6), P5-C002."""
import os
for key in ["OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"]:
    os.environ[key] = "1"
from math import atanh, log
import numpy as np
from scipy.optimize import minimize_scalar, brentq


def dual(checks):
    span,gens = {},[]
    m = len(checks)
    for i,row in enumerate(checks):
        x = int(row)
        d = 1<<i
        while x and x.bit_length() in span:
            a,b = span[x.bit_length()]
            x,d = x^a,d^b
        if not x:
            gens.append(np.array([(d>>j)&1 for j in range(m)],np.uint8))
        else:
            span[x.bit_length()] = x,d
    assert len(gens)<=22
    mat = np.zeros((2**len(gens),m),np.uint8)
    for i,g in enumerate(gens):
        mat[2**i:2**(i+1)] = mat[:2**i]^g
    weights = mat.sum(1,dtype=int)
    total = np.bincount(weights,minlength=m+1)
    hist = np.array([np.bincount(weights[col.astype(bool)],minlength=m+1) for col in mat.T])
    return len(span),total,hist


def evaluate(checks,k,tau,grid=8192):
    m = len(checks)
    rank,total,hist = dual(checks)
    scale = tau/(k*log(2))
    rate = 2/(scale*m)
    def logz(h):
        return m*np.log(np.cosh(h))+np.log(np.polynomial.polynomial.polyval(
            np.tanh(h),total))
    def value(t):
        return scale*logz(rate*t)-t*t
    def answers(t):
        u = np.tanh(rate*np.atleast_1d(t))
        powers = u[:,None]**np.arange(m)
        norm = np.ones(len(u))+(powers@total[1:])*u
        return u[:,None]+((1-u*u)/norm)[:,None]*(powers@hist[:,1:].T)
    t = np.linspace(0,1,grid+1)
    curve = value(t)
    arg = int(curve.argmax())
    a,b = t[max(0,arg-1)],t[min(grid,arg+1)]
    result = minimize_scalar(lambda x:-value(x),method="bounded",bounds=(a,b))
    z = t[arg] if curve[arg]>-result.fun else float(result.x)
    fields = answers(t)
    assert fields[0].min()>=0 and fields.max()<=1+1e-10
    assert np.diff(fields,axis=0).min()>=-1e-10
    # Independent check: integrate equal-argument derivatives by both sides.
    def integral(a):
        return np.vstack([np.zeros(m),np.cumsum(a,axis=0)])*(2/grid)-t[:,None]**2
    right = integral(fields[1:])
    assert np.min(right.mean(1)-curve)>-1e-10
    assert np.max(integral(fields[:-1]).mean(1)-curve)<1e-10
    hi = right.max(0).mean()+2/grid
    h = z*rate
    bias = answers(z)[0]
    gain = (bias*bias).mean()
    info = (h*bias.sum()-logz(h))/(k*log(2))
    net = gain-tau*info
    assert abs(net-value(z)-np.mean((z-bias)**2))<1e-10
    collision = np.exp(logz(2*h)-2*logz(h)-k*log(2))
    peak = np.exp(m*h-logz(h)-k*log(2))
    assert collision<=peak+1e-10 and peak<=1+1e-10 and net<=hi+1e-9
    return np.array([net,hi-net,gain,info,peak,collision,rank])


def local(alpha,tau):
    r = 2*log(2)/(tau*alpha)
    s = 0 if r<=1 else brentq(lambda t:atanh(t)/t-r,1e-8,1-1e-14)
    v = ((1+s)*log(1+s)+(1-s)*log(1-s))/(2*log(2))
    return s*s-tau*alpha*v,s*s,alpha*v


def compare_direct():
    # Summing over files instead of subsets checks both routes to each moment.
    rng = np.random.default_rng(2951)
    for k in range(2,10):
        rows = rng.choice(np.arange(1,2**k),min(2*k,2**k-1),replace=False)
        m = len(rows)
        _,count,hist = dual(rows)
        states = np.array([[(-1)**int(b&t).bit_count() for b in rows]
                           for t in range(2**k)])
        for h in [.07,.6,1.2]:
            mass = np.exp(h*states.sum(1))
            u = np.tanh(h)
            denom = count @ (u**np.arange(m+1))
            means = u+(1-u**2)*(hist[:,1:] @ (u**np.arange(m)))/denom
            assert abs(np.log(mass.mean())-m*np.log(np.cosh(h))-np.log(denom))<1e-12
            assert np.max(np.abs((mass@states)/mass.sum()-means))<1e-12
            assert abs(mass.max()/mass.sum()-np.exp(m*h)/mass.sum())<1e-12
    print("Direct moment checks on 8 small portfolios passed.")


def circuits():
    for m in range(3,9):
        def slope(h):
            return (np.log(np.cosh(h))+np.log1p(np.tanh(h)**m)/m)/(h*h)
        # Allow the optimum at zero. A single local search may miss even
        # this endpoint when there is a second local maximum below it.
        g = np.linspace(.001,2,2000)
        i = int(np.argmax(slope(g)))
        opt = minimize_scalar(lambda x:-slope(x),bounds=(g[max(i-1,0)],g[min(i+1,len(g)-1)]),
                              method="bounded")
        print("cycle",m,"slope and location",max((.5,0.),(-float(opt.fun),float(opt.x))))
    t,r=.5,.025
    a = 161*log(3)/328
    c = 161*log(41/39)/176
    x = brentq(lambda z:atanh(z)/z-2*a,.4535,.4536)
    m,q = 82/161,44/161
    assert abs(atanh(t)-2*a*m)<1e-12 and abs(atanh(r)-2*c*q)<1e-12
    states = np.array([[i,j,i*j] for i in [1,-1] for j in [1,-1]])
    v = .55+.05*(states@[-1/m,-1/m,1/q])
    assert all((v>=0)&(v<=1))
    for p,j in [(x,x*x),(m,q)]:
        z = .55+.05*(states@[-p/m,-p/m,j/q])
        print("narrow fee posterior bids",z,"fixed, uniform incremental",
              np.maximum(.5-z,0).mean(),z.var()/2)


def experiment(k,m,b):
    rng = np.random.default_rng([58177,k,m,b])
    checks = rng.integers(0,2**k,size=m,dtype=np.uint64)
    assert checks.min()>0 and len(set(map(int,checks)))==m
    return evaluate(checks,k,.95)


def main():
    compare_direct()
    circuits()
    for k in [20,40,60]:
        for m in [11*k//10,5*k//4]:
            ans = np.array([experiment(k,m,b) for b in range(8)])
            print("bits, list",k,m,"separate limit",np.round(local(m/k,.95),7))
            print("net, gap, gross, info, MAP, collision, rank")
            for label,op in [("mean",np.mean),("min",np.min),("max",np.max)]:
                print(label,np.round(op(ans,axis=0),7))
    for alpha in [1.10,1.25]:
        t=brentq(lambda x: local(alpha,x)[0]+x-1,.5,1.)
        print("lower critical price",alpha,t)


if __name__=="__main__":
    main()

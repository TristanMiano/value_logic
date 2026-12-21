"""P7-C010. Learn how to price a hearing via unrelated success histories."""
from math import comb
from pathlib import Path
import sys
import numpy as np
from base import random,table,grade,check_finite
from mlp import ten,torch,DEVICE
from bench_exact import basis,price

LEVELS=(5,13,31)
PANEL=(1,4,24)
PRACTICE=32768
DUES=.008


def basic(m,rho=.1):
    n=m+2
    k=np.arange(n+1)
    theta=np.array([-.6,0.,.6])
    weight=np.array([.5*(1.-rho),rho,.5*(1.-rho)])
    p=(1.+theta[:,None])/2.
    mass=weight[:,None]*np.array([comb(n,i)*1. for i in k])*p**k*(1.-p)**(n-k)
    total=mass.sum(0)
    target=(theta@mass)/total
    prob=np.stack([mass*(1.-p),mass*p],-1)
    assert abs(prob.sum()-1.)<1e-12
    if rho==.1:
        a,v=map(lambda z:np.array(z,dtype=float),basis(n))
        np.testing.assert_allclose(total,a)
        np.testing.assert_allclose(target,v,atol=1e-14)
    return total,target,prob


def history(m,keys,num=PRACTICE,rho=.1):
    # Training outcomes are independent realizations conditional on true Q.
    # Toss many jobs simultaneously by drawing joint cell counts.
    _,_,prob=basic(m,rho)
    records=np.stack([random(int(k),41,m).multinomial(num,prob.ravel()).reshape(prob.shape)
                      for k in keys])
    raw=records.sum(1)
    count=(raw+raw[:,::-1,::-1])*.5
    assert np.allclose(count.sum((1,2)),num)
    return count


def linear(count):
    n=count.shape[1]-1
    x=np.linspace(-1.,1.,n+1)
    numerator=(count[:,:,1]-count[:,:,0])@x
    denom=count.sum(-1)@(x*x)
    return ((numerator/denom)[:,None]*x).clip(-1.,1.)


def units(count,keys,width,ages=(1024,)):
    # Positive-part hinge pairs, reflection symmetry. Slope changes at
    # trainable positive thresholds. The knots and coefficients are personal.
    n=count.shape[1]-1
    mass=count.sum(-1)
    weight=ten(mass/count.sum((1,2))[:,None])
    mean=ten((count[:,:,1]-count[:,:,0])/np.maximum(mass,1.))
    pars=[]
    for key in keys:
        g=random(int(key),42,n,width)
        knots=g.uniform(.01,.9,width)
        c=g.normal(0.,.15/np.sqrt(width),width)
        pars.append(np.r_[0.,knots,c])
    params=ten(np.stack(pars)).requires_grad_()
    opt=torch.optim.Adam([params],lr=.018,fused=DEVICE=='cuda')
    x=ten(np.linspace(-1.,1.,n+1))[None,:,None]
    def predict():
        blocks=params[:,None,1:]
        knots=blocks[:,:,:width].abs()
        out=(torch.relu(x-knots)-torch.relu(-x-knots))
        return params[:,0,None]*x[:,:,0]+(out*blocks[:,:,width:]).sum(-1)
    results={}
    for j in range(max(ages)):
        opt.zero_grad(set_to_none=True)
        loss=(weight*(predict()-mean).square()).sum()
        loss.backward()
        opt.step()
        if j+1 in ages:
            with torch.no_grad():
                z=predict().cpu().numpy().astype(float).clip(-1.,1.)
                np.testing.assert_allclose(z,-z[:,::-1],atol=1e-7)
                results[j+1]=z
    return results


def loss(f,m):
    p,y,_=basic(m)
    return (.25*(f-y)**2)@p


def run(keys,m,ages=(1024,)):
    pure=linear(history(0,keys))
    data=history(m,keys)
    fits={(-2,0):np.broadcast_to(basic(m)[1],data.shape[:2]),(-1,0):linear(data)}
    for width in PANEL:
        for j,y in units(data,keys,width,ages).items():
            fits[width,j]=y
    return pure,fits


def it(f,m,x):
    p=(1.+x[:,None])*.5
    k=np.arange(m+1)
    return np.sum(np.array([comb(m,i)*1. for i in k])*p**k*(1.-p)**(m-k)*f[:,1:-1],1)


def fixed(f,m,x,steps=128,stop=True):
    for j in range(steps):
        x=np.where((x>DUES) | (not stop),it(f,m,x),0.)
    return x


def pilot():
    keys=np.arange(2750,2814)
    for m in LEVELS:
        pure,fits=run(keys,m)
        for (w,t),y in fits.items():
            k=np.arange(m+1)
            gain=float(price(m))+loss(pure,0)-loss(y,m)
            slope=y[:,1:-1]@np.array([comb(m,i)*(2*i-m)/2**m for i in k])
            high=fixed(y,m,np.full(len(keys),.6))
            low=fixed(y,m,gain)
            print(m,w,np.round([gain.mean(),loss(y,m).mean(),*np.percentile(slope,[10,50,90]),
                                 (high>.2).mean(),(low>.2).mean(),low.mean()],5),flush=True)


if __name__=='__main__':
    pilot()

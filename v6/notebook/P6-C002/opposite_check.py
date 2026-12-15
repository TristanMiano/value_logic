"""Numerical checks of the Boolean paths and calibration margins."""
from itertools import product,permutations
import numpy as np


def decode():
    # Gate classifications, then independently compare the truth tables.
    for first in range(2):
        for flip in range(2):
            yield 'literal',first,0,flip
    for i,j,l in product(range(2),repeat=3):
        yield 'product',i,j,l
    for l in (0,1):
        yield 'signed',0,0,l


def flip(x,j):
    return 1-x if j else x


def form(tag,a,b):
    kind,i,j,l=tag
    if kind=='literal':
        return flip(b if i else a,l)
    if kind=='product':
        return flip(flip(a,i)*flip(b,j),l)
    return flip(.5+.5*(2*a-1)*(2*b-1),l)


def pay(U,a,b):
    return (1-a)*(1-b)*U[0]+(1-a)*b*U[1]+a*(1-b)*U[2]+a*b*U[3]


def rank(q):
    ix=np.argsort(q,kind='stable')
    return ix,np.argsort(ix)


def raise_product(a,b,w):
    # Work in magnitudes. Bisection implemented by formula for increasing
    # both, with the corner case when one reaches one.
    x=np.minimum(a,b)
    y=np.maximum(a,b)
    h=w-x*y
    inc=np.sqrt(((x-y)/2)**2+w)-(x+y)/2
    step=np.where(y+inc>1,w-x,inc)
    lo=np.where(h>0,x+step,w/np.maximum(y,1.e-30))
    hi=np.where(h>0,np.minimum(1.,y+step),y)
    return np.where(a<=b,lo,hi),np.where(a<=b,hi,lo)


def perturb(tag,a,b,q):
    kind,i,j,l=tag
    w=flip(q,l)
    if kind=='literal':
        return (a,w) if i else (w,b)
    if kind=='product':
        u,v=raise_product(flip(a,i),flip(b,j),w)
        return flip(u,i),flip(v,j)
    u,v=2*a-1,2*b-1
    goal=2*w-1
    # Leave the larger sign unchanged. Reverse the other sign at a crossing.
    su,sv,sg=(np.where(x>=0,1,-1) for x in (u,v,goal))
    small=abs(u)<=abs(v)
    change=su*sv!=sg
    su=np.where(small&change,-su,su)
    sv=np.where(~small&change,-sv,sv)
    x,y=raise_product(np.where(small&change,0.,abs(u)),
                      np.where(~small&change,0.,abs(v)),abs(goal))
    return (1+su*x)/2,(1+sv*y)/2


def path(tag,a,b,q,z,rank):
    kind,i,j,l=tag
    if kind=='literal':
        for r in np.linspace(0.,1.,9):
            w=flip(q*(1-r)+r*z,l)
            yield (a*(1-r),w) if i else (w,b*(1-r))
        return
    if kind=='product':
        for r in np.linspace(0.,1.,9):
            v=(1-r)*flip(b,j)+r
            yield flip(flip(q,l)/v,i),flip(v,j)
        for r in np.linspace(0.,1.,9):
            yield flip(flip(q*(1-r)+r*z,l),i),flip(np.ones_like(b),j)
        return
    u,v=2*flip(a,l)-1,2*b-1
    p=u*v
    u=np.where(p==0,0.,u)
    sv=np.where(v>=0,1.,-1.)
    for r in np.linspace(0.,1.,9):
        w=v*(1-r)+r*sv
        x=p/np.where(w==0,1,w)
        yield flip(.5+.5*x,l),.5+.5*w
    for target in [np.linspace(-.75,-.25,len(z))[rank],
                   np.linspace(.25,.75,len(z))[rank],2*z-1]:
        # At each crossing change sign only while that coordinate is zero.
        changes=np.where((sv<0)&(p<=0)&(target>0))[0]
        event=[(p[j]/(p[j]-target[j]),j) for j in changes]
        for r,j in sorted(event+[(r,-1) for r in np.linspace(0.,1.,9)]):
            w=p*(1-r)+r*target
            if j!=-1:
                for val in [-1.,0.,1.]:
                    sv[j]=val
                    yield flip(.5+.5*w*sv,l),.5+.5*sv
            else:
                yield flip(.5+.5*w*sv,l),.5+.5*sv
        p=target


def check():
    rng=np.random.default_rng(618)
    gates=set()
    steps=points=changed=0
    for tag in decode():
        U=tuple(int(form(tag,a,b)) for a,b in product([0,1],repeat=2))
        gates.add(U)
        for k in [2,3,4,8,16,32]:
            for trial in range(48):
                a,b=rng.uniform(0,1,(2,k))
                if trial%3==1:
                    a,b=(np.round(u*2)/2 for u in [a,b])
                if trial%3==2:
                    b[:]=.5
                q=pay(U,a,b)
                ix,order=rank(q)
                z=np.linspace(.25,.75,k)[order]
                eps=.999*rng.uniform(.01,1.)/(200*k**3)
                rho=10*k*eps
                tau=8*rho
                gap=2*(rho+eps*k*k/(k-1))
                y=q*(1-tau)+tau*z
                c,d=perturb(tag,a,b,y)
                assert max(np.max(abs(a-c)),np.max(abs(b-d)))<np.sqrt(2*tau)+1.e-11
                assert np.max(abs(pay(U,c,d)-y))<1.e-10
                changed+=1
                if trial%6!=0:
                    a,b,q=c,d,y
                if min(q.min(),1-q.max())<=rho or np.ptp(q)<=8*k*eps:
                    continue
                cuts=np.diff(q[ix])>gap
                for u,v in path(tag,a,b,q,z,order):
                    steps+=1
                    assert np.max(np.abs(np.r_[u,v]-.5))<.5+1.e-10
                    w=pay(U,u,v)
                    assert min(w.min(),1-w.max())>rho and np.ptp(w)>8*k*eps
                    assert min(np.diff(w[ix]))>-1.e-10
                    assert np.all(np.diff(w[ix])[cuts]>gap)
                assert np.max(abs(w-z))<1.e-10
                points+=1
    assert len(gates)==14
    print(changed,'perturbations',points,'paths',steps,'positions')
    total=0
    for k in range(2,9):
        eps=1/(200*k**3)
        z=np.linspace(.25,.75,k)
        for v in permutations(z):
            r=np.array(v)*(.25/z)-.25
            cash=np.maximum(r,0).mean()-max(0,r.mean())
            bias=(10*k+1)*eps
            fee=1/(12*k*(k-1))
            if np.array_equal(z,v):
                assert cash+bias<fee
            else:
                assert cash-bias>fee
            total+=1
    print(total,'queries')


if __name__=='__main__':
    check()

"""Independent fee and action enumeration for a retained file of signs."""
from itertools import product
import numpy as np
from scipy.linalg import hadamard
from scipy.special import xlogy


def entropy(x):
    return -np.sum(xlogy(x,x),axis=-1)/np.log(2)


def signs(n):
    return np.array(list(product([-1,1],repeat=n)))


def check(n,channel,rng,binary_flip=False):
    x=signs(n)
    mass=channel.mean(0)
    post=channel.T/(mass[:,None]*len(x))
    mutual=n-mass@entropy(post)
    m=post@x
    Q=mass@(m*m).mean(1)
    W=mass@np.abs(m).mean(1)**2
    def f(z):
        s=np.sqrt(np.clip(z,0,1))
        return 1-entropy(np.stack([.5+.5*s,.5-.5*s],-1))
    assert mutual/n>=f(Q)-2.e-12
    assert (mass@((m*m-Q)**2).mean(1)
            <=12*np.log(2)*(mutual/n-f(Q))+2.e-11)
    if binary_flip:
        assert abs(Q-W)+abs(mutual/n-f(Q))<1.e-10
    # Enumerate each actual operating condition and compare executing from
    # the compressed file with executing from a customer's original.
    U=x.copy()
    pays=np.zeros((len(x),len(U),2*n))
    for j in range(n):
        for c,t in enumerate((-1,1)):
            pays[:,:,2*j+c]=np.outer(x[:,j]==t,U[:,j]==t)
    before=np.maximum(.5,pays.mean(2))
    student=np.einsum('ix,xyt->iyt',post,pays)
    default=np.maximum(.5,student.mean(2))
    true=np.maximum(.5,pays).mean(2)-before
    act=np.maximum(.5,student).mean(2)-default
    price=post@true
    # At the optimal cutoff c, uniform cost has conditional mean c/2.
    settle=lambda c:4*c*(c-c/2)
    err=max(abs(mass@settle(price).mean(1)-(1+Q/n)/32),
            abs(mass@settle(act).mean(1)-(W+Q/n)/32),
            abs((8*n*(price@U)/len(U))-m).max(),
            abs((8*n*(act@U)/len(U))-m).max())
    assert err<1.e-10
    if not binary_flip:
        sub=rng.integers(len(x),size=n+3)
        mu=rng.dirichlet(np.ones(len(sub)))
        gamma,_=direction(U[sub],mu)
        full=(settle(true[:,sub])@mu).mean()
        short=mass@(settle(price[:,sub])@mu)
        assert gamma*(1-Q)<=32*n*(full-short)+1.e-11
    return err


def direction(U,mu):
    v=np.array(list(product([-1,0,1],repeat=U.shape[1])))
    v=v[np.any(v!=0,axis=1)]
    ratios=((v@U.T)**2@mu)/np.sum(v*v,axis=1)
    j=np.argmin(ratios)
    return ratios[j],v[j]


def sharp(U,mu):
    n=U.shape[1]
    x=signs(n)
    gamma,v=direction(U,mu)
    # All original records apart from the attaining pair are retained.
    i=np.where(v!=0,v,1)
    j=i-2*v
    q=lambda a:np.mean(U==a[None,:],axis=1)*.25
    w=(q(i)+q(j))/2
    loss=2*mu@((q(i)-w)**2+(q(j)-w)**2)/len(x)
    m=(i+j)/2
    residual=2*(1-np.mean(m*m))/len(x)
    assert abs(32*n*loss-gamma*residual)<1.e-11
    return gamma,len(np.unique(U@x.T,axis=1).T)


if __name__=='__main__':
    rng=np.random.default_rng(19812)
    err=0.
    entries=ordinary=tight=0
    for n in range(1,7):
        x=signs(n)
        for j in range(30):
            C=rng.dirichlet(.3+np.ones(j%8+1),size=len(x))
            err=max(err,check(n,C,rng))
            U=x[rng.integers(len(x),size=2*n)]
            sharp(U,rng.dirichlet(np.ones(2*n)))
            ordinary+=1
        dims=np.sum(x[:,None,:]!=x[None,:,:],axis=-1)
        for p in (0.,.03,.125,.25,.4,.5):
            A=(p**dims)*((1-p)**(n-dims))
            err=max(err,check(n,A,rng,True))
            tight+=1
    D=np.c_[hadamard(4),[1,1,1,-1]]
    g,c=sharp(D,np.repeat(.25,4))
    print('four customers on five signs',g,c)
    assert g==.2 and c==32
    print('arbitrary files and panels',ordinary,'optimal channels',tight,'max error',err)

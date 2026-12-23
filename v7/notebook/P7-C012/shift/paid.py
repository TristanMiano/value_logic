"""P7-C012 · Codex GPT-6. Reconstruct office laws from pair-job bids.
Rows are distinct training histories. The user of the bids sees no counts.
"""
from pathlib import Path
import numpy as np
import torch as t
t.set_num_threads(1)


N=8
# Each workplace receives pair jobs consisting of one good and one bad site.
POS,NEG=np.array([(i,j) for i in range(0,N,2) for j in range(1,N,2)]).T
U=np.eye(N)
X=U[POS]+U[NEG]
INC=U[POS]-U[NEG]
MAP=np.linalg.pinv(INC)
TURN=np.roll(U,1,axis=1)
SEND=np.array([0,3,5])
GET=np.array([1,2,6])
HOLD=np.array([4,7])
SPLIT=U.copy()
SPLIT[SEND]=.5*(U[SEND]+U[GET])


def norm(x):
    return x/x.sum(-1,keepdims=True)


def spread(x):
    return np.exp(x-x.max(-1,keepdims=True))


def mix(p,k):
    return np.einsum('bi,bij->bj',p,k) if k.ndim==3 else p@k


def cases(rng,m):
    p=norm(np.exp(rng.uniform(-.8,.8,(m,N))))
    priority=np.exp(rng.uniform(-.85,.85,(m,N)))
    # New choice of target and held-out permutation are different per office.
    trial=norm(rng.exponential(1.,size=(m,N,N)))
    perm=U[np.argsort(rng.random((m,N)),axis=1)]
    return p,priority,trial,perm


def counts(rng,p,n):
    return np.stack([rng.multinomial(n,row) for row in p])


def office(rng,p,g,k,kind,n=16384,local=False):
    """Trial data enter only through counts and dividends. A second run
    supplies frequencies for an enacted stake or pairs for practice. k is
    the current assignment. local=True fixes only the reference archive.
    """
    if kind=='constant':
        u=mix(norm(p*p),k)
        return g*counts(rng,u,n)
    u=mix(p,k)
    sites=counts(rng,u,n)
    reference=p if (kind=='pair' and local) else u
    return g*sites*counts(rng,reference,n)


def true(p,g,k,kind,local=False):
    u=mix(p,k)
    if kind=='constant':return norm(g*mix(norm(p*p),k))
    a=p if (kind=='pair' and local) else u
    return norm(g*u*a)


def pairbid(w):
    return w[:,POS]/np.maximum(1e-18,w[:,POS]+w[:,NEG])


def earn(y,mass):
    # Gain from accepting below y against a uniform charge in [0,1].
    # Error against an informed bidder is the same weighted quadratic.
    amount=mass[:,POS]
    volume=amount+mass[:,NEG]
    return amount*y-volume*y.square()/2


def learn(seed,mass,width=12,depth=1,steps=320):
    rng=t.Generator().manual_seed(seed)
    m=len(mass)
    weights=t.tensor(norm(mass),dtype=t.float32)
    params=[]
    a=N
    for b in [width]*depth+[1]:
        params.extend([t.nn.Parameter((1.7 if b>1 else .5)*t.randn(m,a,b,generator=rng)/np.sqrt(a)),
                       t.nn.Parameter(.08*t.randn(m,1,b,generator=rng))])
        a=b
    features=t.tensor(X,dtype=t.float32).expand(m,-1,-1)
    def forward():
        x=features
        layers=[]
        for i in range(0,len(params),2):
            x=t.baddbmm(params[i+1],x,params[i])
            if i<len(params)-2:
                x=t.tanh(x)
                layers.append(x)
        return t.sigmoid(x[:,:,0]),layers
    opt=t.optim.Adam(params,lr=.03)
    for s in range(steps):
        if s==int(steps*.85):opt.param_groups[0]['lr']=.007
        opt.zero_grad(set_to_none=True)
        y,_=forward()
        objective=-earn(y,weights).sum()
        objective.backward()
        opt.step()
    with t.no_grad():
        y,rep=forward()
        ks=[]
        for x in rep:
            z=x-x.mean(1,keepdim=True)
            k=z@z.transpose(1,2)
            ks.append((k/k.square().sum((1,2),keepdim=True).sqrt().clamp(min=1e-9)).numpy())
    return y.numpy().astype(float),ks


def read(y,tick=.002):
    # The external reader sees submitted bids rounded independently of
    # the offer and no administrative probabilities.
    z=((y/tick).round()*tick if tick else y).clip(.001,.999)
    log=np.log(z/(1-z))
    a=log@MAP.T
    return a,np.abs(a@INC.T-log).mean(1)


def ratio(y0,y1,tick=.002):
    return read(y1,tick)[0]-read(y0,tick)[0]


def power(y0,split,tick=.002):
    d=ratio(y0,split,tick)
    return (d[:,SEND].mean(1)-d[:,HOLD].mean(1))/np.log(.5)


def invert(baseline,cycle,h=1.,tick=.002):
    x=read(baseline,tick)[0]
    v=ratio(baseline,cycle,tick)
    # u = centered h log p. Right multiplication by TURN shifts to the
    # destination of each row.
    u=v@np.linalg.pinv(TURN-U)
    prob=norm(spread(u/np.broadcast_to(h,(len(v),))[:,None]))
    return prob,norm(spread(x-u)),norm(spread(x))


def mae(x,y):
    return np.mean(abs(x-y),1)


def tv(x,y):
    return abs(x-y).sum(1)*.5


def transfer(baseline,cycle,h,k,tick=.002):
    alpha=np.broadcast_to(h,(len(cycle),))[:,None]
    p,g,w=invert(baseline,cycle,alpha[:,0],tick)
    return norm(g*mix(p,k)**alpha)

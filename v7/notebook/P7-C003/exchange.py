"""An independently computed two-sided market. No code from the grid process.
Physical spot utility, cutoffs and transfers are evaluated in batches.
P7-C003 · Codex (GPT-6).
"""
from itertools import product
import numpy as np

FEATURES=np.array(list(product((1.,-1.),repeat=4)))
N=12


def initial():
    return np.array([k*FEATURES[:,i]*.8 for j in range(2)
                    for i,k in product(range(3),(1.,-1.))])


def mean_others(q):
    return (q.sum(axis=-2,keepdims=True)-q)/(N-1)


def inner(x,y):
    return (x*y).mean(axis=-1)


def cut(values,c,h):
    # Threshold in terms of the buyer's idiosyncratic enjoyment.
    return np.clip(c-values,-h,h)


def bill(criterion,buyrule,c,h):
    # Chosen opportunities evaluated at actual present tastes.
    z=cut(buyrule,c,h)
    benefit=(h-z)/(2*h)
    return benefit*(criterion-c+.5*(z+h))


def other(p):
    return (p.sum(axis=-1)-np.diagonal(p,axis1=-2,axis2=-1))/(N-1)


def book(s,q,c=.25,M=20,h=1.,legacy=None):
    if legacy is None:
        legacy=s
    # Own net preference evaluated at legacy rather than candidate.
    own=inner(q-s,legacy-.5*(q+s))
    # Row i of each matrix carries deals assessed by i.
    norm=1./16.
    practiced=s.swapaxes(-1,-2)
    before=norm*(s@practiced)
    after=norm*(q@practiced)
    audiences=norm*(legacy@practiced)
    sell=M*c*other(cut(before,c,h)-cut(after,c,h))/(2*h)
    buy=M*other(bill(audiences,after,c,h)-bill(audiences,before,c,h))
    return own,sell,buy


def income(x,c=.25,M=20,h=1.):
    value=(x@x.swapaxes(-1,-2))/16.
    prob=(h-cut(value,c,h))/(2*h)
    receipts=M*c*other(prob.swapaxes(-1,-2))
    expense=M*c*other(prob)
    assert np.allclose(receipts.sum(axis=-1),expense.sum(axis=-1))
    return receipts.mean(axis=-1)


def joint(w,r):
    same=FEATURES[:,None]==FEATURES[None,:]
    core=np.prod(np.where(same,1.-.5*r,1.-r),axis=-1)/(2.-1.5*r)**4
    return (w[:,None]*w[None,:])*core


def draw(seed,name='last'):
    if name=='last':
        return FEATURES[:,3]
    if name=='one':
        return np.ones(16)
    return np.random.default_rng([seed,1]).choice(np.array([-1.,1.]),16)


def study(seed,w,rate=.5,eta=.25,opening=.01,length=256,c=.25,M=20,
          h=1.,audit=False,anchor=False):
    B=len(seed)
    base=initial()
    s=np.broadcast_to(base,(B,N,16)).copy()
    old=s.copy() if anchor else None
    K=np.stack([joint(u,rate) for u in w])
    random=np.stack([np.random.default_rng([k,11]).uniform(size=base.shape)
                    for k in seed])
    # An initial voluntary move of random size in each entry. No feedback about a destination.
    first=-np.sign(s)*opening*random
    state,logs=[],[]
    for j in range(length+1):
        want=s+(first if j==0 else eta*mean_others(s)@K)
        q=np.clip(want,-1.,1.)
        own,sales,copies=book(s,q,c,M,h,old)
        advantage=own+sales+copies
        agree=advantage>1.e-13
        oldvalue=inner(s,base)
        current=income(s,c,M,h) if audit else np.zeros(B)
        moved=np.where(agree[:,:,None],q-s,0.)
        # Check the performance of the joint move, judging new buyers
        # against the same neighbors they will actually have after revision.
        future=s+moved
        if audit:
            true=(s@future.swapaxes(-1,-2))/16.
            action=(future@future.swapaxes(-1,-2))/16.
            own_real=-.5*inner(moved,moved)
            buy_real=M*other(bill(true,action,c,h))
            norm=(s@s.swapaxes(-1,-2))/16.
            buy_old=M*other(bill(norm,norm,c,h))
            actual=income(future,c,M,h)-current+(own_real+buy_real-buy_old).mean(axis=1)
        else:
            actual=current
        outside=(abs(want)>1).any(axis=(1,2))
        unclipped=(np.abs(c-(s@s.swapaxes(-1,-2))/16.)<=h).all(axis=(1,2))
        contrary=((~agree)&(np.max(abs(q-s),axis=-1)>1.e-7)).any(axis=1)
        logs.append(np.stack((outside,~unclipped,contrary,agree.mean(axis=1),
                         (agree*advantage).mean(axis=1),actual,current),axis=1))
        s=future
        state.append(s.copy())
    return np.stack(state,axis=1),np.stack(logs,axis=1)


def check():
    X=initial()
    for r in (.1,.5,.8,1.):
        for w in (np.ones(16),FEATURES[:,3],draw(51,'random')):
            G=joint(w,r)
            for b in product((True,False),repeat=4):
                u=w*np.prod(FEATURES[:,b],axis=1)
                assert np.allclose(G@u,(r/(4-3*r))**sum(b)*u)
    z=np.random.default_rng(717)
    for j in range(100):
        s=z.uniform(-.6,.6,(N,16))
        d=z.uniform(-.1,.1,s.shape)
        gain=sum(book(s,s+d))
        A=(d@s.T)/16.
        predicted=2.5*inner(d,mean_others(s))-.5*inner(d,d)-5*other(A*A)
        assert np.allclose(gain,predicted)


if __name__=='__main__':
    check()

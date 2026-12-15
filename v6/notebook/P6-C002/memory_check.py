"""Independent enumeration of plans, label interchange and hidden depth example."""
from memory_test import *
from itertools import product


def hand(q,t):
    # First option decline, second accept. Revenues expressed over safe payment.
    no=[0.,(q[0]+q[1])/2-t]
    yes=[.5*(a*(q[0]-t)+b*(q[1]-t)) for a,b in product([0,1],repeat=2)]
    return max(no),max(yes)


def oracle(q,b,p,fee):
    pay=np.zeros(4)
    for t,bid in zip(TS,b):
        prior,perfect=hand(q,t)
        ask=perfect-prior
        skip=(sum(q)/2-t)*(sum(p)>2*t)
        hear=.5*sum((x-t)*(y>t) for x,y in zip(q,p))
        breaks=sorted({0.,min(ask,fee),min(bid,fee),fee})
        for lo,hi in zip(breaks,breaks[1:]):
            f=(lo+hi)/2
            actual=(hear-f if bid>f else skip)-prior
            exact=max(ask-f,0.)
            same=ask-f if bid>f else 0.
            pay+=np.array([actual,exact,exact-same,same-actual])*(hi-lo)/fee
    return pay/len(b)


def receipt(q):
    return np.array([[b-a for a,b in [hand(r,t)]] for r in q for t in TS]).reshape(len(q),-1)


def at(x,y,u):
    return np.array([[sum((p if i else 1-p)*(r if j else 1-r)*table[2*i+j]
                       for i,j in product([0,1],repeat=2)) for p,r in zip(a,b)]
                     for a,b,table in zip(x,y,u)])


def check(n=256,seed=247):
    rng=np.random.default_rng(seed)
    x,y,U=inputs(rng,n)
    q=at(x,y,U)
    assert np.allclose(q,expected(x,y,U))
    assert np.allclose(q[:,::-1],at(x[:,::-1],y[:,::-1],U))
    assert np.allclose(1-message(x)[:,::-1],message(x[:,::-1]))
    assert np.allclose(receipt(q),receipts(q))
    assert np.allclose(receipt(q),receipt(q[:,::-1]))
    assert np.all(np.minimum(U,1-U).max(1)>=.225)
    for j in [0,1]:
        marker=np.tile(np.eye(2)[j],(n,1))
        vals=[]
        for gate in ELICIT:
            y0=at(q,marker,np.tile(gate,(n,1)))
            vals.append(4*receipt(y0)[:,MID])
        assert np.allclose(vals[0],q[:,j])
        assert np.allclose(vals[1],1-q[:,j])
    # Check every accounting field for arbitrary and near-optimal decisions.
    largest=0.
    for p,b in [(rng.random(q.shape),rng.random((n,len(TS)))*.25),(q,receipts(q)),
                (q[:,::-1],receipts(q))]:
        bill=profit(q,b,p)
        expected_bill=np.mean([oracle(a,c,d,FMAX) for a,c,d in zip(q,b,p)],0)
        diff=abs(expected_bill-np.array([bill[k] for k in ['gain','max','ask','use']]))
        largest=max(largest,diff.max())
        assert largest<1.e-12
    print(n,'paired tasks. Integrated payoff maximum residual',largest)
    # Check different interpretation of hidden states for every assignment of
    # named bits to three leaves in the unequal-depth example.
    k=bad=fixed=visible=0
    for X in product([0.,1.],repeat=6):
        a,b,c=np.array(X).reshape(3,2)
        F=lambda r,s:(r*s)[::-1]
        correct=a*b*c
        short=F(F(a,b),c)
        padded=F(F(a,b),F(c,np.ones(2)))
        k+=1
        bad+=int(any(short!=correct))
        fixed+=int(all(padded==correct))
        visible+=int(np.ptp(short)!=np.ptp(correct))
        assert np.array_equal(short,a*b*c[::-1])
    print(k,'triples, wrong',bad,'visible in price',visible,'exact after padding',fixed)
    assert fixed==k


if __name__=='__main__':
    check()

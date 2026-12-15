"""Independent checks on the single-buyer economic calculations and query protocol."""
from itertools import product
import numpy as np
from office import expected,expense,settle,examples,logical_data,record,TABLES


def enum(a,b,U,c,h):
    total=0
    conditional=[0,0]
    for shock in (-1,1):
        shift=h[0]*shock
        for j in (0,1):
            x=np.array([1-a[j],a[j]])
            y=np.array([1-b[j],b[j]])
            gain=0.
            for u,v in product([0,1],repeat=2):
                gain+=x[u]*y[v]*(U[2*u+v]-c[j]-shift)
                conditional[j]+=x[u]*y[v]*U[2*u+v]/2
            total+=.25*max(0.,gain)
    without=sum(.5*max(0.,np.mean(conditional)-c.mean()-h[0]*s) for s in (-1,1))
    return np.array(conditional),total-without,without


def plans(y,q,c,h,fee,quote):
    # Knowing the answer gives four possible actions indexed by report and shock.
    # Declining leaves two actions. Enumerate all deterministic contingent plans.
    scores={}
    for buy in [0,1]:
        for schedule in product([0,1],repeat=2*(1+buy)):
            key=(buy,schedule)
            pay=-fee*buy
            for j,shock in enumerate([-1,1]):
                for report in [0,1]:
                    pay+=.25*(y[report]-c[report]-h[0]*shock)*schedule[j*2+report if buy else j]
            scores[key]=pay
    d=tuple(int(q[reply]-c[reply]-h[0]*s>0) for s in [-1,1] for reply in [0,1])
    z=tuple(int(q.mean()-c.mean()-h[0]*s>0) for s in [-1,1])
    baseline=max(v for (i,p),v in scores.items() if i==0)
    take=int(quote>fee)
    gain=scores[(take,d if take else z)]-baseline
    same=max(v for (i,p),v in scores.items() if i==take)
    return np.array([max(scores.values())-baseline,gain,max(scores.values())-same,same-baseline-gain])


def check():
    rng=np.random.default_rng(853)
    x,y,c,h,_=examples(rng,8192)
    assert np.all(np.minimum(x[:,4:],1-x[:,4:]).max(1)>=.225)
    assert np.all(np.max(abs(c-np.array([0,2])),axis=1)>.13)
    # Reconstruct old prices from each allowed pair of conditional rates.
    for j in [0,2]:
        phi=x[:,j:j+2]
        rates=np.c_[1-phi[:,0],phi[:,1]]
        old=(rates+[0.,2.])/3
        for i in [0,1]:
            t=(i+1)/3
            before=np.maximum(t,old.mean(1))
            after=np.maximum(t,old).mean(1)
            assert np.allclose(6*(after-before),phi[:,i])
    n=512
    a,b,U,c,h,fee=logical_data(rng,n)
    Y=expected(a,b,U)
    reference=[enum(*args) for args in zip(a,b,U,c,h)]
    error1=np.max(abs(Y-np.array([v[0] for v in reference])))
    error2=np.max(abs(expense(Y,c,h)-np.array([v[1] for v in reference])))
    for j in [0,1]:
        guard=np.tile([0.,2.],(n,1))
        if j:
            guard=guard[:,::-1]
        assert np.allclose(2*expense(Y,guard,np.zeros_like(h)),Y[:,j])
    q=rng.random((n,2))
    w=rng.random(n)*.12
    truth=np.array([plans(*args) for args in zip(Y,q,c,h,fee,w)]).mean(0)
    result=settle(Y,c,h,q,w,fee)
    error3=np.max(abs(np.array([result[k] for k in ('oracle','profit','acq','use')])-truth))
    assert max(error1,error2,error3)<1.e-12
    truth={'AND':lambda a,b:a*b,'OR':max,'XOR':lambda a,b:int(a!=b),
           'NAND':lambda a,b:1-a*b,'LEFT':lambda a,b:a,'RIGHT':lambda a,b:b,
           'IMPLIES':lambda a,b:int(a<=b),'NOT':lambda a,b:1-a}
    for name,fn in truth.items():
        assert np.all([fn(a,b)==TABLES[name][2*a+b] for a,b in product([0,1],repeat=2)])
    print('8192 exclusions and old price pairs per event, 512 plan sets and eight gates')
    print('max errors means, prices and economic decomposition',error1,error2,error3)


if __name__=='__main__':
    check()

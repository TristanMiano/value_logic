"""Evidence for physical wiring from the fees on actual purchases alone."""
import numpy as np
from scipy.special import logsumexp
from scipy.stats import binom
from routing_from_reservations import ring_panel


def sample_archive(rng,offers,returned,priced,trials):
    t=rng.binomial(offers,returned,size=(trials,len(returned)))
    h=rng.binomial(t,priced)
    return t,h


def certify(total,high,universe,truth,graph,shape_rate):
    probs=shape_rate[universe]
    # Each successful bid names its fee. Count-only factors cancel from conditional LRs.
    score=high@np.log(probs).T+(total-high)@np.log1p(-probs).T
    logweight=score-logsumexp(score,axis=1,keepdims=True)
    threshold=1/(1+20*(len(universe)-1))
    keep=logweight>np.log(threshold)
    size=keep.sum(axis=1)
    compulsory=(keep.astype(float)@(1-graph).astype(float))==0
    income=(compulsory*(truth-.5)).mean(axis=1)
    return [(size==1).mean(),np.median(size),(~keep[:,0]).mean(),income.mean()]


def main():
    _,_,archive,graphs,_=ring_panel()
    p=np.array([4381,3595,3202,3102,2757,3215,2645])/32256
    hi,lo=binom.cdf(81,1024,p),binom.cdf(88,1024,p)
    theta=hi/(hi+lo)
    idx=np.flatnonzero(np.all((archive==6)==(archive[0]==6),axis=1))
    rates=[hi[archive[i]] for i in idx[:2]]
    same=np.minimum(*rates)
    training=same/rates[0]
    assert np.allclose(training*rates[0],(same/rates[1])*rates[1])
    q=training*(lo[archive[0]]+hi[archive[0]])/2
    rng=np.random.default_rng(208933)
    # 1,024 independent populations for each horizon; only the within-arm price is retained.
    for n in (128,1024,8192,65536):
        total,high=sample_archive(rng,n,q,theta[archive[0]],1024)
        print("opportunities per start, mean purchases filed",n,round(total.sum(axis=1).mean(),1))
        for ids in [idx,np.arange(len(archive))]:
            out=certify(total,high,archive[ids],graphs[0],graphs[ids],theta)
            print("  possible",len(ids),"singleton fraction / median remaining / false exclusion / income on guaranteed links",
                  np.round(out,6).tolist())


if __name__=="__main__":
    main()

"""Calendar-time exposure when a rational owner can pay to hide an old grade."""
import argparse
import numpy as np
from scipy.special import betainc, expit


A = .3
HORIZONS = np.array([100, 10000, 1000000])


def posterior_means(n, hits, binary):
    if binary:
        return expit(hits*np.log(.5/.8) + (n-hits)*np.log(.5/.2))
    # The signed success rate is uniform on [.5,.8]. Its posterior is a truncated beta.
    alpha, beta = hits+1, n-hits+1
    mass = betainc(alpha,beta,.8)-betainc(alpha,beta,.5)
    first = alpha/(alpha+beta) * (betainc(alpha+1,beta,.8)-betainc(alpha+1,beta,.5))
    if np.any(mass<=0):
        raise ArithmeticError("Truncated-beta tails require log-domain evaluation on this path.")
    return (.8-first/mass)/A


def one_path(rng, capacity=24000):
    signed = rng.random(capacity) < .8     # true world has no causal display effect
    n = np.arange(capacity+1)
    hits = np.r_[0,np.cumsum(signed)]
    waits, prices = rng.random((2,capacity))
    results = []
    for binary in (True,False):
        mean = posterior_means(n,hits,binary)
        assert np.all((mean>=-1e-10) & (mean<=1+1e-10))
        prob = mean[:-1]/2
        with np.errstate(divide="ignore",over="ignore"):
            duration = np.ceil(np.log(waits)/np.log1p(-prob))
        duration[prob==0] = np.inf
        dates = np.cumsum(np.minimum(duration, HORIZONS[-1]+1).astype(np.int64))
        if dates[-1]<=HORIZONS[-1]:
            raise RuntimeError("Increase capacity to cover the final calendar horizon.")
        count = np.searchsorted(dates,HORIZONS,side="right")
        costs = np.r_[0,np.cumsum(A*mean[:-1]*prices)]
        results.append(np.column_stack((count,mean[count],costs[count])))
    return results


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--paths",type=int,default=256)
    args=parser.parse_args()
    rng = np.random.default_rng(2080226)
    results=np.array([one_path(rng) for _ in range(args.paths)])
    for j,tag in enumerate(('two point','continuum')):
        for i,h in enumerate(HORIZONS):
            print(tag,'date',h,'median sealed cases, posterior causal share, cumulative actual fees',
                  np.round(np.median(results[:,j,i,:],axis=0),7).tolist(),
                  'count 10th/90th percentiles',np.percentile(results[:,j,i,0],[10,90]).tolist())
    d0 = .8*np.log(.8/.5)+.2*np.log(.2/.5)
    d1 = .5*np.log(.5/.8)+.5*np.log(.5/.2)
    print('KL per signed sealed job under track / make',d0,d1,
          'two-point limiting seals / log(calendar time) under track',1/d0)


if __name__=='__main__':
    main()

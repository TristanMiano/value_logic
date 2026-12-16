"""Hold the whole experience fixed while changing accounting periods and disclosure."""
from pathlib import Path
import sys
import numpy as np
from renewal import state, BANDS, MASS, act
from settlement import SIGNS, projection, ridge
from school import save

N=6144
M=384
ORDER=[6,12,24,48,96,192,384,768,1536,3072,6144]
MEANS=state(-.18)[1][0,1]  # pro-success buyer commissions H
PROB=MASS[None,:]*np.ones((2,1))*.5
PRIOR=np.array([[.33,.8],[.33,.8]])
PRIOR_N=48.*PROB
RULES={
    'counts':np.zeros((2,2)),
    'blind':np.array([[.2,.8],[.2,.8]]),
    'ordinary':PRIOR,
    'probe':np.array([[1.,1.],[0.,1.]]),
    'linked':PRIOR,
}


def value(threshold):
    return (act(threshold,MEANS)*PROB).sum((-1,-2))


def experiment(exact,seed,size):
    # Each group of six jobs is a multinomial split over the four cells.
    # Use binomial thinning within cells to couple all reports on one file.
    rng=np.random.default_rng(seed)
    base=(size,N//6,2,2)
    if exact:
        n=np.broadcast_to(np.rint(6*PROB).astype(int),base)
    else:
        n=rng.multinomial(6,PROB.ravel(),size=base[:2]).reshape(base)
    w=rng.binomial(n,MEANS)
    # Build a histogram of within-band acceptance fractions on one file.
    levels=np.unique(np.concatenate([
        np.clip(2*(v-BANDS),0.,1.).ravel() for v in RULES.values()]))
    levels=np.unique(levels.round(9))
    def cumulative(y):
        cur=np.zeros_like(y)
        d={0.:cur}
        for x,z in zip(levels,levels[1:]):
            cur=cur+rng.binomial(y-cur,min(1.,(z-x)/(1-x)))
            d[z]=cur
        return d
    wins=cumulative(w)
    lost=cumulative(n-w)
    for rule,threshold in RULES.items():
        rate=np.clip(2*(threshold-BANDS),0.,1.).round(9)
        successes=np.zeros_like(n)
        bought=np.zeros_like(n)
        for r in levels:
            successes[:,:,rate==r]=wins[r][:,:,rate==r]
            bought[:,:,rate==r]=(wins[r]+lost[r])[:,:,rate==r]
        economic=value(PRIOR if rule=='counts' else threshold)
        for m in ORDER:
            a=lambda arr:arr.reshape(size*N//m,m//6,2,2).sum(1)
            cells=a(n)
            yes=a(w)
            amount=a(bought)
            gross=a(successes).sum((1,2))
            k,sc=projection(cells,yes[:,1].sum(1),yes[:,:,1].sum(1),
                            yes.sum((1,2)),amount,gross)
            if rule=='linked':
                k,sc=np.zeros_like(k),yes
            if rule=='probe':
                assert np.allclose(sc,yes) and np.allclose(k,0)
            total=lambda arr:arr.reshape(size,N//m,*arr.shape[1:]).sum(1)
            nn=total(cells)
            z=total(k)
            # Estimate ratio of expectations with known population denominator.
            frac=1.-z*(1./PROB).sum()/N
            eff,s=ridge((nn+PRIOR_N)[:,None],(total(sc)+PRIOR*PRIOR_N)[:,None],
                         z[:,None])
            v=(s/eff)[:,0]
            error=((v-MEANS)**2*PROB).sum((1,2))
            outcome=value(v)
            yield (exact,rule,m),np.column_stack([frac,z,error,
                      np.full(size,value(MEANS)-economic),
                      value(MEANS)-outcome,outcome-value(PRIOR)])


def results():
    panels={}
    for exact in (False,True):
        for j in range(M//32):
            for key,values in experiment(exact,33114+j,32):
                panels.setdefault(key,[]).append(values)
    for (exact,rule,m),arr in panels.items():
        d=np.concatenate(arr)
        e=d.mean(0)
        yield dict(fixed=int(exact),rule=rule,m=m,reports=N//m,
                   fraction=e[0],scaled=m*e[0],lost=e[1],mse=e[2],
                   initial_loss=e[3],next_loss=e[4],improve=e[5],
                   se_loss=d[:,4].std(ddof=1)/np.sqrt(M))


if __name__=='__main__':
    save(Path(sys.argv[1])/'account_size.csv',results())

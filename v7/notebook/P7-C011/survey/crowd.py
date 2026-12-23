"""Ancestry and active review as tests of price persistence. Vectorized multinomial chains."""
from residents import *


def rnd(seed,idx):
    return np.random.default_rng([idx,seed])


def crowd(seed,n,rep,t,x=.05,u=.09,steps=1600,mode="full",do=None):
    # mode: full (demography), exact (conditional proportions), review (only reviewer noise),
    # seed (only total-price noise), dormant (only noise in reviewers with zero bid).
    S,U=constants()
    K=17.
    assert mode in ['full','exact','review','seed','dormant']
    # a,c,p count high financial, all financial, all high, respectively.
    c,p,a=[np.full(rep,float(round(n*q))) for q in (u/t,x,x*u)]
    g1,g2,g3=rnd(seed,70),rnd(seed,80),rnd(seed,90)
    init_c=c.copy()
    best=np.ones(rep)
    min_c=c.copy()
    total=np.zeros(rep)
    small=np.full(rep,steps+1)
    full=np.full(rep,steps+1)
    samples={}
    for j in range(steps):
        b=p-a
        total+=U*a+S*b
        small[(p==0)&(small>j)]=j
        full[(p/n>.8)&(full>j)]=j
        if j in [0,1,2,20,50,100,200,400,800]:
            samples[j]=np.array([p/n,c/n,a/n])
        if j<101:
            min_c=np.minimum(c,min_c)
            best=np.minimum(best,p/n)
        # Lower t from the next set of births, if an assignment intervenes.
        if do and j==do[0]:
            t=do[1]
        weight=K*n+U*a+S*b
        C=(K*c+U*a)/weight
        X=(K+S)*b/weight
        # It is possible that the entire population is steadfast and high.
        high=t*C
        low=np.divide(C*(1-t*X),1-X,out=np.zeros(rep),where=X<1.-1.e-13)
        assert low.min()>=-1.e-9 and low.max()<=1+1.e-8 and X.max()<=1+1.e-9
        low=np.clip(low,0.,1.)
        X=np.clip(X,0.,1.)
        if mode in ['full','seed','dormant']:
            p=g1.binomial(n,X).astype(float) if mode!='dormant' else X*n
        else:
            p=X*n
        if mode=='full':
            a=g2.binomial(p.astype(np.int64),high).astype(float)
            c=a+g3.binomial(n-p.astype(np.int64),low)
        elif mode=='seed' or mode=='exact':
            a=p*high
            c=a+(n-p)*low
        else:
            # Formula for fractional slots: independently sample the integer slots,
            # and assign the remaining fraction its conditional mean.
            ip=p.astype(np.int64)
            a=p*high if mode=='dormant' else g2.binomial(ip,high)+(p-ip)*high
            iz=(n-p).astype(np.int64)
            c=a+g3.binomial(iz,low)+(n-p-iz)*low
        if mode in ['review','dormant']:
            # Beyond the resolution of one site, these deterministic masses may
            # persist. These arms diagnose a transient, not finite extinction.
            assert (c<=n+1.e-4).all() and (p>=0).all()
    frame=pd.DataFrame(dict(world=np.arange(rep),seed=seed,n=n,mode=mode,
        last=p/n,keep=(p/n>.8).astype(int),empty=(p==0).astype(int),
        area=total/steps/n,c0=init_c/n,review=c/n,lowest=min_c/n,
        floor100=best,down=small,up=full))
    for k in samples:
        frame[f'x{k}'],frame[f'c{k}'],frame[f'a{k}']=samples[k]
    return frame


if __name__=='__main__':
    for n in [2000,8000,32000,128000,512000,2048000]:
        for t in (.12,.60):
            for mode in (['full','seed'] if t==.6 else ['full']):
                y=crowd(5,n,256,t,steps=1400,mode=mode)
                print(n,t,mode,*np.round(y[['keep','empty','area','x100']].mean(),4),flush=True)

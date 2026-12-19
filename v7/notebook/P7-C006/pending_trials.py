"""Forecast the same underlying preferences at different levels of expertise."""
from pending import *
import scipy.linalg as la

EPOCH=(8,128,2048,32768)
LABELS=('balanced','unequal')
TAGS=('local','origin','random','greedy','repeat','broad','mixed')
ONE=np.flatnonzero(CLOSURE)
JUMP=np.flatnonzero(np.all(MID==[1.,0.,0.],axis=1)&np.all(abs(THERE)==[2,0,0],axis=1))
QUAD=np.column_stack([FINAL,FINAL**2,FINAL*np.roll(FINAL,1,1)]).astype(float)
EARLY=BLANK@U
# All parties can know the reference cost; price offers are centered on it.
HARD=np.flatnonzero(~CLOSURE)
assert len(JUMP)==1


def laws(seed,arm):
    g=np.random.default_rng([9874,seed])
    row=g.uniform(.70,.90)
    p=np.roll(np.eye(D),1,1)
    if g.integers(2):p=p.T
    tilt=g.uniform(.12,.28)
    k=int(g.integers(3))
    z=np.full(D,row)
    if arm:z[k]-=tilt
    p=p*z[:,None]+p.T*(1.-z[:,None])
    h=g.random((D,EPOCH[-1],1))
    steps=(h>p.cumsum(-1)[:,None,:]).sum(-1)
    for age in EPOCH:
        a=np.eye(D)[steps[:,:age]].sum(1)
        yield age,p,(a+1/3)/(age+1)


def make_designs(m,g):
    # Local book, one very short or one or more adaptively placed probes,
    # all based on beliefs alone. The observer can never use a true cost
    # or price for question selection.
    yield 'local',ONE
    yield 'origin',np.r_[ONE,JUMP]
    yield 'random',np.r_[ONE,g.choice(HARD,size=1)]
    z=m[ONE]
    pinv,_,rank,_=decompose(z)
    covariance=pinv@pinv.T
    # One exact step of experimental design. If there is a missing
    # direction, ask its most informative question first.
    if rank<F-1:
        _,null,_,_=decompose(z)
        chosen=((m@null)**2).sum(-1).argmax()
    else:
        w=m@covariance
        projected=w[:,DELIVERY[:,0]]
        reduction=projected.var(axis=1)/(1+(w*m).sum(-1))
        chosen=reduction.argmax()
    yield 'greedy',np.r_[ONE,chosen]
    yield 'repeat',np.tile(ONE,2)
    # Same count as local, include a difference basis by rank-revealing QR.
    # Then 33 rows on which the basis is least precise.
    _,_,order=la.qr(m.T,mode='economic',pivoting=True)
    start=order[:F-1]
    residual=np.setdiff1d(np.arange(len(m)),start)
    leverage=np.sum((m[residual]@np.linalg.pinv(m[start]))**2,-1)
    broad=np.r_[start,residual[leverage.argsort()[-(len(ONE)+1-F):]]]
    yield 'broad',broad
    # A second bank of questions, chosen to match the doubled local count.
    yield 'mixed',np.r_[ONE,broad]


def predict_error(y,truth=EARLY):
    return (abs(np.clip(y-EARLY,-.5,.5)-np.clip(truth-EARLY,-.5,.5))).mean()


def root(v):
    return np.sqrt(np.mean(v*v))


def assess(m,prices,indices,noise,rough):
    r=m[indices]
    y=prices[indices]+noise[:len(r)]
    inst=r@rough+noise[:len(r)]
    plus,null,k,least=decompose(r)
    label=BLANK@rough
    scoring=BLANK@plus
    quad=(BLANK@QUAD)@np.linalg.pinv(r@QUAD)
    miss=np.max(abs(BLANK@null),axis=-1)
    amp=root(np.sqrt(np.sum(scoring**2,-1)))
    est=scoring@y
    smooth=quad@y
    # Fit a small residual on top of a quadratic using a fixed regularizer.
    # Solve regularized least squares toward the same data's smooth fit.
    proj=r@QUAD
    reg=np.linalg.solve(r.T@r+.025*np.eye(F),r.T)
    fused=quad+(BLANK@reg)@(np.eye(len(r))-proj@np.linalg.pinv(proj))
    # Transfer to cancellation. Keeping the entire original price instead
    # models an evaluator with the premium retained as a direct judgment.
    return dict(n=len(r),rank=k,identified=(miss<1.e-7).mean(),
       exact_error=root(scoring@prices[indices]-EARLY),least=least,
       log_noise=np.log10(amp),log_rmse=np.log10(root(est-EARLY)),
       tail=amp>100,arbitrary=predict_error(est),smooth=predict_error(smooth),
       fused=predict_error(fused@y),hard=predict_error(scoring@inst,label),
       hard_smooth=predict_error(quad@inst,label),hard_fused=predict_error(fused@inst,label),
       utility_error=root((plus@y-U)-(plus@y-U).mean()),
       current=predict_error(est,prices),
       query_size=DIST[indices].mean(),after_clean=root(r@U-prices[indices]))


def linked(a):
    p,mat=bids(a)
    a0=RING
    b0=np.roll(a0,-1,axis=0)
    x=(a0+b0)/2
    rate=((x+.1*x@influence(a).T)*(a0-b0)).sum(-1)
    assert np.all(np.isfinite(rate))
    return p,mat,max(rate.min(),-rate.max())


def single(seed,long=False):
    rng=np.random.default_rng([446,seed])
    noise=SIGMA*rng.normal(size=2*len(ONE))
    rough=U+rng.uniform(-.23,.23,F)
    rows=[]
    for j,arm in enumerate(LABELS):
        for age,p,a in laws(seed,j):
            bid,m,loop=linked(a)
            correct,matched=bids(p)
            # Optimal pre-receipt score cannot fit arbitrary edge prices.
            # Match all unordered pairs by their antisymmetric column average.
            price=np.zeros((S,S))
            price[X,Y]=bid;price[Y,X]=-bid
            prior=price.mean(1)
            residual=root(bid-(prior[X]-prior[Y]))
            old=predict_error(bid)
            # Equal prior, noisily observe the willingness to pay after one waiver.
            # Gaussian error and observed prices are in fixed credit units.
            from scipy.special import ndtr
            lift=abs(bid-EARLY)
            one=ndtr(-lift/(2*SIGMA))
            info=dict(block=seed,arm=arm,age=age,ordinary=root(correct-bid),
                xerror=root(influence(a)-influence(p)),cycle=loop,closed=loop>.02,
                scalar_error=residual,repeat_error=old,balanced_error=(one.mean()),
                simple_error=one[ONE].mean(),best_error=one.min(),
                known_law=root(matched[ONE]@U-bid[ONE]))
            if long:print(info)
            for name,idx in make_designs(m,np.random.default_rng([seed,873])):
                if name in ['random','origin','repeat','mixed'] and age not in [8,32768]:continue
                r=assess(m,bid,idx,noise,rough)
                rows.append(dict(**info,book=name,**r))
    return rows


def launch(home,first,count,chunk):
    from time import perf_counter
    home.mkdir(exist_ok=True,parents=True)
    for i in range(first,first+count,chunk):
        dest=home/f'codings_{i}.csv'
        if dest.exists():continue
        start=perf_counter()
        results=[r for n in range(i,i+chunk) for r in single(n)]
        table(home,f'pressure_{i}',results)
        (home/'tables'/f'pressure_{i}.csv').replace(dest)
        print(i,round(perf_counter()-start,1),flush=True)


if __name__=='__main__':launch(Path(sys.argv[1]),*map(int,sys.argv[2:]))

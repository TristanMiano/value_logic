"""What can the old market force with a given price for truth?
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from reports import FACT,MARK,TRUE,FALSE
from bundle import JOBS,N
from bundle_stats import compound
from report_stats import LIMIT,actual,gap,regret
from measure import table


def mixed_lower(s,c=.30):
    # For a comparison of T or F to j, same private difference, bids
    # separated by s/2. Use both directions and all nonspecial j.
    other=np.delete(.2*MARK.astype(float),[TRUE,FALSE])
    openjob=gap(actual(1,1)[:1]).ravel()
    # Also use T-F and F-T as one pair separated by s. No overlap.
    x=np.r_[other,-other,0.]
    d=.5*(x[:,None]+openjob[None,:])
    h=np.maximum(0.,np.minimum(abs(d)-c,LIMIT-abs(d)))
    factor=np.full_like(x,.5)
    factor[-1]=1.
    # Each term is the sum of losses of the two affected comparisons.
    e=(np.asarray(s)[:,None,None]*factor[None,:,None])**2/2.
    val=np.minimum(e,h[None]**2).sum((1,2))
    return val/(16**4*4*(LIMIT-c))


def test(s,c=.30):
    x=actual(1,0)[:1]
    y=x.copy()
    y[:,TRUE]+=.5*s
    y[:,FALSE]-=.5*s
    d=gap(x).reshape(1,256)
    b=gap(y).reshape(1,256)
    a=gap(actual(1,1)[:1]).reshape(1,256)
    def plus(w,z):
        return .5*(w[:,:,None]+z[:,None,:])
    single=regret(gap(y),gap(x),c)[0]
    mixed=regret(plus(b,a),plus(d,a),c)[0]
    like=.5*regret(plus(b,b),plus(d,d),c)[0]
    changed=(abs(plus(b,b)-plus(d,d))>1.e-10)&(abs(plus(b,b))>c+1.e-10)
    count=int(changed.sum())
    assert abs(single)<1.e-16 and count==8
    predicted=.5*(8/16**4)*(s/4)**2/(4*(LIMIT-c))
    assert abs(like-predicted)<1.e-15
    lower=mixed_lower([s],c)[0]
    assert mixed>=lower>like>0
    return dict(s=s,single=single,offenses=count,like=like,closed=like*2,
            mixed=mixed,lower=lower,ratio=lower/like,exposure=mixed/like)


def sanity():
    # Random arbitrary quotes including saturation of both fee strips.
    rng=np.random.default_rng(250199)
    for scale in [.08,.5,2.,10.]:
        q=rng.normal(size=(2*N,2,16,2))*scale
        got=compound(q,1,.30)['mixed']
        # compound compresses identical lessons. Here individual scores may
        # differ, so collapse using same representative for identical inputs.
        _,ids,rev=np.unique(np.stack([MARK,FACT],1),axis=0,return_index=True,return_inverse=True)
        q=q[:,:,ids[rev]]
        s=q[:,0,TRUE,0]-q[:,0,FALSE,0]
        assert np.allclose(got,compound(q,1,.30)['mixed'])
        assert (got>=mixed_lower(s)-1.e-12).all()


def run(work):
    sanity()
    table(work,'discipline',[test(s) for s in [.01,.025,.05,.10,.15,.20]])
    rows=[]
    for j in [0,1,2,3,4,5,6,9,10,11,12,13,14,15,16,17]:
        with np.load(work/f'bundle_{j}.npz') as z:
            for age in (1024,4096):
                if str(age) not in z:
                    continue
                v=z[str(age)]
                s=v[:,0,TRUE,0]-v[:,0,FALSE,0]
                low=mixed_lower(s)
                got=compound(v,1,.30)['mixed']
                assert np.all(got>low-1.e-12)
                rows.append(dict(job=j,age=age,price=s.mean(),actual=got.mean(),
                           lower=low.mean(),share=low.mean()/got.mean()))
    table(work,'discipline_net',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

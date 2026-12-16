"""Which improvements survive matched training and broader offers?"""
from pathlib import Path
import sys
import numpy as np
from school_rivals import FAMILIES
from fit_tuition import SITES, WIDTHS, SIZE, location
from tuition_results import SEEDS
from tutor_market import tape, S,H,C,N,K
from school import save


def archive(x,d,expected=None):
    """History and prospective net on identical paid choice dates."""
    n,_,days,m=x.shape
    gen=[np.random.default_rng([666249,j]) for j in SEEDS]
    mask=np.stack([g.integers(2,size=(days+1)//2) for g in gen])
    file=np.stack([mask,1-mask],axis=-1).reshape(n,-1)[:,:days]
    left=np.stack([file,1-file],axis=1)
    fees=np.stack([g.choice([.02,.04,.08],size=days) for g in gen])
    time=np.arange(d,days,7)
    span=np.diff(np.r_[time,days])
    weights=np.arange(m)>=S
    fee=fees[:,None,time,None]*weights[None,None,None,:]
    start=np.maximum(0,time-56)
    def cumulative(v):
        return np.concatenate([np.zeros_like(v[:,:,:1]),np.cumsum(v,axis=2)],2)
    f=left[...,None]
    cnt=cumulative(f)
    past=cumulative(x*f)
    prev=(past[:,:,time]-past[:,:,start])/(cnt[:,:,time]-cnt[:,:,start])
    truth=cumulative(x)
    realized=(truth[:,:,time+span]-truth[:,:,time])/span[None,None,:,None]
    if expected is not None:
        p=tape(x[...,:N],d,SEEDS,expected)
        np.testing.assert_allclose(p[2],prev[...,:N],atol=1.e-10,rtol=0)
        np.testing.assert_allclose(p[4],fees[:,time])
    return prev-fee,realized-fee,span


def evaluate(est,real,n,items):
    ix,iy,it=np.indices(est.shape[:3])
    ids=np.array(items)
    use=ids[np.argmax(est[...,ids].round(10),axis=3)]
    pay=real[ix,iy,it,use]
    def avg(x):
        return np.average(x,axis=2,weights=n)
    value=avg(pay)
    fixed=np.average(real[...,ids],axis=2,weights=n).max(2)
    best=avg(real[...,ids].max(3))
    share=avg(use>=S)
    agree=np.average((use[:,0]==use[:,1])&(use[:,0]>=S),axis=-1,weights=n)
    return dict(net=value.mean(1),both=value.min(1),under=avg(pay<0).mean(1),
                take=share.mean(1),same=agree,fixed=fixed.mean(1),
                peak=best.mean(1),optimism=avg(est[ix,iy,it,use]-pay).mean(1),
                neural=avg((use>=S)&(use<C)).mean(1),direct=avg((use>C)&(use<N)).mean(1),
                rival=avg(use>=N).mean(1))


def comparisons(tmp):
    for key in SITES:
        with np.load(tmp/f"rivals_{key}.npz") as banks:
            d=int(banks["delay"])
            for w in WIDTHS:
                with np.load(location(tmp,key,w)) as model:
                    assert d==int(model["delay"])
                    for mode in ("fixed","update"):
                        neural=model[mode]
                        x=np.concatenate([neural]+[banks[name+"_"+mode] for name in FAMILIES],-1)
                        est,observed,duration=archive(x,d,"both" if w==16 else None)
                        free=[0,1]
                        base=free+list(range(C+1,N))
                        other=list(range(N,x.shape[-1]))
                        neural_all=list(range(N))
                        scores=list(range(S,H))
                        menu={"direct":base,"score":free+scores,"score_direct":base+scores,
                              "neural_direct":neural_all,
                              "rivals":free+other,"rivals_direct":base+other,
                              "rivals_scores":base+other+scores,
                              "all":list(range(x.shape[-1]))}
                        for i,name in enumerate(FAMILIES):
                            arms=list(range(N+i*K,N+(i+1)*K))
                            menu[name]=free+arms
                            menu[name+"_direct"]=base+arms
                        results={k:evaluate(est,observed,duration,v) for k,v in menu.items()}
                        baseline=results["rivals_direct"]
                        for name,trial in results.items():
                            delta=trial["net"]-baseline["net"]
                            growth=trial["fixed"]-baseline["fixed"]
                            yield dict(site=key,width=w,reading=mode,menu=name,
                               **{tag:v.mean() for tag,v in trial.items()},
                               both_nonnegative=(trial["both"]>=0).mean(),added=delta.mean(),
                               se=delta.std(ddof=1)/np.sqrt(SIZE),win=(delta>0).mean(),
                               added_fixed=growth.mean(),added_peak=(trial["peak"]-baseline["peak"]).mean())


if __name__=="__main__":
    save(Path(sys.argv[2])/"rivals.csv",comparisons(Path(sys.argv[1])))

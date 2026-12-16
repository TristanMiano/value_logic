"""Single deployment with agreement counts and dispute ranks. Check conditional and file risks."""
from pathlib import Path
import sys,itertools
import numpy as np
from scipy.stats import binom
from office7 import M,panel,fixed,steady,gross,save,se
from probes7 import FIRST,N

FEE=.001


def eligibility(x):
    y,l,h,t,v,*_=fixed(x)
    low,high,z,p,s=steady(l,h)
    return low,high,z,p,s,t,v


def panels(data):
    low,high,z,p,s,t,v=[a.reshape(-1,1) for a in data]
    eligible=(z>1.e-10)&(z<1-1.e-10)&(p>1.e-10)&(p<1-1.e-10)
    base=gross(M*p,v)-s
    rng=np.random.default_rng([17927,614])
    count=2048
    for k in (2,4,8,16,32):
        # Generate actual consecutive agreement labels and a disputed quote sample.
        # Conditional laws of the first k successes in each category factorize.
        f=(len(p),count,k)
        j=(rng.random(f)<p[:,:,None]).sum(-1)
        quotes=rng.random((len(p),count,k-1))
        cutoff=np.take_along_axis(np.concatenate((np.zeros(f[:2]+(1,)),np.sort(quotes,axis=2),
                     np.ones(f[:2]+(1,))),axis=2),j[...,None],axis=2)[:,:,0]
        fraction=(k-1)/(k+1)
        for tag,rule in [("rank",low+cutoff*(high-low)),("scale",low+(j/k)*(high-low)),
                         ("whole",M*(j/k))]:
            # The latter two know absolute monetary scale. The middle one also knows both endpoints.
            used=np.where(eligible,rule,M*p)
            gain=np.where(eligible,gross(used,v)-base,0.)
            if tag=="rank":pred=s*fraction
            if tag=="scale":pred=s*(1-1/k)
            if tag=="whole":pred=s-M*p*(1-p)/(2*k)
            pred=np.where(eligible,pred,0.)
            err=(gain-pred).mean(1).reshape(-1,2).mean(1)
            accept=pred>FEE
            hit=np.broadcast_to(accept,gain.shape)
            pay=np.where(accept,gain-FEE,0.)
            # Compare two independent monetary appraisals of a common file and same practice.
            high_val=np.where(eligible,gross(used,M)-gross(M*p,M)+s,0.)
            low_val=np.where(eligible,gross(used,0.)-gross(M*p,0.)+s,0.)
            respondents=hit.sum()
            yield dict(k=k,rule=tag,n=len(p),active=eligible.sum(),reps=count,
               pred=pred.mean(),gain=gain.mean(),se=se(err),z=err.mean()/se(err),
               worse=(gain[eligible[:,0]]< -1.e-10).mean(),
               worst=np.quantile(gain[eligible[:,0]],.05),
               error=np.abs(used/M-p)[eligible[:,0]].mean(),
               buy=accept.sum(),net=pay.mean(),given_loss=(pay< -1.e-10).sum()/respondents,
               both=((high_val>=-1.e-10)&(low_val>=-1.e-10))[eligible[:,0]].mean())


def random_budget(data):
    low,high,z,p,s,t,v=[a.reshape(-1,1) for a in data]
    # A fixed number of fresh independent offers. Mix over the number disputed.
    for n in (2,3,8,16,32,64,128,256,512):
        m=np.arange(n+1)
        k=np.minimum(n-m,m+1)
        prob=binom.pmf(m,n,np.clip(z,0,1))
        assert np.allclose(prob.sum(1),1)
        ratio=np.maximum(0.,(k-1)/(k+1))
        gain=prob@(ratio[:,None])*s
        # Knowing w and p lets a buyer price the rule before seeing any file.
        gross_value=np.maximum(0.,gain-FEE)
        yield dict(fresh=n,effect=gain.mean(),limit=s.mean(),fraction=gain.mean()/s.mean(),
             buy=(gain>FEE).mean(),net=gross_value.mean(),loss=np.maximum(s-FEE,0.).mean()-gross_value.mean(),
             max_per_query=gross_value.mean()/(2*n),offers=(prob[:,k>=2].sum(1)).mean())


def safe(data):
    # Sharp bound for reuse: for any gross value v in [0,M] the worst difference
    # is at v=0 or M. Compare two orders for the fresh purchase.
    low,high,z,p,s,t,v=[a.reshape(-1,1) for a in data]
    rng=np.random.default_rng([7189,829])
    for k in (2,4,8,16,32):
        j=rng.binomial(k,p,size=(len(p),4096))
        v0=np.where((j==0)|(j==k),j/k,rng.beta(np.maximum(j,1),np.maximum(k-j,1)))
        rule=low+(high-low)*v0
        left=gross(rule,0.)-gross(M*p,0.)+s
        right=gross(rule,M)-gross(M*p,M)+s
        avg=gross(rule,v)-gross(M*p,v)+s
        mask=((p>0)&(p<1)&(z<1)&(z>0)).ravel()
        yield dict(k=k,rule="analytic_draw",both=(np.minimum(left,right)[mask]>=-1.e-10).mean(),
                   worse=(avg[mask]< -1.e-10).mean(),gain=avg[mask].mean())


def report(work,out):
    data=eligibility(panel(work,32,N,FIRST)[:,:,1])
    save(out/"rank_files.csv",panels(data))
    save(out/"rank_cost.csv",random_budget(data))
    save(out/"rank_check.csv",safe(data))


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))

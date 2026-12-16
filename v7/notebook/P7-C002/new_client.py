"""Transfer to an independent client who can subscribe to another buyer's judgment."""
from pathlib import Path
import sys
import numpy as np

from school import save

TRAIN=slice(384,896)
VALID=slice(896,1280)
FUTURE=slice(1280,1536)
COST=.00018


def standard(x):
    before=x[TRAIN]
    center=before.mean(0,keepdims=True)
    scale=before.std(0,keepdims=True)
    return ((x-center)/np.maximum(scale,1.e-9)).clip(-6.,6.)


def fit(z,cols,transfer=None):
    # Only observations on the purchaser's own earlier jobs. Intercept unpenalized.
    base=z[TRAIN].mean(0)
    if not cols:
        return np.broadcast_to(base,z.shape)
    f=np.stack(cols,axis=-1)
    f=f.transpose(1,0,2)
    m=f[:,TRAIN,:].mean(1,keepdims=True)
    a=f[:,TRAIN,:]-m
    coef=np.linalg.solve(a.transpose(0,2,1)@a+10*np.eye(len(cols)),
                         a.transpose(0,2,1)@(z[TRAIN].T-base[:,None])[...,None])
    design=f if transfer is None else np.stack(transfer,axis=-1).transpose(1,0,2)
    return (base+((design-m)@coef)[...,0].T).clip(0.,1.)


def score(log,n,observations):
    """Record shape: time, field, independent market pair, agent."""
    z=log[:,7,:,0]*2.-1.
    assert np.array_equal(z,log[:,7,:,1]*2.-1.)
    mu=1/6+.06*z
    lag=standard(np.roll(observations,1,axis=0))
    # Only relative prices. The client does not know the structural intercept,
    # hidden sign, pressure rate or scale. Normalize each seller using earlier bids.
    a=standard(log[:,6,:,0].astype(float))
    b=standard(log[:,6,:,1].astype(float))
    actA=standard((log[:,1,:,0]==0).astype(float)-(log[:,1,:,0]==1).astype(float))
    actB=standard((log[:,1,:,1]==0).astype(float)-(log[:,1,:,1]==1).astype(float))
    models=dict(mean=[],own=[lag],quote=[lag,a],dual=[lag,a,b],
                tape=[lag,actA,actB],all=[lag,actA,actB,a,b])
    preds={k:fit(observations,v) for k,v in models.items()}
    preds['copy']=fit(observations,[lag,a],[lag,b])
    preds['turn']=fit(observations,[lag,a],[lag,-b])
    def avg(values):
        return values[FUTURE].mean(0)
    def dev(p):
        return (.5*(observations[VALID]-p[VALID])**2).mean(0)
    def benefit(p):
        return avg(.5*((mu-preds['own'])**2-(mu-p)**2))
    gains={k:benefit(p) for k,p in preds.items()}
    def market(free,service):
        offer=dev(preds[free])-dev(preds[service])
        paid=offer>COST
        diff=gains[service]-gains[free]-COST
        return dict(buy=paid.astype(float),gain=paid*diff,
                    hurt=(paid&(diff<0)).astype(float),
                    quote=offer,assign=diff)
    rows={**gains,'own_loss':avg(.5*(mu-preds['own'])**2)}
    for m,free,service in [('first','own','quote'),('two','own','dual'),('more','tape','all')]:
        rows.update({m+'_'+k:v for k,v in market(free,service).items()})
    return rows


def run(log,seed):
    # Nested label counts. There are no shared transactions with the original buyers.
    rng=np.random.default_rng(seed)
    p=1/6+.06*(log[:,7,:,0].astype(float)*2.-1.)
    total=np.zeros_like(p)
    last=0
    for n in (1,8,96):
        total+=rng.binomial(n-last,p)
        yield n,score(log,n,total/n)
        last=n


def records(work,name,desc,seed):
    with np.load(work/f'process_{name}_{desc}.npz') as f:
        d=f['log']
        rates=f['rates']
    for i,rate in enumerate(rates):
        for n,rows in run(d[:,:,i],seed+i):
            yield float(rate),n,rows


def results(work,out,name,labels,seed):
    allrows=[]
    for label in labels:
        for r,n,rows in records(work,name,label,seed):
            stats={k:x.mean() for k,x in rows.items()}
            errors={'se_'+k:x.std(ddof=1)/np.sqrt(len(x)) for k,x in rows.items()
                    if k in ('first_gain','more_gain','turn','quote','two_gain')}
            allrows.append(dict(buyer=label,rate=r,batch=n,**stats,**errors))
    save(out/'client.csv',allrows)


if __name__=='__main__':
    results(Path(sys.argv[1]),Path(sys.argv[2]),'client',
            ['net-8-full-square','net-8-full-income','known'],2147164)

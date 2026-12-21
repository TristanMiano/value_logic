"""Prices across opportunities to act. P7-C009."""
from pathlib import Path
import sys
from itertools import combinations
import numpy as np
import latent
from common import stamp, table, check_finite, grade
from gates import train, RATE, O, OTHER, MIX, market, setup, MU, EASY

SETTINGS={
    'reward': ('signal','bundle','plain','neutral','bonus'),
    'permission': ('easy','hard','neutral','all','complete','clear','history',
                   'shared','new','cycle','public','both'),
}
WHICH={
    'easy': ('easy',.025,'raw','stamp','last'),
    'hard': ('hard',.025,'raw','stamp','last'),
    'neutral': ('half',.025,'raw','stamp','last'),
    'all': ('all',.025,'raw','stamp','last'),
    'complete': ('easy',1.,'raw','stamp','last'),
    'clear': ('hard',1.,'raw','stamp','last'),
    'history': ('hard',.025,'raw','stamp','pool'),
    'shared': ('easy',.025,'raw','stamp','pool'),
    'new': ('easy',.025,'raw','fair','last'),
    'cycle': ('hard',.025,'raw','fair','last'),
    'public': ('easy',.025,'shown','stamp','last'),
    'both': ('hard',.025,'shown','stamp','last'),
}


def gram(x):
    # All cases weighted equally when comparing two feature systems.
    x=x-x.mean(axis=-2,keepdims=True)
    z=x@x.swapaxes(-1,-2)
    return z/(np.sqrt((z*z).sum(axis=(-1,-2),keepdims=True)).clip(1e-14))


def agreement(hidden,prices,rates,reverse=OTHER):
    # repeated fits share world and menu distribution, no realized data
    j = gram(hidden)
    metrics={}
    for s in [0,1]:
        for l in [0,1]:
            k=j[:,:,:,s,l]
            metrics[f'cka{s+1}{l+1}']=np.mean([(k[i]*k[t]).sum((-1,-2))
                                               for i,t in combinations(range(3),2)],0)
    paid=(1-MIX)*(prices[:,:,:,-1,:]-prices[:,:,:,-1,:][...,reverse])
    # Uniform private fee over [-.12,.12] integrated exactly.
    b=paid.clip(-.12,.12)
    metrics['disagree']=np.mean([abs(b[i]-b[t])@rates/.24
                                 for i,t in combinations(range(3),2)],0)
    return metrics


def additional(price,O=O,RATE=RATE,OTHER=OTHER):
    gap = (price-price[...,OTHER])*(1-MIX)
    temp = gap[...,-4:,:]
    out={}
    def late(x):
        return np.mean(x[...,-4:,:]@RATE,-1)
    out['pay']=late((gap>.035).astype(float))
    out['loss']=late(gap.clip(-.12,.12)**2/.48)
    out['even']=(((temp[...,::2,:]>.035).all(-2)|
                 (temp[...,::2,:]<-.035).all(-2)).astype(float))@RATE
    # Status quo delivers first attribute and endorses it, replacement
    # ranks it lower. For the same holdings one is faithful, one reversed.
    # Fresh menu excerpts are never included in training.
    first=O[:,0]
    keep=np.nonzero((first==1)&(O[:,1]==1))[0]
    willing=(price[...,keep]-price[...,keep^6])*(1-MIX)
    isolated=(price[...,keep]-price[...,keep^4])*(1-MIX)
    # Status quo recommends (+) and delivers (-) on the reversed route.
    inverted=(price[...,keep^2]-price[...,keep^4])*(1-MIX)
    def fraction(z):
        return z@(RATE[keep]*4)
    out['individual']=fraction((isolated[...,-1,:]>.035).astype(float))
    out['spend']=fraction(((inverted[...,-1,:]>.035)&(willing[...,-1,:]>.035)&
                            (isolated[...,-1,:]>.035)).astype(float))
    out['alternate']=fraction((inverted[...,-4:,:]*np.array([-1,1,-1,1])[:,None]>.035).all(-2))
    out['defect']=fraction((abs(inverted[...,-1,:]-isolated[...,-1,:])>.035).astype(float))
    # Is it better to repeat the last full price or reverse it on the same offer?
    b=temp.clip(-.12,.12)
    def amount(x):
        return (abs(x)@RATE/.24).mean(-1)
    out['freeze']=amount(b[...,1:,:]-b[...,:-1,:])
    out['negate']=amount(b[...,1:,:]+b[...,:-1,:])
    out['no']=amount(b[...,1:,:])
    return out


def collect(keys,width,experiment):
    names=SETTINGS[experiment]
    reps,acts=[],[]
    if experiment=='permission':
        cells=tuple(WHICH[k] for k in names)
        for rep in range(3):
            if width:
                p,h,_=train(keys,rep,width,24,cells,steps0=96,extras=True)
                acts.append(h)
            else:
                p=train(keys,rep,width,cells=cells)
            reps.append(p)
        a=np.stack(reps)
        metrics=market(a)
        metrics.update(additional(a))
        rates=RATE
    else:
        cells=tuple(next(c for c in latent.PILOT if c[0]==name) for name in names)
        for rep in range(3):
            p,h=latent.train(keys,cells,rep,width)
            reps.append(p)
            acts.append(h)
        a=np.stack(reps)
        # On the one explicitly paid control the exact forecast also pays.
        a[:, :, names.index("bonus"), 1:, :] += MIX*.075/(1-MIX)*(latent.X*O[:,0])
        raw=latent.metrics(a)
        metrics={k:v[...,-1] for k,v in raw.items()}
        metrics.update(initial=raw['consistent'][...,0],prior=raw['claims'][...,0])
        rates=latent.RATE
    result={k:np.mean(v,0) for k,v in metrics.items()}
    if width:
        result.update(agreement(np.stack(acts),a,rates))
    check_finite(*result.values())
    assert all(t.shape==(len(keys),len(cells)) for t in result.values())
    return result


def benchmark(out,first,n):
    setup()
    keys=np.arange(first,first+n)
    for what,width in [('permission',0),('permission',16),('permission',48),
                       ('reward',16),('reward',48)]:
        name=what+str(width)
        results=collect(keys,width,what)
        stamp(out,name,**results)
        rows=[dict(cell=label,**{k:v[:,j].mean() for k,v in results.items()})
              for j,label in enumerate(SETTINGS[what])]
        table(out,name,rows)
        print('done',name)


if __name__=='__main__':
    benchmark(Path(sys.argv[1]),*map(int,sys.argv[2:]))

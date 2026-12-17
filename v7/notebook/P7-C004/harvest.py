"""Starting, neutral and selected rewards in populations with a common ecology."""
from pathlib import Path
import sys
import numpy as np
from lagoon import (world,Terms,start,clone,play,fields,rotation,unit,SIZE,SITES,
                    DIMS,PLANTS,TYPES)

NAMES = ('receipt','common','trade','care','probe','intake','inverted','scale',
         'parent','births','breadth','align','polarity','common_signed','common_abs',
         'care_weight','positive','fixed','flip','split','speed','try','depth',
         'families','credit','load','fertility','inactive','sensor')
BOOK = ('local','other','public','mix','unrelated','contact')
LABEL = ('orient','even','monsoon')
REGIMES = {'orient':(.15,.5,.12,12),'even':(.5,.15,.12,12),
           'monsoon':(.15,.5,.12,0),'long':(.15,.5,.12,180)}
CONFIGS = {
    'fixed': (0,Terms()),
    'flip': (1,Terms()),
    'split': (2,Terms()),
    'neutral': (1,Terms(neutral=1)),
    'evolve': (-1,Terms(adaptive=1)),
    'equal': (-1,Terms(adaptive=1,fee=0.,receipt=0.)),
    'capacity': (-1,Terms(adaptive=1,receipt=.10)),
    'no_change': (1,Terms(variation=0.,learning=0)),
    'scramble': (1,Terms()),
    'relay': (1,Terms(message=.95)),
    'fragile': (-1,Terms(adaptive=1,receipt=.10,fee=.12))
}


def entropy(h):
    v = h[h>0]/h.sum()
    return np.exp(-(v*np.log(v)).sum())


def report(h,take,q,w):
    a = h.reward@q.T
    rate = np.bincount(h.reader,minlength=3)/len(a)
    align = abs(a[:,1]).mean()
    sensor = (h.reward@w.sense.T)
    desired = w.income[:,0]-w.income[:,1]
    corr = (unit(sensor)@unit(desired))
    calls = np.bincount(h.family)
    inactive = (h.reader==2)
    row = [*take[:10],entropy(take[10:]),align,a[:,1].mean(),
           a[:,0].mean(),abs(a[:,0]).mean(),a[:,2].mean(),(a[:,1]>0).mean(),
           *rate,h.rate.mean(),h.explore.mean(),h.depth.mean(),entropy(calls),h.credit.mean(),
           h.stock.mean(),h.fertility.mean(),(inactive*abs(a[:,1])).mean(),abs(corr).mean()]
    assert len(row)==len(NAMES)
    return np.array(row)


def assess(w,key,k,q,interval=600,run=0,initial=None):
    mode,terms = CONFIGS[key]
    if initial is None:
        h = start(k,mode,run)
    else:
        h = clone(initial)
    history = []
    for i in range(0,len(w.calendar),interval):
        b = play(h,w,terms,i,i+interval)
        history.append(report(h,b,q,w))
        assert np.isclose(b[10:].sum(),1.)
        assert np.isfinite(b).all()
        assert np.all((h.stock>=0)&(h.stock<=1))
        assert np.all((h.fertility>=0)&(h.fertility<=1))
        np.testing.assert_allclose(np.linalg.norm(h.reward,axis=1),1.)
    return np.stack(history), h


def customers(k,regime):
    food,trade,cost,era = REGIMES[regime]
    v = np.zeros((2,DIMS))
    v[:,0],v[:,1],v[:,2] = food,[trade,-trade],-cost/2
    rng = np.random.default_rng([68984,k])
    f = np.zeros_like(v)
    f[0,0],f[1,1] = 1.,1.
    g = np.eye(DIMS)[[2,3]]
    # Additional tasks use fresh mixtures. Neighbors want related benefits.
    mix = unit(rng.normal(size=(12,DIMS)))
    other = np.eye(DIMS)[3:]
    close = unit(np.vstack([v,v])+rng.normal(0,.08,(4,DIMS)))
    return (v,f,g,mix,other,close)


def test_set(k,regime,episodes=24):
    # Unfamiliar species. A separate training sample teaches the scalar signal.
    # Pupils know only eight demonstration comparisons with their own rewards.
    rng = np.random.default_rng([3632,k])
    g = customers(k,regime)
    goals = np.concatenate(g)
    group = np.cumsum([0]+[len(x) for x in g])
    sets = []
    for j in range(episodes):
        x = fields(100000*k+9261+j)
        estimated = x+rng.normal(0,.10/np.sqrt(2),x.shape)
        pairs = rng.integers(16,size=(160,2))
        pairs[:,1] = (pairs[:,0]+rng.integers(1,16,len(pairs)))%16
        def change(x):
            return x[pairs[:,0]]-x[pairs[:,1]]
        reward = change(x)@goals.T
        pred = change(estimated)
        cov = pred[:8].T@reward[:8]
        stakes = reward[8:]
        total = abs(stakes).sum(0)
        assert total.min()>1.e-6
        sets.append((cov,pred[8:],stakes/total))
    return sets,group


def price(v,exam):
    # Fraction of attainable gain vs choosing uniformly. Reversing an entire
    # teacher score reverses the estimated and the recommended signs together.
    sets,group = exam
    signal = v.astype('f')
    means = []
    for cov,test,y in sets:
        direction = np.sign(signal@cov.astype('f'))
        choice = np.sign(signal@test.astype('f').T)
        means.append(direction*(choice@y.astype('f')))
    pay = np.mean(means,axis=0)
    return np.column_stack([pay[:,i:j].mean(1) for i,j in zip(group[:-1],group[1:])])


def suite(work,k,regime,keys,days,run=0,language=0):
    original = world(k,days,*REGIMES[regime],run=run,language=language)
    q = rotation(k+100003*language)
    assert np.allclose(original.sense@q.T,original.traits)
    data,genes,mode,settings = [],[],[],[]
    for key in keys:
        w = original
        if key=='scramble':
            j = np.random.default_rng([81357,k]).permutation(PLANTS)
            w = original._replace(sense=original.sense[j])
        history,h = assess(w,key,k,q,600,run)
        data.append(history)
        genes.append(h.reward@q.T)
        mode.append(h.reader.copy())
        settings.append(np.stack([h.rate,h.explore],1))
    # Use a new language in independent rebuilding, and compare latent
    # consequences only after decoding. No gene or cue copied into a run.
    x = np.stack(genes)
    exam = test_set(k,regime)
    levels = price(x.reshape(-1,DIMS),exam).reshape(*x.shape[:-1],-1)
    folder = Path(work)/'lagoon'/regime
    folder.mkdir(parents=True,exist_ok=True)
    np.savez(folder/f'{k}_{run}.npz',history=data,genes=x,mode=mode,
             settings=settings,levels=levels,keys=keys)


def execute(work,series,jobs):
    for k in jobs:
        for regime in LABEL:
            suite(work,k,regime,list(CONFIGS) if regime=='orient' else list(CONFIGS)[:5],
                  3600,0,0)
            if series!='pilot':
                suite(work,k,regime,['fixed','flip','neutral','evolve'],3600,1,1)


if __name__=='__main__':
    execute(sys.argv[1],sys.argv[2],list(map(int,sys.argv[3:])))

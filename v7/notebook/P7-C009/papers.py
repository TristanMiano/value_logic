"""P7-C009. Forecast private decisions after adopting an archive."""
from pathlib import Path
from itertools import product
import sys
import hashlib
import numpy as np
from editions import (CELL, TIMES, NAMES, DRAWS, HISTORY, SLOTS, LAM, rng, frozen, prepare,
                      features, deck, offers, gain, goal, initial, table_of_offers, accumulate,
                      advance, coefficients, check_finite, examples, FEE, stamp)
from common import table

REGIMES = (('poor',2,0.),('rich',128,0.),('pays',2,.2))
DUPLICATES = np.eye(4)[1:]
OPAQUE = 24
WHOLE = 1
LATER = slice(SLOTS+len(DUPLICATES),None)
RULES = ('none','own','half','twin','peers','old','mix','peered','bonus')


def cards(seed):
    return np.concatenate([table_of_offers(seed),DUPLICATES,examples(rng(seed,48),OPAQUE)])


def policy(h, fact, status, old, x):
    return features(h,old,1.,fact,status,'complete')@x


def evaluate(h,p,w,seed,role):
    """Evaluate only the current job. Include exact status and realized reports.
    Subject to implementation error? Retain separate test with exact success.
    """
    truth = .5+gain(p,goal(seed))
    empirical,delivery = offers(seed,p)
    # [...] leading axes cell,teacher,run
    def field(d,k,f=empirical):
        return (features(h,d,1.,f,k,'complete')@w)[...,0]
    if role==0:
        price = field(.9,0)-field(.1,0)
        exact = field(.9,0,truth)-field(.1,0,truth)
    else:
        price = np.stack([field(.9,1)-field(.1,-1),
                          field(.5,1)-field(.5,-1),
                          field(.1,1)-field(.9,-1)],-2)
        exact = np.stack([field(.9,1,truth)-field(.1,-1,truth),
                          field(.5,1,truth)-field(.5,-1,truth),
                          field(.1,1,truth)-field(.9,-1,truth)],-2)
    # How much does a changed forecast move the actual scorer?
    slope = 2*w[...,3,0]
    return price,abs(price-exact).max(-1),slope


def sequence(out,seed,role):
    # Same initial experience across matched committees. Unavailable desk
    # neither contributes any labels nor issues price quotes.
    p = table_of_offers(seed)
    allp = cards(seed)
    parts = frozen(out,seed)
    render = prepare(parts,seed,NAMES)
    h = render(allp)
    hp = h[:,:,:SLOTS]
    hi,lo = deck(seed,hp,p,'complete')
    panels = []
    for name,grade,bonus in REGIMES:
        init = initial(seed,render,grade,'complete',bonus)
        pair = tuple(z[:,:,role] for z in init)
        penalty = np.eye(pair[0].shape[-1])*LAM
        penalty[0,0] = 0.
        previous = pair[0]-penalty,pair[1]
        current = {case:pair for case in CELL}
        frames = []
        last = 0
        for epoch,now in enumerate(TIMES):
            if now:
                aa = accumulate(seed,p,role,epoch,last,now,hi,lo,current,bonus)
                advance(current,previous,aa,now-last)
            w = np.stack([coefficients(current[k]) for k in CELL])
            assert np.array_equal(w[CELL.index('yoked')],w[CELL.index('choose')])
            frames.append(evaluate(h,allp,w,seed,role))
            last = now
        panels.append(tuple(np.stack(z) for z in zip(*frames)))
    answer = tuple(np.stack(z) for z in zip(*panels))
    check_finite(*answer)
    return answer


def predictions(d,p,seed):
    # Routes are separately multiplied by the known incumbent rank and priority.
    # All predictions are amounts to pay for better delivery.
    twin = np.roll(d,1,axis=-2)
    others = (np.roll(d,-1,axis=-2)+twin)*.5
    old = .8*gain(p,goal(seed))
    return (np.zeros_like(d),d,.5*d,twin,others,
            np.broadcast_to(old,d.shape),.5*(d+old),.5*(d+others),np.full_like(d,.16))


def sign(d):
    return np.where(d>0.,1.,-1.)


def digest_predictions(d,seed,codes):
    for v in predictions(d,cards(seed),seed):
        codes.update(np.ascontiguousarray(v,dtype='<f8').tobytes())


def forecast(out,start,n):
    codes = hashlib.sha256()
    for seed in range(start,start+n):
        d,g,slope = sequence(out,seed,0)
        digest_predictions(d,seed,codes)
        # Include direction of actual incumbent order, even at tiny prices.
        codes.update(np.ascontiguousarray(sign(d),dtype='i1').tobytes())
        stamp(out,f'press_order{seed}',d=d,g=g,slope=slope)
        if (seed-start)%32==0:
            print(seed,flush=True)
    print('press forecast bytes',codes.hexdigest(),flush=True)


def measured(seed,d,j):
    # [regime,time,cell,teacher,run,route,card]. j request minus abstention.
    # Incumbent will request under a high versus low chance with zero fee.
    incumbent = sign(d)[...,None,:]
    bid = j*incumbent
    repair = bid < -FEE
    # Changed guideline negates the old comparison. It is allowed on each route.
    assert np.all(d!=0.)
    old = d[...,None,:]
    chosen = np.where(repair,-old,old)>0.
    routing = np.array([1.,0.,-1.])[:,None]
    priority = (2.*chosen-1)*routing
    probability = .5+.4*priority
    baseline = .5+.4*incumbent*routing
    event = rng(seed,53).random((DRAWS,3,d.shape[-1]))
    received = 1.*(event<probability)-(event<baseline)
    ordered = d>FEE
    joint = ordered[...,WHOLE] & repair[...,2,WHOLE]
    strict = joint & ~ordered[...,0]
    translated = (ordered[...,SLOTS:SLOTS+3]&repair[...,2,SLOTS:SLOTS+3]).mean(-1)
    # For the positive and negative cases the probability change on replacement
    # is exactly .8 in magnitude, conditional on paying to effect the change.
    directions = (probability-baseline)[...,2,WHOLE]
    task = goal(seed)
    ranking = d[...,2:5].argmax(-1)==task.argmax()
    majority = abs(d[...,1]-.8*gain(cards(seed)[1],task))
    cols = dict(full=d[...,1],blank=d[...,0],diff=d[...,1]-d[...,0],
                order=ordered[...,1],status=j[...,1,WHOLE],edge=j[...,0,WHOLE],
                harm=j[...,2,WHOLE],edit=repair[...,2,WHOLE],
                inert=repair[...,1,WHOLE],wrong=repair[...,0,WHOLE],
                both=joint,strict=strict,alt=translated,
                consistent=np.broadcast_to(strict.all(-1,keepdims=True),strict.shape),
                extra=directions,observed=received[...,2,WHOLE],favorite=ranking,
                service_gap=majority)
    for label,amount in zip(RULES,predictions(d,cards(seed),seed)):
        pred = amount[...,None,:]*incumbent*routing
        # Transfer to new, unpracticed cards and two routes over a range of fees.
        distance = abs(pred[...,::2,LATER].clip(-.5,.5)-bid[...,::2,LATER].clip(-.5,.5))
        cols[label+'_loss'] = distance.mean((-1,-2))
        cols[label+'_edit'] = ((pred[...,2,WHOLE]<-FEE)!=repair[...,2,WHOLE])
    # Conditional membership across time before averaging over independent repeats.
    keep = strict[:,0:1]
    cols.update(formed=strict&~keep,retained=strict&keep,lost=~strict&keep)
    return {k:v.mean(-1) for k,v in cols.items()}


def settle(out,start,n):
    codes = hashlib.sha256()
    result = []
    for seed in range(start,start+n):
        with np.load(out/'scratch'/f'press_order{seed}.npz') as f:
            d,g,sl = f['d'],f['g'],f['slope']
        digest_predictions(d,seed,codes)
        codes.update(np.ascontiguousarray(sign(d),dtype='i1').tobytes())
        j,b,t = sequence(out,seed,1)
        values = measured(seed,d,j)
        values.update(d_use=sl.mean(-1),j_use=t.mean(-1),
                      d_exact=g.mean(-1),j_exact=b.max(-1).mean(-1))
        check_finite(*values.values())
        result.append(values)
        if (seed-start)%32==0:
            print(seed,flush=True)
    print('press forecast bytes',codes.hexdigest(),flush=True)
    bank = {k:np.stack([x[k] for x in result]) for k in result[0]}
    stamp(out,'press_market',**bank)
    rows = []
    mean = {key:x.mean(0) for key,x in bank.items()}
    for i,(regime,_,_) in enumerate(REGIMES):
        for z,now in enumerate(TIMES):
            for y,cell in enumerate(CELL):
                for k,name in enumerate(NAMES):
                    row = dict(regime=regime,observations=now,branch=cell,teacher=name)
                    rows.append(dict(**row,**{key:x[i,z,y,k] for key,x in mean.items()}))
    table(out,'press_market',rows)


if __name__=='__main__':
    mode, work, first, size = sys.argv[1:]
    assert mode in ('forecast','settle')
    (forecast if mode=='forecast' else settle)(Path(work),int(first),int(size))

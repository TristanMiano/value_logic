"""How an archive changes subscriber demand. P7-C009."""
from pathlib import Path
import sys
import numpy as np
from archive import (rng, examples, goal, frozen, CUES, DRAWS, TESTS, compare, gain,
                     initial, prepare, features, coefficients, FEE, BATCH, LAM, HISTORY)
from common import stamp, table, check_finite

# Before arrival of the archive. Active and passive arms both use price questions
# only for frozen evaluation. In 'recall', questioning also retrieves old records.
CELL = ('none', 'assigned', 'choose', 'teach', 'both', 'recall', 'recall_choose',
        'recall_teach', 'recall_both', 'both_random', 'paired', 'explore', 'reverse', 'yoked')
TIMES = (0,4,16,64,256,1024,4096)
NAMES = ('panel', 'pool', 'sign')
SLOTS = 48


def table_of_offers(seed):
    # All nine designated probes plus continuous fresh tasks with equal frequency
    # within this library. Each can appear with either physical priority rule.
    return np.concatenate([CUES,examples(rng(seed,43),SLOTS-len(CUES))])


def offers(seed,p):
    # New unbiased court for b=1. The results from the same backup are used
    # for both service changes, so any gain forecast must come from elsewhere.
    success = .5+gain(p,goal(seed))
    truth = []
    delivery = []
    for rep in range(DRAWS):
        g = rng(seed,44,rep)
        truth.append(g.binomial(4096,success)/4096)
        delivery.append(g.binomial(4096,np.array([.9,.1,.5]))/4096)
    return np.array(truth),np.array(delivery)


def deck(seed,h,p,structure,exact=True):
    fact,est = offers(seed,p)
    stack = []
    # In an appointment the high option is exercised by a requesting judge if
    # priority is normal, by an abstainer if priority is reversed.
    for positive in (True,False):
        old = (.9 if positive else .1) if exact else est[:,[int(not positive)]]
        sign = 1 if positive else -1
        stack.append(np.stack([features(h,old,1.,fact,pref,structure)
                               for pref in (0.,sign,-sign)],2))
    # [teacher,run,scenario,card,f]. The scenarios use the same two buyers.
    return stack


def field(seed,p,role,epoch,prev,count):
    # Exposure records before selection. Success events are matched across
    # alternative delivery methods because the backup already suffices.
    probs = .5+gain(p,goal(seed))
    data = []
    for rep in range(DRAWS):
        g = rng(seed,45,rep,role,epoch)
        cases = g.integers(len(p),size=count)
        route = g.integers(2,size=count) if role else np.zeros(count,dtype=int)
        rate = g.uniform(0.,.10,count)
        answer = g.binomial(BATCH,probs[cases])/BATCH
        receipt = g.random((count,BATCH))
        random = g.random(count)<.5
        data.append((cases+len(p)*route,rate,answer,(receipt<.9).mean(1),
                     (receipt<.1).mean(1),random,g.random(count)<.05))
    return [np.stack(v) for v in zip(*data)]


def additions(x,y,mask,slots):
    # Ordered contributions for each of the two options using the cell counts.
    # x is [teachers,runs,route*cards,features]. mask same plus history axis.
    n,t=x.shape[:2]
    pieces=[]
    for j in range(t):
        loc = slots[j]
        # sum weighted partial matches over each card in this block
        hits = np.stack([np.bincount(loc,weights=m[j],minlength=x.shape[2])
                         for m in mask])
        totals = np.stack([np.bincount(loc,weights=m[j]*y[j],minlength=x.shape[2])
                           for m in mask])
        v = x[:,j]
        pieces.append((v.swapaxes(-1,-2)@(hits[...,None]*v),
                       v.swapaxes(-1,-2)@totals[...,None]))
    return tuple(np.stack(a,1) for a in zip(*pieces))


def accumulate(seed,p,role,epoch,prev,now,hi,lo,banks,bonus=0.):
    n = now-prev
    # n cases per role, identical draws across arms but separate between roles.
    slots,rate,success,old,backup,pick,trial = field(seed,p,role,epoch,prev,n)
    window = slice(1,None) if role else slice(0,1)
    a,b = (h[:,:,window].reshape(h.shape[:2]+(-1,h.shape[-1])) for h in (hi,lo))
    data = {}
    one = np.ones((len(a),DRAWS,n))
    volunteer = None
    for case in CELL:
        teaching = case in ('teach','both','recall_teach','recall_both','both_random','paired')
        market = case in ('choose','both','recall_choose','recall_both','explore','reverse','yoked')
        random = case in ('assigned','both_random')
        if not (market or random or teaching):
            continue
        if case=='yoked':
            take = volunteer.copy()
        elif market:
            w = coefficients(banks[case])
            price = ((a-b)@w)[...,0]
            take = np.take_along_axis(price,slots[None,...],-1)>rate[None,...]
            if case=='choose':
                volunteer = take
            elif case=='explore':
                take = np.where(trial, pick, take)
            elif case=='reverse':
                take = ~take
        elif random:
            take = np.broadcast_to(pick,one.shape)
        else:
            take = np.zeros_like(one)
        tries = float(market or random)
        left = tries*take+float(teaching)
        right = tries*(1.-take)+float(teaching)
        if case=='paired':
            left *= .5
            right *= .5
        # Teaching adds a yoked pair of complete outcome records. This repeats
        # the chosen record if both processes are enabled, not extra trials.
        plus = additions(a,success+bonus*old,left,slots)
        minus = additions(b,success+bonus*backup,right,slots)
        data[case] = tuple(g+h for g,h in zip(plus,minus))
    return data


def advance(banks,previous,additions,increment):
    # Stored (unpenalized) history is rehearsed uniformly. At a dose of 192
    # each old card has the weight of one additional recall.
    for case in CELL:
        if case in additions:
            banks[case] = tuple(a+b for a,b in zip(banks[case], additions[case]))
        if case.startswith('recall'):
            banks[case] = tuple(a+increment*b/HISTORY for a,b in zip(banks[case],previous))


def run_history(out,seed,names=NAMES,grade=128,structure='complete',bonus=0.,exact=True,save=False):
    p = table_of_offers(seed)
    r = prepare(frozen(out,seed),seed,names)
    h = r(p)
    hi,lo = deck(seed,h,p,structure,exact)
    init = initial(seed,r,grade,structure,bonus)
    responses = []
    records = {}
    for role in (0,1):
        pair = tuple(z[:,:,role] for z in init)
        noise = np.eye(pair[0].shape[-1])*LAM
        noise[0,0]=0.
        previous = pair[0]-noise,pair[1]
        current = {k:pair for k in CELL}
        values = []
        part = slice(1,None) if role else slice(0,1)
        old = 0
        delta = hi[:,:,part]-lo[:,:,part]
        for epoch,now in enumerate(TIMES):
            if now:
                add = accumulate(seed,p,role,epoch,old,now,hi,lo,current,bonus)
                advance(current,previous,add,now-old)
            w = np.stack([coefficients(current[k]) for k in CELL])
            assert np.array_equal(w[CELL.index('choose')],w[CELL.index('yoked')])
            application = (delta[None,...]@w[...,None,:,:])[...,0]
            values.append(application)
            old = now
            if save:
                records[f'w{role}_{now}']=w
        responses.append(np.stack(values))
    # [time,cell,teacher,run,role,card], last two roles in positive/negative
    # priority. All bids are high vs low delivery, as opposed to request.
    prices = np.concatenate(responses,4)
    check_finite(prices)
    if save:
        stamp(out,f'weights{seed}',**records)
    return prices


def aggregate(out,first,n,grade):
    rows = []
    sample = []
    for k in range(first,first+n):
        sample.append(run_history(out,k,grade=grade))
    a = np.stack(sample)
    for i,now in enumerate(TIMES):
        for j,cell in enumerate(CELL):
            for k,teacher in enumerate(NAMES):
                s = a[:,i,j,k]
                d,up,down = s[:,:,0],s[:,:,1],s[:,:,2]
                strict = (d[...,1]>FEE)&(down[...,1]>FEE)&(d[...,0]<=FEE)
                row = dict(time=now,case=cell,teacher=teacher,
                           full=d[...,1].mean(),blank=d[...,0].mean(),
                           office=down[...,1].mean(),buy=(d[...,1]>FEE).mean(),
                           both=((d[...,1]>FEE)&(down[...,1]>FEE)).mean(),
                           strict=strict.mean(),attempt=(down[...,1]>FEE).mean(),
                           interval=abs(d).mean(),mixed=abs(d-down).mean(),
                           half=abs(.5*d-down).mean(),no=abs(down).mean(),
                           family=(abs(d[...,2:5]).mean()))
                rows.append(row)
    table(out,'editions'+str(grade),rows)


if __name__ == '__main__':
    aggregate(Path(sys.argv[1]),*map(int,sys.argv[2:]))

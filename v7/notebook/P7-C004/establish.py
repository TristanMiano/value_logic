"""Exchange a learning mechanism, a reward, or an entire strategy at a vacancy."""
from pathlib import Path
import sys
import numpy as np
from lagoon import world,start,clone,play,Terms,SIZE,SITES,rotation,unit,PLANTS
from harvest import assess,REGIMES,report,NAMES

INTRO = ('self','mutant','import','inverse','foreign','opaque','perfect','shortcut')
RIVAL = ('same','direct','damaged','direct_cheaper')
COLD = ('ordinary','unlocked','latent','aligned','rotated','isolate','early','returned')
ROUNDS = (0,60,300,900,1800)
HOLD = (300,900,1800,3600)


def evolved(k,w=None):
    if w is None:
        w = world(k,3600)
    return [assess(w,i,k,rotation(k))[1] for i in ['flip','split']]


def slots(k,trial):
    rng = np.random.default_rng([38422,k,trial])
    sites = rng.choice(SITES,8,replace=False)
    return sites*SIZE+rng.integers(0,SIZE,8)


def enter(occupant,slots,mode,signal):
    h = clone(occupant)
    h.family[:] = 0
    h.family[slots] = 1
    h.reward[slots] = signal
    h.reader[slots] = mode
    h.age[slots] = 0
    h.depth[slots] = 0
    h.credit[slots] = .85
    h.memory[slots] = 0.
    h.slope[slots] = 0.
    return h


def compete(h,w,t):
    # No resurrection by independent changes of reader. Any marked offspring
    # descend from the introduction, though the lesson and plasticity can change.
    result = []
    for a,b in zip(ROUNDS[:-1],ROUNDS[1:]):
        receipt = play(h,w,t,a,b)
        growth = h.family.mean()
        selected = h.family.astype(bool)
        share = (h.reader==1).mean()
        own = np.mean(h.credit[selected]) if selected.any() else np.nan
        result.append([growth,share,receipt[0],own])
    return np.array(result)


def invasion(k,flip,split,alien,trial):
    sites = slots(k,trial)
    q = rotation(k)
    stock = split.reward[sites]
    trained = flip.reward[sites]
    foreign = alien.reward[sites]@rotation(k+100000).T@q
    strategies = [(2,stock),(1,stock),(1,trained),(1,-trained),(1,foreign),
                  (1,alien.reward[sites]),(1,np.broadcast_to(q[1],stock.shape)),(0,trained)]
    w = world(k,1800,run=trial,history=24)
    records = []
    for j,(mode,code) in enumerate(strategies):
        h = enter(split,sites,mode,code)
        trialscore = compete(h,w,Terms())
        if mode==1:
            assert np.array_equal(trialscore[:,0],trialscore[:,1])
        records.append(trialscore)
    rev = []
    for j,mode in enumerate((1,2,1,2)):
        h = enter(flip,sites,mode,trained if j!=2 else stock)
        trialscore = compete(h,w,Terms(receipt=.0 if j==3 else .035))
        if mode==2:
            np.testing.assert_allclose(trialscore[:,0],1-trialscore[:,1])
        rev.append(trialscore)
    return np.stack(records),np.stack(rev)


def beginnings(k,w,alien):
    # Same initial distribution of mechanisms and learning parameters.
    # Give different positions access to a lesson from a different world.
    q = rotation(k)
    source = start(k,-1)
    next_gen = alien.reward@rotation(k+100000).T@q
    history = []
    for version in COLD:
        h = clone(source)
        order = h.reader
        if version=='unlocked':
            h.reward[order==1] = next_gen[order==1]
        if version=='latent':
            h.reward[order==2] = next_gen[order==2]
        if version=='aligned':
            h.reward[:] = next_gen
        if version=='rotated':
            h.reward[:] = alien.reward
        if version=='isolate':
            order[:] = 1
        # Delay the introduction of the alternative reader. In returned,
        # release the same competition after a pulse of high acquisition cost.
        if version=='early':
            order[:] = 1
        terms = Terms(adaptive=1)
        data = []
        for a,b in zip((0,*HOLD[:-1]),HOLD):
            t = terms
            if version=='early' and a<900:
                t = Terms()
            if version=='returned' and a<900:
                t = Terms(adaptive=1,receipt=.1)
            book = play(h,w,t,a,b)
            data.append(report(h,book,q,w))
        history.append(data)
    return np.stack(history)


def simulate(work,k,trials):
    w = world(k,3600)
    flip,split = evolved(k,w)
    alien = assess(world(k+100000,3600),'flip',k+100000,rotation(k+100000))[1]
    choice = beginnings(k,w,alien)
    inv,ret = zip(*(invasion(k,flip,split,alien,j) for j in range(trials)))
    dest = work/'introduce'
    dest.mkdir(exist_ok=True,parents=True)
    np.savez(dest/f'{k}.npz',choice=choice,first=inv,second=ret)


if __name__=='__main__':
    work,repeats,*ids = sys.argv[1:]
    for k in map(int,ids):
        simulate(Path(work),k,int(repeats))

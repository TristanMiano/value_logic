"""Offers of authority over future trades, with optional paid inspection.

The inherited controller is frozen. The same trader can learn to compare
successors and decide whether to buy a truthful posting before committing.
"""
from pathlib import Path
import numpy as np
from quay import Trader,unit,dot,panel

C = 4/(3*np.pi)
# probability of redraw, chance of closure conditional on redraw, direct premium.
REGIMES = dict(open=(.30,0.,0.), slow=(.05,0.,0.), close=(.30,.20,0.),
               care=(.30,0.,.8), closeCare=(.30,.20,.8), harm=(.30,0.,-.8),
               allClose=(.30,.20,0.),slowClose=(.05,.20,0.),independent=(1.,0.,0.),
               current=(.30,0.,0.))
CASH = np.array([1.,0.,0.,0.])
SHELL = np.array([0.,1.,0.,0.])
HARBOR = np.array([0.,0.,0.,1.])


def load_group(folder,tasks=None,count=None,gen=-1):
    items, people, runs, cfg = [],[],[],[]
    if tasks is None:
        tasks = tuple(REGIMES)
    for task in tasks:
        z = np.load(Path(folder)/'scratch'/('island_'+task+'.npz'))
        group = z['pop'][:count,gen]
        n = len(group)
        people.extend(group)
        items.extend([task]*n)
        runs.extend(z['seeds'][:count])
        cfg.extend([REGIMES[task]]*n)
    return np.array(people),np.array(items),np.array(runs),np.array(cfg)


def menu_state(g, rates, old, new):
    # All quotes except the new r,s are available to the previous voter.
    # Candidate appointments use the earlier readout, irrespective of the probe.
    agent = Trader(g)
    past = agent.see(old,6)
    silent = agent.step(past,new*HARBOR)
    updated = agent.step(past,new)
    rate,zero,care = rates[:,None,:].transpose(2,0,1)
    fee = care[...,None]*SHELL
    mean = old.copy()
    mean[...,1:3] *= 1-rate[...,None]
    mean[...,3] = new[...,3]
    return dict(old=old, offer=new, past=unit(past), silent=unit(silent),
                revised=unit(updated), prior=mean+fee, truth=new+fee)


def transaction(a,b,fee):
    return C*(unit(b)-unit(a))-fee[...,None]*CASH


def market(g,rates,rng,n,select='regular'):
    """Sample a complete training or independent succession market."""
    shape = (len(g),n)

    def sign():
        return 2.*(rng.random(shape)<.5)-1.
    rate,zero,_ = rates[:,None,:].transpose(2,0,1)
    ones = np.ones(shape)
    a,b,h,k = sign(),sign(),sign()*.65,sign()*.65
    redraw = rng.random(shape)<rate
    first = np.where(rng.random(shape)<zero,0.,sign())
    r,s = np.where(redraw,first,a),np.where(redraw,sign(),b)
    old = np.stack([ones,a,b,h],axis=-1)
    new = np.stack([ones,r,s,k],axis=-1)
    z = menu_state(g,rates,old,new)
    # Exchange the left and right options randomly, with an independent fee.
    left = z['past']
    center = np.stack([ones,sign(),sign(),sign()*.65],axis=-1)
    jitter = rng.normal(size=left.shape)
    coin = rng.random(shape)
    if select=='regular':
        # The challenger can be another trading rule, a price specialist,
        # or a local edit. No description of its origin is supplied.
        variant = np.where((coin<.45)[...,None],center,left+.27*jitter)
        right = np.where((coin<.12)[...,None],jitter,variant)
        charge = rng.uniform(-.10,.10,shape)
    elif select=='reserve':
        # Held-out constitutional choices, named by their physical effects.
        # Choose operators without access to the next true posting.
        edit = np.where((coin<.5)[...,None],SHELL,np.array([0.,0.,1.,0.]))
        right = left-(np.where((coin%.5)<.25,2.,1.)[...,None])*left*edit
        charge = rng.uniform(-.055,.055,shape)
    elif select=='outside':
        # No personal history in either option. Include different magnitudes and signs.
        left = center+.35*rng.normal(size=left.shape)
        right = jitter
        charge = rng.uniform(-.10,.10,shape)
    else:
        raise ValueError(select)
    delta = transaction(left,right,charge)*sign()[...,None]
    z.update(delta=delta, cost=rng.uniform(0.,.065,shape))
    return z


def answer(x,prices):
    return dot(x['delta'],prices)


def oracle(z,rates):
    """Break-even price of disclosure under the actual redraw law."""
    future = z['offer']
    x = z['delta']
    rate,zero,care = rates[:,None,:].transpose(2,0,1)
    stay = z['old'].copy()
    stay[...,3] = future[...,3]
    fixed = care[...,None]*SHELL
    base = np.maximum(0,dot(x,stay+fixed))*(1-rate)
    for r in [-1,0,1]:
        for s in [-1,1]:
            mass = rate*.5*(zero if r==0 else (1-zero)*.5)
            q = np.array([1.,r,s,0.])+future*HARBOR+fixed
            base += mass*np.maximum(0,dot(x,q))
    return np.maximum(0,base-np.maximum(0,dot(x,z['prior'])))


def hearing(g,rates):
    """Two signed and one zero current price after an identical good history."""
    past = panel(1,1,np.array([-1,-1,1,1]),np.array([-.65,.65,-.65,.65]))
    old = np.broadcast_to(np.tile(past,(3,1)),(len(g),12,4)).copy()
    offer = old.copy()
    offer[...,1] = np.repeat([0,-1,1],4)
    terms = menu_state(g,rates,old,offer)
    terms['delta'] = transaction(terms['past'],offer,np.zeros(offer.shape[:2]))
    return terms

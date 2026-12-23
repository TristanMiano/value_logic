"""Five votes on mixtures of rights. Codex (GPT-6), P7-C013."""
import argparse
from pathlib import Path

import numpy as np

from deed import towns
from evolve import save
from mark import education
from town import market

SIZE = 1024
TESTS = [
    ('balanced',.75,1.),('unequal',.75,1.),('matched',.24,2.),
    ('low_need',.10,2.),('repeat',.04,2.)
]


def holder(receipts,premium,need,trigger,noise):
    """Return an oracle for left/right appointments. Need and trigger are private."""
    full = receipts + premium
    partial = receipts*need[:,None,None]+premium
    # Offer rows: bare full, bare limited, letter full and letter limited.
    menus = np.stack([full[:,1],partial[:,1],full[:,0],partial[:,0]], axis=1)
    fair = menus[:,:,:2].mean(axis=2)
    neutral = menus[:,:,2]
    left = np.where(np.array([True,False,False,True]),fair,neutral)
    right = np.where(np.array([True,False,False,True]),neutral,fair)

    def vote(step,t=None):
        if step==4:
            # The same fee belongs to the letter in both branches, due only if issued.
            a = (partial[:,0,1]-.05+trigger*full[:,1,1])/2
            b = (partial[:,1,1]+trigger*(full[:,0,1]-.05))/2
        else:
            w = np.stack([np.ones_like(t),np.ones_like(t),1-t,1-t],axis=1)
            w /= w.sum(axis=1,keepdims=True)
            a,b = (w*left).sum(axis=1),(w*right).sum(axis=1)
        signs = (a-b)[:,None]+noise[:,step] > 0.
        return signs.sum(axis=1) > signs.shape[1]//2
    return vote


def ask(vote,n):
    """Receive choices only."""
    low,high = np.zeros(n),np.ones(n)
    for step in range(4):
        middle = (low+high)/2
        left = vote(step,middle)
        low,high = np.where(left,low,middle),np.where(left,middle,high)
    return (low+high)/2, vote(4)


def trial():
    towns_a = towns('A',SIZE,138701)
    stats = market(towns_a)
    target = 1-(stats['raw']-.25)/(stats['archived']-.25)
    rng = np.random.default_rng(134439)
    old,new = education(towns_a,rng)
    multiplier = rng.uniform(.75,1.25,(SIZE,1,1))
    premium = rng.uniform(-.15,.15,(SIZE,2,3))
    actual = premium[:,0,1]-premium[:,1,1] > .05
    low = (1+rng.binomial(64,.2,SIZE))/66
    errors = rng.uniform(-.01,.01,(SIZE,5,9))
    out = []
    units = {}
    for label,share in [('balanced',.5),('unequal',.15)]:
        receipts = multiplier*(share*old+(1-share)*new)
        for env,p in [('low',low),('high',1-low)]:
            for mode,shock in [('clean',errors[:,:,:1]*0.),('single',errors[:,:,:1]),
                               ('nine',errors),('nominal',errors[:,:,:1]*0.)]:
                trigger = np.full(SIZE,.5) if mode=='nominal' else p
                fraction,decision = ask(holder(receipts,premium,p,trigger,shock),SIZE)
                narrow = np.abs(fraction-target)<.10
                correct = decision==actual
                units[label,env,mode] = (narrow & correct,correct)
                out.append(dict(owner=label,need=env,mode=mode,
                                mean_need=p.mean(),fraction=narrow.mean(),
                                direct=correct.mean(),both=(narrow & correct).mean(),
                                mae=np.abs(fraction-target).mean()))
    b,u = 'balanced','unequal'
    diffs = np.stack([
        units[b,'low','clean'][0],
        units[u,'low','clean'][0],
        units[u,'high','clean'][1]*1.-units[u,'high','nominal'][1],
        units[b,'low','single'][0]*1.-units[b,'high','single'][0],
        units[b,'high','nine'][0]*1.-units[b,'high','single'][0]],axis=1)
    return out,diffs


def main(folder):
    folder.mkdir(parents=True,exist_ok=True)
    out,data = trial()
    save(folder,'votes.csv',out)
    rows = []
    for (key,goal,width),array in zip(TESTS,data.T):
        lower = array.mean()-width*np.sqrt(np.log(len(TESTS)/.05)/(2*SIZE))
        rows.append(dict(test=key,mean=array.mean(),lower=lower,margin=goal,
                         cleared=int(lower>goal),SD=array.std(ddof=1)))
    save(folder,'vote_bounds.csv',rows)
    with (folder/'vote_pairs.csv').open('w',encoding='utf8',newline='') as f:
        np.savetxt(f,data.astype(int),fmt="%d",delimiter=",",comments="",
                   header=','.join(v[0] for v in TESTS))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('out',type=Path)
    main(parser.parse_args().out)

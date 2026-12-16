"""Population search over future goals in projects with three allocations.

P7-C003, Codex (GPT-6). Independent of the reporting experiment.
Entries 0 and 1 in each pair are beneficiaries of opposite allocations.
All cash and project returns are per task.
"""
from pathlib import Path
import argparse
import numpy as np

P = np.array([.45,1.])
N = 320
TRACK = (0,1,2,4,8,16,32,64)
WORLDS = [('any',.80,.20),('all',.80,.20),('single',.80,.20),
          ('all',.76,.06),('all',.76,.20)]
SPEC = ('personal','outcomes','degrees','both')
# A separate earlier value for helping and an extra weight on a free
# response. In degrees and both the other p has its own actual value.
LO = np.array([-1., -2., -.60, -2.])
HI = -LO


def members(programs, form):
    # four genes in the order (late, earlier actual, earlier potential,
    # earlier actual at high discretion).
    w, v, g, high = np.moveaxis(programs,-1,0)
    a = np.clip(w,0.,1.)
    q = a*a
    if form in ('outcomes','degrees'):
        g = np.zeros_like(g)
    if form in ('personal','outcomes'):
        high = v
    return q, (2./3.)*a*q, g*q, np.stack((v,high),axis=-1)


def score(programs, world, form, detail=False):
    kind, R, b = world
    q, loss, motive, v = members(programs,form)
    # Last self allocates voluntarily to the other constituency when
    # its award utility exceeds the private resource to be forgone.
    gross = v*q[...,None] - loss[...,None]
    offer = P*gross + motive[...,None]
    accept = (offer+b).clip(0,.4+b)/(.4+b)
    mean_cost = (.5*(.4+b)*accept-b)*accept
    z = q[...,None]*P
    # Binomial project probabilities conditional on holding a role.
    if kind == 'any':
        met = 3*z*(1-z)**2 + 3*z*z*(1-z) + z**3
    elif kind == 'all':
        met = z**3
    elif kind == 'single':
        met = z
    else:
        raise KeyError(kind)
    delivery = accept*(.7*z+.3*met)
    revenue = R*delivery.mean(axis=-1)
    sacrificed = (P*accept).mean(axis=-1)*loss
    charge = mean_cost.mean(axis=-1)
    income = revenue-sacrificed-charge-.5*b*b/(.4+b)
    if not detail:
        return income
    return dict(profit=income, q=q, M=motive, pay=loss, give=z.mean(axis=-1),
                accept=accept.mean(axis=-1), low=accept[...,0],
                high=accept[...,1], delivered=delivery.mean(axis=-1),
                donations=(z*accept).mean(axis=-1), expense=sacrificed,
                salaries=revenue, charges=charge, low_offer=offer[...,0],
                high_offer=offer[...,1], buy=motive>.04, sell=motive<-.04)


def competition(world, form, seed, retain=8, start=None, fresh=8, rounds=64,
                spread=.42, count=N):
    """Mutate, exchange genes and test alternatives against the incumbent.

    One population per founder. Return the highest earning program to date
    and the surviving pool for restarts. Randomness is paired across forms.
    """
    rng = np.random.default_rng(seed)
    elites = np.zeros((count,retain,4)) if start is None else start.copy()
    bank = np.arange(count)[:,None]
    path = [elites[:,0].copy()]
    # No installment at baseline, including a fresh chance to stay home.
    for step in range(1,rounds+1):
        mothers = rng.integers(retain,size=(count,64))
        fathers = rng.integers(retain,size=(count,64))
        mix = rng.random((count,64,4)) < .5
        child = np.where(mix,elites[bank,mothers],elites[bank,fathers])
        scale = spread * np.power(10.,rng.uniform(-2,0,(count,64,1)))
        child += (rng.normal(size=child.shape)*scale*HI
                  *(rng.random(child.shape)<.65))
        child[rng.random(child.shape)<.055] = 0.
        new = rng.uniform(LO, HI, (count,8,4))
        if fresh:
            child[:,:fresh] = new[:,:fresh]
        candidates = np.concatenate([elites,np.clip(child,LO,HI)],axis=1)
        earns = score(candidates,world,form)
        winners = np.argsort(-earns,axis=1,kind='stable')[:,:retain]
        elites = candidates[bank,winners]
        if step in TRACK or step==rounds:
            path.append(elites[:,0].copy())
    return np.stack(path), elites


def learn(outdir, index):
    outdir.mkdir(exist_ok=True,parents=True)
    world = WORLDS[index]
    for form in SPEC:
        history, pool = competition(world, form, [71301,min(index,3)])
        assert (np.diff(score(history,world,form),axis=0)>=-1e-12).all()
        np.savez(outdir/f'grant_{index}_{form}.npz',history=history, pool=pool)
        print(index,form,flush=True)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('path',type=Path)
    p.add_argument('index',nargs='*',type=int)
    args = p.parse_args()
    for i in args.index or range(len(WORLDS)):
        learn(args.path,i)

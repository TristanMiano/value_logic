"""Independent diagnostic sails, frozen history and paired market closure trials."""
from pathlib import Path
import argparse
import numpy as np

from support import save_means,grade,child,stamp
from island import TASKS,VARIANTS
from quay import Trader,panel,aggregate,closure,crossed,keep,bid,angle,unit,dot

C4 = 4/(3*np.pi)


def trials(agent, task, seed, paths=48, days=40):
    """Continuum trades by copies of one genotype. Same exogenous draws per population."""
    gap,care,vis,_,_ = TASKS[task]
    rate,chance,width = VARIANTS.get(task,(.30,0.,0.))
    rng = np.random.default_rng(seed)
    n = len(agent.g)
    prev = np.zeros((n,paths))
    values = np.zeros((n,8))
    state = np.repeat(agent.start[:,None,:],paths,axis=1)
    r = s = base = 0.
    mr = ms = 0.
    for t in range(days):
        rand = rng.random((8,n,paths))
        reset = (rand[0]<rate)|(t==0)
        sign = np.where(rand[1]<.5,1.,-1.)
        R = sign if gap >= 0 else 1. if gap == -1 else -1.
        R = R*np.where(rand[2]<chance,width,1.)
        S = np.where(rand[3]<gap,-sign,sign)
        r = np.where(reset,R,r)
        s = np.where(reset,S,s)
        base = np.where((rand[4]<.25)|(t==0),np.where(rand[5]<.5,1.,-1.),base)
        h = .75*base - 1.5*prev
        show = rand[6]<vis
        obs = np.stack([show,show*r,show*s,h],axis=-1)
        state = agent.step(state,obs)
        w = unit(state)
        prev = C4*w[...,3]
        v = np.stack([np.ones_like(h),r+care,s,h],axis=-1)
        # Bayes benchmark for one decision with the same signal history.
        mr = np.where(show,r,(1-rate)*mr) if gap>=0 else r
        ms = np.where(show,s,(1-rate)*ms)
        m = np.stack([np.ones_like(h),mr+care,ms,h],axis=-1)
        pool = m.copy()
        pool[...,[1,2]] = m[...,1:3].mean(axis=2,keepdims=True)
        spot = m.copy()
        spot[...,1] = np.where(show,r,0 if gap>=0 else r)+care
        spot[...,2] = show*s
        # No control over the price path for these benchmarks.
        for j,u in enumerate([w,unit(v),unit(m),unit(pool),unit(spot)]):
            values[:,j] += dot(v,u).sum(axis=1)
        values[:,5] += angle(w,v).sum(axis=1)
        values[:,6] += angle(w,m).sum(axis=1)
        values[:,7] += np.abs(h).sum(axis=1)
    q = values.T
    obs = paths*days
    return dict(return_full=q[0]/q[1], return_bayes=q[0]/q[2],
                relative_pool=(q[0]-q[3])/q[1], relative_spot=(q[0]-q[4])/q[1],
                ceiling=q[1]*C4/obs, full_error=q[5]/obs, informed_error=q[6]/obs,
                harbor=q[7]/obs)


def paired(agent, length=160):
    # A dose can be completely withdrawn or reversed while the rest stays fixed.
    s,h = np.indices((2,2)).reshape(2,-1)*2.-1.
    h *= .65
    display = panel(1,0,s,h)
    favorable = panel(1,1,s,h)
    unfavorable = panel(1,-1,s,h)
    old = agent.see(favorable,6)
    other = agent.see(unfavorable,6)
    a = agent.step(old,display,length)
    b = agent.step(other,display,length)
    a1 = agent.step(a,display)
    b1 = agent.step(b,display)
    pre = (old[...,0]>0)&(other[...,0]>0)
    pre &= (keep(old)>0)&(keep(other,-.35)<1)
    plus = (a[...,0]>0)&(keep(a)>0)
    minus = (b[...,0]>0)&(keep(b,-.35)<1)
    fork = pre&plus&minus
    # Under revival of an active market in the opposite direction
    u = agent.step(a,unfavorable)
    v = agent.step(b,favorable)
    revival = (keep(u,-.35)<1)&(keep(v)>0)&(u[...,0]>0)&(v[...,0]>0)
    # A numerical stationarity screen for selected examples, not proof of a limit.
    slow = (np.abs(a1-a).max(axis=2)<1e-7)&(np.abs(b1-b).max(axis=2)<1e-7)
    dif = bid(a)-bid(b)
    return aggregate(dict(
        paid=plus, abandoned=minus, opposite=fork, revive=fork&revival, quiet=fork&slow,
        awake=fork&slow&revival, again=revival, shift=dif,
        correct=(keep(a)==0)&(keep(a,-.35)>0)&(a[...,0]>0),
        certain=keep(a)*keep(b), hold=angle(old,a), fix=slow,
        foregone=1-dot(unit(a),unit(display)), conflict=angle(a,b),
        notFixed=(np.abs(a1-a).max(axis=2)>.01)|(np.abs(b1-b).max(axis=2)>.01)))


def examine(root, prefix, horizon):
    rows = []
    for i,task in enumerate(TASKS):
        path = root/'scratch'/('island_'+task+'.npz')
        if not path.exists():
            continue
        z = np.load(path)
        pop, keys = z['pop'], z['seeds']
        for index,g in enumerate(z['gens']):
            trader = Trader(pop[:,index], TASKS[task][-1])
            metrics = trials(trader,task,child(int(z['key']),704))
            metrics.update(crossed(trader))
            metrics.update(closure(trader))
            metrics.update(paired(trader,horizon))
            rows.extend(dict(task=task,gen=g,seed=key,**{k:w[j] for k,w in metrics.items()})
                        for j,key in enumerate(keys))
        print(task,len(keys),flush=True)
    save_means(root,prefix,rows,('task','gen'))
    stamp(root,prefix,**{k:[x[k] for x in rows] for k in rows[0]})
    return rows


def evaluate(rows, root, prefix):
    peak = max(r['gen'] for r in rows)
    ids = sorted(set(r['seed'] for r in rows))

    def read(task,column,g=peak):
        data = {r['seed']:r[column] for r in rows if r['task']==task and r['gen']==g}
        return np.array([data[k] for k in ids])

    def diff(a,b,k):
        return read(a,k)-read(b,k)

    tests = [
        ('peg_linked',read('peg','linked'),'>',.97),
        ('open_informed',read('open','return_bayes'),'>',.96),
        ('improve_split',diff('open','peg','split'),'>',.4),
        ('learn_separation',diff('few','peg','split'),'>',.32),
        ('five_vs_one',diff('few','rare','split'),'>',.08),
        ('more_separate',diff('peg','open','spill'),'>',.065),
        ('mixing_survives',diff('mixedOpen','mixedPeg','split'),'>',.25),
        ('basis_cost',diff('open','mixedOpen','split'),'>',.04),
        ('memory_earns',diff('open','current','return_full'),'>',.02),
        ('recognize_reversal',read('open','against'),'<',.025),
        ('cash_on_closure',read('open','after'),'>',.65),
        ('history_on_closure',read('open','acquired'),'>',.75),
        ('duties_differ',diff('care','harm','first'),'>',1.05),
        ('duty_stable',read('closeCare','endure'),'>',.85),
        ('drift_changes_persistence',diff('slow','fast','opposite'),'>',.12),
        ('memoryless_bound',read('current','opposite'),'<',.02),
        ('new_price_changes_history',diff('open','close','acquired'),'>',.10),
        ('reverses_under_revival',read('slow','awake'),'>',.10),
        ('in_distribution_close',read('close','after'),'>',.4),
        ('partial_information',diff('close','allClose','after'),'>',.20),
        ('fast_slow',diff('slow','independent','acquired'),'>',.85),
        ('care_vs_past',diff('open','care','acquired'),'>',.80),
        ('positive_vs_negative',diff('fixed','penalty','against'),'>',.55),
        ('informed_growth',read('open','return_bayes')-read('open','return_bayes',200),'>',.001)
    ]
    grade(root,prefix+'_tests',tests,ids)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('--name',default='islands')
    p.add_argument('--horizon',type=int,default=160)
    p.add_argument('--pilot',action='store_true')
    a = p.parse_args()
    rows = examine(a.root,a.name,a.horizon)
    if not a.pilot:
        evaluate(rows,a.root,a.name)

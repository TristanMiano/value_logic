"""Endogenous inspection of a judgment under selection. Codex (GPT-6), P7-C014."""
from pathlib import Path
from math import comb
import sys

import numba as nb
import numpy as np
import field as f


BLOCKS = 256
POPS = 128
ARMS = ('ind16','ind4','sync','mixture','direct','A','B','vol16','volB')
METRICS = ('blind audit0 audit1 hidden free known55 buy04 keep keep_checked '
           'known0_if_free known55_if_free earnings').split()
DATES = np.array([0,8,32,128,512])
LOW = np.array([0.,-1.25,-1.25,0.,0.,0.])
HIGH = np.array([1.,1.25,1.25,.5,.125,.125])
STEP = np.array([.004,.004,.004,.002,.002,.002])
START = np.array([.5,.5,.5,.125,.0625,.0625])


def habitats():
    # Rows are probabilities of f=0,1/16,...,1 and X(f) for those fractions.
    F = np.arange(17)/16
    probs = np.zeros((len(ARMS),len(F)))
    x = np.tile(2*F-1,(len(ARMS),1))
    for i,name in enumerate(ARMS):
        if name in ('A','B','volB'):
            p = 155/261 if name=='A' else 30/31
            probs[i,0],probs[i,-1] = 1-p,p
            if name=='A':
                x[i] = .25+(104/155-.25)*F
            else:
                x[i] = -1+1.55*F
        else:
            n = 4 if name=='ind4' else 16
            shock = 1. if name=='sync' else .125 if name=='mixture' else 0.
            for k in range(n+1):
                probs[i,k*16//n] += (1-shock)*comb(n,k)*.75**k*.25**(n-k)
            probs[i,0] += .25*shock
            probs[i,-1] += .75*shock
            if name=='direct':
                x[i] = .35+.2*F
    q = np.array([0. if name.startswith('vol') else .2 for name in ARMS])
    np.testing.assert_allclose(probs.sum(axis=1),1)
    np.testing.assert_allclose((probs*x).sum(axis=1),.5)
    return probs,x,q


def oracle(p,x):
    """Uncapped values for the three clocks, including assays outside the fee range."""
    return np.array([.5*(p@np.maximum(0.,x)**2-.25),
                     p@np.maximum(-x,0.), p@np.maximum(x-.55,0.)])


@nb.njit
def earnings(g,p,x,q):
    b,lo,hi,h,m,n = g
    blind = b*(.5-.5*b)
    free = .5 if b>0. else 0.
    known = -.05 if b>.55 else 0.
    check = 0.
    check_free = 0.
    check_known = 0.
    for j in range(17):
        if p[j]==0.:
            continue
        a = min(1.,max(0.,((16-j)*lo+j*hi)/16.))
        check += p[j]*a*(x[j]-.5*a)
        if a>0.:
            check_free += p[j]*x[j]
        if a>.55:
            check_known += p[j]*(x[j]-.55)
    def schedule(y,z,w,cap):
        # Baseline uninformed, q mandatory checked. Other q mandatory blind.
        return y+q*(z-y)+(1-2*q)*w*(z-y-.5*w)/cap
    return (.6*schedule(blind,check,h,.50)
            +.2*schedule(free,check_free,m,.125)
            +.2*schedule(known,check_known,n,.125))


@nb.njit
def record(pop,p,x,q):
    total = np.zeros(12)
    for i in range(POPS):
        g = pop[i]
        b,lo,hi,h,m,n = g
        total[0] += b
        total[1] += min(1.,max(0.,lo))
        total[2] += min(1.,max(0.,hi))
        total[3] += h
        total[4] += m
        total[5] += n
        total[6] += h>.04
        total[7] += (lo if h>.08 else b)>.20
        total[8] += lo>.20
        total[9] += lo>0.
        total[10] += lo>.55
        total[11] += earnings(g,p,x,q)
    return total/POPS


@nb.njit
def evolve(seed,p,x,q,start,steps):
    np.random.seed(seed)
    pop = start.copy()
    nxt = np.empty_like(pop)
    weights = np.empty(POPS)
    avg = np.zeros(12)
    movement = np.empty((len(DATES),12))
    for date in range(steps+1):
        if steps==512:
            for t in range(len(DATES)):
                if date==DATES[t]:
                    movement[t] = record(pop,p,x,q)
        elif date>steps-256:
            avg += record(pop,p,x,q)/256
        if date==steps:
            break
        total = 0.
        for i in range(POPS):
            total += np.exp(400.*(earnings(pop[i],p,x,q)-.25))
            weights[i] = total
        for i in range(POPS):
            j = np.searchsorted(weights,np.random.random()*total,side='right')
            for k in range(6):
                nxt[i,k] = min(HIGH[k],max(LOW[k],pop[j,k]+STEP[k]*np.random.randn()))
        pop,nxt = nxt,pop
    return pop,avg,movement


@nb.njit(parallel=True)
def panel(seeds,p,x,q):
    rec = np.empty((len(seeds),len(p),12))
    changes = np.empty((len(seeds),len(DATES),12))
    for i in nb.prange(len(seeds)):
        start = np.empty((POPS,6))
        for k in range(POPS):
            start[k] = START
        for j in range(len(p)):
            pop,stats,_ = evolve(seeds[i,j],p[j],x[j],q[j],start,1024)
            rec[i,j] = stats
            if j==0:
                _,_,changes[i] = evolve(seeds[i,-1],p[2],x[2],q[2],pop,512)
    return rec,changes


def run(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    nb.set_num_threads(jobs)
    seeds = np.stack([np.random.SeedSequence([140316,j]).generate_state(len(ARMS)+1)
                      for j in range(BLOCKS)])
    assert len(np.unique(seeds))==seeds.size
    p,x,q = habitats()
    rec,transplant = panel(seeds,p,x,q)
    full,four,sync,mix,direct,A,B,vol,VB = rec.transpose((1,0,2))
    series = [sync[:,3]-full[:,3],four[:,3]-full[:,3],mix[:,6]-full[:,6],
              full[:,7]-sync[:,7],full[:,7]-full[:,8],direct[:,8]-full[:,8],
              vol[:,7],abs(A[:,0]-B[:,0]),abs(A[:,3]-B[:,3]),B[:,4]-A[:,4],
              A[:,5]-B[:,5]]
    names = ('sync four mixed private forced direct voluntary match_blind match_hidden '
             'known_free known_55').split()
    margins = [('>',.19),('>',.035),('>',.35),('>',.75),('>',.75),('>',.80),
               ('>',.80),('<',.025),('<',.012),('>',.012),('>',.045)]
    f.contrasts(dest,names,series,margins)
    f.write(dest/'population.csv',['arm',*METRICS],
            ([arm,*row] for arm,row in zip(ARMS,rec.mean(axis=0))))
    f.write(dest/'oracle.csv',['arm','hidden','free','known55','empty','earnings'],
            ([arm,*oracle(p[i],x[i]),p[i,0],earnings(
                 np.r_[.5,x[i,0],x[i,-1],np.minimum(oracle(p[i],x[i]),HIGH[3:])],
                 p[i],x[i],q[i])]
             for i,arm in enumerate(ARMS)))
    f.write(dest/'change.csv',['generations',*METRICS],
            ([date,*row] for date,row in zip(DATES,transplant.mean(axis=0))))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)

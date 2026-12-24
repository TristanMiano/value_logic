"""Fork inspection ecologies after a history of voluntary access. Codex (GPT-6), P7-C014."""
from pathlib import Path
import sys

import numba as nb
import numpy as np

import ask as prior
import field as f


DATES = np.array([0,128,384,768,2048,4096])
ARMS = ('B','common','direct','choice','supply20','denied','supply02','early','response')
METRICS = ('blind response known_live inquiry if_free if_55 keep_if_shown '
           'neither response_edit price_edit both joint_effect').split()
N = prior.POPS
LOW,HIGH,STEP = prior.LOW,prior.HIGH,prior.STEP


@nb.njit
def schedule(x,y,z,top,a,b):
    return x+(a+(1.-a-b)*z/top)*(y-x)-.5*(1-a-b)*z*z/top


@nb.njit
def earnings(g,e,retire,a,b):
    """a obligatory inspection, b obligatory blind, rest voluntary."""
    live = (.50-retire*e)/(1.-e)
    u,l,h,p,z,w = g
    l = min(1.,max(0.,l))
    h = min(1.,max(0.,h))
    x1 = u*(.5-.5*u)
    y1 = e*l*(retire-.5*l)+(1.-e)*h*(live-.5*h)
    x2 = .5*(u>0.)
    y2 = e*retire*(l>0.)+(1.-e)*live*(h>0.)
    x3 = -.05*(u>.55)
    y3 = e*(retire-.55)*(l>.55)+(1.-e)*(live-.55)*(h>.55)
    return (.6*schedule(x1,y1,p,.5,a,b)+.2*schedule(x2,y2,z,.125,a,b)
            +.2*schedule(x3,y3,w,.125,a,b))


@nb.njit
def observation(pop):
    ans = np.zeros(12)
    for i in range(N):
        u,l,h,p,z,w = pop[i]
        ans[0] += u
        ans[1] += min(1.,max(0.,l))
        ans[2] += min(1.,max(0.,h))
        ans[3] += p
        ans[4] += z
        ans[5] += w
        ans[6] += l>.20
        # Metrics 7..10 are fractions GIVING UP on a retirement trial.
        ans[7] += (l if p>.015 else u)<=.20
        ans[8] += (0. if p>.015 else u)<=.20
        ans[9] += l<=.20  # Inspection bid replaced by 53/2480 > .015.
        ans[10] += 1.
    ans[11] = ans[10]+ans[7]-ans[8]-ans[9]
    return ans/N


@nb.njit
def evolve(seed,start,arm):
    np.random.seed(seed)
    pop = start.copy()
    if arm==8:
        pop[:,1] = -.05
    nxt = np.empty_like(pop)
    w = np.empty(N)
    e = 1./8 if arm==1 else 1./31
    retire = .25 if arm==2 else -1.
    dates = 1024 if arm<3 else 4096
    record = np.zeros((len(DATES),12))
    mark = 0
    for t in range(dates+1):
        if arm>=3 and t==DATES[mark]:
            record[mark] = observation(pop)
            mark += 1
        if t==dates:
            break
        a = .2 if (arm==4 or (arm==7 and t<768)) else .02 if arm==6 else 0.
        b = .2 if arm==5 else 0.
        total = 0.
        for i in range(N):
            total += np.exp(400.*(earnings(pop[i],e,retire,a,b)-.25))
            w[i] = total
        for i in range(N):
            parent = np.searchsorted(w,np.random.random()*total,side='right')
            for j in range(6):
                nxt[i,j] = min(HIGH[j],max(LOW[j],pop[parent,j]+STEP[j]*np.random.randn()))
        pop,nxt = nxt,pop
    return pop,record


@nb.njit(parallel=True)
def panel(seeds):
    opening = np.empty((len(seeds),3,12))
    result = np.empty((len(seeds),6,len(DATES),12))
    for i in nb.prange(len(seeds)):
        start = np.empty((N,6))
        for k in range(N):
            start[k] = prior.START
        base,unused = evolve(seeds[i,0],start,0)
        opening[i,0] = observation(base)
        for j in range(1,3):
            pop,unused = evolve(seeds[i,j],start,j)
            opening[i,j] = observation(pop)
        for j in range(3,9):
            _,result[i,j-3] = evolve(seeds[i,j],base,j)
    return opening,result


def run(dest,jobs):
    dest.mkdir(parents=True,exist_ok=True)
    nb.set_num_threads(jobs)
    seeds = np.stack([np.random.SeedSequence([140327,i]).generate_state(9)
                      for i in range(prior.BLOCKS)])
    assert len(np.unique(seeds))==seeds.size
    opening,result = panel(seeds)
    np.testing.assert_array_equal(result[:,:5,0],np.repeat(opening[:,:1],5,axis=1))
    B,C,D = opening[:,:,6].T
    choice,full,blind,low,pulse,edit = result[:,:,:,6].transpose((1,0,2))
    series = [B,B-C,D,opening[:,0,11],choice[:,3]-full[:,3],blind[:,3]-full[:,3],
              low[:,3]-full[:,3],choice[:,1]-edit[:,1],B-choice[:,5],choice[:,4]-pulse[:,4]]
    labels = ('voluntary common direct joint supply blind low response later early').split()
    margins = [('>',v) for v in [.70,.40,.80,.50,.25,.20,.15,.60,.40,.10]]
    f.contrasts(dest,labels,series,margins)
    f.write(dest/'opening.csv',['arm',*METRICS],
            ([name,*row] for name,row in zip(ARMS[:3],opening.mean(axis=0))))
    f.write(dest/'forks.csv',['arm','after',*METRICS],
            ([arm,time,*row] for arm,table in zip(ARMS[3:],result.mean(axis=0))
             for time,row in zip(DATES,table)))


if __name__=='__main__':
    run(Path(sys.argv[1]),int(sys.argv[2]) if len(sys.argv)>2 else 3)

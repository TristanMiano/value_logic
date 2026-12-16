"""Exploratory disturbances after the prospective search in basin.py."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from grants import WORLDS, score
from measure import table

TIMES = np.array([0,1,8,32,128,512,2048,8192])


@njit
def profit(goal, b):
    w, v, g = goal
    w = min(max(w,0.),1.)
    # Only the 'all' project with rate .76.
    q = w*w
    out = 0.
    for p in (.45,1.):
        z = p*q
        full = z*(v-2*w/3.)+g*q
        bid = max(-b,min(.4,full))
        worth = .76*(.7*z+.3*z**3)-2*w*z/3.
        out += ((b+bid)*worth-.5*bid*bid)/(.4+b)
    return .5*out


@njit
def trial(entry, b, width, seed, jumps, times):
    """Individual hill climbing, with a chance of wholesale revision."""
    np.random.seed(seed)
    pop = entry.copy()
    old = np.array([profit(p,b) for p in pop])
    out = np.zeros((len(times),len(entry),3))
    out[0,:,:] = entry
    step = 1
    scale = np.array([1.,2.,.60])
    cand = np.empty(3)
    for i in range(1,times[-1]+1):
        for j in range(len(pop)):
            whole = np.random.random()<jumps
            for d in range(3):
                bit = 2*np.random.random()-1.
                change = bit*scale[d]*width
                val = bit*scale[d] if whole else pop[j,d]+change
                cand[d] = min(scale[d],max(-scale[d],val))
            grade = profit(cand,b)
            if grade>old[j]:
                old[j] = grade
                pop[j,:] = cand
        if i==times[step]:
            out[step,:,:] = pop
            step += 1
    return out


def main(work):
    L = np.load(work/'basin_3.npz')['path'][-1,:,:3]
    H = np.load(work/'basin_4.npz')['path'][-1,:,:3]
    high = L[:,0]>.95
    assert high.sum()==483
    rows = []
    def report(prior, b, fork, chance, paths):
        W = np.concatenate([paths,np.zeros((*paths.shape[:2],1))],axis=2)
        u = score(W, ('all',.76,b), 'personal',True)
        calc = [profit(z,b) for z in paths[0]]
        assert np.allclose(u['profit'][0],calc)
        assert (np.diff(u['profit'],axis=0)>=-1e-11).all()
        for k,t in enumerate(TIMES):
            rows.append(dict(source=prior,subsidy=b,mutation=chance,trial=fork,
                    proposals=t,n=len(paths[k]),high=(u['q'][k]>.90).mean(),
                    low=(u['q'][k]<.50).mean(),giving=u['donations'][k].mean(),
                    q=u['q'][k].mean(),bid=u['M'][k].mean(),
                    profit=u['profit'][k].mean(),restore=np.abs(u['q'][k]-
                    (1 if prior=='strong' else .362)).mean()))
    for prior, entry in [('strong',L[high]),('moderate',H[high])]:
        for jumps in (0., .25):
            # Select the same operators, start at a perturbed copy.
            bump = np.random.default_rng(1277001).uniform(-.02,.02,entry.shape)
            scale = np.array([1.,2.,.60])
            start = np.clip(entry+bump*scale, -scale,scale)
            src = .06 if prior=='strong' else .20
            dst = .20 if prior=='strong' else .06
            for name, v, b in [('disturb',start,src),('switch',entry,dst),
                               ('erase',np.zeros_like(entry),src)]:
                hist = trial(v,b,.024,615928,jumps,TIMES)
                report(prior,b,name,jumps,hist)
                if name=='switch':
                    re = trial(hist[-1],src,.024,615929,jumps,TIMES)
                    report(prior,src,'return',jumps,re)
    table(work,'basin_return',rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))

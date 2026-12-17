"""Direct new fertility only to designated other seats. No material or record copied."""
from typing import NamedTuple
from pathlib import Path
import sys
import numpy as np
from numba import njit
from lagoon import Terms,tick,play,start,clone,SIZE,SITES
from extremes import DAYS,view,prepare,inspect,LOG,plants


class Flow(NamedTuple):
    sources: np.ndarray
    value: np.ndarray


def mapto(k,way):
    i = np.arange(SIZE*SITES)
    base = i//SIZE
    local = i%SIZE
    refs = base[:,None]*SIZE+(local[:,None]+np.arange(1,SIZE))%SIZE
    if way=='peer':
        src = refs
    elif way=='other':
        # Send to the next site in a random directed cycle, excluding the
        # corresponding seat, with exactly equal weight and beneficiary count.
        order = np.random.default_rng([1802,k]).permutation(SITES)
        parent = np.roll(order,1)[order.argsort()]
        src = refs%SIZE+SIZE*parent[base,None]
    elif way=='own':
        src = i[:,None]
    elif way=='all':
        src = np.sort(np.column_stack((refs,i)))
    else:
        raise ValueError(way)
    np.testing.assert_array_equal(np.bincount(src.flatten()),np.full(len(i),src.shape[1]))
    if way in ('peer','other'):
        assert (src!=i[:,None]).all()
        assert ((src//SIZE==base[:,None])==(way=='peer')).all()
    return Flow(src,np.full(len(i),.5))


@njit(cache=True)
def time(h,w,t,b,e,f):
    result = np.zeros(26)
    local,foreign,repeat,diversity = 0.,0.,0.,0.
    for u in range(b,e):
        tick(h,w,t,u,result,f)
        if (u+1)%12==0:
            for i in range(len(h.age)):
                self = h.reward[i]
                for j in f.sources[i]:
                    local += h.family[i]==h.family[j]
                    repeat += np.dot(self,h.reward[j])
                next_site = (i+SIZE)%len(h.age)
                foreign += h.family[i]==h.family[next_site]
                diversity += np.dot(self,h.reward[next_site])
    n = (e-b)*len(h.age)
    result /= n
    rate = 12./n
    return result,np.array([local*rate/f.sources.shape[1],foreign*rate,
                            repeat*rate/f.sources.shape[1],diversity*rate])


def check():
    # Reproduces the earlier all-to-all treatment on the same ecology.
    k = 2
    raw = prepare(k,600)
    w,t = view(raw,k,'anonymous',6,'recovery')
    a = start(k,1,run=183,dimensions=16)
    for steps in (1,600):
        b,c = clone(a),clone(a)
        p = play(b,w,t,0,steps)
        f = mapto(k,'all')
        q,_ = time(c,w,t,0,steps,f)
        np.testing.assert_allclose(p,q,atol=1.e-10)
        for row,d in zip(b,c):
            np.testing.assert_allclose(row,d,atol=1.e-10)
        np.testing.assert_allclose(f.value,np.repeat(c.fertility,SIZE),atol=1.e-10)
    # With no births or stock effects, altering just one plant's restoration
    # for one visit by one occupant can change only neighbors' fertility.
    for way in ['peer','other']:
        h = clone(a)
        f = mapto(k,way)
        val = np.arange(16)
        i,j = val[w.traits[:,2]==1][0],val[w.traits[:,2]==-1][0]
        f2 = mapto(k,way)
        menu = w.offers.copy()
        menu[0] = i
        t0 = t._replace(birth=0.,flood=0.)
        time(h,w._replace(offers=menu),t0,0,1,f)
        menu[0,0] = j
        time(clone(a),w._replace(offers=menu),t0,0,1,f2)
        d = (f2.sources==0).any(1)
        assert d.sum()==SIZE-1 and not d[0]
        np.testing.assert_allclose(f.value-f2.value,d*.10/(SIZE-1),atol=1.e-10)
    print('Directed transfer and all-to-all baseline verified')


COLUMNS = LOG+('kin','away_kin','similar','away_similar')
SCHEMES = {'usual':(.96,.010),'loose':(.0,0.),'closed':(1.,0.),
           'cluster':(.96,0.),'relocate':(.0,.010),'high':(.99,.025),
           'blind':(.96,.010),'always':(1.,.010),'outside':(.55,.010),
           'other_blind':(.99,.025)}
ROUTES = ('peer','other','all','own')


def run(work,k):
    raw = prepare(k,period=877)
    w,t = view(raw,k,'anonymous',6,'recovery')
    initial = start(k,1,run=298,dimensions=16)
    series = []
    for code,(club,flood) in SCHEMES.items():
        x = t._replace(club=club,flood=flood)
        current = w
        if 'blind' in code:
            current = w._replace(replace=np.repeat(w.replace[:,:,:1],3,axis=2))
        for way in ROUTES:
            h = clone(initial)
            f = mapto(k,way)
            line = []
            for z in range(0,DAYS,600):
                outcome,sharing = time(h,current,x,z,z+600,f)
                stats,_,_ = inspect(h,w,outcome)
                line.append(np.r_[stats,sharing])
            series.append(line)
    np.savez(Path(work)/'extreme'/f'others{k}.npz',m=series)


if __name__=='__main__':
    if len(sys.argv)==2:
        check()
    for k in map(int,sys.argv[2:]):
        run(sys.argv[1],k)

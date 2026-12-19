"""Check optimizer, the posterior formulas, and an external benchmark."""
from itertools import product
import numpy as np
from inquire import pick,solve,law,LAWS,benchmark


def full_choices(ans,p,t):
    # Explicit singleton and pair enumeration.
    def value(index):
        reward=0.
        for choice in product((-1,1),repeat=len(index)):
            q=p.copy()
            for j,a in zip(index,choice):
                q *= (1+ans[j]*a)*.5
            reward += np.sum(abs(t@q))
        return reward
    for ids in pick(ans,p,t):
        greatest=max(value(u) for u in product(range(len(ans)),repeat=len(ids)))
        assert abs(value(ids)-greatest)<1.e-8


def form(r):
    return np.column_stack([r,-r[:,::-1]])


def trial(seed):
    rng=np.random.default_rng(seed)
    ans=form(rng.integers(-8,9,size=(7,2))/8)
    t=form(rng.integers(-10,11,size=(51,2)))
    true=np.vstack([ans,form(np.array([[1.,1.],[1.,-1.]]))])
    for key in LAWS:
        p=law(key)
        full_choices(ans,p,t)
        ceiling=benchmark(t,p)
        def apply(ids):
            return solve(true,true,np.array(ids),t,t,t,p,p)
        v=apply([-2,-1])
        assert abs(v['gain']-1)<1.e-10 and v['dual']==1.
        for i,k in zip([-2,-1],['control','purpose']):
            assert abs(apply([i])['gain']-ceiling[k])<1.e-10
        if np.allclose(p,p[::-1]):
            for i in range(7):
                single=apply([i])
                both=apply([i,i])
                assert abs(both['gain']-single['gain'])<1.e-10
                assert abs(both['minor']-.5*single['gain'])<1.e-10
            for j in range(6):
                q=apply([j,j+1])
                lower=ceiling['gc']*(1-q['c'])+ceiling['gd']*(1-q['d'])
                assert 1.-q['gain']>=lower-1.e-10


if __name__=='__main__':
    for i in range(24):
        trial(i)
    print('24 trials with 7 laws each')

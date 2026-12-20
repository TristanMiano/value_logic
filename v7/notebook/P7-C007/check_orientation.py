"""Audits of the blind search, control transition laws and impossibility test."""
import numpy as np
from orient import pairs,reverse,scores,SIGN
from river import law
from badges import protocol,episodes


def verify():
    rng=np.random.default_rng(2221)
    _,order,b=law(4,'free')
    for trial in range(10):
        f,y,z=law(4,'free')
        key,perm,hold=protocol(trial)
        assert np.array_equal(perm[perm],np.arange(32))
        assert np.array_equal(y[perm],y)
        assert np.array_equal(np.sort(key),np.arange(32))
        y0=None
        for t in ['order','whole','other','mixed']:
            keyseq,meals,mask,site=episodes(trial,t)
            # Given any badge, uniform signs give the same multiset of orders.
            dist=np.sort(meals[:,:,1]@(1<<np.arange(4)),axis=1)
            if y0 is not None:
                assert np.array_equal(y0,dist)
            y0=dist
            assert mask.sum()==64
            assert np.all(keyseq[:,:,0]==key[:,None])
            assert np.all(np.sum(episodes(trial,t+'Twin')[2][:,:2],axis=0)==16)
        # A blind additive fit must find the explicit diet. A linear
        # transformation plus an arbitrary order-only term cannot change it.
        x=(1-2*b)@rng.normal(size=(5,16))+np.cos(order@rng.normal(size=(4,16)))
        q,group=pairs(x,order,rng)
        reference=1-2*b[group[:,0],0]
        v,r=scores(q)
        assert np.argmax(v)==reverse(reference) and abs(v.max()-1)<1e-10
        # Check projection score against direct least squares under random signs.
        for i in [0,reverse(reference),1,1110,8714]:
            d=SIGN[i]
            basis=d[:,None]*np.c_[np.ones(16),1-2*order[group[:,0]]]
            pred=basis@np.linalg.lstsq(basis,q,rcond=None)[0]
            assert abs(v[i]-np.sum(pred**2)/np.sum(q**2))<1e-11
        # All literal codes in the mixed setting. Half of situations disagree.
        a=reference
        c=1-2*b[perm[group[:,0]],0]
        assert np.mean(c!=a)==.5
        error=.2*(np.mean(SIGN!=a,1)+np.mean(SIGN!=c,1))
        assert abs(min(error.min(),.4-error.max())-.1)<1e-11
    print('Direct fits, order frequencies, holdouts and ceiling OK')


if __name__=='__main__':
    verify()

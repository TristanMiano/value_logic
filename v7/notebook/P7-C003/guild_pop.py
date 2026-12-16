"""Fresh histories, code interventions and uptake over time. Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from guild import play,founding,SIGNS

TIMES=(0,1,2,4,8,16,32,64,128,256,512,1024)
ARMS=dict(
    common=dict(frame=0),fourth=dict(frame=8),unrelated=dict(frame='new'),
    entry=dict(frame=8,style=0),first=dict(frame=0,style=0),
    alone=dict(frame=8,copy=False),weak=dict(frame=8,fee=2.75),
    customer=dict(frame=8,locked=True),original=dict(frame=8,founder=True),
    cost=dict(frame=8,price=.0001),paid=dict(frame=8,price=.003),
    habit=dict(frame=8,carry=.06),resist=dict(frame=8,carry=.25))


def template(j):
    return np.random.default_rng([7351951,j]).choice(
                np.array([-1,1],dtype=np.int32),size=16)


def run(j,arm):
    kw=dict(fee=3.)
    kw.update(ARMS[arm])
    if kw['frame']=='new':
        kw['frame']=template(j)
    X,H=play([51927713,j],end=TIMES[-1],points=TIMES,**kw)
    if arm not in ('customer','original'):
        r=X/5
        corr=(r@r.transpose(0,2,1))/16
        # Fixed terms in the potential have disappeared in differences.
        mag=np.mean(r*r,axis=-1).sum(axis=-1)
        phi=kw['fee']*(corr.sum(axis=(1,2))-mag)/(4*11)-.5*kw.get('carry',0.)*mag
        assert (np.diff(phi)>-1.e-10).all()
        if kw.get('carry',0.)==0.:
            assert np.allclose(np.diff(phi),H[1:,:,4].sum(axis=1))
    assert np.all(np.max(abs(X),axis=(1,2))<=5)
    return X,H


def gather(work,arm):
    out=[run(j,arm) for j in range(192)]
    v,h=map(np.array,zip(*out))
    assert np.all(v[:,0]==founding())
    np.savez(work/f'guild_{arm}.npz',X=v.astype(np.int8),H=h)
    print(arm,flush=True)


if __name__=='__main__':
    for arm in (sys.argv[2:] or ARMS):
        gather(Path(sys.argv[1]),arm)

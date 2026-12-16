"""Verify compressed normal equations against direct least squares and bound checks."""
import numpy as np
from settlement import SIGNS, projection, bill, force, ridge
from renewal import state, truth, WORLDS, X


def check(seed=320032):
    rng=np.random.default_rng(seed)
    gap=np.zeros(3)
    for i in range(3000):
        r=rng.integers(1,100)
        j=rng.integers(0,4,r)
        t,h=j%2,j//2
        a=(j==i%4) if i%3==0 else (rng.random(r)<rng.uniform(0.,1.,4)[j])
        y=rng.integers(0,2,r)
        m=np.eye(4)[j]
        q=np.column_stack([np.ones(r),t,h,a])
        fit=np.linalg.lstsq(q,m,rcond=None)[0]
        p=q@fit
        n=m.sum(0).reshape(1,2,2)
        lost,score=projection(n,(y@h)[None],(y@t)[None],y.sum()[None],
                             (a@m).reshape(1,2,2),(a@y)[None])
        normal=np.diag(n.ravel())-lost[0]*np.outer(SIGNS,SIGNS)
        gap[0]=max(gap[0],abs(p.T@m-normal).max())
        gap[1]=max(gap[1],abs(p.T@y-score.ravel()).max())
        nn,ss=ridge((n+2)[None],(score+1)[None],lost[None])
        x=np.linalg.solve(normal+2*np.eye(4),p.T@y+1).clip(.005,.995)
        gap[2]=max(gap[2],abs((ss/nn).ravel()-x).max())
    assert max(gap)<1e-9
    x=np.array([.2,.46,.8])
    for ph,b,low,high,clone in WORLDS.values():
        _,u=state(b)
        raw=np.zeros((2,2))
        price=(np.arange(6000)+.5)/6000
        weights=2*np.where(price<.5,1-ph,ph)
        y=x[:,None]+b*np.array([[1],[0],[-1]])*np.sign(price-.5)
        for i,v in enumerate([y,1-y]):
            f=(v-price)*weights/3
            base=f.sum(0)
            for k,z in enumerate((0,2)):
                raw[i,k]=(f[z].clip(0)+(base-f[z]).clip(0)-base.clip(0)).mean()
        assert np.max(abs(raw-truth(u,ph)))<1.e-8
    print('3000 regression checks and 32 pricing checks. Maximum errors',gap)


if __name__=='__main__':
    check()

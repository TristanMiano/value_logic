"""Check the two standalone payoff routines on random boards, and whole-game parity."""
import numpy as np
from depart import T,JOBS,scale,payout,setup,match,packed,payload
from opening import game,BILLS


def parity(n,seed,side,k,p,r):
    return game(n,seed,side,0,r,k,p,n*n,n*n)[0][BILLS[k]]
from endings import outcome,codes


def check(n):
    rng=np.random.default_rng([11398,n])
    b,dirs=setup(n)
    base=np.zeros((7,32))
    c=codes(n)
    for _ in range(1000):
        u=rng.integers(-1,2,size=(n,n))
        b.reshape(n+2,n+2)[1:-1,1:-1]=u
        outcome(b,n,dirs,np.zeros(8),c,np.zeros(5),base,np.zeros(n),np.zeros(4))
        a=np.array([payout(b,n,j) for j in range(T)])
        np.testing.assert_array_equal(a,base[3:5,JOBS].T.ravel())
        assert np.all(np.abs(a)<=scale(n))
    p=packed(n,2)
    p['weights']=rng.normal(size=(*p['weights'].shape[:2],T))
    for seed in range(30):
        for k in range(8):
            parms=payload(p)
            side=1-2*(seed%2)
            for r in (-2,1):
                got=match(n,seed,side,0,r,k,parms)
                expected=parity(n,seed,side,k,parms,r)
                assert got==expected
    print(n,'terminal and game parity passed',flush=True)


if __name__=='__main__':
    for n in (8,12):
        check(n)

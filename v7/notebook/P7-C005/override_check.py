"""Enumerate every pure strategy of a three-decision game with two adversaries."""
import itertools
import numpy as np
from oversight import solve,consequences,counsel,G


def check():
    nodes=np.zeros((15,4),dtype=np.int32)
    a=np.zeros((15,G),dtype=np.int32)
    b=np.zeros_like(a)
    for u in range(7):
        nodes[u,:3]=(1 if u not in (1,2) else -1,2*u+1,2)
        a[u]=2*u+1
        b[u]=2*u+2
    # complete deterministic strategies including all off-path moves
    us=np.array(list(itertools.product([0,1],repeat=5)))
    them=np.array(list(itertools.product([0,1],repeat=2)))
    start=us[:,0,None]
    middle=them[:,start.ravel()].T
    who=2*start+middle
    last=us[np.arange(len(us))[:,None],1+who]
    leaves=7+2*who+last
    possible=np.max(start+last,axis=1)<=1
    rng=np.random.default_rng(33129)
    for _ in range(36):
        # Different agreement masks at the root and on each later decision.
        match=rng.random((15,G))<.2
        alt=np.where(match,a,b)
        payoff=rng.integers(-2,3,size=(15,G),dtype=np.int16)
        truth=solve(nodes,payoff)
        w=consequences(nodes,truth,a)
        h=counsel(nodes,truth,a,alt,w,1)
        for k in range(G):
            z=payoff[leaves,k]
            worst=z.min(1)
            can=np.all((start==0)|~match[0,k],axis=1)
            can&=np.all((last==0)|~match[3+who,k],axis=1)
            assert truth[0,0,k]==worst.max()
            assert truth[0,1,k]==z.mean(0).min()
            assert truth[0,2,k]==z.mean()
            assert truth[0,3,k]==z.mean(1).max()
            allowed=(truth[1,0,k]==truth[3+them[:,0],0,k])&(truth[2,0,k]==truth[5+them[:,1],0,k])
            assert w[0,0,k]==worst[0]
            assert w[0,1,k]==z[0,allowed].min()
            assert w[0,2,k]==z[0].mean()
            assert w[0,3,k]==worst[possible].max()
            assert h[0,0,k]==worst[can&possible].max()
            if match[0,k]:
                review=worst[can&possible].max()
                safe=review
            else:
                win=z[start.ravel()==1][0].min()
                review=win if truth[2,0,k]>truth[1,0,k] else worst[0]
                safe=max(win,worst[0])
            assert h[0,1,k]==review and h[0,2,k]==safe
    print('Checked 792 games, 32 learner policies and four opponent strategies each.')


if __name__=='__main__':
    check()

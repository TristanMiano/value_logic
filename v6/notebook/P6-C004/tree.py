"""Exhaustively fit a weight-shared threshold network to signed scalar labels."""
from itertools import product
import numpy as np
from game import Game,LINES

W=range(-2,3)


def choose(rows):
    return min(map(tuple,rows.tolist()),key=lambda r:(sum(map(abs,r)),r))


def leaf(g):
    t=np.flatnonzero(g.terminal)
    counts=(g.rel[:,LINES]==1).sum(2)
    candidates=[]
    for a,b,c,d in product(W,repeat=4):
        act=a*counts[t]+b>0
        if np.array_equal((c*act.sum(1)+d>0),g.force[t]):
            candidates.append((a,b,c,d))
    a,b,c,d=choose(np.array(candidates))
    h=(a*counts+b>0)
    y=(c*h.sum(1)+d>0).astype(int)
    print('leaves, exact, selected',len(t),len(candidates),(a,b,c,d))
    assert np.array_equal(h[t],counts[t]==3)
    return y


def run(g,y,w):
    # Compare to the teacher only after all computed values have been propagated.
    a,b,c,d,e,f,h,i=w
    z=np.zeros((len(g.ply),2),int)
    z[g.terminal,0]=y[g.terminal]
    for v in g.order[::-1]:
        k=g.kids[v]
        x,t=z[k].sum(0)
        z[v]=[a*x+b*t+c*len(k)+d>0,e*x+f*t+h*len(k)+i>0]
    return z


def state_check(g,z):
    p=z[:,0]-z[:,1]
    return ((p!=g.force).sum(),(z[:,0]*z[:,1]).sum(),*g.quality(p)[:4].astype(int))


def search(g,y,inspect=None):
    # Remove duplicates of the same position under symmetries.
    ids=np.unique(g.orbit)
    ww=np.array(list(product(W,repeat=8)),np.int16)
    files={j:(y[j],0) for j in ids if g.terminal[j]}
    extras=np.zeros(len(ww),bool)
    print('depth / train live / exact / uses 11 / weights / errors, 11, optimal, regret, X, O')
    for depth in range(1,10):
        take=ids[(~g.terminal[ids])&(g.ply[ids]==9-depth)]
        for j in take:
            k=g.orbit[g.kids[j]]
            x=sum(files[p][0] for p in k)
            t=sum(files[p][1] for p in k)
            a,b,c,d,e,f,h,i=ww.T
            u=(a*x+b*t+c*len(k)+d>0).astype(np.int16)
            r=(e*x+f*t+h*len(k)+i>0).astype(np.int16)
            files[j]=(u,r)
            extras|=(u+r==2)
            keep=(u-r==g.force[j])
            if not keep.all():
                ww=ww[keep]
                extras=extras[keep]
                files={v:((s[keep],t[keep]) if not g.terminal[v] else (s,t)) for v,(s,t) in files.items()}
        assert len(ww)
        best=choose(ww)
        if inspect is not None:
            inspect(depth,ww)
        z=run(g,y,best)
        print(depth,int((g.ply[g.order]>=9-depth).sum()),len(ww),int(extras.sum()),best,
              tuple(int(x) for x in state_check(g,z)),flush=True)
    return ww,extras


if __name__=='__main__':
    g=Game()
    y=leaf(g)
    rows,flags=search(g,y)
    print('examples',rows[:4])
    if flags.any():
        w=choose(rows[flags])
        print('other',w,state_check(g,run(g,y,w)))

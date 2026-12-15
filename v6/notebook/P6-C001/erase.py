"""Reconstruct the last choice with earlier judgments on legal positions."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"seeds"))
import penultimate_test as game
import numpy as np
import itertools

G=.9
PAY=np.sqrt(.5)
CLEAR=G*G*PAY
THREAT=(G*G-G)*PAY/2
CUT=(CLEAR+THREAT)/2
CELL=np.asarray(game.states)
LEFT=(CELL==0).sum(1)


def replace(s,a,sign):
    return s[:a]+(sign,)+s[a+1:]


def table():
    roots=[]
    successors=[]
    probes=[]
    for s,cs in game.tree.items():
        if len(cs)!=2 or not all(c in game.tree for c in cs):
            continue
        i=game.idx[s]
        roots.append(i)
        successors.append([game.idx[c] for c in cs])
        xs=np.flatnonzero(CELL[i]==1)
        assert len(xs)==4
        # Query only on seven occupied cells. Each candidate's old
        # X is now O. Remove one of its four marks to restore turn order.
        probes.append([[game.idx[replace(tuple(-v for v in c),j,0)] for j in xs] for c in cs])
    return tuple(map(np.array,(roots,successors,probes)))


ROOT,CHILD,TEST=table()
DRAW=game.Y[CHILD,1]
CHANGES=(DRAW[:,0]!=DRAW[:,1])
TARGET=game.old_target[TEST]
TRIGGERS=TARGET<CUT
SPLIT=[tuple(itertools.combinations(range(4),q)) for q in range(5)]


def first_test(score,q,cut=CUT):
    if q==0:
        return DRAW.mean(1)
    # For each test side sample q distinct deletions uniformly
    # without replacement. Choose it unless a threat is detected.
    observed=score[TEST][:,:,np.array(SPLIT[q])]
    alarm=np.mean(observed.min(-1)<cut,axis=2)
    return ((1-alarm)*DRAW+alarm*DRAW[:,::-1]).mean(1)


def pick(prices,draw=DRAW):
    best=prices==prices.max(axis=1,keepdims=True)
    return (draw*best).sum(1)/best.sum(1)


def full(score):
    return pick(score[TEST].min(2))


def forward(score):
    return pick(score[CHILD])


def defender():
    assert np.all(LEFT[ROOT]==2) and np.all(LEFT[TEST]==2)
    assert game.continuing[TEST].all() and game.continuing[CHILD].all()
    assert np.max(abs(game.old_target[CHILD]+G*PAY))<1.e-12
    assert np.max(abs(game.old_target[ROOT]-CLEAR))<1.e-12
    assert np.max(abs(np.where(TRIGGERS,THREAT,CLEAR)-TARGET))<1.e-12
    assert np.array_equal((~TRIGGERS.any(axis=2)).astype(float),DRAW)
    assert np.min(TRIGGERS.sum(2)[DRAW==0])>=2
    assert np.all(first_test(game.old_target,3)==DRAW.max(1))
    print("states, decisive",len(ROOT),sum(CHANGES),"draw opportunities",int(DRAW.max(1).sum()))
    print("unique probes",len(np.unique(TEST)),"unique children",len(np.unique(CHILD)))
    count,ns=np.unique(TRIGGERS.sum(2)[DRAW==0],return_counts=True)
    print("trigger counts on losses",dict(zip(count.tolist(),ns.tolist())))
    for q in range(5):
        v=first_test(game.old_target,q)
        print(q,"exact draw",v.mean(),"on decisive",v[CHANGES].mean())
    group=(game.continuing & (LEFT==1))
    assert set(CHILD.ravel())<=set(np.flatnonzero(group))
    print("all final one-empty decisions",group.sum())
    for idx in np.flatnonzero(CHANGES)[:1]:
        print("example",CELL[ROOT[idx]].reshape(3,3),DRAW[idx],TARGET[idx])


if __name__=="__main__":
    defender()

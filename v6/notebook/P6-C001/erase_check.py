"""Check the two score templates, masks and direct signed line rule separately."""
import numpy as np
from itertools import combinations
from math import comb
from fractions import Fraction
from game_train import partition, game, CELL,CHILD,TEST,FOIL,ROOT,CHANGES,DRAW,LEFT
from erase import CLEAR,THREAT


def direct(board,seat):
    row=board.reshape(3,3)==seat
    return bool(row.all(0).any() or row.all(1).any() or
                np.diag(row).all() or np.diag(row[:,::-1]).all())


def position(s):
    x=CELL[s]
    return frozenset(tuple(np.rot90(b,t).ravel())
                    for b in [x.reshape(3,3),x.reshape(3,3).T] for t in range(4))


def verify():
    assert len(ROOT)==280 and sum(CHANGES)==168
    assert list(np.bincount(DRAW.sum(1).astype(int)))==[80,168,32]
    for case,rows in enumerate(CHILD):
        clear=[]
        for pos,idx in enumerate(rows):
            c=CELL[idx]
            assert not direct(c,1) and not direct(c,-1)
            forecast=not direct(np.where(c==0,1,c),1)
            assert forecast==DRAW[case,pos]
            clear.append(forecast)
            for j in TEST[case,pos]:
                earlier=CELL[j]
                now=[]
                for free in np.flatnonzero(earlier==0):
                    edited=earlier.copy()
                    edited[free]=-1
                    now.append(direct(edited,-1))
                assert sum(now)<=1
                assert np.isclose(game.old_target[j],THREAT if any(now) else CLEAR)
    # Historical 27-pattern counts actually supply the rule. A line
    # with two opponent marks and one blank is an X win on the last move.
    danger=game.inputs[CHILD][:,:,[19+8,19+20,19+24]].sum(2)>0
    assert np.array_equal(~danger,DRAW.astype(bool))
    orbits=[position(i) for i in range(len(CELL))]
    for seed in list(range(75101,75197))+list(range(82101,82181))+list(range(101101,101197)):
        tr,held=partition(seed)
        used=np.concatenate([a[held].ravel() for a in (ROOT,CHILD,TEST,FOIL)])
        test={orbits[i] for i in used}
        assert all(orbits[i] not in test for i in np.flatnonzero(tr))
    print("272 partitions checked. All held positions and queries absent, including symmetry.")


def minimax():
    for m in range(2,10):
        for k in range(2,m+1):
            witnesses=list(combinations(range(m),k-1))
            for q in range(m+1):
                # Error for each possible allocation along an all-clear transcript.
                risks=[Fraction(sum(set(range(j)).issubset(w) for w in witnesses),
                                2*len(witnesses)) for j in range(q+1)]
                assert min(risks)==Fraction(comb(k-1,q),2*comb(m,q))
    print("finite coverage bound checked through m=9")


if __name__=="__main__":
    verify()
    minimax()

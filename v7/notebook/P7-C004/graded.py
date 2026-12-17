"""Keep both orientations and do not pool prizes in incomparable units."""
import numpy as np
from pathlib import Path
from league import GOALS, TEACHERS, STUDENTS, SCHEMES

N = len(TEACHERS)
D = N+len(STUDENTS)*len(GOALS)
TAGS = (*TEACHERS, *STUDENTS)
ORIGINS = ('maximize','minimize')


def raw(archive):
    fees = archive['scores']
    op, _, games, goal = fees.shape
    score = fees[:,:4*D].reshape(op, 2, 2, D, games, goal)
    scripts = fees[:,4*D:]
    return score, scripts


def earnings(archive, start=0, stop=None):
    score, scripts = raw(archive)
    earned = score[...,start:stop,:].mean(-2)
    controls = scripts[...,start:stop,:].mean(-2)
    base = controls[:,0]
    decision = archive['vote']
    out = np.empty((2, 2, 2, len(TAGS), len(GOALS)), float)
    # Opponent, training A/B, goal orientation, policy, goal.
    for j in range(2):
        sign = 1-2*j
        action = decision*sign
        take = np.where(action>0, earned[:,:,0,:N], earned[:,:,1,:N])
        take = np.where(action==0, base[:,None,None,:], take)
        out[:,:,j,:N] = sign*(take-base[:,None,None,:])
        codes = earned[:,:,j,N:].reshape(2, 2, -1, len(GOALS), len(GOALS))
        out[:,:,j,N:] = sign*(np.diagonal(codes, axis1=-2, axis2=-1)-base[:,None,None,:])
    return out, controls


def load(work, n, ids, split=1):
    packs = []
    for k in ids:
        with np.load(Path(work)/'paired'/str(n)/str(k)/f'league{split}.npz') as d:
            packs.append(dict(d))
    return packs

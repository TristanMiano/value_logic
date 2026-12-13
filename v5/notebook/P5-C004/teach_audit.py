"""Independent checks of paired scoring and common objective under the masks."""
from teach_setup import Game, GAMES, Curriculum, VAR, R
from teach import exact_compare
import numpy as np


def check(g,b):
    c = Curriculum(g,b)
    uniform,changed = exact_compare(g,b)
    assert len(set(g.orbit[uniform.test])&set(g.orbit[uniform.train]))==0
    assert len(set(g.initial)&set(c.fit))==0
    assert np.allclose(changed.pay[:,::2],-changed.pay[:,1::2])
    assert np.allclose(c.potential[:,g.initial],0)
    before = c.A[c.fit]
    for i in range(len(VAR)):
        z = c.z[i] * np.sqrt(R/g.na)
        if VAR[i]=='natural':
            z = z+c.orig[c.fit].mean(axis=0)
        labels = c.q[:,:1]+g.side[g.S,None]*c.potential[i,g.S]
        original = c.action[:,:,None] + z[:,None,:]
        # Compare every fitted row as an action value per copy, including
        # the mask-to-label map and the initial action label intercept.
        valid = np.isin(g.S,c.fit)
        assert np.max(abs(labels[valid]-original[g.legal][valid]))<1e-10
        full = (original[c.fit]/np.sqrt(R)).reshape(len(c.fit),-1)
        full -= full.mean(0)
        U,_,_ = np.linalg.svd(before.T@full, full_matrices=False)
        assert np.linalg.norm(U[:,:R]@U[:,:R].T-c.P[i]@c.P[i].T)<1e-6
    # Rank-3 curriculum, scalar equation fit for one reward, all actions.
    h = c.low(0)[0]
    e = changed
    train = e.train[:128]
    x = (h-h[train].mean(0))/h[train].std(0).clip(.01)
    x = np.c_[x,np.ones(g.n)]
    score = np.full(g.legal.shape,-np.inf)
    q = e.q[:,0]
    for j in range(g.na):
        ids = train[g.legal[train,j]]
        if len(ids)==0:
            score[g.legal[:,j],j] = q[g.row[train][g.row[train]>=0]].mean()
            continue
        w = np.sqrt(1./g.num[ids])
        w /= np.linalg.norm(w)
        X = np.vstack([x[ids]*w[:,None], .1*np.eye(R,R+1)])
        y = np.r_[w*q[g.row[ids,j]],np.zeros(R)]
        u = np.linalg.lstsq(X, y, rcond=None)[0]
        score[g.legal[:,j],j] = x[g.legal[:,j]]@u
    pick = score.argmax(1)
    second = np.sort(score,axis=1)[:,-2]
    margin = (score.max(1)-second).min()
    policy = g.row[np.arange(g.n),pick]
    value = np.r_[np.zeros(g.n),e.pay[:,0]]
    for i in reversed(range(g.n)):
        value[i] = (e.g.P[policy[i]]@value)[0]
    money = value[:g.n]@(g.side*e.test_w)
    err = abs(money-e.run(h)[0][0])
    assert err<1e-8 or margin<1e-9
    print(g.name,"return discrepancy",err,"minimum score gap",margin,flush=True)


if __name__=="__main__":
    for name in GAMES:
        check(Game(name),612)

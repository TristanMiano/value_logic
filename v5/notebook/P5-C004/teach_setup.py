"""Prepare C004 level interventions from the public C003 dynamics.

Everything up through Curriculum uses only the old game, split and terminal
attribute dictionary. No new prize weights or changed-opponent labels enter.
"""
from pathlib import Path
import sys
sys.path.insert(1, str(Path(__file__).resolve().parents[1]/'P5-C003'/'transfer'))
from copy import copy
from time import perf_counter
import numpy as np
from scipy.sparse import csr_matrix
from solve import Game, argbest, NAMES
from trial import features, Exam
from prizes import basis, teachers, EXAM

GAMES = NAMES[:6]
PRIOR = ('center-', 'adjacent own color-', 'center-', 'center-', 'local.2+', 'cell.6-')
BLOCKS = tuple(range(600,624))
VAR = ('steer','same','earlier','boost','state','rawpc','random','shuffle','zero','natural')
BASE = ('empty','raw','untrained','designed','legal','target','dictionary')
R = 3


def zero(x, fit):
    return x-x[fit].mean(0)


def canon(P, fit=slice(None)):
    B = P[fit]
    sign = np.sign(B[np.argmax(np.abs(B), axis=0), np.arange(B.shape[1])])
    assert (sign != 0).all()
    return P*sign[None, :]


def projection(Y, train):
    x = zero(Y, train)
    _, s, wt = np.linalg.svd(x[train], full_matrices=False)
    keep = s > s[0]*1e-8
    W = (wt[keep].T/s[keep][None, :])
    A = canon(x@W, train)
    assert np.max(abs(A[train].T@A[train]-np.eye(keep.sum()))) < 1e-7
    return A


def top(A, d=R):
    x, v = np.linalg.eigh(A)
    return canon(v[:, -1:-d-1:-1])


def panels(g, q):
    mean = np.add.reduceat(q, g.offset[:-1], axis=0)/g.num[:, None]
    delta = q-mean[g.S]
    return g.scatter(delta).reshape(g.n, -1), mean


def align(P, T):
    return np.sum((T.T@P)**2)/(T*T).sum()


def levels(G, S, mult=2.):
    """Return columns W with B=W W' in the weighted row coordinates."""
    t = mult*np.linalg.eigvalsh(G)[-1]
    perp = G@S-S@(S.T@G@S)
    W = np.sqrt(t)*S-perp/np.sqrt(t)
    H = G+W@W.T
    v = top(H, S.shape[1])
    assert np.linalg.norm(v@v.T-S@S.T) < 1e-7
    assert np.allclose(S.T@H@(np.eye(len(G))-S@S.T), 0, atol=1e-8, rtol=1e-8)
    return W


def old_prizes(g):
    T, labels = teachers(g)
    prize = T[:, labels.index(PRIOR[GAMES.index(g.name)])]
    return np.column_stack([g.W, prize])


class Curriculum:
    def __init__(self, g, b):
        self.g, self.block = g, b
        learn, test = g.parts(b)
        fit = self.fit = np.setdiff1d(learn, g.initial)
        self.test = test
        self.old = old_prizes(g)
        self.q = g.solve(self.old)[0]
        controls = features(g, b)
        self.base = controls
        self.A = A = projection(np.c_[g.raw, controls[2]], fit)
        old, self.orig = panels(g, self.q[:, :1])
        self.action = old
        self.D = zero(old, fit)
        assert np.max(abs(old.sum(1))) < 1e-10
        self.intercept = old[fit].mean(0)
        psi = np.column_stack([x/np.sqrt(3*x.shape[1]) for x in basis(g)])
        changed, average = panels(g, g.solve(psi, True)[0])
        T = A[fit].T@changed[fit]
        H = A[fit].T@average[fit]
        self.T, self.H = T, H
        self.S = S = top(T@T.T)
        self.target = A@S
        self.dictionary = np.c_[g.raw, controls[2]]
        self.DL = DL = A[fit].T@self.D[fit]
        self.G = G = DL@DL.T
        self.boost = boost = levels(G, S)
        seed = [971302, b, GAMES.index(g.name)]
        rng = np.random.default_rng(seed)
        _, aux = panels(g, self.q[:, 1:])
        A0 = A[fit].T@g.raw[fit]
        def repeat(y):
            return np.repeat(zero(y, fit), R, axis=1)*np.sqrt(g.na/R)
        perm = A@boost
        # No transfer across train and test. Keep timing and role.
        for ids in (fit, test):
            for st in np.unique(g.step[ids]):
                for sign in (-1, 1):
                    keep = ids[(g.step[ids] == st)&(g.side[ids] == sign)]
                    perm[keep] = perm[rng.permutation(keep)]
        random = np.linalg.qr(rng.standard_normal((A.shape[1], R)))[0]
        self.energy = E = (boost*boost).sum()
        z = np.stack([A@boost, repeat(self.orig), repeat(aux), A@S,
                      A@top(H@H.T), A@top(A0@A0.T), A@random, perm,
                      np.zeros_like(perm), repeat(self.orig)])
        for i in range(8):
            z[i] *= np.sqrt(E/(z[i,fit]**2).sum())
        # Training signals are in orthogonal output coordinates. Recover the
        # actual legal mean on each task by multiplying by sqrt(R / g.na).
        z[:, g.initial] = self.orig[g.initial]*np.sqrt(g.na/R)
        self.z = z
        assert np.allclose(z[:, fit].mean(1), 0, atol=1e-9)
        assert np.allclose((z[:8,fit]**2).sum((1,2)), E)
        self.normalizer = np.sqrt(((self.D[fit]**2).sum()+E)/(len(fit)*(g.na+R)))
        self.labels = np.concatenate([np.repeat(self.D[None], len(z), axis=0), z], axis=2)
        # A global output shift never changes the trained intercept convention.
        self.labels[:, g.initial] = 0.
        self.potential = ((z*np.sqrt(R/g.na)-self.orig[None])*g.side[None,:,None])
        # The natural arm includes its fixed global level intercept. It is
        # subtracted in the supervised fit just as for the action columns.
        self.potential[-1] = 0.
        assert np.max(abs(self.potential[:,g.initial])) < 1e-10
        self.pre, self.P, self.margins = self.before()
        assert self.pre[0, 0] >= self.pre[:,0].max()-1e-9

    def before(self):
        preds, planes, margins = [], [], []
        for t in range(len(VAR)):
            W = self.A[self.fit].T@self.z[t,self.fit]
            H = self.G+W@W.T
            P = top(H)
            values = np.linalg.eigvalsh(H)
            gap = values[-R]-values[-R-1]
            preds.append([align(P, self.T), align(P, self.H)])
            planes.append(P)
            margins.append(gap)
        return np.array(preds), np.array(planes), np.array(margins)

    def low(self, j):
        P = self.P[j]
        h = self.A@P*np.sqrt(len(self.fit))
        q = self.A@P@P.T@self.DL + self.intercept
        return h,q


def opponent(g):
    # Select an ordinary payoff for the opponent, unrelated to the new
    # student's reward. Its stationary choice uses original focal Q against
    # uniform replies. Ties retain support. Focal actions are not changed.
    standard = g.solve(g.W[:, None])[0][:, 0]
    mx = np.maximum.reduceat(standard, g.offset[:-1])
    yes = (standard >= mx[g.S]-1e-10).astype(float)
    count = np.add.reduceat(yes, g.offset[:-1])
    weights = .2/g.num[g.S]+.8*yes/count[g.S]
    assert np.allclose(np.add.reduceat(weights, g.offset[:-1]),1)
    own = copy(g)
    row, col, prob = [], [], []
    for i,s in enumerate(g.states):
        for a, tr in g.spec.moves(s):
            r = g.row[i,a]
            for x,p in tr:
                if g.spec.finished(x):
                    row.append(r)
                    col.append(g.index[x])
                    prob.append(p)
                else:
                    for b, more in g.spec.moves(x):
                        v = weights[g.row[g.index[x],b]]
                        for y,q in more:
                            row.append(r)
                            col.append(g.index[y])
                            prob.append(p*q*v)
    own.P = csr_matrix((prob,(row,col)), shape=g.P.shape)
    own.P.sort_indices()
    own.kernel = (own.offset,own.P.indptr,own.P.indices,own.P.data)
    assert np.max(abs(own.P.sum(1)-1)) < 1e-10
    return own, weights


def physical(g, pay, reply=None, potentials=None):
    """Independent original-turn recursion in first-seat payoff units."""
    m = pay.shape[1]
    pot = np.zeros((g.n+g.e,m))
    if potentials is not None:
        pot[:g.n] = potentials
    assert np.max(abs(pot[g.initial])) < 1e-10
    q = np.empty((g.L, m))
    for seat in np.unique(g.side):
        price = np.zeros((g.n+g.e, m))
        price[g.n:] = pay
        for i in range(g.n-1,-1,-1):
            branches = []
            for a, choices in g.spec.moves(g.states[i]):
                y = sum(p*(price[g.index[t]]+pot[i]-pot[g.index[t]]) for t,p in choices)
                branches.append(y)
                if seat == g.side[i]:
                    q[g.row[i,a]] = y*seat
            if seat == g.side[i]:
                price[i] = seat*np.max(seat*np.array(branches), axis=0)
            elif reply is None:
                price[i] = np.mean(branches,axis=0)
            else:
                price[i] = reply[g.offset[i]:g.offset[i+1]] @ np.array(branches)
    return q


def audit(g,c):
    x = c.potential.transpose(1,0,2).reshape(g.n,-1)
    y = np.repeat(g.W[:,None], x.shape[1], axis=1)
    pred = physical(g, y, potentials=x)
    maxdiff = np.max(abs(pred - (c.q[:, :1]+g.mult*x[g.S])))
    assert maxdiff < 1e-10
    # Check that moving to orthogonal output coordinates preserves the
    # average squared norm of any teaching signal, including all illegal pads.
    for t in range(len(VAR)):
        z = c.z[t]*np.sqrt(R/g.na)
        full = c.D[:,:,None]+z[:,None,:]
        assert np.allclose((full[c.fit]**2).sum()/R,(c.labels[t,c.fit]**2).sum())
    other, w = opponent(g)
    tests = np.c_[c.old,np.random.default_rng(85128).uniform(-1,1,size=(g.e,3))]
    q = physical(other,tests,reply=w)
    err = np.max(abs(q-other.solve(tests)[0]))
    assert err < 1e-10
    v = other.solve(tests)[1]
    test = c.test
    assert np.allclose(other.evaluate(tests, argbest(q,other.offset),test),
                       (g.weights(test)*g.side)@v)
    return maxdiff, err


if __name__ == "__main__":
    for name in GAMES:
        g = Game(name)
        c = Curriculum(g, 600)
        print(name, c.energy, c.margins.min(), audit(g,c),flush=True)

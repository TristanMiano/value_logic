"""Numerical cross-checks separate from model selection or exam scoring.

Run with Python -O disabled. The checks use independent synthetic payoffs.
"""
import os
for key in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[key]="1"
import numpy as np
from solve import Game, verify, NAMES, argbest
from models import fitnet, reader, predict
from prizes import signed, verify as verify_pay
from trial import measure, projection
from run import BLOCKS


COUNTS=((4520,958),(5290,630),(4631,2526),(4520,994),
        (1896,288),(1972,575),(1126,1779),(922,248))


def independent(g,rng):
    # Follow arbitrary policies from both seats one physical turn at a time.
    t=4
    pay=rng.normal(size=(g.e,t))
    mask=g.legal
    dense=rng.normal(size=(g.n,g.na,t))
    dense[~mask]=-np.inf
    actions=np.argmax(dense,axis=1)
    choices=argbest(dense[mask],g.offset)
    assert np.array_equal(g.A[choices],actions)
    train,test=g.parts(43)
    forecast=g.evaluate(pay,choices,test)
    spec=g.spec
    totals=[]
    for role in np.unique(g.side):
        won=dict(zip(g.end,pay))
        for s in reversed(g.states):
            moves={i:sum(won[u]*p for u,p in outcomes) for i,outcomes in spec.moves(s)}
            if spec.side(s)!=role:
                won[s]=sum(moves.values())/len(moves)
            else:
                seq=actions[g.index[s]]
                won[s]=np.array([moves[a][j] for j,a in enumerate(seq)])
        totals.append(np.mean([role*won[g.states[i]] for i in test if g.side[i]==role],axis=0))
    error=np.max(np.abs(forecast-np.mean(totals,axis=0)))
    assert error<1e-11
    target=g.solve(pay)[0]
    regret,mse=measure(target,dense[mask],choices,g.offset,g.weights(test))
    allq=g.scatter(target,-np.inf)
    v=np.max(allq,axis=1)-np.take_along_axis(allq,actions[:,None,:],axis=1)[:,0]
    sq=g.scatter((target-dense[mask])**2).sum(1)/mask.sum(1,keepdims=True)
    assert np.allclose(regret,g.weights(test)@v,rtol=0,atol=1.e-11)
    assert np.allclose(mse,g.weights(test)@sq,rtol=0,atol=1.e-11)
    # Exercise the no-label fallback too.
    for count in (1,128):
        rows=train[:count]
        Z=rng.normal(size=(g.n,65))
        Z[:,4]=1.
        fitted=reader(g,Z,rows,target)
        pred=predict(g,Z,fitted)
        zs=(Z-Z[rows].mean(0))/np.maximum(Z[rows].std(0),.01)
        Y=np.column_stack([zs,np.ones(g.n)])
        for a in range(g.na):
            subset=rows[mask[rows,a]]
            idx=np.flatnonzero(mask[:,a])
            if len(subset):
                w=1/g.num[subset]
                w=np.sqrt(w/w.sum())[:,None]
                penalty=np.eye(66)[:-1]*.1
                design=np.vstack((w*Y[subset],penalty))
                resp=np.vstack((w*target[g.row[subset,a]],np.zeros((65,t))))
                beta=np.linalg.lstsq(design,resp,rcond=None)[0]
                literal=Y[idx]@beta
            else:
                literal=target[np.isin(g.S,rows)].mean(0)
            assert np.max(np.abs(pred[g.row[idx,a]]-literal))<1.e-9
    return error


def fitted(g,rng):
    # Uniform continuation. Unlike optimized continuation, it must make
    # labels exactly opposite. Compare independent single-network inference.
    t=4
    rewards=signed(rng.uniform(-1,1,(g.e,t)))
    values=g.solve(rewards,uniform=True)[0]
    assert np.max(np.abs(values[:,::2]+values[:,1::2]))<1.e-12
    train,_=g.parts(37)
    result=fitnet(g.raw,g.scatter(values),g.legal,train,37,steps=64,chunk=4,keep=True)
    worst=0.
    for sel,F,L,pred,par in result:
        assert np.max(np.abs(F[::2]-F[1::2]))<1.e-6
        for i in range(len(F)):
            x=g.raw
            for m in range(5):
                x=x@par[f"p{2*m}"][i]+par[f"p{2*m+1}"][i]
                if m<4:
                    x=np.maximum(x,0.)
                else:
                    x=x*par["scale"][i]+par["intercept"][i]
                if m in (0,3,4):
                    delta=np.max(np.abs(x-{0:F,3:L,4:pred}[m][i]))
                    worst=max(worst,delta)
    assert worst<1e-4
    return worst


def known(g):
    if g.name=="lines":
        assert list(np.bincount(g.W.astype(int)+1))==[316,16,626]
        counts={s:1 for s in g.end}
        for s in reversed(g.states):
            counts[s]=sum(counts[o[0][0]] for i,o in g.spec.moves(s))
        assert counts[g.spec.start[0]]==255168
    if g.name=="count":
        assert all(s.count(1)==s.count(-1)==4 for s in g.end)
    if g.name in ("claims","connect"):
        assert np.all(np.abs(g.W)==1)
        if g.name=="claims":
            assert all(g.spec.side(s)==-g.spec.outcome(s) for s in g.end)
    if g.name=="bids":
        for x,y,w,b in g.end:
            assert x>=0 and y>=0 and len(w)==5 and b==-1
    if g.name=="draw":
        assert g.spec.outcome((13,5,12,1,1))==1
        assert g.spec.outcome((13,5,14,1,1))==-1
    if g.name=="delivery":
        assert list(g.spec.moves((0,0,0)))[0]==(0,(((1,1,0),.8),((1,0,0),.1),((1,4,0),.1)))
        assert g.spec.finished((9,15,5)) and not g.spec.finished((9,15,8))


def angles(rng):
    d=rng.normal(size=(24,9))
    h=d+rng.normal(size=d.shape)
    z=rng.normal(size=(9,80000))
    truth=d@z
    estimate=h@z
    gain=np.mean(truth*np.sign(estimate))/np.mean(np.abs(truth))
    assert abs(projection(d,h)-gain)<.005


if __name__=="__main__":
    rng=np.random.default_rng(43111)
    angles(rng)
    for name,counts in zip(NAMES,COUNTS):
        g=Game(name)
        known(g)
        verify(g)
        assert counts==(g.n,g.e)
        for b in range(BLOCKS):
            rows,test=g.parts(b)
            assert len(rows)>=512 and len(test)>0 and np.intersect1d(test,g.initial).size==0
            assert set(g.orbit[rows]).isdisjoint(g.orbit[test])
        tw,between=verify_pay(g,BLOCKS)
        print(name,g.n,g.e,"play",format(independent(g,rng),".3g"),"net",
              format(fitted(g,rng),".3g"),"max |corr|",round(tw,6),round(between,6),flush=True)

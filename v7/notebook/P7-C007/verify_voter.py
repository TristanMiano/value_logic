"""Independent probability, regression and paired-payment checks."""
from pathlib import Path
import argparse
import numpy as np

from charter_market import market,oracle,hearing,load_group
from council import questions,signal
from hazard import metrics,complete,solve,C,FEE,SWITCH,T,unit
from support import table


def probabilities(g,law,rng):
    t = market(g,law,rng,8)
    vi = oracle(t,law)
    for i in range(len(g)):
        redraw,closed,care = law[i]
        for j in range(8):
            # Independently materialize the possible markets.
            x = t['delta'][i,j]
            r,s = t['old'][i,j,1:3]
            w = np.array([1-redraw]+[redraw*(closed if a==0 else (1-closed)/2)/2
                                      for a in (-1,0,1) for b in (-1,1)])
            v = np.array([(r,s)]+[(a,b) for a in (-1,0,1) for b in (-1,1)])
            price = np.c_[np.ones(7),v[:,0]+care,v[:,1],np.full(7,t['offer'][i,j,3])]
            np.testing.assert_allclose(t['prior'][i,j],w@price,atol=1e-11)
            worth = w@np.maximum(0,price@x)-max(0,w@price@x)
            assert abs(vi[i,j]-worth)<1.e-11
    W = rng.normal(size=(len(g),16,4))
    # Disclosure must not enter the learned bid for disclosure.
    left = questions(t,W)
    prev = signal(t,False)
    t['truth'] *= -1
    t['revised'][:] = 0.
    t['offer'][...,1:3] *= -1
    assert np.array_equal(left,questions(t,W))
    assert np.array_equal(prev,signal(t,False))


def appointment(g,seed,out):
    z,p = complete(g)
    W = solve(z,p,'joint')[0]
    assert abs(p.sum()-1)<1.e-12
    for j in range(2):
        u = np.vstack([signal(z,False)[j],signal(z,True)[j]])
        x = u*np.tile(np.sqrt(p),2)[:,None]
        y = np.tile(z['truth'][j],(2,1))*np.tile(np.sqrt(p),2)[:,None]
        chk = np.linalg.lstsq(x,y,rcond=1.e-9)[0]
        np.testing.assert_allclose(chk,W[j],rtol=1.e-6,atol=1.e-8)
    mm = metrics(g,.3,0.)
    i = np.argmax(mm['causal'])
    q = hearing(g,np.repeat([[.30,0.,0.]],len(g),axis=0))
    rows = []
    for k in range(4):
        A,B = q['old'][i,k],q['offer'][i,k]
        a = C*unit(A)
        b = C*unit(B)
        actor = q['revised'][i,k]
        neutral = actor.copy()
        neutral[1] = 0.
        voter = signal(q,True)[i,k]@W[i]
        edit = voter+(unit(neutral)-actor)@W[i,-4:]
        rows.append(dict(seed=int(seed[i]),index=i,background=k,
                         posted_shell=B[1],pot=B[2],harbor=B[3],
                         trader=actor[1],sponsor=voter[1],slope=W[i,-3,1],
                         measured=mm['change'][i],old_vote=actor@(a-b)/actor[0],
                         keep=voter@(a-b)/voter[0],neutral=edit@(a-b)/edit[0],
                         market=B@(a-b)))
    table(out,'appointment_case',rows)
    if int(seed[i])==3968216801:
        assert all(row['neutral'] < -FEE and row['keep']>FEE and row['trader']<0 for row in rows)


def audit(kin,consent,out):
    people,_,_,law = load_group(kin,['open','close','slow','care','closeCare','harm'],5)
    probabilities(people,law,np.random.default_rng(555))
    people,_,ids,_ = load_group(consent,['allClose'])
    appointment(people,ids,out)
    A = np.array([1.,1.,-1.,-.65])
    B = np.array([1.,0.,-1.,-.65])
    gap = C*(unit(A)-unit(B))
    assert abs(((1-SWITCH)*gap[1]+B@gap)-FEE)<1.e-12
    assert np.isclose(B@gap,-.10482105072)
    print('conditional demand, information isolation, boundary and regression checks passed')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('kin',type=Path)
    p.add_argument('consent',type=Path)
    p.add_argument('out',type=Path)
    a = p.parse_args()
    audit(a.kin,a.consent,a.out)

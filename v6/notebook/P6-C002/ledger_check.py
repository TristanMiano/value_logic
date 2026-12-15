"""Reconstruct observation probabilities and choices without the simulator update."""
from ledger_test import paths,train,reference,comparison,plan,evaluate,TEST,TEACH,REC
from teach_check import bids
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import numpy as np,math


def joint(prior,teacher):
    raw=defaultdict(float)
    for s in [-1,1]:
        for bits in product([-1,1],repeat=3):
            t=(1+s*math.prod(bits))//2
            for noise in [-1,1]:
                m=(1+s*prior)/16*(.75 if noise==1 else .25)
                y=[int(math.prod(bits)*noise>0),int(min(bits)>0),int(bits[0]>0)][teacher]
                raw[t,y,s]+=m
    return raw


def independent(z,choices,est,fee):
    # Work forward on every hypothesis and record pair. Terminal buyer prices
    # are held fixed from the learned policy. Derive the actual integrated gain.
    worth=0.
    spending=0.
    orders=0.
    beliefs=[[joint(x,i) for i in range(3)] for x in [-1.,1.]]
    for s in [-1,1]:
        base=(1+s*z)/2

        def extend(index,depth,mass):
            nonlocal worth,spending,orders
            action=choices[depth][0][index] if depth<2 else 3
            if action==3:
                for outcome in product([-1,1],repeat=3):
                    grade=(1+s*math.prod(outcome))//2
                    payment=[int(math.prod(outcome)>0),int(min(outcome)>0)]
                    for price,x in zip(est[depth][0][index,grade],payment):
                        worth+=mass*price*(x-price*.5)/16
                return
            spending+=mass*fee[action]
            orders+=mass
            for t,y in product([0,1],repeat=2):
                w=beliefs[(s+1)//2][action][t,y,s]
                if w:
                    extend(12*index+4*action+2*t+y,depth+1,w*mass)
        extend(0,0,base)
    # Old-optimum payoff derived in the rational calculation.
    return worth-spending-float(bids(F(str(z)),F(1),0)['stop']),spending,orders


def check():
    z=np.linspace(-.99,.99,199)
    real,_=paths(None,z)
    mass,post=reference(z)
    worst=0
    for i,x in enumerate(z):
        for a in range(3):
            law=joint(x,a)
            for t,y in product([0,1],repeat=2):
                m=law[t,y,1]+law[t,y,-1]
                ix=a*4+2*t+y
                worst=max(worst,abs(m-mass[i,ix]),
                          abs((law[t,y,1]-law[t,y,-1])/m-post[i,ix]))
    for fee in [.0005,.006,.01,.010875,.015]:
        known=plan(real,np.full((len(z),3),fee))
        assert np.max(known[0][1][:,2]-np.max(known[0][1][:,:2],axis=1))<1.e-11
        got=evaluate(real,real,np.full((len(z),3),fee),known)[0]
        for r in range(1,199,7):
            base=F(round(100*z[r]),100)
            values=bids(base,F(str(fee)),2)
            worst=max(worst,abs(float(max(values.values())-values['stop'])-got[r]))
    # A distinct deliberately undertrained learner, actual costs and decisions.
    m=train(9016,steps=100)
    g=np.random.default_rng(117)
    for mode in ('center','plug','change'):
        for _ in range(20):
            x=g.uniform(-1,1)
            f=g.uniform(0,.01,(1,3))
            real,est=paths(m,np.array([x]))
            ch=plan(est,f,mode)
            got=np.array(evaluate(real,est,f,ch)).ravel()
            other=independent(x,ch,est,f[0])
            worst=max(worst,np.max(abs(got-other)))
    print('199 prior values, 145 rational choices, 60 forward plans. Worst discrepancy',worst)
    assert worst<2.e-12


if __name__=='__main__':
    check()

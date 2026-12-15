"""Audit denominators, paired worlds and all simple Boolean cases independently."""
from itertools import product
from pathlib import Path
import csv
import numpy as np
from jobs import Arm, first_order, pair, truth, frame, record, from_prices, reflection
from hedged import R, teaching
from twins import challenge
from prices_test import transactions


def hard():
    for n in range(1,10):
        vals=np.array(list(product((0.,1.),repeat=n)))
        mu=vals.mean(1)
        x=vals-mu[:,None]
        all_prices=vals @ vals.T / n
        proxy=all_prices[:,:,None]+mu[:,None,None]*x[None,:,:]+mu[None,:,None]*x[:,None,:]
        expected=vals[:,None,:]*vals[None,:,:]
        ok=((proxy>.5)==expected).all()
        assert ok==(n<=5)
        if n in (4,5,6):
            print(n,"smallest 1, largest 0",proxy[expected==1].min(),proxy[expected==0].max())
    a=Arm(17,"four")
    cases=np.array(list(product((0.,1.),repeat=4)))
    u=from_prices(cases,a.o)
    assert np.max(abs(u-record(cases,a.o)))<1.e-13
    ands=first_order(u[:,None,:],u[None,:,:])
    assert np.all((truth(ands,a.o)>.5)==(cases[:,None,:]*cases[None,:,:]))


def same(x,y):
    assert np.max(abs(x-y)) < 1.e-11


def audit(s,tied,twin):
    a=Arm(s,"four",tied,twin)
    b=Arm(s,"four",tied,not twin)
    o=a.o
    u,v,z,k,y=challenge(a,2048,stream=301)
    all_b=challenge(b,2048,stream=301)
    for left,right in zip((u,v,z,k),all_b):
        same(left,right)
    same(2*k,y+all_b[-1])
    same(y-k,((truth(u,o)-.5)*(truth(v,o)-.5)*(truth(z,o)-.5)).mean(1))
    assert abs(y-k).min()>1.e-11
    for x in (u,v,z):
        p=truth(x,o)
        assert (p>=0.).all() and (p<=1.).all()
        same(from_prices(p,o),x)
        same(p.mean(1),.5)
        same((p*a.test).mean(1),.25)
    w=first_order(u,v)
    same(first_order(w,z)[:,0],k)
    pics=teaching(a,0,128)
    other=teaching(b,0,128)
    for left,right in zip(pics[:4],other[:4]):
        same(left,right)
    if tied:
        assert np.array_equal(pics[-1],other[-1])
    else:
        assert np.mean(abs(pics[-1]-other[-1]))>.01
    p,q,i,j,l,d,e,m=transactions(a)
    def portfolio(w):
        return (.5*(w*(.5+d)*(.5+e)+w*(.5-d)*(.5-e))-.25*w).mean(1)
    same(portfolio(p*q),0.)
    for side,sign in [(i,1),(j,0),(l,-1)]:
        h=p+.30*np.eye(4)[side]
        assert (h<=1.).all()
        same(portfolio(h*q),m*sign)
    return abs(y-k).mean(),abs(m).mean()


if __name__=="__main__":
    hard()
    with Path(__file__).with_name("prices.csv").open() as f:
        rows=list(csv.DictReader(f))
    for row in rows:
        if row["arm"] not in ("four","four_tied"):
            continue
        x,y=audit(int(row["seed"]),row["arm"]=="four_tied",bool(int(row["twin"])))
        same(x,float(row["margin"]))
        same(y,float(row["offer"]))
    print("matched all margins, physical trades, restrictions and tied supervision")

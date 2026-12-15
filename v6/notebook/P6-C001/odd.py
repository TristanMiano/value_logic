"""Exploratory audit after the adverse result in prices.csv."""
import numpy as np
import csv
from jobs import Arm, record, pair, first_order, frame
from hedged import R, train_centered


def orthonormal(a):
    v=np.array([a[1],-a[0],a[0],-a[1]],float)
    u=np.array([1.,-1.,-1.,1.])/2.
    return np.array([a,u,v])


def contrast(arm):
    a=(arm.test-.5)/np.linalg.norm(arm.test-.5)
    axes=orthonormal(a)
    assert np.max(abs(axes@axes.T-np.eye(3)))<1.e-10
    return axes


def actual(arm):
    return 2*np.einsum("ia,ja,ka->ijk",*(contrast(arm),)*3)


def decompose(f,arm):
    from itertools import product,permutations
    axes=contrast(arm)@arm.o.T
    mid=np.array([.5,0,0,0])[None,:]
    l,r=np.indices((3,3)).reshape(2,-1)
    h=np.zeros((9,4))
    for s,t in product((-1.,1.),repeat=2):
        p=mid+s*R*axes[l]
        q=mid+t*R*axes[r]
        h+=s*t*(f(p,q)-first_order(p,q))/(4*R*R)
    b=(h@axes.T).reshape((3,3,3))
    proj=np.mean([b.transpose(idx) for idx in permutations(range(3))],axis=0)
    return dict(known=proj[0,0,1],off=proj[0,1,2],uuu=proj[1,1,1],uuv=proj[1,1,2],
                uvv=proj[1,2,2],vvv=proj[2,2,2],asym=np.linalg.norm(proj-b),
                truth=actual(arm)[1,2,2])


def check(seeds=(65001,65002,65003,65004)):
    data={}
    for s in seeds:
        names=["paid","three","four","four_tied","varied"]
        arms=[Arm(s,name.split("_")[0],name.endswith("_tied"),twin)
              for name in names for twin in (False,True)]
        _,fs=next(train_centered(arms,widths=[32],batch=64,steps=2048,activation="relu"))
        for f in fs:
            if f.arm.tied:
                continue
            r=decompose(f,f.arm)
            data.setdefault(f.arm.name,[]).append(list(r.values()))
    print("order",list(r))
    for name,v in data.items():
        print(name,np.mean(v,0).round(4),np.std(v,0).round(4))


if __name__=="__main__":
    check()

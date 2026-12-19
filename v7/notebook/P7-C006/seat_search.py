"""Selection using only b1. A common menu on both board sizes."""
from pathlib import Path
from scipy.optimize import linprog
import numpy as np
from audience import inputs,primary
from hunt import IDS
import csv


def joint_walk(r):
    # gain = price[k]-price[k-1] at step k. Exclude client k each time.
    # Every size, every step, both other clients must clear.
    terms=[]
    for p in r:
        for k in range(3):
            for i in range(3):
                if i==k:continue
                a=np.zeros((3,3))
                a[k]=p[:,i];a[k-1]=-p[:,i]
                terms.append(a.ravel())
    eq=np.repeat(np.eye(3),3,axis=1)
    result=linprog(np.r_[np.zeros(9),-1.],np.c_[-np.array(terms),np.ones(len(terms))],np.zeros(len(terms)),
           np.c_[eq,np.zeros(3)],np.ones(3),bounds=[(0.,1.)]*9+[(None,None)],method='highs')
    assert result.success
    return result.x[:-1].reshape(3,3),-result.fun


def differences(grid,committee):
    h=grid[...,committee,:]
    a=h[...,1,:]-h[...,0,:]
    b=h[...,2,:]-h[...,0,:]
    n=np.cross(a,b)
    flip=np.sign(n.sum(-1))
    n*=flip[...,None]
    w=n/n.sum(-1,keepdims=True)
    outsider=np.setdiff1d(IDS,committee)
    gap=((h[...,:1,:]-grid[...,outsider,:])*w[...,None,:]).sum(-1)
    return w,gap


def ballot(grid,committee,plan):
    g=plan@grid[...,committee,:]
    change=g-np.roll(g,1,axis=-2)
    return change[...,:][...,~np.eye(3,dtype=bool)]


def calculations(data,committee,plan):
    a=data.mean(0)
    others=(data.sum(0)-data)/(len(data)-1)
    v,k=differences(np.concatenate([a[None],others]),committee)
    rate=ballot(data,committee,plan)
    def low(arr):
        return arr[0]-3.*arr[1:].std(axis=0)*np.sqrt(len(data)-1)
    return dict(floor=low(k).min(),outside=k[0].min(),weight=low(v).min(),
               price=rate.mean(0).min(),charge=(rate.mean(0)-3.*rate.std(0)/np.sqrt(len(data))).min())


def select(work):
    matrices=np.stack([primary(inputs(work,k)) for k in (8,12)])
    with (work/'tables/audience_repeated.csv').open() as f:
        labels=list(csv.DictReader(f))
    passers=[k for k in IDS if min(float(t['all_layers']) for t in labels if int(t['school'])==k)>.90]
    with (work/'tables/range_combinations.csv').open() as f:
        seen={}
        for face in csv.DictReader(f):
            ids=tuple(sorted(int(face['school'+str(j)]) for j in range(3)))
            clients=tuple(int(face[i]) for i in ['first','second','third'])
            if set(ids)<=set(passers) and float(face['least_price'])>0.:
                seen[ids,clients]=1+seen.get((ids,clients),0)
    records=[]
    for (ids,clients),num in seen.items():
        if num!=2:continue
        data=matrices[:,:,:,clients]
        plan,price=joint_walk(data.mean(1)[:,ids])
        rec=[calculations(b,ids,plan) for b in data]
        records.append(dict(schools=ids,clients=clients,**{k:min(x[k] for x in rec) for k in rec[0]},
                    weights=plan.ravel()))
    return records


if __name__=='__main__':
    import sys
    r=select(Path(sys.argv[1]))
    m=sorted(r,key=lambda a:min(a['charge'],a['floor']),reverse=True)
    print('cases',len(m))
    for row in m[:6]:
        print(row['schools'],row['clients'],
            np.round([row[k] for k in ('outside','weight','price','charge','floor')],5),row['weights'].round(5))

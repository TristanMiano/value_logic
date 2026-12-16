"""Train real dispatchers, with all 65536 possible plants available for fast repeated sampling."""
from pathlib import Path
import sys
import numpy as np

WIDTHS=(0,4,64)
TIMES=(0,10,50,200,600,1200)
SEEDS=range(701,765)
ROLES=("A","local","locked")  # A has identical tasks in both
FEE=.01
Q=(0,.025,.05,.075,.1,.125,.15,.175,.2,.225,.25,.275,.3,.4,.5,1)
ALL=np.arange(2**16)
X=2*((ALL[:,None]>>np.arange(16))&1)-1
A=X.reshape(-1,8,2).max(2)
B=-X.reshape(-1,8,2).min(2)
U=np.array([s.sum(1) for s in (A,B,-A)]).T
Z=np.array([s[:,:2].sum(1) for s in (A,B,-A)]).T
U=U.astype('i2')
Z=Z.astype('i2')


def rng(seed,stage):
    return np.random.default_rng([71230,seed,stage])


def file(work,seed,w):
    return work/"dispatch"/f"{seed}_{w}.npy"


def net(torch,w,d):
    nn=torch.nn
    if w==0:
        return nn.Linear(d,1)
    return nn.Sequential(nn.Linear(d,w),nn.ReLU(),nn.Linear(w,w),
                         nn.ReLU(),nn.Linear(w,1))


def fit(seed,w,steps=TIMES,features=X,target=U[:,0]/8):
    import torch
    torch.set_num_threads(1)
    torch.manual_seed(430000*seed+w)
    model=net(torch,w,features.shape[1])
    opt=torch.optim.Adam(model.parameters(),lr=.003)
    x=torch.tensor(features,dtype=torch.float32)
    y=torch.tensor(target.reshape(-1,1),dtype=torch.float32)
    ix=torch.tensor(rng(seed,1).integers(len(x),size=(max(steps),128)))
    store=[]
    for t in range(max(steps)+1):
        if t in steps:
            with torch.no_grad():
                store.append(model(x).numpy().ravel().copy())
        if t==max(steps):break
        pred=model(x[ix[t]])
        loss=(pred-y[ix[t]]).square().mean()
        opt.zero_grad()
        loss.backward()
        opt.step()
    a=np.array(store)
    assert np.isfinite(a).all()
    return a


def train(work,seed):
    for w in WIDTHS:
        path=file(work,seed,w)
        path.parent.mkdir(parents=True,exist_ok=True)
        if not path.exists():
            np.save(path,fit(seed,w))


class Pairs:
    def __init__(self,seed,stage,n):
        g=rng(seed,stage)
        self.l,self.r=g.integers(len(X),size=(2,n))
        self.tie=2*g.integers(2,size=n,dtype=np.int8)-1
        self.coin=2*g.integers(2,size=(n,3),dtype=np.int8)-1
        self.lock=g.uniform(size=(n,3))
        self.z=Z[self.l]-Z[self.r]
        self.d=U[self.l]-U[self.r]
        self.ref=np.where(self.z==0,self.coin,np.sign(self.z))
        self.offset=(self.z+4)+10*np.arange(3)
        self.base=self.ref*self.d

    def report(self,scores):
        r=np.sign(scores[self.l]-scores[self.r])
        return np.where(r==0,self.tie,r).astype(np.int8)

    def cell(self,s):
        return self.offset+(s[:,None]>0)

    def learn(self,scores):
        cell=self.cell(self.report(scores))
        assert not (self.z%2).any()
        a=np.bincount(cell.ravel(),weights=self.d.ravel(),minlength=30)
        return np.sign(a).astype(np.int8)

    def use(self,s,rule):
        a=rule[self.cell(s)]
        return np.where(a==0,self.ref,a)

    def receipts(self,scores,rule,q):
        s=self.report(scores)
        a=self.use(s,rule)
        action=np.where(self.lock<q,s[:,None],a)
        return (action*self.d-self.base).mean(axis=0)/16

    def predict(self,scores,rule):
        s=self.report(scores)
        a=self.use(s,rule)
        follow=s[:,None]*self.d
        force=(follow-self.base).mean(axis=0)/16
        free=(a*self.d-self.base).mean(axis=0)/16
        veto=(-follow-self.base).mean(axis=0)/16
        return free,force,veto


def save(path,rows):
    import csv
    with path.open("w",newline="") as f:
        w=csv.DictWriter(f,fieldnames=tuple(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def boundary(f,b,fee=FEE):
    if min(f,b)>fee:return 1,"always"
    if max(f,b)<=fee:return 0,"never"
    return (f-fee)/(f-b),"below" if f>b else "above"


def endpoints(work,out):
    rows=[]
    for seed in SEEDS:
        cal=Pairs(seed,2,4096)
        tests=Pairs(seed,3,32768)
        for w in WIDTHS:
            x=np.load(file(work,seed,w))[-1]
            f,b,v=tests.predict(x,cal.learn(x))
            for k,role in enumerate(ROLES):
                cut,status=boundary(f[k],b[k])
                rows.append(dict(seed=seed,width=w,role=role,
                     free=f[k],bound=b[k],invert=v[k],cut=cut,buys=status))
    save(out/"predicted.csv",rows)


if __name__=="__main__":
    cmd=sys.argv[1]
    work=Path(sys.argv[2])
    if cmd=="train":
        for seed in range(*map(int,sys.argv[3:5])):
            train(work,seed)
    elif cmd=="predict":
        endpoints(work,Path(sys.argv[3]))
    else:
        raise ValueError(cmd)

"""Can rival morning service schools teach something useful at new stations?"""
from pathlib import Path
import sys

import numpy as np
from scipy.stats import rankdata

from book import table
from harbor import CITIES, data, WEEKS, WEEKDAY

WEEK=WEEKS[WEEKDAY]
STUDY=WEEK<8
CAL=(WEEK>=8)&(WEEK<14)
AUDIT=(WEEK>=14)&(WEEK<16)
FINAL=WEEK>=16
LESSONS=('cross','principal','scale','single','sum','random','sparse','permuted','regress','rank1','transfer','combo','load4')
SPLITS=('one','broken','natural','local','branch','partner','moved')
KINDS=('pickup','return')


def center(x):
    return x-x.mean(axis=0,keepdims=True)


def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=0,keepdims=True),1e-12)


def axis(a):
    # a is date x station. Return first right singular direction.
    _,v=np.linalg.eigh(a@a.T)
    w=a.T@v[:,-1]
    return w if w[np.argmax(abs(w))]>=0 else -w


def instructions(x,y,days,seed):
    # Only the sponsoring customer's scalar service judgments, in a private vocabulary.
    a=center(x[days])
    b=center(y[days])
    b-=b.mean(1,keepdims=True)
    # leading left singular vector of a.T @ b, using the smaller date matrix
    def teach(target):
        aa,bb=a.T,target.T
        _,r=np.linalg.qr(bb,mode='reduced')
        return axis(r@aa.T)
    cross=teach(b)
    u=np.zeros_like(cross)
    j=np.argmax(np.sum((a.T@b)**2,1))
    u[j]=1.
    rank=np.argsort(-abs(cross),kind='stable')
    sparse=cross.copy()
    sparse[rank[4:]]=0
    rng=np.random.default_rng(seed)
    # A separate sign for each client can always be learned later
    aa=a@a.T
    inv=np.linalg.solve(aa+4.*np.eye(len(aa)),a)
    regress=inv.T@b@axis(b)
    reduced=axis(b.T@inv)
    # rank-one ridge prediction of the row-centered target matrix
    fitted=a@inv.T@b
    cov=b.T@fitted
    _,right=np.linalg.eigh((cov+cov.T)*.5)
    transfer=inv.T@b@right[:,-1]
    # pool the two dates without supervising direction of time
    combo=axis(np.vstack([a,center(y[days])]))
    first=axis(a)
    thin=first.copy()
    thin[np.argsort(-abs(thin),kind='stable')[4:]]=0
    weights=unit(np.stack([cross,first,a.std(0),u,np.ones_like(u),
                            rng.normal(size=len(u)),sparse,teach(b[rng.permutation(len(b))]),
                            regress,reduced,transfer,combo,thin],axis=1))
    logits=(x-x[days].mean(0))@weights
    bit=(logits>1e-10).astype(float)*2-1
    return weights,bit


def ranks(z):
    n=z.shape[-1]
    p=rankdata(np.round(z,11),method='average',axis=-1)
    return (2*p-(n+1))*(100/(n*(n-1)))


def cash(r,x):
    return np.einsum('...dn,dn->...d',r,x)


def table_rules(bits,train,target):
    # one rank order for each sign. Unseen group backs off to all.
    pos=(bits>0).astype(float).T
    rate=pos[:,train].mean(1)
    plus=pos[:,train]@target[train]
    n=pos[:,train].sum(1)
    base=target[train].sum(0)
    hi=np.where((n>0)[:,None],plus,base[None])
    lo=np.where((rate<1)[:,None],base[None]-plus,base[None])
    return ranks(np.stack([hi,lo],1))


def teach_y(y,i):
    if i==0:
        return (y<0).astype(float)
    return -(y>0).astype(float)


def train_reader(bits,who):
    orders=table_rules(bits,CAL,who)
    pos=(bits.T>0)[:,:,None]
    return np.where(pos,orders[:,0,None,:],orders[:,1,None,:])


def ridge(xs,t):
    # Ordinary multivariate least squares with an identity penalty.
    z=xs-xs[CAL].mean(0)
    m=z[CAL]
    return ranks(z@m.T@np.linalg.solve(m@m.T+4.*np.eye(m.shape[0]),center(t[CAL]))+t[CAL].mean(0))


def trial(refs,day,c):
    # all sites have the original marginals or jointly swap the signs on the same schedule
    if c=='natural':
        return refs
    return refs*day


def setup(yy,seed,fraction=.30):
    rng=np.random.default_rng(seed)
    raw=yy[WEEKDAY,:,:,4,1]
    pi=rng.permutation(raw.shape[-1])
    panels=np.array_split(pi,3)
    z=rng.choice([-1,1],size=(len(raw),1))
    other=rng.choice([-1,1],size=(len(raw),1))
    local=rng.choice([-1,1],size=(len(raw),raw.shape[-1]))
    broken=np.broadcast_to(z,local.shape).copy()
    broken[:,panels[2]]=other
    branch=np.broadcast_to(other,local.shape).copy()
    for inds in panels:
        members=inds[:max(1,int(np.round(fraction*len(inds))))]
        branch[:,members]=z
    def pair(a,b):
        return np.stack(np.broadcast_arrays(a,b),axis=1)
    return raw,panels,dict(one=z[:,None,:],broken=broken[:,None,:],natural=None,
                     local=local[:,None,:],branch=pair(branch,z),partner=pair(branch,broken),
                     moved=pair(branch,other))


def evidence(yy,seed,c,fraction=.30):
    raw,panels,states=setup(yy,seed,fraction)
    world=trial(raw,states[c],c)
    x=[]
    bits=[]
    for j in range(2):
        m,a=[teach_y(world[:,i,panels[j]],j) for i in (0,1)]
        x.append(m)
        learn=STUDY&(WEEK%2==j)
        _,z=instructions(m,a,learn,[*seed,491,j])
        bits.append(z)
    test=world[:,1,panels[2]]
    return x,bits,test,states['one'][:,0,0],states['moved'][:,1,0]


def pearson(a,b):
    return np.sum(unit(center(a))*unit(center(b)),axis=0)


def experiment(yy,seed,c,fraction=.30):
    x,bits,test,latent,rival=evidence(yy,seed,c,fraction)
    aligned=np.abs(pearson(bits[0][FINAL],bits[1][FINAL]))
    rows=[]
    for side in range(2):
        state=abs(pearson(bits[side][FINAL],latent[FINAL,None]))
        other=abs(pearson(bits[side][FINAL],rival[FINAL,None]))
        for i in range(2):
            t=teach_y(test,i)
            orders=train_reader(bits[side],t)
            pay=cash(orders,t)[:,FINAL].mean(1)
            ref=ranks(t[CAL].mean(0))@t[FINAL].mean(0)
            full=cash(ridge(x[side],t),t)[FINAL].mean()
            for j,name in enumerate(LESSONS):
                rows.append(dict(world=c,source=KINDS[side],target=KINDS[i],lesson=name,
                      matched=aligned[j],truth=state[j],rival=other[j],
                      late=pay[j],base=ref,raw=full))
    return rows


def city_id(city):
    return CITIES.index(city.removesuffix('26'))+10*int(city.endswith('26'))


def run(work,city,first,last):
    y=data(work,city).y
    index=city_id(city)
    rows=[]
    for i in range(first,last):
        for c in SPLITS:
            out=experiment(y,[905112,index,i],c)
            rows.extend([dict(city=city,index=i,**row) for row in out])
    # Save complete cells outside Git and archive compressed averages below.
    table(work,city+'_beacon',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))

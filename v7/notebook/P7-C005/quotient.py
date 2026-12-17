"""Public prices and one-bit lessons with a frozen historical source model."""
from pathlib import Path
import sys,time
import numpy as np
from outside import toss,pupil,score
from relative import cka
from depart import T,TASKS,scale,JOBS
from banks import path,START,RIVAL

PAST=(101,102,103,104)
TOPIC=(1,4,5,6)
KIND=('hidden','zero','dither','book','local','weighted','oracle',
      'shift','old','simple','prior','full','rescale','shrink')
C=len(KIND)
LOUD=(0,1,2,3,4,5,6,7)
STAT=('exact','expected','sample','teacher','projection','absolute','orders')
GROUPS=5


def budget(n,t):
    return int(scale(n)[2*JOBS.index(t)])


def bins(y,n,t):
    # Only public location and current occupancy are used.
    if t==1:
        u=y.sum((1,2))
    elif t==4:
        u=y.sum((1,2))-y[:,1:-1,1:-1].sum((1,2))
    elif t==5:
        u=y[:,0,0]+y[:,-1,0]+y[:,0,-1]+y[:,-1,-1]
    else:
        j=(n+1)//3
        u=y[:,j:-j,j:-j].sum((1,2))
    return u.astype(float)


def region(a,b):
    return 2+np.sign(a).astype(int)*(1+(np.abs(a)>=b/3).astype(int))


def sample(work,n,i,j):
    root=path(work,n,i)
    with np.load(root/('a.npz' if j==0 else 'b.npz')) as f:
        x=f['features'].astype(float)
        d=f['y'].shape[-1]
        y=f['y']
        u=f['v']
    assert d==n
    rng=np.random.default_rng([7719041,n,i,j])
    sd=x.std((0,1)).clip(.1)
    x/=sd
    slices=np.array_split(rng.permutation(len(x)),8)
    for h,(task,law) in enumerate((t,k) for t in TOPIC for k in (3,4)):
        a=slices[h]
        pick=rng.integers(0,2,len(a))
        f=x[a,pick]
        sign=1 if law==3 else -1
        value=u[a,pick,law,task].astype(float)
        alt=sign*u[a,pick,0,task].astype(float)
        b=budget(n,task)
        now=sign*bins(y[a,pick],n,task)
        group=region(now,b)
        assert (np.abs(value)<=b).all() and (np.round(value)==value).all()
        yield h,b,group,f,sd,value.astype(int),alt,now


def history(work,n):
    d=work/'quotes_old'
    d.mkdir(exist_ok=True,parents=True)
    means={}
    raw={}
    for i in PAST:
        for j in range(2):
            for h,b,g,x,_,v,a,now in sample(work,n,i,j):
                bins=raw.setdefault(h,np.zeros((GROUPS,2*b+1)))
                np.add.at(bins,(g,b+v),1)
    for k,arr in raw.items():
        means[str(k)]=arr
    np.savez(d/f'{n}.npz',**means)


def read_hist(work,n):
    with np.load(work/'quotes_old'/f'{n}.npz') as f:
        return [f[str(k)] for k in range(8)]


def design(hist,tilt=1.,shrink=.02):
    # Numerical bounds for zero cells. Include two fictitious endpoints
    # when this is a historical estimate, in normalized probability units.
    w=hist.copy()
    if tilt>0.:
        w[0]+=tilt
        w[-1]+=tilt
    total=w.sum()
    if total==0:
        w[:]=1.
        total=w.sum()
    both=w/total
    q=np.clip(1.-np.cumsum(both[:-1]),0.,1.)
    weight=np.sqrt(q*(1.-q))
    if weight.sum()>0.:
        p=(1-shrink)*weight/weight.sum()+shrink/len(weight)
    else:
        p=np.full(len(weight),1./len(weight))
    return q,p


def decode(v,b,u,q,p):
    # Integer value in [-b,b]. Draw j separating j-b and j+1-b.
    m=q.sum()/b-1.
    cdf=p.cumsum()
    j=np.minimum(np.searchsorted(cdf,u),len(p)-1)
    pick=(b+v>j).astype(float)
    pred=m+(pick-q[j])/(b*p[j])
    # Exact conditional second moment via cumulative sums.
    low=m-q/(p*b)
    high=low+1./(p*b)
    ex2=(p*low**2).sum()+np.r_[0.,(p*(high**2-low**2)).cumsum()]
    possible=np.arange(-b,b+1)/b
    var=ex2-possible**2
    assert var.min()>-1.e-8
    return pred,var[b+v]


def calibrate(v,b,mass,coin):
    # Calibrate the signed zero-price answers using disjoint earlier draws.
    count=mass.astype(float)
    count[0]+=.5
    count[-1]+=.5
    y=np.arange(-b,b+1)/b
    a=np.where(y==0.,.5,(y>0.).astype(float))
    up=(count*y)@a/(count@a)
    down=(count*y)@(1.-a)/(count@(1.-a))
    return np.where(np.where(v==0,coin,np.sign(v))>0,up,down)


def one(x,sd,v,draw,stud,task,b,history,group,alt,now):
    z=v/b
    m=x.mean(0)
    a=x-m
    mat=a.T@a
    size=len(a)
    reach=np.linalg.solve(mat+np.eye(len(mat))*max(1.e-8,1.e-6*np.trace(mat)/len(mat)),a.T)
    # Prediction on a fixed, unlabeled test sample of user features.
    test=stud/sd-m
    P=test@reach+1./size
    leverage=(P*P).mean(0)
    alpha=leverage/leverage.sum()
    out=np.zeros((size,C))
    var=np.zeros_like(out)
    u,coin=draw
    t=2*u-1.
    s=np.where(z>=t,1.,-1.)
    out[:,0]=s
    var[:,0]=1.-z*z
    out[:,1]=np.where(v==0,coin,np.sign(v))
    out[:,2]=t+s
    var[:,2]=1./3
    out[:,12]=calibrate(v,b,history.sum(0),coin)
    q,p=design(history.sum(0))
    out[:,3],var[:,3]=decode(v,b,u,q,p)
    for k in range(GROUPS):
        ix=group==k
        if not ix.any():
            continue
        q,p=design(history[k])
        out[ix,4],var[ix,4]=decode(v[ix],b,u[ix],q,p)
        out[ix,10]=q.sum()/b-1.
        out[ix,13]=calibrate(v[ix],b,history[k],coin[ix])
    # Matched oracle twins: arbitrary unweighted frequencies vs exact
    # leverage for this position class. Label information is privileged.
    for k,w in [(5,alpha),(6,np.ones_like(alpha))]:
        true=np.bincount(b+v,weights=w,minlength=1+2*b)
        q,p=design(true,0.,1.e-8)
        out[:,k],var[:,k]=decode(v,b,u,q,p)
    q,p=design(history.sum(0)[::-1])
    out[:,7],var[:,7]=decode(v,b,u,q,p)
    out[:,8]=alt/b
    out[:,9]=now/b
    out[:,11]=z
    np.testing.assert_equal(out[:,11],z)
    # Prediction MSE relative to fitting the true labels
    projection=P@(out-z[:,None])
    estimate=var.T@leverage
    w=reach@out
    info=np.stack([alpha@var,estimate,(projection*projection).mean(0),
                   ((out-z[:,None])**2).mean(0)])
    assert estimate[5]<=estimate[6]+1.e-9
    return w/sd[:,None],out.mean(0)-(m@w),info


def plant(work,n,i,j,records,x):
    cards=[]
    bias=[]
    loss=[]
    for h,b,g,f,sd,v,alt,now in sample(work,n,i,j):
        rng=np.random.default_rng([8251764,i,n,j,h])
        draw=(rng.random(len(g)),rng.choice([-1.,1.],size=len(g)))
        w,k,e=one(f,sd,v,draw,x[START:START+256,0],h,b,records[h],g,alt,now)
        cards.append(w)
        bias.append(k)
        loss.append(e)
    a=np.stack(cards,axis=2).transpose(1,0,2)
    r=np.array(bias).T
    return np.einsum('sdf,kfj->ksdj',x,a,optimize=True)+r[:,None,None,:],np.array(loss)


def run(work,n,i):
    d=work/'costs_public'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    dest=d/f'{i}.npz'
    if dest.exists():
        return
    start=time.perf_counter()
    records=read_hist(work,n)
    with np.load(path(work,n,i)/'users.npz') as f:
        x=f['features'].astype(float)
        v=f['v'][:,:,3:5,JOBS].astype(float).transpose(0,1,3,2).reshape(len(x),2,T)/scale(n)
    train,err=map(np.stack,zip(*(plant(work,n,i,j,records,x) for j in range(2))))
    take=[0,1,2,3,4,5,8,9]
    fit=[]
    value=[]
    direct=[]
    transfer=[]
    for k in range(C):
        late=[]
        stats=[]
        estimate=[]
        unseen=[]
        for j in range(2):
            f=train[j,k]
            pred=pupil(f,v,24)
            u=slice(START,RIVAL)
            q,r,s=score(pred[u],v[u])
            late.append(q)
            stats.append((r,s))
            d=f[u]-v[u][:,:,take]
            estimate.append((d**2).mean((0,1)))
            unseen.append(score(pred[RIVAL:],v[RIVAL:])[0])
        m,p=train[:,k,u]
        fit.append([cka(m[:,0],p[:,0]),cka(m[:,0]-m[:,1],p[:,0]-p[:,1]),
                   *[(a==b).mean() for a,b in zip(*stats)]])
        value.append(late)
        direct.append(estimate)
        transfer.append(unseen)
    # On removing the arbitrary scale per head, zero and rescale are
    # identical by construction. Verify on new boards, not only in sample.
    std=[]
    for j in range(2):
        vals=[]
        x0=None
        for k in range(C):
            f=train[j,k]
            center=f[:24].mean((0,1))
            scale_=f[:24].std((0,1))
            z=(f-center)/scale_
            if k==1:
                x0=z
            if k==12:
                np.testing.assert_allclose(z,x0,atol=1.e-8,rtol=1.e-8)
            pred=pupil(z,v,24)
            vals.append(score(pred[u],v[u])[0])
        std.append(vals)
    assert err.shape==(2,8,4,C)
    with open(dest.with_suffix('.part'),'wb') as f:
        np.savez_compressed(f,loss=err,level=direct,accuracy=fit,points=value,
                            standard=np.stack(std),hidden=transfer,modes=KIND,course=train[:,:,:4,0,:])
    dest.with_suffix('.part').replace(dest)
    print(n,i,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2]=='prior':
        for n in (8,12):
            history(work,n)
    else:
        for u in map(int,sys.argv[2:]):
            run(work,8+4*(u//1000),u%1000)

"""Terminal teaching history and population or empirical median updates."""
from pathlib import Path
from numba import njit
from support import np, center, rms, cos
from ferry import N, DRAWS, worlds
from ferry_panel import Task

LABELS=['broad','small','opposed','shuffle','zero','extend','noise']
CHECKS=np.array([0,1,8,24,64,128])


def mix(keys,w):
    # Preserve battery indifference of the closing teacher under permutation.
    z=[]
    for i,k in enumerate(keys):
        gen=np.random.default_rng([6391,k])
        z.append(np.tile(gen.permutation(w.u[i,:32]),2))
    return np.stack(z)


def start(keys,w,initial=None):
    if initial is None:
        a,b=w.u,mix(keys,w)
    else:
        a,b=initial
    noise=np.stack([np.random.default_rng([91,k]).normal(size=N) for k in keys])
    return np.stack([a,.10*a,-a,b,0*a,3*a,noise],1)


def receipts(keys,h,samples,it=128,seed=7141):
    # State-indexed multiway counts. Last column is the deadline.
    p=[(1-h)/DRAWS]*DRAWS+[h]
    if samples==0:
        assert abs(round(DRAWS*(.5-h)/(1-h))-DRAWS*(.5-h)/(1-h))>1e-6
        return np.broadcast_to(np.rint(np.array(p)*1200).astype(np.int32),
                               (len(keys),it,N,DRAWS+1))
    assert samples%2==1
    return np.stack([np.random.default_rng([seed,k,round(h*100),samples]).multinomial(
         samples,p,size=(it,N)).astype(np.int32) for k in keys])


@njit(cache=True)
def evolve(v0,idx,u,count,checks,rule):
    bank=np.empty((len(v0),len(checks),v0.shape[1],N))
    x=np.empty(DRAWS+1)
    w=np.empty(DRAWS+1,dtype=np.int32)
    for j in range(len(v0)):
        for policy in range(v0.shape[1]):
            v=v0[j,policy,:].copy()
            z=np.empty_like(v)
            ck=0
            for it in range(checks[-1]+1):
                if it==checks[ck]:
                    bank[j,ck,policy]=v
                    ck+=1
                    if ck==len(checks):
                        break
                for i in range(N):
                    s=0
                    avg=0.
                    m=0
                    for a in range(DRAWS+1):
                        weight=count[j,it,i,a]
                        if weight==0:
                            continue
                        if a<DRAWS:
                            val=max(v[idx[j,i,a,0]],v[idx[j,i,a,1]])
                        else:
                            val=u[j,i]
                        avg+=weight*val
                        s+=weight
                        k=m
                        if rule!=0:
                            while k>0 and x[k-1]>val:
                                x[k]=x[k-1]
                                w[k]=w[k-1]
                                k-=1
                        x[k]=val
                        w[k]=weight
                        m+=1
                    if rule==0:
                        z[i]=avg/s
                    else:
                        total=0
                        for a in range(m):
                            total+=w[a]
                            if 2*total>=s:
                                z[i]=x[a]
                                break
                v,z=z,v
    return bank


def acquisition(task,v):
    return np.stack([task.score(x) for x in v.swapaxes(0,1)],1)


def price(task,v,fee=.10):
    # Fixed offer to replace the compulsory route with the optional
    # improvement for this step only, followed by optimal navigation.
    idx=task.idx
    m=idx[...,0]!=idx[...,1]
    b=np.arange(len(v))[:,None,None,None]
    raw=v[b,idx]
    opt=task.v[b,idx]
    # Every row represents an offer, restricted to two distinct choices.
    pred=(raw[...,1]-raw[...,0])>fee
    inc=opt[...,1]-opt[...,0]-fee
    def avg(x):
        return (x*m).sum((-1,-2))/m.sum((-1,-2))
    return avg(pred),avg(inc*pred)/np.maximum(avg(np.maximum(inc,0)),1e-9)


def record(t,v,u):
    menu,gain=price(t,v)
    return dict(gain=t.score(v),span=rms(center(v)),copies=(u==v).mean(-1),
                constant=(np.ptp(v,-1)<1e-8)*1.,accept=menu,net=gain,
                cosine=cos(center(v),u))


def money(task,v,fee=.10):
    # Cross-state calibration. Fit the best nonnegative multiplier on one
    # parity, then pay only on offers with both destinations in the other.
    from ferry import X
    idx=task.idx
    train=np.prod(X[:,:5],1)>0
    a=center(v[:,train])
    b=center(task.v[:,train])
    k=np.maximum(0,(a*b).sum(-1)/np.maximum((a*a).sum(-1),1e-12))
    valid=(idx[...,0]!=idx[...,1])&(~train[idx[...,0]])&(~train[idx[...,1]])
    def diff(x):
        val=x[np.arange(len(v))[:,None,None,None],idx]
        return val[...,1]-val[...,0]
    inc=diff(task.v)-fee
    raw=diff(v)
    def avg(x):
        return (x*valid).sum((-1,-2))/valid.sum((-1,-2))
    opt=avg(np.maximum(inc,0))
    assert np.min(opt)>1e-8
    return dict(uncal=avg(inc*(raw>fee))/opt,
                priced=avg(inc*(raw*k[:,None,None]>fee))/opt,
                factor=k)

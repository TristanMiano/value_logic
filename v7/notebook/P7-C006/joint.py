"""Change the pairing of forecasts, leaving every policy lottery intact."""
from deeds import np,N,NAMES,K,TOLLS,UPFRONT,HOUSES,TERM,simulate,install,matrix,TRIALS,CASES
from inherit import njit,triangle,radius
from support import meanrow,table,grade
from pathlib import Path
import sys

MODES=['shared','opening','independent']
TRIP=np.array([(i,j,k) for i in range(K) for j in range(i+1,K) for k in range(j+1,K)]).T


def offers(n,seed):
    # Complete start grid and new offers for each deployment.
    g=np.random.default_rng([1776,n,seed])
    s=np.repeat(np.arange(N),n)
    agendas=g.integers(N,size=(n*N,TERM[-1]))
    return s,agendas


@njit(cache=True)
def frequency(end):
    dist=np.zeros((N,K,N))
    count=len(end)//N
    for e in range(len(end)):
        for j in range(K):
            dist[e//count,j,end[e,j]]+=1/count
    return dist


def coupling(q,ends,cost,charge=UPFRONT):
    # Compare all three authorities from identical marginal samples.
    paired=q[ends[:,:,None],ends[:,None,:]].mean(0)
    freq=frequency(ends)
    conditional=(freq@q@freq.swapaxes(-1,-2)).mean(0)
    law=freq.mean(0)
    plain=law@q@law.T
    price=cost.mean(0)
    price[1:]+=charge
    deals=np.stack((paired,conditional,plain))+price[:,None]-price[None,:]
    assert abs(deals+deals.swapaxes(-1,-2)).max()<1.e-8
    return deals


def summation(r):
    # Opposite orientations recorded separately for replication.
    a,b,c=TRIP
    cycle=np.stack((r[...,a,b],r[...,b,c],r[...,c,a]),-1)
    pos=cycle.min(-1)
    neg=(-cycle).min(-1)
    return np.concatenate([pos,neg],axis=-1)


def fit(q,person,banks,market):
    # The level and posted markets have no time-varying part.
    menus=[]
    for start,offer in banks:
        rates=np.empty((1,1,1))
        end,cost,_,_=simulate(q,*install(q),market,start,offer,rates,
                              person.mean(0),TOLLS,np.array(TERM))
        menus.append(np.stack([coupling(q,e,v) for e,v in zip(end,cost)]))
    p=np.stack(menus)
    assert np.max(np.abs(p[:,:,:1]-p))<=2*radius(q)[0]+1.e-7
    # p: 2 x horizon x coupling x earlier x challenger. Use the two
    # independent rollouts both separately and in agreement tests.
    # Do not substitute average prices for the independent coupling.
    u=p[...,0,:]
    pick=u.argmax(-1)
    best=u.max(-1)
    strong=summation(p)
    survive=np.min(strong,axis=0).max(-1)
    swap=pick!=pick[:,:,:1]
    shift=abs(u-u[:,:,:1]).max(-1)
    pressure=np.min(abs(p-p[:,:,:1]),axis=0)
    def maximum(d):
        return d.max((-1,-2))
    def consistency(x):return x[0]==x[1]
    # Evaluate the choices of each first sample method under every
    # independent second sample method (entries, not votes).
    def held(selected):
        return np.take_along_axis(u[1],selected[0,...,None],-1)[...,0]
    regret=best[1]-held(pick[:,:,:1])
    alt=best[1,:,:1]-np.take_along_axis(u[1,:,:1],pick[0,...,None],-1)[...,0]
    # Same strict flip on the same alternatives in both banks.
    plus=(p>.001)&(p[:,:,:1]<-.001)
    flip=maximum(plus.all(0))
    robust=consistency(pick)&consistency(pick[:,:,:1])&swap.all(0)
    # Maximum relevant difference in price vs default with same sign
    # across replications. Keep ex post choice of the strongest contrast explicit.
    diff=u-u[:,:,:1]
    agreement=np.maximum(diff.min(0),(-diff).min(0)).max(-1)
    metrics=dict(choice_cost=best.mean(0),premium=(best-best[:,:,:1]).mean(0),
        best_price=abs(best-best[:,:,:1]).mean(0),change=swap.mean(0),repeat_change=robust,
        variation=shift.mean(0),stable_range=agreement,flip_pair=flip,
        stable_cycle=survive>.001,cycle=(strong.max(-1)>.001).mean(0),
        peak_margin=np.maximum(survive,0.),fail_repeat=~consistency(pick),
        allchange=maximum(pressure),switched_loss=regret,paired_loss=alt)
    metrics['gentle']=maximum(p>.001).mean(0)
    assert all(a.shape==(len(TERM),len(MODES)) for a in metrics.values())
    for i,name in enumerate(NAMES):metrics[name]=(pick==i).mean(0)
    return metrics


def one(d,n,reps,indices=(6,0,7,8),panels=(0,2,1,3),markets=(0,1)):
    p=d['world']@HOUSES.T
    y=matrix(d['bid1200'])
    views={}
    for r in range(len(p)):
        banks=[offers(reps,2*(n+r)+i) for i in range(2)]
        for i in indices:
            for j in panels:
                for market in markets:
                    fields=fit(y[i,r,0,j],p[r,j],banks,market)
                    views.setdefault((i,j,market),[]).append(fields)
    return {k:{a:np.stack([r[a] for r in v]) for a in v[0]} for k,v in views.items()}


def sweep(work,first,count,batch,reps):
    # Explicitly exploratory on an existing bank. Use the first
    # repetition in each block and all four measured panels.
    data=[]
    for n in range(first,first+count,batch):
        with np.load(work/f'choices_{n}_16.npz') as d:
            data.append(one(d,n,reps,indices=(6,0)))
        if (n-first)%(4*batch)==0:print(n,flush=True)
    summary=[]
    for (i,c,m),rows in data[0].items():
        values={k:np.concatenate([a[i,c,m][k] for a in data]) for k in rows}
        for t,h in enumerate(TERM):
            for j,name in enumerate(MODES):
                summary.append(meanrow({k:z[:,t,j] for k,z in values.items()},
                    case=CASES[c],model=TRIALS[i][0],schedule=['posted','level'][m],time=h,mode=name))
    table(work,'joint',summary)


if __name__=='__main__':
    sweep(Path(sys.argv[1]),*map(int,sys.argv[2:]))

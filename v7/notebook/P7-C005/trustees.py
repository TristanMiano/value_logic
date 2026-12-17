"""Can occasional actual votes preserve a distinction the forecast already knows?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from divided import sample,assess,K,STEP,AUCTIONS,POP,NAMES

SCHEMES=('none','early','late','periodic','even','forecast','high','cheap','varied',
         'price_only','continued','predict_action','median','observed','tape')
DURATION=256
DISTANCE=256
FINE=.010
CHUNK=64
RATE=12
AGE=tuple(range(0,DURATION+DISTANCE+1,16))
Q=len(SCHEMES)
PUBLISH=NAMES.index('public_fixed')


def dose():
    plan=np.zeros((Q,DURATION+DISTANCE),np.int64)
    plan[1,:CHUNK]=48
    plan[2,DURATION-CHUNK:DURATION]=48
    plan[3,3:DURATION:4]=48
    plan[4:,:DURATION]=RATE
    plan[10,DURATION:]=RATE
    assert np.all(plan[1:,:DURATION].sum(1)==RATE*DURATION)
    return plan


@njit(cache=True)
def act(pop,inputs,count,arm,adaptive):
    charge=np.zeros(len(pop))
    if count==0:
        return charge
    pivot=0.
    if arm==12:
        pivot=max(.002,np.median(np.abs(.8*(pop[:,1]+pop[:,K+1]))))
    for t in range(count):
        u,v,ready,price=inputs[t]
        # Which applicant has the higher reserve is randomized.
        if arm!=8:
            u=.9 if ready>.5 else .1
            v=1.-u
        amt=u-v
        save=u*(1.-u)-v*(1.-v)
        c=FINE
        if arm==6:
            c=.1
        elif arm==7:
            c=.001
        elif arm==9:
            c=.13*price
        elif arm==12:
            c=pivot
        elif arm>=13:
            c=adaptive
        for j in range(len(pop)):
            w=pop[j]
            receipt=amt*w[1]+save*w[2]
            vote=receipt+amt*w[K+1]+save*w[K+2]
            if arm==5:
                charge[j]+=6.*receipt*receipt
            elif arm==11:
                charge[j]+=6.*vote*vote
            elif vote>c:
                charge[j]+=c
    return charge/AUCTIONS


@njit(cache=True)
def run_lives(ancestors,rates,plan,seed,prior):
    np.random.seed(seed)
    pop=np.zeros((Q,POP,2*K+1))
    pop[:]=ancestors
    tmax=plan.shape[1]
    record=np.empty((Q,tmax//16+1,POP,2*K+1))
    record[:,0]=pop
    origin=np.zeros((Q,POP),np.int32)
    rooted=np.zeros((Q,tmax//16+1,POP),np.int32)
    expenses=np.zeros((Q,tmax,6))
    current=FINE
    tape=np.zeros(tmax)
    child=np.empty_like(ancestors)
    for t in range(tmax):
        if t==DURATION:
            for h in range(Q):
                origin[h]=np.arange(POP)
                rooted[h,t//16]=origin[h]
        draw=np.random.rand(AUCTIONS,7)
        extra=np.random.rand(48,4)
        lottery=np.random.randint(0,POP,(POP,3))
        eps=np.random.randn(POP,2*K)
        game=sample(rates,draw,1.,1.,0.)
        for j in range(Q):
            result=assess(pop[j],game,1.)
            debit=act(pop[j],extra,plan[j,t],j,current if j==13 else prior[t])
            if j==13 and t<DURATION:
                tape[t]=current
                # Only the previous batch of binary purchases determines
                # the new price. Mean one-sided purchase target is 1/4.
                paid=debit.mean()*AUCTIONS/(RATE*current)
                current=min(.13,max(.002,current*np.exp(2.*(paid-.25))))
            pay=result[:,0]-debit
            expenses[j,t,0]=pay.mean()
            expenses[j,t,1]=result[:,1].mean()
            expenses[j,t,2]=result[:,2].mean()
            expenses[j,t,3]=debit.mean()
            expenses[j,t,4]=debit.max()-debit.min()
            expenses[j,t,5]=debit.mean()>0. and debit.max()-debit.min()<1.e-13
            roots=origin[j].copy()
            for k in range(POP):
                a=lottery[k,0]
                for b in lottery[k,1:]:
                    if pay[b]>pay[a]:
                        a=b
                origin[j,k]=roots[a]
                for r in range(2*K):
                    child[k,r]=pop[j,a,r]+eps[k,r]*STEP
                child[k,-1]=1.
            pop[j]=child
        if (t+1)%16==0:
            record[:,(t+1)//16]=pop
            rooted[:,(t+1)//16]=origin
    return record,expenses,rooted,tape


def run(work,n,i):
    d=work/'trustee'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    start=time.perf_counter()
    with np.load(work/'divided'/str(n)/f'{i}.npz') as z:
        w=z['weights'][:,PUBLISH,-1]
        v=z['rates']
    stages=dose()
    records=[]
    cost=[]
    roots=[]
    tapes=[]
    for g in (0,1):
        seed=int(np.random.SeedSequence([82633,n,i,g]).generate_state(1)[0])
        a,b,family,price=run_lives(w[g],v[0,g,:,0],stages,seed,np.full(DURATION+DISTANCE,FINE))
        tapes.append(price)
        assert np.array_equal(a[4,:DURATION//16+1],a[10,:DURATION//16+1])
        assert np.array_equal(b[4,:DURATION],b[10,:DURATION])
        roots.append(family)
        records.append(a)
        cost.append(b.reshape(Q,-1,16,6).mean(2))
    for g in (0,1):
        seed=int(np.random.SeedSequence([82633,n,i,g]).generate_state(1)[0])
        a,b,family,price=run_lives(w[g],v[0,g,:,0],stages,seed,tapes[1-g])
        assert np.array_equal(price,tapes[g])
        assert np.array_equal(a[:-1],records[g][:-1])
        records[g][-1]=a[-1]
        cost[g][-1]=b[-1].reshape(-1,16,6).mean(1)
        roots[g][-1]=family[-1]
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,record=np.stack(records),cost=np.stack(cost),
             prices=np.stack(tapes),ancestor=np.stack(roots),stages=stages,names=SCHEMES)
    f.with_suffix('.part').replace(f)
    print(n,i,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    for h in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8+4*(h//1000),h%1000)

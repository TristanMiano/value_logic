"""Do pressure for truth and pressure for service select the same office?"""
import numpy as np
from pathlib import Path
import time,sys
from numba import njit
from deeds import games,BAND,SALARY,REGIMES as PRIOR

# One track predicts the firm's private receipts, the other is an optional
# deviation for appointments. Three languages for the same action.
# Modes: external recipient, discretionary frequency, residual enabled
# (0 off / 1 on / 2 inherited), dual audit, report public receipt too.
NAMES=('common','public','common_fixed','public_fixed','public_tied','public_split',
       'private_split','public_unseen','common_unseen','transparent',
       'public_rare','common_tied')
DESIGN=((0,1.,2,1,0),(1,1.,2,1,0),(0,1.,1,1,0),(1,1.,1,1,0),(1,1.,0,1,0),
        (1,.5,1,1,0),(0,.5,1,1,0),(1,1.,1,0,0),(0,1.,1,0,0),
        (1,1.,1,1,1),(1,.9,1,1,0),(0,1.,0,1,0))
K=7
POP=48
G=256
AUCTIONS=48
STEP=.00225
AUDIT=6.
CHANGE=.025
SAVE=(0,2,8,16,32,64,128,192,256)


@njit(cache=True)
def sample(gains,draw,external,p,public):
    n=len(draw)
    offer=np.empty((n,2,K))
    truth=np.empty((n,2))
    fee=np.empty(n)
    real=np.empty(n,dtype=np.int32)
    total=np.empty(n)
    for i in range(n):
        q=draw[i]
        u,v=q[0],q[1]
        a=(1. if q[2]>.5 else 0.)-(1. if q[3]>.5 else 0.)
        prob=u-v
        rent=u*(1.-u)-v*(1.-v)
        actual=1 if q[4]<p else 0
        g=gains[int(q[5]*len(gains))]
        real[i]=actual
        for j in (0,1):
            private=g*(a+(1.-external)*prob*j)+BAND*rent*j
            truth[i,j]=private
            r=offer[i,j]
            r[0]=a
            r[1]=prob
            r[2]=rent
            r[3]=prob*j
            r[4]=rent*j
            r[5]=private/BAND
            r[6]=public*g*prob*j/BAND
        total[i]=g*a+actual*(g*prob+BAND*rent)
        fee[i]=(2*q[6]-1)*SALARY
    return offer,truth,fee,real,total


@njit(cache=True)
def assess(pop,data,both):
    f,y,fee,real,total=data
    mean=np.zeros((POP,3))
    for j in range(POP):
        a=pop[j]
        profit=err=0.
        for i in range(len(f)):
            p=real[i]
            book=other=skip=0.
            for h in range(K):
                book+=a[h]*f[i,p,h]
                other+=a[h]*f[i,1-p,h]
                skip+=a[K+h]*f[i,p,h]
            cost=(book-y[i,p])**2
            if both:
                cost=.5*(cost+(other-y[i,1-p])**2)
            err+=cost
            if book+a[-1]*skip>fee[i]:
                profit+=total[i]-fee[i]
        mean[j,0]=(profit-AUDIT*err)/len(f)
        mean[j,1]=profit/len(f)
        mean[j,2]=err/len(f)
    return mean


@njit(cache=True)
def evolve(gains,design,seed):
    np.random.seed(seed)
    runs=len(design)
    pop=np.zeros((runs,POP,2*K+1))
    for i in range(runs):
        mode=design[i,2]
        for j in range(POP):
            pop[i,j,-1]=j%2 if mode==2 else mode
    history=np.empty((runs,G+1,POP,2*K+1))
    fitness=np.empty((runs,G,3))
    history[:,0]=pop
    for t in range(G):
        choice=np.random.rand(AUCTIONS,7)
        lottery=np.random.randint(0,POP,(POP,3))
        eps=np.random.randn(POP,2*K)
        flip=np.random.rand(POP)<CHANGE
        for i in range(runs):
            external,p,mode,both,public=design[i]
            options=sample(gains,choice,external,p,public)
            score=assess(pop[i],options,both)
            for j in range(POP):
                winner=lottery[j,0]
                for k in lottery[j,1:]:
                    if score[k,0]>score[winner,0]:
                        winner=k
                kid=history[i,t+1,j]
                parent=pop[i,winner]
                for k in range(2*K):
                    kid[k]=parent[k]+STEP*eps[j,k]
                kid[-1]=1.-parent[-1] if (mode==2 and flip[j]) else parent[-1]
            pop[i]=history[i,t+1]
            for m in range(3):
                fitness[i,t,m]=score[:,m].mean()
    return history,fitness


def run(work,n,i):
    d=work/'divided'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    start=time.perf_counter()
    y=games(work,n,i)
    a=[]
    b=[]
    for g in (0,1):
        seed=int(np.random.SeedSequence([18722063,n,i,g]).generate_state(1)[0])
        w,s=evolve(y[0,g,:,0],np.array(DESIGN),seed)
        a.append(w[:,SAVE])
        b.append(s.reshape(len(DESIGN),-1,16,3).mean(2))
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,rates=y,weights=np.stack(a),fitness=np.stack(b),rules=NAMES)
    f.with_suffix('.part').replace(f)
    print(n,i,round(time.perf_counter()-start,2),flush=True)


if __name__=='__main__':
    for h in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8+4*(h//1000),h%1000)

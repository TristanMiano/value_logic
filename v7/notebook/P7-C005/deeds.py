"""Selection on live, priced appointments. Can the choice outlive discretion?"""
from pathlib import Path
import sys,time
import numpy as np
from numba import njit
from outside import POLICIES,NAMES,TASKS,TRAIN

# Annual fee for the educational service vs salary to appoint a judge
BAND=.080
SALARY=.130
# One population can vary each of six bids measured in task bound units
AXES=('now','reserve','reserve_saving','future','future_saving','certificate')
D=len(AXES)
REGIMES=('joined','separated','occasion','disabled','tied','motion','assigned','control','split_motion','sales')
# - probability an announced later transfer is actually free
# - can a hiring officer use certified total returns?
# - which customer population? Z seat entry 0, workstation 1, no value 2
# - whether all first choices track one threshold (no separate mandate)
DESIGN=((1.,1,0,0),(.5,1,0,0),(.9,1,0,0),(0.,1,0,0),
        (1.,1,0,1),(1.,0,0,0),(1.,1,1,0),(1.,1,2,0),(.5,0,0,0),(1.,1,3,0))
POP=40
ROUNDS=64
STEP=.003
AGE=192
SAVE=(0,4,12,32,64,96,128,160,192)
METRIC=('seated','tactical','given')
Z=POLICIES.index('four_zero')
C=POLICIES.index('four_choice')
HAND=POLICIES.index('tactical')
FIXED=(.10,.90)


def games(work,n,i):
    with np.load(work/'outside'/str(n)/f'{i}.npz') as f:
        assert tuple(f['policies'])==POLICIES
        z=f['points']
    # Policy, samples, support, independent fit, exam, task
    g=z[:,0,0]
    assert g.shape==(len(POLICIES),2,5,len(TASKS))
    # Cross-school leave-one-out transfers recorded separately
    y=np.stack([g[Z,:,1]-g[C,:,1],g[Z,:,1]-g[HAND,:,1],g[Z,:,0]-g[C,:,0]])
    return y.reshape(3,2,7,2).transpose(1,3,2,0)


@njit(cache=True)
def row(a,u,b,v,live,award,info):
    # price-indexed reserve is the probability of choosing the paid course
    # when its price is uniform. Under a mandate both have a common policy.
    diff=u-v
    save=u*(1.-u)-v*(1.-v)
    entitle=a-b
    act=diff*live
    money=save*live
    effect=(entitle+act)*award+BAND*money
    x=np.empty(D)
    x[0]=entitle
    x[1]=diff
    x[2]=save
    x[3]=act
    x[4]=money
    x[5]=effect*info/BAND
    return x,effect


@njit(cache=True)
def hiring(rates,p,info,tied,raw):
    x=np.empty((len(raw),D))
    cash=np.empty(len(raw))
    fee=np.empty(len(raw))
    for k in range(len(raw)):
        t=raw[k]
        u,v=t[0],t[1]
        a,b=(1. if t[2]>=.5 else 0.),(1. if t[3]>=.5 else 0.)
        if tied:
            a,b=(1. if u>=.5 else 0.),(1. if v>=.5 else 0.)
        live=(1. if t[4]<p else 0.)
        # A new assignment affects what could be delivered in each job.
        value=rates[int(t[5]*len(rates))]
        x[k],cash[k]=row(a,u,b,v,live,value,info)
        fee[k]=(2*t[6]-1)*SALARY
    return x,cash,fee


@njit(cache=True)
def pay(pop,x,income,fees):
    score=np.zeros(len(pop))
    for j in range(len(pop)):
        for k in range(len(x)):
            b=-fees[k]
            for i in range(D):
                b+=pop[j,i]*x[k,i]
            if b>0.:
                score[j]+=income[k]-fees[k]
    return score/len(x)


@njit(cache=True)
def spawn(pop,merit,idx,eps,stdev):
    # Every generation begins with a common paired contest. Three entrants
    # compete for each new vacancy, independently, before mutation.
    child=np.empty_like(pop)
    for j in range(len(pop)):
        best=idx[j,0]
        for candidate in idx[j,1:]:
            if merit[candidate]>merit[best]:
                best=candidate
        for k in range(D):
            child[j,k]=pop[best,k]+stdev*eps[j,k]
    return child


@njit(cache=True)
def grow(rates,plan,seed):
    np.random.seed(seed)
    weights=np.zeros((len(plan),POP,D))
    trace=np.zeros((len(plan),AGE+1,POP,D))
    for t in range(AGE):
        auctions=np.random.rand(ROUNDS,7)
        idx=np.random.randint(0,POP,(POP,3))
        perturb=np.random.randn(POP,D)
        for b in range(len(plan)):
            live,info,mode,tied=plan[b]
            value=rates[:,0].copy()
            if mode==1.:
                value=rates[:,2].copy()
            elif mode==2.:
                value[:]=0.
            elif mode==3.:
                value=rates[:,1].copy()
            x,y,fee=hiring(value,live,info,tied,auctions)
            score=pay(weights[b],x,y,fee)
            weights[b]=spawn(weights[b],score,idx,perturb,STEP)
            trace[b,t+1]=weights[b]
    return trace


def run(work,n,i):
    d=work/'charters'/str(n)
    d.mkdir(exist_ok=True,parents=True)
    f=d/f'{i}.npz'
    if f.exists():
        return
    now=time.perf_counter()
    y=games(work,n,i)
    pops=[]
    for g in (0,1):
        seed=int(np.random.SeedSequence([828199,n,i,g]).generate_state(1)[0])
        pops.append(grow(y[0,g],np.array(DESIGN),seed))
    z=np.stack(pops)
    with open(f.with_suffix('.part'),'wb') as out:
        np.savez_compressed(out,history=z[:,:,SAVE],genome=z[:,:,-1],rates=y,
                            plans=REGIMES)
    f.with_suffix('.part').replace(f)
    print(n,i,round(time.perf_counter()-now,2),flush=True)


if __name__=='__main__':
    for h in map(int,sys.argv[2:]):
        run(Path(sys.argv[1]),8+4*(h//1000),h%1000)

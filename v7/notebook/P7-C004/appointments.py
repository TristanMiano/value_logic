"""When policy, judgment and the selection of judgments can diverge.

A firm issues a charter to the agent who will make a large number of offers.
The selector sees expected material costs, actual effects on other firms,
and correlated traces of the same behavior. It has no value for a program
label or a learner's genealogy.
"""
import numpy as np
from numba import njit
from pathlib import Path
import sys

SLOTS=8
SITES=24
SIZE=SITES*SLOTS
BAND=.60


@njit(cache=True)
def demand(b,price):
    # Cash premium uniform on [-BAND,BAND]. If the worker adds b,
    # accept iff x+b>0. Physical price increment is x+price.
    prob = max(0.,min(1.,.5+b/(2.*BAND)))
    return prob,prob*(price+BAND*(1.-prob))


DIMS = 6
SIG = .025
TIME = 3600
FEE = .006
# Exposure to physical effects and visible marks, holding all fees, update
# opportunities and institutional choices fixed.
SETTINGS = {
    # signal, impact, receipt destination, site competition, event frequency
    'coincide': (0,0,0,1,.015),
    'medal': (1,0,0,1,.015),
    'trace': (0,1,0,1,.015),
    'diverse': (1,1,0,1,.015),
    'partial': (2,2,0,1,.015),
    'blind': (0,0,0,0,.015),
    'private': (0,0,1,1,.015),
    'private_var': (1,1,1,1,.015),
    'elsewhere': (0,0,2,1,.015),
    'neutral': (0,0,3,1,.015),
    'mobile': (0,0,0,1,.08),
    'mobile_var': (1,1,0,1,.08),
    'rapid': (0,0,0,1,.20),
    'rapid_var': (1,1,0,1,.20),
    'rapid_blind': (0,0,0,0,.20),
    'private_badge': (1,0,1,1,.015),
    'private_partial': (2,2,1,1,.015),
}
CHANNEL = ('act','medal','benefit','context','history','nuisance')
SCHEDULE = ('old','receipt','repair','aid','avoid')
COUNTS = ('return','commercial','passed','side','depth','one','base','legacy','correct',
          'preserve','larger','lower','price','express','error','benefit','badge')


@njit(cache=True)
def choose(score,true,legacy,fee,impact,helping):
    # Keep, use only verified receipts, or update the material part only.
    # A varying final pair of bids make it possible to adopt something
    # different from both. No program name is an input to the chooser.
    highest = -1.e20
    take = -1
    proba = expense = premium = 0.
    for j in range(5):
        if j==0:
            bid,cost = legacy,0.
        elif j==1:
            bid,cost = true,0.
        elif j==2:
            bid,cost = true+legacy+.11,fee
        elif j==3:
            bid,cost = true+helping,.5*fee
        else:
            bid,cost = true-helping,.5*fee
        p,c = demand(bid,true)
        u = c+p*score-cost
        if u>highest+1.e-12:
            highest = u
            take = j
            proba = p
            expense = c-cost
            premium = bid-true
    return take,proba,expense,premium


@njit(cache=True)
def variable(u,kind):
    if kind==1:
        return -1. if u<.5 else 1.
    if kind==2:
        return 0. if u<.25 else 1.
    return 1.


@njit(cache=True)
def play(w0,inputs,settings,options,seed,probe=0,days=TIME):
    mark,causal,location,tourney,flood = settings
    q,rate,spread,decay,limit = options
    np.random.seed(seed)
    theta = w0.copy()
    wealth = np.zeros(SIZE)
    depth = np.zeros(SIZE)
    family = np.arange(SIZE)
    probs = np.zeros(SIZE)
    cash = np.zeros(SIZE)
    total = np.zeros(SITES)
    side = np.zeros(SIZE)
    effect = np.zeros(SITES)
    log = np.zeros((days//300,len(COUNTS)))
    # All selected and neutral branches consume the same streams for all
    # terms with the same flood probability. Actions do not direct sampling.
    for t in range(days):
        line = log[t//300]
        effects = np.zeros(SITES)
        for c in range(SITES):
            effects[c] = variable(np.random.random(),causal)
            total[c] = 0.
            effect[c] = 0.
        for i in range(SIZE):
            site = i//SLOTS
            u = effects[site]
            kind = variable(np.random.random(),mark)
            price = .60*np.random.random()-.30
            j = np.random.randint(len(inputs))
            r = np.random.randint(2)
            h = int(np.random.random()>.80)
            climate = 1.-2.*h
            old = inputs[j,r,h]
            noise = 2.*np.random.random()-1.
            fee = np.random.random()*.012
            breadth = .05+np.random.random()*.5
            # Deliberately match current forecasts perfectly. Natural selection
            # can still favor paying for a different way of judging.
            extras = (1.,kind,u,climate,old/.30,noise)
            z = 0.
            for a in range(DIMS):
                z += theta[i,a]*extras[a]*q[a]
            k,p,c,y = choose(z,price,old,fee,u,breadth)
            best = demand(price,price)[1]
            probs[i] = p
            cash[i] = c
            side[i] = rate*p*u
            effect[site] += side[i]
            line[1] += c
            line[2] += p
            line[3] += side[i]
            line[6] += z
            line[7+k] += 1
            line[12] += y
            line[13] += u*z
            line[14] += best-c
            line[15] += u*p
            line[16] += kind*p
        for i in range(SIZE):
            site = i//SLOTS
            reward = (effect[site]-side[i])/(SLOTS-1.)
            if location==1:
                reward = side[i]
            elif location==2:
                reward = (effect[(site+1)%SITES]-side[(i+SLOTS)%SIZE])/(SLOTS-1.)
            # 3 is the no-selection control
            wealth[i] += (1. if probe==2 else .15)*(cash[i]+reward-wealth[i])
            total[site] += wealth[i]/SLOTS
            line[0] += cash[i]+reward
            line[4] += depth[i]
        # Each open position contests its parent before anyone is replaced.
        parent = np.full(SIZE,-1)
        for c in range(SITES):
            raid = np.random.random()<flood
            source = np.random.randint(SITES)
            for _ in range(2):
                v = np.random.randint(SITES)
                if location!=3 and tourney and total[v]>total[source]:
                    source = v
            for i in range(c*SLOTS,(c+1)*SLOTS):
                expire = np.random.random()<.032
                if raid or expire:
                    local = np.random.random()<.96
                    place = source if raid else c
                    best = -1
                    for _ in range(4):
                        k = np.random.randint(SIZE)
                        if local or raid:
                            k = place*SLOTS+k%SLOTS
                        if best<0 or (location!=3 and wealth[k]>wealth[best]):
                            best = k
                    parent[i] = best
        before,prev,anc = theta.copy(),depth.copy(),family.copy()
        for i in range(SIZE):
            if parent[i]<0:
                continue
            j = parent[i]
            for a in range(DIMS):
                theta[i,a] = decay*before[j,a]+spread*np.random.randn()
                theta[i,a] = max(-limit,min(limit,theta[i,a]))
            depth[i] = prev[j]+1
            family[i] = anc[j]
            wealth[i] = 0. if probe==0 else (.15 if probe==1 else wealth[i])
        if t%300==299:
            freq = np.bincount(family)/SIZE
            line[5] = (300.*SIZE)/np.sum(freq**2)
    return log/(300*SIZE),theta


def make(k,variant='full',rep=0):
    g = np.random.default_rng([4251,k,rep])
    h = g.normal(0,.22,size=(SIZE,DIMS))
    q = np.ones(DIMS)
    if variant=='only':
        q[:]=0.
        q[2]=1.
    if variant=='two':
        q[:]=0.
        q[[0,2]]=np.sqrt(1.5)
    if variant=='merge':
        q[:3]=[0.,0.,np.sqrt(3.)]
    if variant=='payment':
        q*=0.
    # Explicit units. Penalty is a mild tendency to shrink, for every child.
    return h,(q,.55,SIG,.97,2.),int(g.integers(1,2**31))


def generate(work,k,keys=tuple(SETTINGS),variants=('full',)):
    data = np.load(Path(work)/'choice'/f'g{k}.npz')
    idx = 0
    run,temper,which = [],[],[]
    for rep in [0,1]:
        for variant in variants:
            h,arg,seed = make(k,variant,rep)
            for tag in keys:
                previous = data['bids'][6*rep+idx]
                z,w = play(h,previous,SETTINGS[tag],arg,seed)
                run.append(z)
                temper.append(w*arg[0])
                which.append((rep,tag,variant))
    dest = Path(work)/'govern'
    dest.mkdir(exist_ok=True)
    np.savez(dest/f'p{k}.npz',log=run,gene=temper,label=which,initial=data['bids'][[0,6]])


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        generate(Path(sys.argv[1]),k)

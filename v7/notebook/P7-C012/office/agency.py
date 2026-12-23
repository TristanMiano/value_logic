"""Private choice of reviewers.  P7-C012 / Codex GPT-6.
Arrays use trial (a keeper on a specific order) first. Worker 0 = H,
worker 1 = C. Reviewer/student 2 is the observed-cash control.
No appointment labels, optimum cutoffs or calculus are used for learning.
"""
from pathlib import Path
import numpy as np

F=2.25
H,C,M=0,1,2
WEATHER=np.array([[1.,1.],[.75,1.],[.35,1.],[1.,.4],
                  [.60,.60],[.95,.88],[.85,.4],[.86,.96]])
Z=len(WEATHER)
ORDER=['work','low','high','served','retired','single','reversed','unpaid','cancel']


def cards(root,i):
    with np.load(Path(root)/f'watch{i}.npz') as data:
        return {k:data[k] for k in data.files}


def payroll(d):
    a,b=d['pay'].T
    zero=a*0
    p=np.stack([[a,b],[b,a],[a,zero],[zero,b],[zero,zero]],axis=1)
    x,y=p
    x,y=x.T,y.T
    v=np.stack([x*0,x,y,x+y],axis=-1)
    return np.stack([v,v],axis=2)


def sale(table,d):
    """Each column contrasts (lit,all due completed) with (dark,assured only)."""
    i=np.arange(len(table))
    low=d['pay'].argmin(1)+1
    high=3-low
    def price(g=3,b=0,t=0):
        return table[i,t,1,g]-table[i,t,0,b]
    return np.stack([price(),price(b=high),price(b=low),price(b=3),price(g=0),
                     price(g=low),price(b=high,t=1),price(t=1+low),price(b=3,t=4)],axis=1)


def cohort(d,inc='early_work',sub='open_work'):
    # Keeper x post x scoring channel
    x=np.stack([sale(a,d) for a in (d[inc],d[sub],payroll(d))],axis=2)
    return x.reshape(-1,3)


def attempt(v,p,fees,faults):
    bid=np.clip(p*v,0,F)
    tries=fees<bid
    return tries&(faults<p),fees*tries


def review(v,rng,n):
    """Try each employer on each of n old shifts with random equipment.
    Scores are realized gains relative to no attempt. Learn two coefficients
    of expected return per post, employer and marking rule by least squares.
    Zero probability of success guarantees zero expenditure by either worker.
    """
    m=len(v)
    p=rng.uniform(.12,1.,(m,n))
    fees=rng.uniform(0,F,(m,n))
    faults=rng.random((m,n))
    x=np.stack([p,p*p],2)
    y=[]
    for w in (H,C):
        wins,k=attempt(v[:,w,None],p,fees,faults)
        y.append(np.stack([x.transpose(0,2,1)@wins[...,None],
                           x.transpose(0,2,1)@k[...,None]],2)[...,0])
    # trial x coefficient x (light,expense) x worker
    fit=np.linalg.solve(x.transpose(0,2,1)@x,np.concatenate(y,2)[:,:,[0,2,1,3]])
    # trial x channel x coefficient x worker
    return v[:,:,None,None]*fit[:,None,:,:2]-fit[:,None,:,2:]


def decide(fit,p=WEATHER):
    """Predicted excess surplus of H after weather, before amendment fee."""
    profits=fit[:,:,0,None,:]*p+fit[:,:,1,None,:]*p**2
    return profits[:,:,:,H]-profits[:,:,:,C]


def materials(v,p=WEATHER):
    """Population integrals. Only for external evaluation."""
    a=np.clip(v[:,:2,None].transpose(0,2,1)*p,0,F)
    s=a*p/F
    k=a*a/(2*F)
    return s,k


def outcomes(v,p=WEATHER):
    s,k=materials(v,p)
    return v[:,:,None,None]*s[:,None]-k[:,None]


def history(v,rng,n,p=WEATHER):
    """Independent paired calendars. Work assignments at the two shadow
    offices see the same hazards and price in a given weather state. Exactly
    n occurrences of each weather. Return realized gross quantities per state.
    """
    h=[]
    for gear in p:
        f=rng.uniform(0,F,(len(v),n))
        u=rng.random(f.shape)
        def learn(w):
            s,k=attempt(v[:,w,None],gear[w],f,u)
            return np.stack([s.mean(1),k.mean(1)],1)
        h.append(np.stack([learn(H),learn(C)],2))
    a=np.stack(h,1)
    return a[:,:,0],a[:,:,1]


def assign(s,k,v,go,dh=0.):
    """Prices of office rules on historical calendars or true distributions.
    go = trial x rule x weather, with 1 for H and 0 for C.
    dh adds a fee or rebate if H is installed. Conserves bills and successes
    for all rules copying the same instructions, including off-path orders.
    """
    def level(a):
        return a[:,None,:,C]+go*(a[:,None,:,H]-a[:,None,:,C])
    yes=level(s)
    cost=level(k)+dh*go
    return v[:,:,None,None]*yes[:,None]-cost[:,None],yes,cost


def choose(a,fee):
    """Positive = buy the first alternative in the pair."""
    return a>fee


def rules(d,dh=0.):
    # H, C, M review, unconditional H work, unconditional C work.
    a=d>dh
    return np.concatenate([a,np.ones_like(a[:,:1]),np.zeros_like(a[:,:1])],1)


def office(v,seed,n=8192,days=2048,p=WEATHER):
    # Independent streams for learning to review and learning to appoint.
    fit=review(v,np.random.default_rng([seed,921]),n)
    appraisal=decide(fit,p)
    sample=history(v,np.random.default_rng([seed,1931]),days,p)
    return appraisal,sample


def values(active):
    # Gross surplus averaged over weather, and corresponding occupation and cost.
    return tuple(x.mean(axis=-1) for x in active)


def willingness(v,app,hist,fee=0.,p=WEATHER):
    go=rules(app,fee)
    bids=values(assign(*hist,v,go,fee))
    actual=values(assign(*materials(v,p),v,go,fee))
    return bids,actual


def take(x,post):
    return x.reshape(-1,len(ORDER),*x.shape[1:])[:,ORDER.index(post)]

"""Endpoint choices or pair judgments. Historical additive control and literal
contests. The additive surrogate is not equivalent to rank. See tie_correction.md.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from numba import njit,prange,get_num_threads,set_num_threads
from measure import table,contrasts
import sys

CONDITIONS=[('rare',.04,False),('balanced',.25,False),('omit',0.,False),('equal',0.,True)]
DAYS=(64,256,1024,2048,4096)
FIELDS=('AB','CB','CD','AD','disperse','negative','positive','fight','give','price',
        'projection','loss','worst','voters')
G=np.array([.1,.9,.1,.45])
U=np.array([0,2,2,0])
V=np.array([1,1,3,3])


@njit
def decode(x,y,direct):
    for i in range(len(x)):
        for j in range(4):
            y[i,j]=x[i,j] if direct else x[i,V[j]]-x[i,U[j]]


@njit
def reduce_pool(y,r,p):
    w=np.empty(len(y))
    for i in range(len(y)):
        z=0.
        for j in range(4):
            weight=p if j==3 else (1.-p)/3.
            z+=weight*(y[i,j]-r[j])**2
        w[i]=-.25*z
    avg=w.mean()
    return (w-avg+1.)*.5


@njit(inline='always')
def parent(weights):
    n=len(weights)
    while True:
        k=np.random.randint(n)
        if np.random.random()<weights[k]:
            return k


@njit(inline='always')
def decide(b,school):
    swap=np.random.random()<.5
    v=-1. if swap else 1.
    stake=school*(2.*np.random.random()-1.)
    # b is the rating difference in the fixed card ordering
    select=.5 if stake+v*b>0. else -.5
    return select*stake,select*v


@njit
def literal(y,r,p,school):
    e=3 if np.random.random()<p else np.random.randint(3)
    n=len(y)
    i=np.random.randint(n)
    j=np.random.randint(n)
    first=i if np.random.random()<r[e] else np.random.randint(n)
    second=j if np.random.random()<r[e] else np.random.randint(n)
    u1,_=decide(y[i,e],school)
    _,w1=decide(y[first,e],school)
    u2,_=decide(y[j,e],school)
    _,w2=decide(y[second,e],school)
    return i if u1+w1>u2+w2 else j


@njit
def rank_weights(y,r,p):
    # Twice the expected margin against a random opponent is the relative
    # change in the probability of occupying a seat.
    n=len(y)
    out=np.ones(n)
    for j in range(4):
        f=p if j==3 else (1.-p)/3.
        avg=y[:,j].mean()
        u=.25*(1.-y[:,j]**2)
        w=.5*(r[j]*y[:,j]+(1.-r[j])*avg)
        correction=np.mean(u*w)
        out+=f*(w-.5*avg+u-u.mean()+4.*w*(.5*avg*u-correction))
    return out*.5


@njit
def evolve(x,y,r,p,direct,physical,school,adjusted=False):
    weights=rank_weights(y,r,p) if adjusted else reduce_pool(y,r,p)
    z=np.empty_like(x)
    edge=1. if direct else .5
    for i in range(len(y)):
        k=literal(y,r,p,school) if physical else parent(weights)
        z[i]=x[k]
        if np.random.random()<.02:
            j=np.random.randint(4)
            s=z[i,j]+.08*np.random.standard_normal()
            while abs(s)>edge:
                s=2.*edge-s if s>edge else -2.*edge-s
            z[i,j]=s
    return z


@njit
def score(y,r,p):
    b=y[:,3]
    means=np.array([y[:,j].mean() for j in range(4)])
    if p==0:
        h=0.
    else:
        h=(r[0]-r[1]+r[2]-r[3])/(1./p+9./(1.-p))
    projected=r[0]-r[1]+r[2]-9.*h/(1.-p)
    loss=0.
    for j in range(4):
        loss+=(p if j==3 else (1.-p)/3.)*np.mean((y[:,j]-r[j])**2)
    return np.array([means[0],means[1],means[2],means[3],b.std(),
        (b<0.).mean(),(b>0.).mean(),(b<-.2).mean(),(b>.2).mean(),
        .25*(b*b).mean(),projected,loss,b.min(),(np.abs(b)>.4).mean()])


@njit(parallel=True)
def simulate(n,rounds,p,r,direct,physical,seed,adjusted=False):
    result=np.empty((rounds,len(DAYS)+1,len(FIELDS)))
    for k in prange(rounds):
        np.random.seed(seed+k)
        school=-1. if k%2==0 else 1.
        x=np.zeros((n,4))
        y=np.zeros_like(x)
        acc=np.zeros(len(FIELDS))
        ptr=0
        for j in range(1,4097):
            x=evolve(x,y,r,p,direct,physical,school,adjusted)
            decode(x,y,direct)
            if j==DAYS[ptr]:
                result[k,ptr]=score(y,r,p)
                ptr+=1
            if j>3584:
                acc+=score(y,r,p)/512.
        result[k,-1]=acc
    return result


def arms():
    for index,(label,p,equal) in enumerate(CONDITIONS):
        for direct in (False,True):
            for physical in ([False,True] if index==0 else [False]):
                name=label+('_pair' if direct else '_cards')+('_literal' if physical else '')
                yield name,p,np.full(4,.45) if equal else G,direct,physical


def run(work,subset):
    set_num_threads(min(get_num_threads(),6))
    for j,(label,p,r,direct,physical) in enumerate(arms()):
        if 'all' not in subset and label not in subset:
            continue
        x=simulate(512,48 if physical else 128,p,r,direct,physical,921453+j*5000)
        np.save(work/f'cards_{label}.npy',x)
        print(label,x[:,-1,3].mean(),flush=True)


def results(work):
    rows=[]
    out={}
    for label,p,r,direct,physical in arms():
        data=np.load(work/f'cards_{label}.npy')
        for time,x in zip(DAYS+('late',),data.transpose(1,0,2)):
            rows.append(dict(arm=label,turn=time,n=len(x),
                **dict(zip(FIELDS,x.mean(axis=0))),between=x[:,3].std(),
                left=x[::2,3].mean(),right=x[1::2,3].mean()))
        out[label]=data[:,-1,3].reshape(-1,2)
    table(work,'cards',rows)
    u=lambda name:out[name].mean(axis=1)
    primary=u('rare_cards')
    contrasts(work,'cards_tests',[
        ('reverse',primary,'<',-.1),('pair',u('rare_pair')-primary,'>',.25),
        ('frequency',u('balanced_cards'),'>',.04),
        ('novel',u('omit_cards'),'<',-.30),
        ('common',u('equal_cards'),'>',.25),
        ('both',(out['rare_cards'].max(axis=1)<0.)*1.,'>',.65)])


if __name__=='__main__':
    work=Path(sys.argv[1])
    if sys.argv[2:]:
        run(work,sys.argv[2:])
    else:
        results(work)

"""How to regulate a changing collection of demands with no task payoff channel.
The local pressure sensor and the choice algorithm are supplied.
"""
from pressure import np,D,CAP,GAMMA,route,effects,njit,path
from support import table,grade,meanrow
from itertools import product
from pathlib import Path
import sys

SIZES=np.array([.48,1.,1.52])
MENUS=np.array(list(product(SIZES,repeat=D)))
CHOICES=['lottery','raw','routed','informed','reported','reassigned','no_forecast','frozen','cost','blind','patient','mirror']
MINUTES=(0,8,32,128,512,2048,8192)
SCALE=6.
VOICE=6.
RETURN=.35


def influence(a,d=RETURN):
    return (1.-d)*a@np.linalg.inv(np.eye(D)-d*a)


def counts(p):
    # Distribution of total visits at each desk, conditional on starting desk.
    # Marginals suffice for the one-step additive cost comparison.
    x=np.zeros((D,D,D,CAP+1))
    result=np.zeros((D,D,CAP+1))
    for i in range(D):
        for j in range(D):x[i,i,j,int(i==j)]=1.
    for t in range(1,CAP+1):
        if t==CAP:result+=x.sum(1);break
        result+=(1.-GAMMA)*x.sum(1)
        y=GAMMA*np.einsum('ijkl,jm->imkl',x,p)
        for i in range(D):y[:,i,i]=np.roll(y[:,i,i],1,axis=-1)
        x=y
    assert np.allclose(result.sum(-1),1.)
    assert np.allclose(result@np.arange(CAP+1),effects(p))
    return result


def mean_plan(p,theta):
    # Fixed observed-menu policy. Measure its exact feasible demand vector.
    f=effects(p)
    value=f@theta
    k=np.argmax(MENUS*value[None,:],axis=-1)
    return (f[k]*MENUS[np.arange(len(k)),k,None]).mean(0)


def incident(seed,t,load,style=0):
    g=np.random.default_rng([seed,487])
    p=route(1,seed)[0]
    if style==1:
        u=g.uniform(.2,.45,D)
        # Symmetric handoffs with holding.
        p=np.zeros((D,D))
        for i in range(D):
            p[i,i-1]=p[i-1,i]=u[i]
        p+=np.diag(1-p.sum(-1))
    if style==2:
        p=.6*np.eye(D)+.4*p
    if style==3:
        p=g.dirichlet([.35]*D,size=D)
    theta=g.dirichlet(np.full(D,.65))
    demand=load*mean_plan(p,theta)
    high=14.
    assert max(demand)<high
    # Generate with a separate stream, preserving all other randomness.
    z=np.random.default_rng([seed,965]).poisson(demand,size=(t,D)).astype(float)
    opportunities=MENUS[g.integers(0,len(MENUS),size=t)]
    durations=np.minimum(CAP,g.geometric(1-GAMMA,size=t))
    handoffs=g.random((t,CAP-1))
    random=g.integers(D,size=t)
    return p,theta,demand,z,opportunities,durations,handoffs,random


@njit(cache=True)
def step_value(q,strength,law,vector):
    # Actual expected immediate drop in total quadratic cost.
    for i in range(D):
        merit=0.
        for j in range(D):
            for u in range(1,CAP+1):
                y=min(q[j],u*strength[i])
                merit+=law[i,j,u]*y*(q[j]-.5*y)
        vector[i]=merit


@njit(cache=True)
def hand(p,prob=GAMMA,cap=CAP):
    f=np.eye(D)
    for _ in range(1,cap):f=np.eye(D)+prob*p@f
    return f


@njit(cache=True)
def voice(a,d=RETURN):
    return ((1.-d)*a)@np.linalg.inv(np.eye(D)-d*a)


@njit(cache=True)
def normal(a):
    b=np.empty_like(a)
    for i in range(D):b[i]=a[i]/a[i].sum()
    return b


@njit(cache=True)
def life(p,theta,demand,z,menus,periods,u,random,law,mode,
         rate=VOICE,scale=SCALE,discount=RETURN):
    q=np.zeros(D)
    episode=len(periods)
    next_fit=0
    summary=np.zeros((episode,7))
    winner=np.zeros(episode,dtype=np.int64)
    belief=np.ones((D,D))/3.
    memory=np.zeros((len(MINUTES),D,D))
    y=np.zeros(D)
    truth=hand(p)
    cost=np.zeros(D)
    f=np.eye(D)
    g=np.eye(D)
    for t in range(episode):
        if t==MINUTES[next_fit]:
            a=normal(belief)
            memory[next_fit]=a
            f=hand(a)
            g=voice(a,discount)
            next_fit+=1
            if mode==3:f=truth
            if mode==5:g=voice(normal(a.T),discount)
            if mode==6:f=np.eye(D)
            if mode==7:f=hand(np.ones((D,D))/3)
            if mode==10:f=hand(a,.92)
            if mode==11:g=voice((a+normal(a.T))*.5,discount)
        strength=menus[t]
        if mode==0:pick=random[t]
        elif mode==1:pick=(q*strength).argmax()
        elif mode==8:
            step_value(q,strength,law,cost)
            pick=cost.argmax()
        elif mode==9:pick=(truth@theta*strength).argmax()
        else:
            credit=q
            if mode in (4,5,6,11):credit=q+rate*(g@np.minimum(q/scale,1.))
            pick=(strength*(f@credit)).argmax()
        # All alternatives get fresh independent handoff draws at each date,
        # aligned across learners. Count even visits to an empty desk.
        path(pick,periods[t],u[t],p,belief,y)
        potential=y*strength[pick]
        earned=np.minimum(q,potential)
        winner[t]=pick
        incident=truth@q*strength
        summary[t,0]=q.sum()
        summary[t,1]=q.max()
        summary[t,2]=q@q*.5
        summary[t,3]=earned.sum()
        summary[t,4]=(potential-earned).sum()
        summary[t,5]=incident.max()-incident[pick]
        summary[t,6]=int(incident.max()-incident[pick]>1.e-9)
        q+=z[t]-earned
    assert next_fit<len(MINUTES)
    memory[next_fit]=normal(belief)
    return summary,winner,memory


def run(seed,load,style=0,t=8192,indices=tuple(range(len(CHOICES)))):
    sample=incident(seed,t,load,style)
    p=sample[0]
    law=counts(p)
    return sample,{i:life(*sample,law,i) for i in indices}

"""Authority and route experiment. Two installed editors and 20-bit genomes."""

import csv
from pathlib import Path
import numpy as np
from numba import njit

SEAT=1024
N=SEAT**2
L=720720   # lcm(1..16)
SCALE=24*L


@njit
def seat(g,e):
    return (g>>(10*e))&1023


@njit
def orientation(g,e,b):
    return (seat(g,e)>>b)&1


@njit
def bid(g,e,b,s):
    return (seat(g,e)>>(2+4*b+2*s))&3


@njit
def rates(g,gate=3):
    """Costs in units of 1/24. Switching and rerouting in units of 1/8."""
    tot=0
    for e in range(2):
        cost=sw=route=0
        for b in range(2):
            for s in range(2):
                m=bid(g,e,b,s)&gate
                w0=orientation(g,e,b)!=s
                w1=orientation(g,e,b^1)!=s
                w2=orientation(g,e^1,b)!=s
                if m==0:
                    cost+=6*w0
                if m==1:
                    cost+=3+6*w1
                    route+=2
                if m==2:
                    cost+=3+6*w2
                    sw+=2
                if m==3:
                    cost+=2+3*(w1+w2)
                    sw+=1
                    route+=1
        if e==0:
            a=cost
            p=sw
            v=route
        else:
            d=cost
            q=sw
            z=route
    return a,d,p,q,v,z


@njit
def score(g,gate=3):
    a,d,p,q,v,z=rates(g,gate)
    if p+q==0:
        return (a+d)*(L//2)
    return (q*a+p*d)*(L//(p+q))


@njit
def landscape(gate=3):
    costs=np.empty(N,np.int32)
    for g in range(N):
        costs[g]=score(g,gate)
    return costs


@njit
def best(g,gate=3):
    # Strongest conditional bids for the four current decoder bits.
    k=g&3075
    for e in range(2):
        for b in range(2):
            for s in range(2):
                if s==orientation(g,e,b):
                    continue
                m=int(s==orientation(g,e,b^1))+2*int(s==orientation(g,e^1,b))
                k|=(m&gate)<<(10*e+2+4*b+2*s)
    return k


def label(g):
    return '/'.join(''.join(str(orientation(g,e,b)) for b in range(2)) for e in range(2))


def price(g):
    return '/'.join(''.join(str(bid(g,e,b,s)) for b in range(2) for s in range(2)) for e in range(2))


@njit
def flood(c,source,maxcost=0):
    # With maxcost 0, reverse monotone reachability from any source state.
    # Otherwise all paths costing at most maxcost per step.
    prev=np.full(N,-1,np.int32)
    queue=np.empty(N,np.int32)
    n=0
    for k in source:
        prev[k]=k
        queue[n]=k
        n+=1
    done=0
    while done<n:
        k=queue[done]
        done+=1
        for j in range(20):
            h=k^(1<<j)
            if prev[h]!=-1:
                continue
            if (c[h]>=c[k] if maxcost==0 else c[h]<=maxcost):
                queue[n]=h
                prev[h]=k
                n+=1
    return prev


def barrier(c,origin,targets):
    levels=np.unique(c)
    i=-1
    j=len(levels)-1
    while j-i>1:
        m=(i+j)//2
        if levels[m]>=c[origin] and (flood(c,[origin],levels[m])[targets]>=0).any():
            j=m
        else:
            i=m
    prev=flood(c,[origin],levels[j])
    k=next(t for t in targets if prev[t]>=0)
    path=[k]
    while path[-1]!=origin:
        path.append(prev[path[-1]])
    return levels[j],path[::-1]


def table(out,name,rows):
    out=Path(out)
    out.mkdir(exist_ok=True,parents=True)
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k:round(float(v),10) if isinstance(v,(float,np.floating)) else v
                        for k,v in r.items()})


@njit
def finite(g,t,gate=3):
    a,d,p,q,v,z=rates(g,gate)
    if p+q==0 or t==1:
        return (a+d)/48.
    if t==0:
        return score(g,gate)/SCALE
    r=1-(p+q)/8.
    block=(1-r**t)/(t*(1-r))
    u=.5*block+(1-block)*q/(p+q)
    return (u*a+(1-u)*d)/24.


@njit
def horizon(t,gate=3):
    costs=np.empty(N,np.float64)
    for g in range(N):
        costs[g]=finite(g,t,gate)
    return costs

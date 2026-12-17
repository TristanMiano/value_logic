"""A team with anonymous alternatives, public shifts and distinct service objectives."""
from dataclasses import dataclass
from pathlib import Path
import sys

import numpy as np
from scipy.stats import rankdata
from numba import njit
from book import table
from river import DURATIONS, RESERVES, CITIES, DAYS

WEEKS=np.arange(DAYS)//7
WEEKDAY=(np.arange(DAYS)%7<5)
TEACH=12
SCALE=100.
# Each contrast is per hundred placements. A coin toss earns 0.
MESSAGES=('own','imposed','direction','activity','team','traffic','imbalance',
          'unordered_team','blend_team','selected','unordered_private','recent','all_type')


@njit(cache=True)
def unordered(n,a):
    # Dynamics conditional on the two attempt counts, random relative order.
    p=np.zeros((n+1,n+1,2))
    for i in range(n+1):
        for j in range(n+1):
            if i+j==0:
                continue
            for k in range(2):
                if i:
                    p[i,j,k]+=i/(i+j)*p[i-1,j,k]
                if j:
                    p[i,j,k]+=j/(i+j)*p[i,j-1,k]
            if i-j>=a:
                p[i,j,0]=1.-p[i,j,1]
            if j-i>=a:
                p[i,j,1]=1.-p[i,j,0]
    return p


@dataclass
class City:
    name:str
    y:np.ndarray
    vol:np.ndarray
    initial:int
    maps:list


def data(work,city):
    z=np.load(work/f'{city}_river.npz')
    v=z['totals']
    keep=(v[:56,:,:,-1,:].sum((1,-1))>0).sum(0)>=40
    assert keep.sum()>=3
    maps=[unordered(int(v.max()),a+1) for a in RESERVES]
    return City(city,z['y'][:,:,keep],v[:,:,keep],len(keep),maps)


def positions(score):
    # net signed wins divided by number of pairs, including half ties
    n=score.shape[-1]
    x=rankdata(np.round(score,12),axis=-1,method='average')
    return (2*x-(n+1))/(n*(n-1)/2)


def rules(y,z):
    # y, z = station x 2 forecasts of pickup gain and return displacement
    # z allows a common forecast with smoothed probabilities
    w=z[:,0]-z[:,1]
    p=z[:,0]+z[:,1]
    u,v=positions(np.stack([w,p]))
    opp=int(v@p>u@w+1e-11)
    team=v if opp else u
    pair=np.stack([team,(-1 if opp else 1)*team])
    own=positions(y.T)*np.array([[1],[-1]])
    return own,pair,opp,np.array([u@w,v@p])


def plans(s,t,flows,prior,day):
    # s = learning cutoff in weeks. t, flows and prior are date x station x side
    learn=(WEEKS<s)&(WEEKDAY==day)
    y=t[learn].mean(0)
    z=prior[learn].mean(0)
    own,pair,opp,gm=rules(y,y)
    o2,p2,uopp,ugm=rules(z,z)
    _,p3,bopp,_=rules(y,(y+z)*.5)
    raw=flows[learn].mean(0)
    v=positions(raw.sum(1))
    imbalance=positions(np.log((raw[:,0]+.1)/(raw[:,1]+.1)))
    w,p=positions(np.stack([y[:,0]-y[:,1],y.sum(1)]))
    recent=t[learn&(WEEKS>=s-4)].mean(0)
    all_type=t[WEEKS<s].mean(0)
    tr=dict(own=own,imposed=own[::-1],
            direction=np.stack([w,w]),activity=np.stack([p,-p]),team=pair,
            traffic=np.stack([v,-v]),imbalance=np.stack([imbalance,imbalance]),
            unordered_team=p2,blend_team=p3,
            unordered_private=o2,recent=rules(recent,recent)[0],
            all_type=rules(all_type,all_type)[0])
    return tr,(opp,uopp,bopp,gm,ugm)


def gain(tr,t):
    # average over *all* unordered pairs and both offered orders
    return {name:SCALE*.5*np.einsum('dns,sn->ds',t,x)*np.array([1.,-1.])
            for name,x in tr.items()}


SELECT=('own','direction','activity','traffic','imbalance','unordered_private',
        'blend_team','recent','all_type')


def cell(city,day,slot,h,k):
    t=city.y[:,slot,:,h,k]
    u=city.vol[:,slot,:,h,:]
    observed=np.stack([t<0,t>0],axis=-1).astype(float)
    expected=city.maps[k][u[:,:,0],u[:,:,1]]
    tr,meta=plans(TEACH,observed,u,expected,day)
    learn=(WEEKS<TEACH)&(WEEKDAY==day)
    valid=learn&(WEEKS>=8)
    inner=plans(8,observed,u,expected,day)[0]
    best=gain(inner,observed[valid])
    choices=np.vstack([best[name].mean(0) for name in SELECT]).argmax(0)
    tr['selected']=np.stack([tr[SELECT[j]][i] for i,j in enumerate(choices)])
    assert set(tr)==set(MESSAGES)
    test=(WEEKS>=TEACH)&(WEEKDAY==day)
    benefits=gain(tr,observed[test])
    opp,uopp,bopp,gm,ugm=meta
    keys=dict(city=city.name,weekday=int(day),hour=6+8*slot,duration=DURATIONS[h],reserve=RESERVES[k])
    row=dict(**keys,stations=t.shape[1],opposite=opp,unordered_opp=uopp,blend_opp=bopp,
             fit_direction=gm[0]*25,fit_activity=gm[1]*25,
             ufit_direction=ugm[0]*25,ufit_activity=ugm[1]*25,
             selected_d=SELECT[choices[0]],selected_r=SELECT[choices[1]],
             mean_attempts=u[test].sum(-1).mean(),moved=(t[test]!=0).mean())
    n=5 if day else 2
    blocks=[dict(**keys,week=j+TEACH+1) for j in range(8)]
    for name in MESSAGES:
        g=benefits[name].reshape(8,n,2).mean(1)
        for i,f in enumerate(('d','r')):
            row[name+'_'+f]=g[:,i].mean()
            for z,x in enumerate(g[:,i]):
                blocks[z][name+'_'+f]=x
    return row,blocks


def process(work,name):
    city=data(work,name)
    rows,units=[],[]
    for day in [True,False]:
        for slot in range(2):
            for h in range(len(DURATIONS)):
                for k in range(len(RESERVES)):
                    row,block=cell(city,day,slot,h,k)
                    rows.append(row)
                    units.extend(block)
    table(work,name+'_harbor',rows)
    table(work,name+'_weeks',units)
    print(name,city.initial,city.y.shape[2],len(rows),len(units))


if __name__=='__main__':
    for name in sys.argv[2:]:
        process(Path(sys.argv[1]),name)

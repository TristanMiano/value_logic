"""What does each side authorize if everyone can fund an alternative?"""
from pathlib import Path
import sys

import numpy as np

from book import table
from harbor import data, positions, WEEKS, WEEKDAY, DURATIONS, RESERVES


COSTS=(0.,.125,.25,.50,1.,2.,4.)
OUTSIDE=('coin','counts','bag','free_private')


def efficient(z):
    w=(z[:,0]+z[:,1])
    p=(z[:,0]-z[:,1])
    a,b=positions(np.stack([w,p]))
    return int(b@p>a@w+1e-10)


def local(z):
    rho=0.
    if np.all(np.ptp(z,axis=0)>0):
        rho=float(np.clip(np.corrcoef(z.T)[0,1],-1.,1.))
    prob=np.arccos(rho)/np.pi
    opt=efficient(z)
    # start with a random pilot, improve sender then receivers
    same,opposite=positions(np.stack([z.sum(1),z[:,0]-z[:,1]]))
    safe=np.array([min(same@z),min(opposite@z*[1,-1])])>=-1e-11
    assert safe[opt]
    return prob if safe.all() else float(opt)


def reports(city,day,slot,h,k):
    dates=(WEEKDAY==day)
    train=dates&(WEEKS<8)
    def block(j):
        return dates&(WEEKS>=8+4*j)&(WEEKS<12+4*j)
    y=city.y[:,slot,:,h,k]
    t=np.stack([(y<0).astype(float),-(y>0).astype(float)],axis=-1)
    v=city.vol[train,slot,:,h,:]
    raw=v.mean(0)
    bag=city.maps[k][v[:,:,0],v[:,:,1]].mean(0)
    z=t[train].mean(0)
    pilot=local(z)
    side=efficient(z)
    # Independent, disjoint offices learning both constituencies on odd and even weeks
    a,b=[t[train&(WEEKS%2==j)].mean(0) for j in (0,1)]
    other=np.array([efficient(a),efficient(b)])
    probs=np.array([local(a),local(b)])
    coinc=probs.prod()+(1-probs).prod()
    reporters=np.stack([raw[:,0]+raw[:,1],np.log((raw[:,0]+.1)/(raw[:,1]+.1)),
                        bag[:,0],bag[:,1],z[:,0],z[:,1],z.sum(1),z[:,0]-z[:,1]])
    samples=np.stack([t[block(j)].mean(0) for j in range(3)])
    # both users see demonstrations of all offers they can access
    g=50*positions(reporters)@samples
    assert g.shape==(3,8,2)
    return g,pilot,side,other,coinc


def evaluate(g,pilot,side):
    # first expose one convention at a time, then both to a vote.
    # The license costs a fixed amount per hundred decisions in this period.
    # dimensions (ruling period, public alternative, fee, task)
    n,m=len(OUTSIDE),len(COSTS)
    c=np.array(COSTS)[None,None,:,None]
    v=g[:2]
    def own(j):
        return np.stack([v[:,j,0],v[:,j+1,1]],-1)
    priv=own(4)
    bag=own(2)
    cash=np.zeros((2,2))
    raw=np.abs(v[:,:2,:]).max(1)
    base=np.stack([cash,raw,np.maximum(raw,abs(bag)),np.maximum.reduce([raw,abs(bag),abs(priv)])],1)
    public=base[:,:,None,:]
    solo=abs(priv)[:,None,None,:]-2*c
    alternative=np.maximum(public,solo)
    arch=np.abs(v[:,6:8,:])[:,None,None,:,:]-c[...,None,:]
    diff=arch-alternative[...,None,:]
    feasible=diff.min(-1)>1e-10
    combined=np.where(feasible,diff.sum(-1),-np.inf)
    pick=combined.argmax(-1) # ties to direction
    take=feasible.any(-1)
    fallback=solo>public+1e-10
    assert diff.shape==(2,n,m,2,2)
    i=np.arange(2)[:,None,None]
    j=np.arange(n)[None,:,None]
    k=np.arange(m)[None,None,:]
    approval=take.astype(float)
    old=(1-pilot)*feasible[:,:,:,0]+pilot*feasible[:,:,:,1]
    fit_gain=diff[i,j,k,pick,:]*take[...,None]
    # Insist on a single proposal chosen on training solely by total service.
    planned=feasible[:,:,:,side]
    # Value of each acceptable share
    def pay(given):
        f=g[given]
        def act(index):
            return f[:,index,:]*np.where(v[:,index,:]>=0,1.,-1.)
        def private(index):
            return np.stack([act(index)[:,0],act(index+1)[:,1]],-1)
        vr=np.stack([act(0),act(1)],1)
        vp=private(4)
        vb=private(2)
        def best(options,values):
            choices=np.abs(np.stack(options,1)).argmax(1)
            return np.take_along_axis(np.stack(values,1),choices[:,None,:],axis=1)[:,0,:]
        public_pay=np.stack([cash,
            best([cash,v[:,0],v[:,1]],[cash,vr[:,0],vr[:,1]]),
            best([cash,v[:,0],v[:,1],bag],[cash,vr[:,0],vr[:,1],vb]),
            best([cash,v[:,0],v[:,1],bag,priv],[cash,vr[:,0],vr[:,1],vb,vp])],1)
        sub=np.where(fallback,vp[:,None,None,:]-2*c,public_pay[:,:,None,:])
        club=np.stack([act(6),act(7)],1)[:,None,None,:,:]-c[...,None,:]
        diff=club-sub[...,None,:]
        joint=diff[i,j,k,pick,:]*take[...,None]
        one=(diff*feasible[...,None]*np.array([1-pilot,pilot])[None,None,None,:,None]).sum(-2)
        return sub,joint,one
    alt,actual,inc=pay([1,2])
    old_alt,onhold,_=pay([2,2])
    # Actual response relation can differ from the intended one after validation
    flips=(np.sign(v[:,6:,0]*v[:,6:,1])==-1).astype(int)
    assert not ((fit_gain<-1e-10).any())
    vote=flips[i,pick]
    trialrows=[]
    for j,d in enumerate(OUTSIDE):
        for k,price in enumerate(COSTS):
            both=(take[:,j,k]).all()
            buyer=take[:,j,k]
            def avg(z):
                return z[:,j,k].mean()
            trialrows.append(dict(outside=d,fee=price,
               both_votes=avg(approval),first=int(buyer[0]),next=int(buyer[1]),renew=int(both),
               change=int(both and pick[0,j,k]!=pick[1,j,k]),opposite=avg(approval*vote),
               joined_after_search=avg(approval)-avg(old),elected=avg(planned),incumbent=avg(old),
               otherwise_private=avg(fallback),actual_private=avg(fallback&~take[...,None]),
               outside_net=avg(alt),expected=avg(fit_gain),net=avg(actual),
               one_school=avg(inc),gain_search=avg(actual-inc),
               harmed=(actual[:,j,k].min(1)<-1e-10).mean(),
               both_gain=(actual[:,j,k].min(1)>1e-10).mean(),
               frozen=onhold[0,j,k].mean(),renewable=actual[1,j,k].mean(),
               contract_review=(actual[1,j,k]-onhold[0,j,k]).mean(),
               full_review=(actual[1,j,k]+alt[1,j,k]-onhold[0,j,k]-old_alt[0,j,k]).mean()))
    return trialrows


def process(work,name):
    city=data(work,name)
    offices=[]
    markets=[]
    for day in [True,False]:
        for slot in range(2):
            for h in range(len(DURATIONS)):
                for k in range(len(RESERVES)):
                    keys=dict(city=name,weekday=int(day),hour=6+slot*8,duration=DURATIONS[h],reserve=RESERVES[k])
                    g,pilot,side,other,coinc=reports(city,day,slot,h,k)
                    offices.append(dict(**keys,local_opp=pilot,training_opp=side,odd=other[0],
                                        even=other[1],match=int(other[0]==other[1]),local_match=coinc))
                    for row in evaluate(g,pilot,side):
                        markets.append(dict(**keys,**row))
    table(work,name+'_offices',offices)
    table(work,name+'_licenses',markets)
    print(name,len(offices),len(markets))


if __name__=='__main__':
    for name in sys.argv[2:]:
        process(Path(sys.argv[1]),name)

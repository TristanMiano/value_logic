"""Train two judges on one buyer's paid history. Price each one two ways."""
from pathlib import Path
import sys

import numpy as np

from weather import (act, gross, priors, world, features, curve, PRI, FEE,
                     PAY, Student, BANDS, MASS)
from school import save

TRAIN,COMPARE,TEST=1024,512,512
COST=.0004
OPTIONS=['income_estimates','income_actions','square_estimates','square_actions']


def evidence(v,w):
    # Four prices and threshold policies, per-agent axes after candidate.
    vs=np.stack([v,v,w,w])
    net=curve(vs)
    # Direct readout from acceptance behavior. Default rate is public.
    mu=PRI[np.arange(len(v))%2]
    q=2*(vs[1::2]-BANDS)
    a=q.clip(0,1)
    a0=(2*(mu[:,None,None]-BANDS)).clip(0,1)
    f=lambda x:np.where(BANDS==0,(1-x)**2,x**2)
    net[1::2]=.25*((f(a)@MASS)-f(a0)[None,:,None,:,0]).mean(-1)
    return vs,net


def evaluate(v,bid,pick,law,mu,n,y):
    # n,y refer to latent jobs. Reveal just the purchased answer history later.
    rows=np.arange(len(mu))
    arm=pick.clip(max=1)
    use=pick<2
    f=v[rows,arm]
    value=(act(f,law[rows,arm])@MASS).mean(1)-FEE
    base=gross(mu[:,None,None])[...,0].mean(1)
    net=np.where(use,value-base,0.)
    # Actual earned advantage over using the public default. The job pays
    # integrated profit over its price band. This keeps its binary payoff noise.
    num=n[rows,arm]
    yes=y[rows,arm]
    freq=yes/num.clip(min=1)
    delta=act(f,freq)-act(mu[:,None,None],freq)
    earnings=np.where(use,(delta*num).sum((1,2))/num.sum((1,2))-FEE,0.)
    return net,earnings,num,yes


def choose(bid):
    return np.where(bid.max(-1)>FEE,bid.argmax(-1),2)


def records(work,rates,pairs,volume,hidden,seed,label,horizon=TEST,transfer=None):
    size=len(rates)*pairs*2
    rows=np.arange(size)
    sign,n,y=world(rates,pairs,TRAIN+COMPARE+horizon,volume,seed)
    who,fav,n0,s0=priors(size//2,48.)
    mu=PRI[who]
    schools=[Student(np.random.default_rng([seed,6]),s0/n0,hidden,'full',obj)
             for obj in ('income','square')]
    rng=np.random.default_rng([seed,20])
    total=np.zeros((4,size))
    earned=np.zeros_like(total)
    periods=np.zeros((2,3,size))
    total_bid=np.zeros_like(total)
    erased=np.zeros((2,size))
    fixed=np.zeros_like(total)
    anchor=np.zeros((2,size))
    for t in range(TRAIN+COMPARE):
        if t==TRAIN+COMPARE//2:
            half=earned.copy()*8/COMPARE
        if t==TRAIN:
            first=schools[0].x.copy()
            assert np.array_equal(first,schools[1].x)
        live=PAY[sign[t].repeat(2),who]
        h1,v=schools[0].read(schools[0].x)
        h2,w=schools[1].read(schools[1].x)
        vs,b=evidence(v,w)
        pick=choose(b)
        if t%4==0:
            order=rng.random((4,size)).argsort(0)
        j=order[t%4]
        choice=pick[j,rows]
        train=t<TRAIN
        if train:
            choice=np.where(rng.random(size)<.12,rng.integers(0,2,size=size),choice)
        net,gross_pay,num,yes=evaluate(vs[j,rows],b[j,rows],choice,live,mu,n[t],y[t])
        stage=int(not train)
        periods[stage,0]+=net
        periods[stage,1]+=gross_pay
        periods[stage,2]+=FEE*(choice<2)
        if train:
            for student,h,z in zip(schools,[h1,h2],[v,w]):
                student.fit(z,h,choice,num,yes)
        else:
            total[j,rows]+=net
            earned[j,rows]+=gross_pay
            # Offline pricing intervention only. Neither feedback nor selection.
            for k in range(4):
                fixed[k]+=evaluate(vs[k],b[k],pick[k],live,mu,n[t],y[t])[0]
            for m,theta in enumerate([v,w]):
                # Same public default as the behavioral formula. Insert network
                # values directly for each response. The learner never sees this.
                prior=gross(mu[:,None,None])[...,0].mean(-1)
                quote=(gross(theta)@MASS).mean(-1)-prior[:,None]
                anchor[m]+=evaluate(theta,quote,choose(quote),live,mu,n[t],y[t])[0]
            erased+=(pick[::2]!=pick[1::2])
            total_bid+=b.max(-1)
            for student in schools:
                student.x=features(num,yes,choice,'full')
    # Each version starts from the buyer's actual recent paid file. Follow
    # separate future histories. The client selects before these are simulated.
    fees=np.array([0.,0.,COST,COST])[:,None]
    best=(earned*4/COMPARE-fees).argmax(0)
    def deploy(initial,start):
        record=[]
        inputs=[initial.copy() for j in range(4)]
        for t in range(start,TRAIN+COMPARE+horizon):
            actual=PAY[sign[t].repeat(2),who]
            data=[]
            for j in range(4):
                h,v=schools[j//2].read(inputs[j])
                b=evidence(v,v)[1][j%2]
                take=choose(b)
                net,realized,num,yes=evaluate(v,b,take,actual,mu,n[t],y[t])
                inputs[j]=features(num,yes,take,'full')
                data.append([net,realized,take])
            record.append(data)
        return np.asarray(record,dtype=np.float32)

    record=deploy(schools[0].x,TRAIN+COMPARE)
    # Exploratory counterfactual. Commit immediately for both windows.
    direct=deploy(first,TRAIN)
    if transfer is not None:
        transfer(work,schools,sign,n,y,who,mu,best,hidden)
    np.savez(work/f'retainer_{label}_{hidden}.npz',rates=rates,
             size=pairs,volume=volume,hidden=hidden,seed=seed,
             learn=periods[0]/TRAIN,judge=periods[1]/COMPARE,
             half=half,panel=total*4/COMPARE,observed=earned*4/COMPARE,fixed=fixed/COMPARE,
             bids=total_bid/COMPARE,disagree=erased/COMPARE,
             best=best,anchor=anchor/COMPARE,log=record,direct=direct)


if __name__=='__main__':
    records(Path(sys.argv[1]),[.02,.12,.30,.50,.70,.88,.98],80,96,
            int(sys.argv[2]),314556,'market')

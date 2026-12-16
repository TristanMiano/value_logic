"""One-block decisions in a switching pressure process. Conditional counts only."""
from pathlib import Path
import sys

import numpy as np
from scipy.special import expit,logit

from renewal import MASS,BANDS,act,gross,state,priors,X

# Axes: current sign, goal, service, price band, response.
PAY=np.stack([state(a)[1] for a in (-.18,.18)])
PRI=np.array([X.mean(),1-X.mean()])
FEE=.016
DATA=np.stack([state(a)[0] for a in (-.18,.18)])
BUY=np.arange(2)
TAGS=np.array([0,2])
INITIAL=np.array([1.,0.])
INFO=(PAY[1]-PAY[0])/2
AVERAGE=PAY.mean(0)
LOG1=np.log(PAY[1]/PAY[0])
LOG0=np.log((1-PAY[1])/(1-PAY[0]))


def curve(v):
    return ((gross(v)@MASS)-gross((v@MASS)[...,None])[...,0]).mean(-1)


def world(rates,pairs,length,width,seed):
    # Both customers within a pair face the same regime but see independent jobs.
    rng=np.random.default_rng([seed,1])
    count=len(rates)*pairs
    current=rng.integers(0,2,size=count)
    z=np.empty((length,count),np.int8)
    x=np.empty((length,count*2,2,2,2),np.int16)
    y=np.empty_like(x)
    for t in range(length):
        z[t]=current
        # Each cell (price band, state) has probability 1/6.
        n=rng.multinomial(width,np.full(6,1/6),size=2*count).reshape(-1,2,3)
        s=rng.binomial(n,DATA[current.repeat(2)])
        s[1::2]=n[1::2]-s[1::2]
        for a,out in [(n,x),(s,y)]:
            yes=a[:,:,TAGS].swapaxes(1,2)
            out[t,...,1]=yes
            out[t,...,0]=a.sum(-1)[:,None,:]-yes
        current=current^(rng.random(count)<np.repeat(rates,pairs))
    return z,x,y


def features(n,s,which,kind):
    # Last paid file. No outcome from an unpurchased service enters.
    visible=which<2
    chosen=which.clip(max=1)
    if kind=='pooled':
        n=n.sum(1,keepdims=True)
        s=s.sum(1,keepdims=True)
        d=np.repeat((2*s-n)/(n+2.),2,axis=1)
    else:
        d=(2*s-n)/(n+2.)
    rows=np.arange(len(n))
    f=np.zeros((len(n),2,5))
    f[rows,chosen,:4]=d.reshape(-1,4)
    f[rows,chosen,4]=1.
    return f.reshape(-1,10)*visible[:,None]


class Student:
    def __init__(self,rng,bias,width,kind,loss):
        self.width,self.kind,self.loss=width,kind,loss
        n=len(bias)
        mats=[rng.normal(size=(n,10,width))*.3,np.zeros((n,width)),
              rng.normal(size=(n,width,8))*.12/np.sqrt(width),
              logit(bias).reshape(n,8)]
        self.params=mats
        self.ms=[np.zeros_like(a) for a in mats]
        self.vs=[np.zeros_like(a) for a in mats]
        self.x=np.zeros((n,10))
        self.age=0

    def read(self,x):
        a,b,c,d=self.params
        h=np.tanh((x[:,None]@a)[:,0]+b)
        v=expit((h[:,None]@c)[:,0]+d)
        return h,v.reshape(-1,2,2,2)

    def fit(self,v,h,which,n,s):
        # Train only on the selected service and task. Cost-sensitive loss
        # differentiates integrated realized income among the possible offers.
        m=len(h)
        q=which.clip(max=1)
        ix=np.arange(m)
        p=v[ix,q]
        err=(p*n-s)/n.sum((1,2))[:,None,None]
        if self.loss=='income':
            err=2*err*((p>BANDS)&(p<BANDS+.5))
        elif self.loss=='square':
            pass
        elif self.loss=='log':
            err=err/np.maximum(p*(1.-p),1e-15)
        else:
            raise ValueError(self.loss)
        g=np.zeros_like(v)
        g[ix,q]=err*p*(1.-p)*(which<2)[:,None,None]
        g=g.reshape(m,8)
        dh=(self.params[2]@g[...,None])[...,0]*(1-h*h)
        derivatives=[self.x[...,None]*dh[:,None],dh,h[...,None]*g[:,None],g]
        self.age+=1
        scale=.018*np.sqrt(1-.999**self.age)/(1-.9**self.age)
        for a,f,u,w in zip(self.params,derivatives,self.ms,self.vs):
            u*=.9
            u+=.1*f
            w*=.999
            w+=.001*(f*f)
            a-=scale*u/(np.sqrt(w)+1e-8)
        self.x=features(n,s,which,self.kind)


def markov(masses,hyp,who,which,n,s):
    rows=np.arange(len(who))
    q=which.clip(max=1)
    lr=((LOG1[who,q]*s+LOG0[who,q]*(n-s))).sum((1,2))
    p=expit(lr*(which<2))
    m=masses*np.stack([1-p,p],-1)[:,None,:]
    m/=m.sum((1,2),keepdims=True)
    return m*(1.-hyp)+m[:,:,::-1]*hyp


def audit(student,who):
    # Two price halves each see 32 no replies and 16 yes replies.
    # Each band has 23 successes. Reverse the triple while preserving margins.
    out=[]
    for q,source in enumerate([[[23,0],[17,6]],[[7,16],[13,10]]]):
        n=np.broadcast_to([32.,16.],(len(who),2,2))
        best=[]
        for j in (1,-1):
            s=np.array(source)[::j]
            s=np.where(who[:,None,None]==0,s,n-s)
            x=features(n,s,np.full(len(who),q),student.kind)
            hidden,v=student.read(x)
            bids=curve(v)
            z=(bids[:,0]-bids[:,1]+.004)/.018*(1-2*who)
            full=((v-AVERAGE[who])*INFO[who]).sum((1,2,3))/(INFO[0]**2).sum()
            pref=np.where(bids.max(1)>FEE,bids.argmax(1),2)
            best.append(np.stack([z,full,pref]))
        out.append(best)
    return np.asarray(out)


def study(work,rates,pairs,length,width,seed,name,specs):
    z,x,y=world(rates,pairs,length,width,seed)
    who,fav,n0,s0=priors(len(rates)*pairs,48.)
    rows=np.arange(len(who))
    n=len(rows)
    oracle_rate=np.repeat(rates,pairs*2)
    baseline=gross(PRI[who,None,None])[...,0].mean(-1)
    for desc in specs:
        rng=np.random.default_rng([seed,2])
        coin=np.random.default_rng([seed,3])
        terms=desc.split('-')
        learn=terms[0]=='net'
        exact=terms[0] in ('known','grid')
        discount=.98
        if learn:
            student=Student(rng,s0/n0,int(terms[1]),*terms[2:4])
        if exact:
            hyp=oracle_rate[:,None,None] if desc=='known' else np.linspace(0,1,41)[None,:,None]
            masses=np.full((n,hyp.shape[1],2),.5/hyp.shape[1])
        else:
            count=np.zeros_like(n0)
            hits=np.zeros_like(n0)
        recorder=[]
        for t in range(length):
            sign=z[t].repeat(2)
            if exact:
                sz=(masses[:,:,1]-masses[:,:,0]).sum(1)
                v=AVERAGE[who]+sz[:,None,None,None]*INFO[who]
            elif learn:
                h,v=student.read(student.x)
            else:
                c=n0+count
                r=s0+hits
                if desc=='separate':
                    v=np.repeat((r.sum(2)/c.sum(2))[:,:,None],2,axis=2)
                else:
                    v=r/c
            bids=curve(v)
            best=bids.argmax(1)
            greedy=np.where(bids[rows,best]>FEE,best,2)
            # Model-aware buyers know that either bought bit is informative.
            # Other buyers pay for random trials with specified probability.
            chance=0. if exact or 'fixed' in terms else .12
            random=coin.random(n)<chance
            take=np.where(random,coin.integers(0,2,size=n),greedy)
            arm=take.clip(max=1)
            yes=take<2
            file=x[t,rows,arm]
            paid=y[t,rows,arm]
            actual=PAY[sign,who]
            solutions=curve(actual)
            direct=solutions[rows,arm]
            b=act(v[rows,arm],actual[rows,arm])
            gain=(b@MASS).mean(-1)-baseline
            net=np.where(yes,gain-FEE,0.)
            offer=np.where(yes,direct-FEE,0.)
            assert np.max(net-offer)<1.e-10
            # Hidden regime is used only for off-line evaluation. A natural
            # forecast of its mean is read off by fitting the two bid differences.
            recovered=(bids[:,0]-bids[:,1]+.004)/.018*(1-2*who)
            # Additional readouts are external tests, never training feedback.
            full=((v-AVERAGE[who])*INFO[who]).sum((1,2,3))/(INFO[0]**2).sum()
            data=[greedy,take,net,offer-net,solutions.max(1)-FEE-offer,recovered,
                  bids[:,1]-bids[:,0],sign,fav,full]
            if learn:
                student.fit(v,h,take,file,paid)
            elif exact:
                masses=markov(masses,hyp,who,take,file,paid)
            else:
                mask=(take[:,None]==BUY)
                count*=discount
                hits*=discount
                count+=mask[:,:,None,None]*file[:,None]
                hits+=mask[:,:,None,None]*paid[:,None]
            recorder.append(np.stack(data).astype(np.float32))
        save=work/f'process_{name}_{desc}.npz'
        np.savez(save,log=np.stack(recorder).reshape(length,10,len(rates),pairs,2),
                 assay=audit(student,who) if learn else np.zeros(0),
                 rates=rates,pairs=pairs,width=width,seed=seed)

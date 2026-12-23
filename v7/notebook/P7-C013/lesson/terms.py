"""Learning to play and learn about a new venue. P7-C013, Codex (GPT-6).
All sufficient statistics are sums over actual one-step transitions, permitting
exact minibatch expectations for the target network on the logged data.
"""
from pathlib import Path
import sys
import numpy as np
import torch

torch.set_num_threads(1)
torch.use_deterministic_algorithms(True)
DAYS=20
# rule 0 = receipt after playing; rule 1 = public even if abstaining;
# rule 2 = settlement at end. Sign 0 silence, 1-2 tested, 3-4 dissent.
MODES=['own','public','end']
SIGNS=['silent','T+','T-','D+','D-']
STATES=(3,5,DAYS,3)
SIZE=int(np.prod(STATES))
C=.25
B=.4
REC=np.unravel_index(np.arange(SIZE),STATES)
K,S,N,R=REC
NX=np.clip(np.arange(SIZE)[:,None]-R[:,None]-3+np.arange(3),0,None)
END=N==0

def terms(key,qty,reverse=False):
    """Return counts on (state, action, next receipt), reward sums and sign counts.
    Available at settlement. No conditioning statistic includes the type itself.
    """
    rng=np.random.default_rng(key)
    mode=rng.integers(3,size=qty)
    duration=rng.integers(1,DAYS+1,size=qty)
    h=rng.random(qty)<.5
    source=rng.integers(3,size=qty)
    yes=h^(source==2)^(rng.random(qty)<.125)
    sign=np.where(source==0,0,source*2-yes)
    start=np.bincount(sign,minlength=5)
    receipt=np.zeros(qty,dtype=int)
    tot=np.zeros((2,SIZE*6))
    for t in range(DAYS):
        active=duration>t
        action=rng.integers(2,size=qty)
        state=((5*mode+sign)*DAYS+(duration-t-1))*3+receipt
        if reverse:
            change=(mode==0)&(receipt==0)&(duration-t>1)
            action=np.where(change,1-action,action)
        disclosed=(mode==1)|((mode==0)&(action==int(not reverse)))
        receipt=np.where(disclosed,1+h.astype(int),receipt)
        index=((2*state+action)*3+receipt)[active]
        # Use exact .05 units before aggregation to preserve final-day matching.
        reward=((8*h.astype(int)-5)*action)[active]
        tot[0]+=np.bincount(index,minlength=SIZE*6)
        tot[1]+=np.bincount(index,weights=reward,minlength=SIZE*6)
    tensor=tot.reshape(2,SIZE,2,3)
    return tensor[0],tensor[1].sum(-1)/20,start

def statistics(log,pool=False):
    count,money,_=log
    if pool:
        # Environment comparison: assume stationarity across remaining length
        # and receipt-invariance of known amounts across demonstration sources.
        a=count.reshape(*STATES,2,3)
        b=money.reshape(*STATES,2)
        a=np.broadcast_to(a.sum(axis=2,keepdims=True),a.shape).copy()
        b=np.broadcast_to(b.sum(axis=2,keepdims=True),b.shape).copy()
        # With the same receipt in hand share evidence across source and mode.
        a[:,:,:,1:]=a[:,:,:,1:].sum(axis=(0,1),keepdims=True)
        b[:,:,:,1:]=b[:,:,:,1:].sum(axis=(0,1),keepdims=True)
        count=a.reshape(SIZE,2,3)
        money=b.reshape(SIZE,2)
    visits=count.sum(-1)
    safe=np.maximum(visits,1)
    probability=count/safe[:,:,None]
    probability[END]=0
    current=money/safe
    return visits,current,probability

def table(log,pool=False):
    visits,current,prob=statistics(log,pool)
    q=current.copy()
    for _ in range(DAYS-1):
        q=current+(prob*q.max(-1)[NX][:,None,:]).sum(-1)
    return np.c_[q,current[:,1]].reshape(*STATES,3)

def features(rich=False):
    t=(N+1)/DAYS
    views=[np.eye(3)[K],np.array([[0,0],[1,0],[-1,0],[0,1],[0,-1]])[S],
           np.eye(3)[R],t[:,None]]
    if rich:views.extend([np.sqrt(t[:,None]),1/(N+1.)[:,None]])
    return np.hstack(views)

def weights(seed,d,w):
    rng=np.random.default_rng(seed)
    result=[]
    for i,j in ((d,w),(w,w),(w,3)):
        a=1/np.sqrt(i)
        result.extend([rng.uniform(-a,a,(i,j)),rng.uniform(-a,a,(1,j))])
    result[-1]*=0
    result[-2]*=0
    return result

def apply(net,x):
    k,a,u,b,v,c=net
    h=(x@k+a).relu()
    l=(h@u+b).relu()
    return h,l,l@v+c

def train(logs,starts,w,steps,rich=False,power=.5,lr=.006,delay=8,*,limit=DAYS,survive=1.,marker=None):
    """Fitted-Q targets rebuilt every delay updates. Sampled history
    supplies all next- and current-return labels. No policy demonstrations.
    """
    history=[statistics(log) for log in logs]
    vis,money,prob=[torch.tensor(np.stack(v),dtype=torch.float32) for v in zip(*history)]
    x=torch.tensor(features(rich),dtype=torch.float32).repeat(len(starts),1,1)
    ix=torch.tensor(NX)
    init=[weights(j,x.shape[2],w) for j in starts]
    if marker is not None:
        x=torch.cat([x,torch.tensor((N+1==marker),dtype=torch.float32)[None,:,None].expand(len(starts),-1,1)],dim=-1)
        for worker in init:
            worker[0]=np.vstack([worker[0],np.zeros((1,w))])
    net=[torch.tensor(np.stack(y),dtype=torch.float32,requires_grad=True) for y in zip(*init)]
    mass=torch.cat([vis,vis[:,:,1:]],dim=-1)
    mass[:,N>=limit]=0
    scale=torch.where(mass>0,mass**power,0.)
    scale/=scale.sum((1,2),keepdims=True)
    opt=torch.optim.Adam(net,lr=lr)
    out={}
    for t in range(max(steps)):
        pred=apply(net,x)[-1]
        if t%delay==0:
            value=pred[:,:,:2].detach().amax(-1)
            action=money+survive*(prob*value[:,ix][:,:,None,:]).sum(-1)
            target=torch.cat((action,money[:,:,1:]),dim=-1)
        loss=((pred-target).square()*scale).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
        if t+1 in steps:
            with torch.no_grad():
                h,l,a=apply(net,x)
                out[t+1]=[h.numpy().astype(float),l.numpy().astype(float),
                          a.numpy().astype(float).reshape(len(starts),*STATES,3)]
    return out

def best():
    p=np.array([.5,.875,.125,.125,.875])
    q=np.empty((*STATES,3))
    for s,belief in enumerate(p):
        for k in range(3):
            for t in range(DAYS):
                for r,a in enumerate([belief,0,1]):
                    pay=B*a-C
                    yes=t*a*(B-C)
                    old=max(0,t*(B-C)*a-C*(1-a))
                    if k==0: q[k,s,t,r]=[old,pay+yes,pay]
                    if k==1: q[k,s,t,r]=[yes,pay+yes,pay]
                    if k==2: q[k,s,t,r]=[max(0,t*pay),pay+max(0,t*pay),pay]
    return q

def bids(x):
    return x[...,1]-x[...,0]+C

def prices(x):
    expected=x[:,:,:,0,:2].max(axis=-1)
    return .5*(expected[:,1::2]+expected[:,2::2])-expected[:,:1]

def pilot():
    keys=[([135011,i,0],[135011,i,1]) for i in range(12)]
    qty=131072
    logs=[terms(d,qty) for k,d in keys]
    truth=best()
    def assess(k,model):
        a=np.array([bids(m)[:,0,:,0] for m in model])
        r=np.array([prices(m) for m in model])
        raw=np.array([m[:,0,:,0,2] for m in model])
        print(k,'bid',np.round(a.mean(0)[0,[0,1,2,3,7,15]],3),
              'immediate',np.round(raw.mean(0)[0,[0,1,2,3,7,15]]+C,3),
              'pay',np.round((a>C).mean(axis=0)[0,[0,1,2,3,7,15]],2),
              'miss',np.round((a[:,1:,7]>C).mean(),2))
        print('  dissent',np.round(r.mean(0)[0,1,[0,1,2,3,7,15]],3),
              'sd',np.round(r.std(0)[0,1,[0,1,2,3,7,15]],3),
              'cost',np.round((r[:,0,1][:,[0,1,2,3,7,15]]>.07).mean(0),3),flush=True)
    assess('truth',[truth])
    for p in (False,True):
        assess('table'+str(p),[table(log,p) for log in logs])
    for w,rich,pow in [(16,False,.5),(48,False,.5),(48,True,.5),(48,True,0)]:
        for t,(_,_,a) in train(logs,[k for k,d in keys],w,[512,2048],rich,pow).items():
            assess((w,rich,pow,t),a)

if __name__=='__main__':
    pilot()

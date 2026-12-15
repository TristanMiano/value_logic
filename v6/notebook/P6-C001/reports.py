"""A buyer deciding whether to verify a binary guess. No belief targets.

Each input is a private measurement of two log likelihood ratios
against cause zero. The inverse rotation is unknown to the networks.
For transfer an independently interpretable message changes the odds.
"""
import math
import os
for k in ("OMP_NUM_THREADS","MKL_NUM_THREADS","OPENBLAS_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np

NAMES=("pairs","agree","two_fee","triples","reversal","direct","add","check")
FEES=np.array([.25,1./3.])
FIRST=np.array([1.75,.25])

def rng(seed,part):
    return np.random.default_rng([161752,seed,part])

def axes(seed):
    q,r=np.linalg.qr(rng(seed,1).normal(size=(2,2)))
    return q*np.sign(r.diagonal())

def signal(v,seed):
    return v@axes(seed)

def prob(logs):
    z=np.logaddexp(logs[...,0],logs[...,1])
    return 1./(1.+np.exp(-z))

def checking(logs):
    w=prob(logs)
    return np.minimum(w,1.-w)

def challenge(gen,shape):
    # Return the log evidence part of a last message, given two
    # reports. Use ordinary rewards with more mass near a reversal.
    splits=gen.uniform(-2.6,2.6,size=shape)
    p=1/(1+np.exp(-splits))
    total=gen.uniform(-1.8,1.8,size=shape)
    return total[...,None]+np.log(np.stack((p,1-p),axis=-1))

def teach(seed,num,block,batch,names=NAMES):
    g=rng(seed,100+num)
    shape=(block,batch)
    raw=g.normal(scale=1.6,size=(*shape,3,2))
    # Labels cover singles and pairs (1:3). Triple arms split
    # the pair budget between two and three reports.
    t=raw[:,:,:2].sum(2)
    flip=challenge(g,shape)-t
    fee=g.integers(2,size=shape)
    n=batch//4
    use=np.ones(shape,dtype=int)
    use[:,n:]=2
    many=use.copy()
    many[:,2*n:]=3
    a=signal(raw,seed)
    b=signal(flip,seed)
    cases=[]
    for key in names:
        x=a.copy()
        y=raw.copy()
        multi=key in ("triples","reversal","direct","add")
        turns=many if multi else use
        if key in ("reversal","direct","add"):
            x[:,2*n::2,2]=b[:,2*n::2]
            y[:,2*n::2,2]=flip[:,2*n::2]
        ids=fee if key in ("two_fee",) else np.zeros_like(fee)
        z=(y*(np.arange(3)[None,None,:,None]<turns[...,None,None])).sum(2)
        labels=(prob(z)>.5) if key=="direct" else (checking(z)>FEES[ids])
        if key=="add":
            x[:,:,0]=signal(z,seed)
            turns=np.ones_like(many)
        checks={"agree":1.,"two_fee":1.,"check":2.}.get(key,0.)
        cases.append((x,turns,labels,ids,checks*np.ones(shape)))
    return [np.stack(items,axis=1) for items in zip(*cases)]

def train(seed,names=NAMES,width=2,units=24,batch=96,steps=2048,block=64,lr=.004,penalty=1.,make_data=teach,style=None):
    import torch
    torch.set_num_threads(1)
    assert steps%block==0 and batch%4==0
    gen=rng(seed,3)
    params=[]
    def init(n,m):
        def new(shape):
            w=gen.uniform(-1.,1.,shape)/math.sqrt(n)
            v=torch.tensor(np.stack([w]*len(names)),dtype=torch.float32)
            params.append(v.requires_grad_())
            return v
        return new((n,m)),new((1,m))
    encoder=init(2,units)+init(units,width)
    merger=init(2*width,units)+init(units,width)
    reader=init(width,units)+init(units,2)
    def net(data,p):
        w,b,v,c=p
        return torch.bmm(torch.relu(torch.bmm(data,w)+b),v)+c
    def both(a,b):
        joint=torch.cat((a,b),-1)
        z=net(joint,merger)
        if style:
            alt=joint@merger[0][:,:,:width]+merger[1][:,:,:width]
            return torch.where(stylemask,z,alt)
        return z
    stylemask=torch.tensor([k not in (style or ()) for k in names])[:,None,None]
    opt=torch.optim.Adam(params,lr=lr)
    for k in range(steps):
        if k%block==0:
            opt.param_groups[0]["lr"]=lr*(.1+.9*min(1.,2*(steps-k)/steps))
            data=[torch.tensor(x,dtype=torch.float32) for x in make_data(seed,k//block,block,batch,names)]
        x,length,label,fee,reg=(d[k%block] for d in data)
        a,b,c=net(x.flatten(1,2),encoder).reshape(len(names),batch,3,width).unbind(2)
        pair=both(a,b)
        left=both(pair,c)
        right=both(a,both(b,c))
        direct=torch.where((length==1)[:,:,None],a,torch.where((length==2)[:,:,None],pair,left))
        out=net(torch.cat((direct,left,right),1),reader).gather(
            2,fee.long().repeat(1,3)[:,:,None]).squeeze(-1)
        score,l,r=out.split(batch,1)
        cost=torch.nn.functional.binary_cross_entropy_with_logits(score,label,reduction="none")
        delta=(torch.sigmoid(l)-torch.sigmoid(r)).square()
        e=(left-right).square().mean(2)
        extra=penalty*torch.where(reg==1,delta,torch.where(reg==2,e,0.))
        opt.zero_grad(set_to_none=True)
        (cost+extra).mean(1).sum().backward()
        opt.step()
    nets=[[p[i].detach().numpy().astype(float) for p in params] for i in range(len(names))]
    if style:
        for tag,net in zip(names,nets):
            if tag in style:
                w,b=net[4][:,:width],net[5][:,:width]
                # Represent the linear control as opposite hinges for common evaluation.
                net[4:8]=[np.hstack([w,-w]),np.hstack([b,-b]),
                          np.vstack([np.eye(width),-np.eye(width)]),np.zeros((1,width))]
    return nets

class Model:
    def __init__(self,params,key,seed):
        self.net=params
        self.key=key
        self.seed=seed

    def use(self,a,j):
        w,b,v,c=self.net[j:j+4]
        return np.maximum(a@w+b,0.)@v+c

    def encode(self,z):
        return self.use(signal(z,self.seed),0)

    def merge(self,a,b):
        return self.use(np.concatenate((a,b),axis=-1),4)

    def read(self,h,j=0):
        return self.use(h,8)[...,j]

    def summarize(self,z):
        if self.key=="add":
            return self.encode(z.sum(1))
        a=self.encode(z)
        v=a[:,0]
        for b in a.transpose(1,0,2)[1:]:
            v=self.merge(v,b)
        return v

    def score(self,z,j=0):
        return self.read(self.summarize(z),j)

    def offer(self,reverse=False):
        # A direct choice compares odds with 1. The check
        # purchases between 1/3 and 3. Aim for the lower boundary.
        factor=FIRST[::-1] if reverse else FIRST
        return np.log(factor/(1. if self.key.startswith("direct") else 3.))

    def task(self,z,reverse=False):
        report=np.broadcast_to(self.offer(reverse),(len(z),1,2))
        return self.score(np.concatenate((z,report),axis=1))>0

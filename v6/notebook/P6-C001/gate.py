"""Ordinary decisions with contingent settlement, after the interaction pilots.

Rows of sensor data are primitive jobs. x @ axes gives the conditional
mean payment. The neural network never sees the axes, conditional means
or inspection probabilities. Each paid case supplies one scalar price.
"""
from dataclasses import dataclass
from math import comb
import numpy as np

PASS=np.array([.2,.4,.6,.8])
TIED=.5+np.array([-1,-1,-1,3])/np.sqrt(60)
MIRROR=np.eye(4)
MIRROR[:3,:3]=2/3-np.eye(3)
MIX=np.array([[1.,-1.,0.,0.],[1.,1.,-2.,0.]])/np.sqrt([[2.],[6.]])


def rng(seed,source):
    return np.random.default_rng([seed,2679,source])


def matrix(seed):
    q,r=np.linalg.qr(rng(seed,0).normal(size=(4,4)))
    return q*np.sign(r.diagonal())


def ball(gen,n,rad=1.,sphere=False):
    x=gen.normal(size=(n,4))
    x=rad*x/np.linalg.norm(x,axis=1,keepdims=True)
    return x if sphere else x*gen.uniform(size=(n,1))**.25


def tail(t,n,l):
    return sum(comb(n,k)*t**k*(1.-t)**(n-k) for k in range(l,n+1))


@dataclass(frozen=True)
class Job:
    seed:int
    kind:str
    twin:bool=False

    @property
    def orient(self):
        return matrix(self.seed)@(MIRROR if self.twin else np.eye(4))

    @property
    def hidden(self):
        return self.kind in ("tied","basic")

    @property
    def factors(self):
        if self.kind=="streak":
            return np.stack([PASS**j for j in range(4)])
        if self.kind=="basic":
            return np.ones((4,4))
        if self.kind=="named":
            return np.array([[1.,1.,1.,1.],[1.,1.,1.,0.],[1.,1.,0.,0.],[1.,0.,0.,0.]])
        if self.kind in ("count","tied"):
            b=TIED if self.kind=="tied" else PASS
            return np.stack([np.ones(4)]+[tail(b,32,k) for k in (10,16,23)])
        raise KeyError(self.kind)


def experience(job,n,stream):
    g=rng(job.seed,500+stream)
    x,y=ball(g,n),ball(g,n)
    j=g.integers(4,size=n)
    # Label generation is identical bit-for-bit for the two orientations
    # if they give the same price in exact arithmetic.
    o=matrix(job.seed) if job.hidden else job.orient
    p,q=x@o,y@o
    p[n//2:]*=q[n//2:]
    value=(p*job.factors[j]).sum(1)  # in quarter-dollar units
    return x,y,j[:,None],value[:,None]


@dataclass
class Business:
    job:Job
    params:list
    activation:str

    def direct(self,x,t):
        for i in range(0,len(t)-2,2):
            x=x@t[i]+t[i+1]
            if self.activation=="relu":
                x=np.maximum(x,0.)
            elif self.activation=="silu":
                x=x/(1.+np.exp(-x))
            else:
                x=np.tanh(x)
        return x@t[-2]+t[-1]

    def earlier(self,x):
        return self.direct(x,self.params[0])

    def combine(self,h,k):
        h,k=np.broadcast_arrays(h,k)
        ab=self.direct(np.concatenate([h,k],axis=-1),self.params[1])
        ba=self.direct(np.concatenate([k,h],axis=-1),self.params[1])
        return .5*(ab+ba)

    def quotes(self,h):
        return self.direct(h,self.params[2])*.25


def initial(job,index,shape):
    out=[]
    g=rng(job.seed,10+index)
    for d1,d2 in zip(shape,shape[1:]):
        out.append(g.normal(0.,1./np.sqrt(d1),(d1,d2)))
        out.append(g.normal(0.,.04,(d2,)))
    return out


def train(jobs,dim=4,encoder=(32,),joiner=(64,),reader=(24,),
          batch=96,steps=4096,block=128,peak=.006,activation="silu",keep=()):
    import torch
    torch.set_num_threads(1)
    assert batch%2==0 and steps%block==0
    def pack(values):
        return torch.tensor(np.stack(values),dtype=torch.float32)
    def model(key,shape):
        return [pack(x).requires_grad_() for x in zip(*(initial(j,key,shape) for j in jobs))]
    enc=model(0,(4,)+tuple(encoder)+(dim,))
    join=model(1,(dim*2,)+tuple(joiner)+(dim,))
    final=model(2,(dim,)+tuple(reader)+(4,))
    opt=torch.optim.Adam(enc+join+final,lr=peak)
    act=dict(silu=torch.nn.functional.silu,relu=torch.relu,tanh=torch.tanh)[activation]
    def call(x,t):
        for i in range(0,len(t)-2,2):
            x=act(torch.bmm(x,t[i])+t[i+1][:,None,:])
        return torch.bmm(x,t[-2])+t[-1][:,None,:]
    for stage in range(steps//block):
        data=[experience(j,block*batch,stage) for j in jobs]
        def stages(z):
            # Alternate primitive and paired halves within each update.
            p,q=pack(z).chunk(2,dim=1)
            return torch.cat([x.reshape(len(jobs),block,batch//2,-1) for x in (p,q)],dim=2)
        xx,yy,jj,tt=[stages(t) for t in zip(*data)]
        jj=jj.long()
        opt.param_groups[0]["lr"]=peak*(.01+.99*np.cos(.5*np.pi*max(0.,(stage+1)*block*1.6/steps-.6))**2)
        for i in range(block):
            opt.zero_grad(set_to_none=True)
            x,y=xx[:,i],yy[:,i,batch//2:]
            u,p,q=call(torch.cat([x,y],dim=1),enc).chunk(3,dim=1)
            h=call(torch.cat([torch.cat([p,q],2),torch.cat([q,p],2)],1),join)
            ab,ba=h.chunk(2,dim=1)
            pred=call(torch.cat([u,.5*(ab+ba)],1),final)
            single=pred.gather(2,jj[:,i])
            loss=(single-tt[:,i]).square().mean((1,2))
            loss.sum().backward()
            opt.step()
        tick=(stage+1)*block
        if tick==steps or tick in keep:
            packs=[[p.detach().double().numpy() for p in t] for t in (enc,join,final)]
            yield tick,[Business(j,[[p[i] for p in t] for t in packs],activation)
                        for i,j in enumerate(jobs)]

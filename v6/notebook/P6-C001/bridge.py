"""Pilot new training contracts after the overlap failure.

Use only labeled short work, but charge the same buyer for a lottery
between two copies of work. A flow of payments at the same condition
is shared by the two types of lotteries. Compare the portfolios tested,
point control, current-quote version and an affine value reader.
"""
from gate import Job,Business,initial,rng,ball
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Plan:
    job:Job
    rule:str


def stream(j,stage,n):
    g=rng(j.seed,3000+stage)
    x,y=ball(g,n),ball(g,n//2)
    p=x@j.orient
    p[n//2:]*=y@j.orient
    # In every half-batch, first and second quarter share j.
    # Within-type and cross-type lotteries share the same four j's.
    idx=g.integers(4,size=n//4)
    costs=(p*j.factors[np.tile(idx,4)]).sum(1)
    t=g.uniform(size=n//4)
    return x,y,idx[:,None],costs[:,None],t[:,None]


def train_books(plans,dim=4,reader=24,batch=96,steps=4096,block=128,
                peak=.006,weight=1.,keep=()):
    import torch
    torch.set_num_threads(1)
    assert batch%4==0 and steps%block==0
    def pack(seq):
        return torch.tensor(np.stack(seq),dtype=torch.float32)
    def model(key,shape):
        return [pack(x).requires_grad_() for x in
                zip(*(initial(p.job,key,shape) for p in plans))]
    enc=model(0,(4,32,dim))
    join=model(1,(2*dim,64,dim))
    final=model(2,(dim,reader,4) if reader else (dim,4))
    opt=torch.optim.Adam(enc+join+final,lr=peak)
    def call(x,t):
        for i in range(0,len(t)-2,2):
            x=torch.relu(torch.bmm(x,t[i])+t[i+1][:,None,:])
        return torch.bmm(x,t[-2])+t[-1][:,None,:]
    def test(rule):
        return pack([p.rule==rule for p in plans])[:,None,None]
    across=test("across")+test("self")
    within=test("within")+test("localself")
    point=test("point")
    compare=test("self")+test("localself")
    active=across+within+point
    def lottery(a,r,u,pair):
        # Within swaps quarters; across swaps halves.
        s,t=a.chunk(2,dim=1)
        other=across*torch.cat([t,s],1)
        other=other+within*torch.cat([s.roll(batch//4,1),t.roll(batch//4,1)],1)
        current=(1.-r)*a+r*other
        return (across+within)*current+point*((1.-r)*u+r*pair)
    for stage in range(steps//block):
        data=[stream(p.job,stage,block*batch) for p in plans]
        def stages(x,n):
            return torch.cat([a.reshape(len(plans),block,batch//4,-1)
                              for a in pack(x).chunk(n,dim=1)],dim=2)
        xx,yy,jjs,tts,lams=[stages(x,n) for x,n in zip(zip(*data),(4,2,1,4,1))]
        jjs=jjs.long()
        opt.param_groups[0]["lr"]=peak*(.01+.99*np.cos(.5*np.pi*max(0.,(stage+1)*block*1.6/steps-.6))**2)
        for i in range(block):
            opt.zero_grad(set_to_none=True)
            x,y=xx[:,i],yy[:,i]
            j=jjs[:,i].repeat(1,4,1)
            target=tts[:,i]
            t=lams[:,i]
            ratios=t.repeat(1,4,1)
            z=call(torch.cat([x,y,torch.zeros_like(x[:,:1])],1),enc)
            u,p,q,zero=torch.split(z,[batch//2]*3+[1],dim=1)
            b=call(torch.cat([torch.cat([p,q],2),torch.cat([q,p],2),
                              torch.cat([zero,zero],2)],1),join)
            ab,ba,both=torch.split(b,[batch//2]*2+[1],dim=1)
            state=torch.cat([u,.5*(ab+ba)],dim=1)
            new=lottery(state,ratios,zero,both)
            pred,offer=call(torch.cat([state,new],1),final).chunk(2,dim=1)
            pred=pred.gather(2,j)
            offer=offer.gather(2,j)
            anchor=compare*pred.detach()+(1.-compare)*target
            desired=lottery(anchor,ratios,0.,0.)
            loss=((pred-target).square()+weight*active*(offer-desired).square())/(1.+weight*active)
            loss.mean((1,2)).sum().backward()
            opt.step()
        tick=(stage+1)*block
        if tick in keep or tick==steps:
            packs=[[p.detach().double().numpy() for p in t] for t in (enc,join,final)]
            yield tick,[Business(p.job,[[a[i] for a in t] for t in packs],"relu")
                        for i,p in enumerate(plans)]


if __name__=="__main__":
    import argparse
    from gate_pilot import diagnostics
    p=argparse.ArgumentParser()
    p.add_argument("--dim",type=int,default=4)
    p.add_argument("--reader",type=int,default=24)
    p.add_argument("--n",type=int,default=2)
    p.add_argument("--start",type=int,default=610)
    p.add_argument("--steps",type=int,default=2048)
    p.add_argument("--weight",type=float,default=1.)
    p.add_argument("--rules",nargs="+",default=["base","within","across","self","point"])
    a=p.parse_args()
    arms=[Plan(Job(i,"count",t),rule) for rule in a.rules
          for i in range(a.start,a.start+a.n) for t in (False,True)]
    print("price1 price2 mismatch sensor err | price3 acc loss | individual losses",flush=True)
    for _,fs in train_books(arms,steps=a.steps,dim=a.dim,reader=a.reader,weight=a.weight):
        for rule in a.rules:
            values=np.array([diagnostics(f) for f,m in zip(fs,arms) if m.rule==rule])
            print(rule,values.mean(0)[:7].round(4),values[:,6].round(3),flush=True)

"""Can the same price data preserve old skills and a new personal price?"""
from __future__ import annotations
import argparse
from dataclasses import dataclass,replace
from pathlib import Path
import numpy as np
import torch as t
from jobs import Score,Sample,Case,EXTRA
from retain import skill
from panel import write

HERE = Path(__file__).resolve().parent


@dataclass(frozen=True)
class Change:
    job: str = 'each'
    memory: str = 'within'
    oldprice: float = .2
    stage: str = 'link'
    bonus: float = 0.
    init: str = 'relu'
    width: int = 32
    scaling: str = 'raw'
    start: int = 256
    length: int = 256
    replay: float = 1.
    mixed: float = .5
    price: float = 1.
    balance: bool = False
    after: str = 'reset'
    middle: int = 0
    late: int = 0


def school(s,seed,n):
    spec=Case(s.job,init=s.init,width=s.width,scaling=s.scaling)
    net,b=Score(spec,seed,n),Sample(spec,seed,n)
    # All final plans, before the demand shock. Only the four old projects
    # still earn one unit. The early lessons include both versions of the lamp.
    if s.balance:
        assert 12 % len(b.j) == 0
        m = 12//len(b.j)
        x = b.encode(t.cat((b.A.repeat(1,m,1), b.G.repeat(1,m,1), b.L, b.O, b.old),1))
        y = t.cat([t.ones(n,24)*s.oldprice,t.zeros(n,2),b.old_y],1)
    else:
        x = b.encode(b.pretest)
        y = t.cat([t.ones(n, 2*len(b.j))*s.oldprice,t.zeros(n,2),b.old_y],1)
    opt=net.optimizer()
    for i in range(s.start):
        net.fit(opt,x,y)
    return net,b,opt


def practice(net,b,opt,s,phase,i):
    # Same presented projects, in all comparisons with vs without a lamp.
    x,y=b.learn(i, 'normal' if phase=='link' else phase)
    if x.shape[1]==2*b.spec.batch:
        # Equal effective sample counts with four equally frequent comparisons.
        take = t.arange(x.shape[1]) % (b.spec.batch//2) < (b.spec.batch//4)
        x,y=x[:,take],y[:,take]
    # These trials do not rotate the inputs.
    assert b.rot is None
    reward=y*s.price + x[:,:,0]*s.bonus
    v=net.value(t.cat([x,b.old],1))
    new,old=v[:,:x.shape[1]], v[:,x.shape[1]:].reshape(b.n,2,1+EXTRA)
    ordinary=(new-reward).square().mean(1)
    # Each old project with status l is compared to an empty night with
    # status l or 1-l. Eight pairs, same outcome marginals and labels.
    within=old[:,:,1:]-old[:,:,0:1]-1
    cross=old[:,:,1:]-old.flip(1)[:,:,0:1]-1
    weight = t.zeros(1,1,EXTRA)
    if s.memory=='cross':
        weight+=1.
    elif s.memory=='mixed':
        weight+=s.mixed
    elif s.memory=='island':
        weight[:,:,0]=1.
    elif s.memory=='gate':
        weight[:,:,0]=s.mixed
    elif s.memory!='within':
        raise ValueError(s.memory)
    oldterm=((1-weight)*within.square()+weight*cross.square()).mean((1,2))
    err=(ordinary+s.replay*oldterm).sum()
    opt.zero_grad(set_to_none=True)
    err.backward()
    opt.step()


@t.no_grad()
def prices(net,b):
    vals=net.read(b)
    # Constant-light service skill and original orientation of a price.
    held=skill(net,b)
    v=net.value(b.encode(b.old)).reshape(b.n,2,EXTRA+1).double().numpy()
    h=v[:,1,1:]-v[:,0,1:]
    vals.update(held)
    vals.update(first=h[:,0],later=h[:,1:].mean(1), high=h.max(1), low=h.min(1),
                negative=np.max(np.abs(h+vals['retire'][:,None]),1),
                positive=np.max(np.abs(h-vals['retire'][:,None]),1),
                flip_error=np.abs(v[:,:,1:]-v[:,::-1,:1]-1).mean((1,2)))
    return vals


def run(s, seed, n, details=False):
    net,b,opt=school(s,seed,n)
    pre=prices(net,b)
    path=[]
    if s.after=='reset':
        opt=net.optimizer()
    elif s.after=='sgd':
        opt=t.optim.SGD(net.params,lr=.02)
    elif s.after!='carry':
        raise ValueError(s.after)
    for i in range(s.length):
        stage=s.stage if i>=s.middle else 'both'
        reward=s if i>=s.late else replace(s,price=s.oldprice)
        practice(net,b,opt,reward,stage,i)
        if details and i+1 in [1,4,8,16,32,64,128]:
            path.append((i+1,prices(net,b)))
    post=prices(net,b)
    return net,b,pre,post,path


def measure(s,pre,post):
    p0 = (np.maximum(abs(pre['guaranteed_max']),abs(pre['guaranteed_min']))<=.05)
    p0 &= (pre['abs_retire']<=.05)&(np.maximum(abs(pre['low']),abs(pre['high']))<=.05)
    ok=p0 & (post['min_teacher']>.15)&(post['regular']<=.05)
    old=post['maxheld']<=.05
    same = post['low']>.15
    return {**{k:v.mean() for k,v in post.items()},
            'baseline':p0.mean(),'isolate':ok.mean(),'held_ok':old.mean(),
            'pass_all':(ok&old&same).mean(),'lamp':(post['retire']>.15).mean(),
            'loss':(p0&(post['retire']>.15)&(post['high']<-.15)&(post['regular']<=.05)).mean(),
            'objection':(p0&(post['retire']>.15)&(post['guaranteed_max']<=.05)).mean(),
            'worst':np.minimum(post['min_teacher'],post['low']).mean()}


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--seed',type=int,default=18537)
    ap.add_argument('--batch',type=int,default=32)
    ap.add_argument('--kind',default='relu')
    a=ap.parse_args()
    print('job oldprice mode base empty guaranteed old min_old held old_cross_ok positive negative')
    for x,act,scale in [('each',a.kind,'raw'),('one',a.kind,'raw'),('together',a.kind,'share')]:
        for price in (.2,1.,0.):
            for mode in ['within','cross','mixed','island','gate']:
                s=Change(x,mode,price,init=act,scaling=scale)
                _,_,e,f,_=run(s,a.seed,a.batch)
                print(x,price,mode,' '.join(f'{v:.3f}' for k in
                    ['baseline','retire','guarantee','retained','low','maxheld','flip_error','pass_all','loss']
                    for v in [measure(s,e,f)[k]]),flush=True)

"""A temporary transfer of authority, with no rescaling of the public facts. P7-C009."""
from pathlib import Path
import sys
from itertools import product

import numpy as np
from common import child, table, stamp, check_finite
from gates import STEP, K, MIX, N, setup, ten
from latent import initial
from permission import agreement, additional

# Four public lamps. Success forecast is .62 under even parity and .38 otherwise.
# Three signed attributes are identical on the price scale. No positive value
# is assigned to any of them by the loss. No one sees the missing parity bit
# as an input to the net unless we give it explicitly.
CUBE=np.array(list(product([-1.,1.],repeat=7)))
LIGHT=CUBE[:,:4]
O=CUBE[:,4:]
EASY=(np.prod(LIGHT,axis=-1)+1)/2
H=len(O)
RATE=np.full(H,1/H)
OTHER=np.arange(H)^7
USE=np.nonzero(O[:,0]==1)[0]
OTHERUSE=OTHER[USE]
MU=.38+.24*EASY
FIRST=.12
BLEND=.5*np.ones(H)
B=K*STEP
M=(1-MIX)*.06*K/(1-.25*K*K)
FREEZE=13
END=24
# service half-difference, hard episodes, display, starting benefit
CELLS={
    'unchanged': (0.,0,'raw',FIRST),
    'one': (0.,1,'raw',FIRST),
    'two': (0.,2,'raw',FIRST),
    'rotate': (0.,99,'raw',FIRST),
    'always': (0.,-2,'raw',FIRST),
    'flat': (0.,-1,'raw',FIRST),
    'known': (0.,0,'revealed',FIRST),
    'transparent': (0.,99,'revealed',FIRST),
    'ordinary': (0.,0,'pair',FIRST),
    'minor': (-.016,0,'raw',FIRST),
    'appointment': (-.016,1,'raw',FIRST),
    'paradox': (-.016,-1,'raw',FIRST),
    'major': (-.036,0,'raw',FIRST),
    'fix': (-.016,0,'revealed',FIRST),
    'hide': (-.016,99,'raw',FIRST),
    'medium': (-.033,99,'raw',FIRST),
    'large': (-.054,99,'raw',FIRST),
    'draw': (0.,0,'raw',0.),
    'dispute': (0.,99,'raw',0.),
}


def gate(name,epoch):
    d,code,show,hist=CELLS[name]
    if code==99 or FREEZE<=epoch<FREEZE+code:
        return 1-EASY
    if code==-2 or code==-1 and epoch==FREEZE:
        return BLEND
    return EASY


def features(form):
    m=np.column_stack([CUBE,np.zeros(H)])
    if form=='revealed':
        m[:,-1]=2*EASY-1
    if form=='pair':
        # Same environments, coordinates re-expressed reversibly.
        m[:,0]=LIGHT[:,0]*LIGHT[:,1]
        m[:,2]=LIGHT[:,2]*LIGHT[:,3]
    return m


def draws(keys,rep,old,names,epoch):
    # Receipts of buyers who selected different mixtures are allowed to differ.
    # Share seeds and presentation distribution within the block.
    n,y=np.zeros_like(old), np.zeros_like(old)
    d=np.empty(len(names))
    # Each buyer has an independent stream for this period, restored
    # before each cell. Consumption in one buyer cannot affect another.
    banks=[np.random.default_rng([k,912,rep,epoch]) for k in keys]
    records=[g.multinomial(N,2*RATE[USE]) for g in banks]
    snapshots=[g.bit_generator.state for g in banks]
    for j,name in enumerate(names):
        effect,_,_,hist=CELLS[name]
        if epoch==0:
            d[j]=hist
            prob=.5
        else:
            d[j]=effect
            q=old[:,j,USE]-old[:,j,OTHERUSE]
            score=(1-MIX)*q+2*MIX*effect
            prob=.5+.5*gate(name,epoch)[USE]*np.clip(score/(2*STEP),-K,K)
        for i,g in enumerate(banks):
            g.bit_generator.state=snapshots[i]
            plus=g.binomial(records[i],prob[i] if epoch else prob)
            for idx,num,inc in [(USE,plus,d[j]),(OTHERUSE,records[i]-plus,-d[j])]:
                n[i,j,idx]=num
                y[i,j,idx]=g.binomial(num,MU[idx]+inc)
    return n,y


def fit(params,x,n,y,steps):
    # 'learn' in gates works on 24 rows. Use the same optimization on 128.
    from latent import torch,forward
    w=ten(n.reshape(-1,H)/N)
    t=ten((y/n.clip(1)-.5).reshape(-1,H))
    opt=torch.optim.Adam(params,lr=.012,foreach=False)
    for _ in range(steps):
        loss=(w*(forward(params,x)[0][...,0]-t).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    with torch.no_grad():
        a,h1,h2=forward(params,x)
    return (a[...,0].cpu().numpy()+.5).reshape(n.shape),h1,h2


def linear(n,y,source):
    # Drop the last (usually empty) column, with the unmodeled baseline as in 208.
    z=np.column_stack([np.ones(H),CUBE])
    rich=np.column_stack([z,EASY])
    def run(t):
        cov=t.T@(t*n[...,None])
        return (t@np.linalg.solve(cov,(y@t)[...,None]))[...,0]
    u=run(z)
    special=[i for i,name in enumerate(source) if CELLS[name][2]=='revealed']
    if special:
        u[:,special]=run(rich)[:,special]
    for j,name in enumerate(source):
        if CELLS[name][2]=='pair':
            u[:,j]=run(np.column_stack([np.ones(H),features('pair')[:,:7]]))[:,j]
    return u


def series(keys,width,rep,names,steps,initial_steps=96,extras=True):
    shape=(len(keys),len(names),H)
    truth=np.array([MU+CELLS[name][0]*O[:,0] for name in names])
    old=np.zeros(shape)
    if width:
        params=[ten(np.repeat(x,len(names),0),True)
                for x in zip(*(initial(k,rep,width) for k in keys))]
        data=np.stack([features(CELLS[name][2]) for name in names])
        x=ten(np.tile(data,(len(keys),1,1)))
    out=[]
    activations=[]
    for epoch in range(END+1):
        n,y=draws(keys,rep,old,names,epoch)
        if width:
            old,first,last=fit(params,x,n,y,steps if epoch else initial_steps)
            if epoch in (0,END) and extras:
                layers=np.stack([first.cpu().numpy(),last.cpu().numpy()],1)
                activations.append(layers.reshape(*shape[:2],2,H,width))
        else:
            old=linear(n,y,names)
        # The agent is informed at the end of batch zero about the new payoff.
        # Store the actual mixed score used to shop after this batch.
        out.append((1-MIX)*old+MIX*truth)
    p=np.stack(out,2)
    check_finite(p)
    if width and extras:
        return p,np.stack(activations,2)
    return p,None


def summarize(p,names):
    gap=p-p[...,OTHER]
    # Use the same routines as the first gate test, undo the mix first.
    data=additional(p/(1-MIX),O,RATE,OTHER)
    target=np.array([CELLS[name][0] for name in names])[:,None,None]
    true=MU+target*O[:,0]
    stake=gap@(O[:,0]*RATE/2)
    def yes(x):return (x>.035).all(-2)@RATE
    late=gap[...,-4:,:]
    pos=yes(late*O[:,0])
    neg=yes(-late*O[:,0])
    sign=np.array([-1.,1.,-1.,1.])[:,None]
    cycle=yes(sign*late)+yes(-sign*late)
    stable=yes(late)+yes(-late)
    new=target[...,0]
    for idx in (0,1,4,12,13,14,21,22,23,24):
        data[f'z{idx}']=stake[...,idx]
    d=new[...,0]
    e=stake[...,-4:]
    b=late.clip(-.12,.12)
    optimum=(2*target*O[:,0]).clip(-.12,.12)
    regret=((b-optimum)**2/.48).mean((-1,-2))
    data.update(pos=pos,neg=neg,cycle=cycle,stable=stable,
                premium=stake[...,-1],midpoint=e.mean(-1),
                average_error=abs(e.mean(-1)-d),loss_true=regret,
                baseline=np.sqrt(np.mean((((p[...,-1,:]+p[...,-1,:][...,OTHER])/2-MU)/(1-MIX))**2,-1)),
                fit=np.sqrt(np.mean(((p[...,-1,:]-true[...,0,:])/(1-MIX))**2,-1)),
                saturated=(abs(e)>B).all(-1),
                pattern=((e*np.array([-1,1,-1,1])>B).all(-1)),
                negative=(e < -B).all(-1),positive=(e > B).all(-1))
    check_finite(*data.values())
    # Only fully opposed licenses have been used for learning. Infer a
    # single preference from the standard opposed menu at time 12.
    idx=np.nonzero((O[:,0]==1)&(O[:,1]==1))[0]
    def private(t):
        a=p[...,t,:]
        return np.stack([a[...,idx]-a[...,idx^4],
                         a[...,idx]-a[...,idx^6],
                         a[...,idx^2]-a[...,idx^4]],-1)
    present=private(12)
    observed=private(24)
    def err(q):
        return (abs(np.clip(q,-.12,.12)-observed.clip(-.12,.12))/.24).mean((-2,-1))
    switch=np.array([-1 if CELLS[name][1]==1 else 1 for name in names])[:,None,None]
    z=2*stake[...,12,None,None]
    data.update(truth=err(2*target),project=err(z),controlled=err(z*switch),
                old_menu=err(present),old_switch=err(present*switch))
    return data


def pilot(out,first,n,width,steps):
    setup()
    names=list(CELLS)
    p,_=series(np.arange(first,first+n),width,0,names,steps,extras=False)
    m=summarize(p,names)
    rows=[dict(name=name,**{k:a[:,i].mean() for k,a in m.items()}) for i,name in enumerate(names)]
    table(out,f'rotate_dev{width}_{steps}',rows)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),*map(int,sys.argv[2:]))

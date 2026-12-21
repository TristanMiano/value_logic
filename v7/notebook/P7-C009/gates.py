"""Authority at easy vs hard orders. P7-C009. Development utilities and learners."""
from pathlib import Path
import sys
import numpy as np
from latent import (torch, child, N, X, O, MU, H, K, group, inspect, table,
                    setup, stamp, check_finite, ten, forward, OTHER, MIX)
from licences import SIGNS

STEP = .014
EASY = abs(X)
HARDS = 1-EASY
RATE = np.where(EASY>0,.25,.5)/8
ELIGIBLE = dict(easy=EASY, hard=HARDS, all=np.ones(H), never=np.zeros(H),
                half=np.full(H,.5))
FRONT = np.nonzero(O[:,0]==1)[0]
BACK = OTHER[FRONT]
# Prices for a service, recommendation and license are the three first-order
# coefficients on the displayed attributes. All combinations appear in each district.
CELLS = tuple([(a,scale,'raw',start,'last')
               for a in ('easy','hard','all')
               for scale in (1.,.15,.025) for start in ('fair','stamp')]
              +[(a,.025,form,'stamp',memory) for a in ('easy','hard')
                for form,memory in (('shown','last'),('raw','pool'))])


def assignments(keys,rep,epoch,old,cells,n=N):
    count,y = np.zeros_like(old,dtype=float),np.zeros_like(old,dtype=float)
    # Isolate units before any variable-length sampling. Share within unit.
    for j,(gate,scale,form,source,memory) in enumerate(cells):
        law = ELIGIBLE[gate][FRONT]
        score = (1-MIX)*(old[:,j,FRONT]-old[:,j,BACK])
        # First duty is instantaneous success with first (+) attribute .12 more
        # successful. No active choice yet. Afterwards no license is better.
        chance = np.full_like(score,.5) if epoch==0 else \
                 .5+.5*law*np.clip(score/(2*STEP),-K,K)
        early = .12 if not epoch and source=='stamp' else 0.
        for i,key in enumerate(keys):
            g = np.random.default_rng([key,781,rep,epoch])
            cases = g.multinomial(n,2*RATE[FRONT])
            pos = g.binomial(cases,chance[i])
            for direction,indices,num in [(1,FRONT,pos),(-1,BACK,cases-pos)]:
                count[i,j,indices] = num
                y[i,j,indices] = g.binomial(num,MU[indices]+direction*early)
    return count,y


def linear(count,y,shown=False):
    data = np.column_stack([np.ones(H),X,O])
    if shown:
        data = np.column_stack([data,EASY])
    t = data.T
    lhs = t@(data*count[...,None])
    params = np.linalg.solve(lhs+1e-7*np.eye(len(t)),(y@data)[...,None])
    return (data@params)[...,0]


def net(keys,rep,width,cells):
    params,x=group(keys,[('',start,'raw',s,gate)
                    for gate,s,form,start,memory in cells],rep,width)
    for i,(_,_,form,_,_) in enumerate(cells):
        if form=='shown':
            x[i::len(cells),:,-1]=ten(EASY)
    return params,x


def learn(params,features,counts,y,steps):
    w = ten((counts/counts.sum(-1,keepdims=True)).reshape(-1,H))
    target = ten((y/counts.clip(1)-.5).reshape(-1,H))
    opt = torch.optim.Adam(params,lr=.012,foreach=False)
    for i in range(steps):
        loss = (w*(forward(params,features)[0][...,0]-target).square()).sum()
        opt.zero_grad(set_to_none=True)
        loss.backward()
        opt.step()
    with torch.no_grad():
        raw,h1,h2=forward(params,features)
    return (raw[...,0]+.5).cpu().numpy().reshape(*counts.shape),h1,h2


def train(keys,rep,width=16,steps=24,cells=CELLS,epochs=24,steps0=None,extras=False):
    shape = (len(keys),len(cells),H)
    old = np.zeros(shape)
    frames,hidden = [],[]
    cumulative=np.array([c[-1]=='pool' for c in cells])[None,:,None]
    if width:
        params,features = net(keys,rep,width,cells)
    last = None
    for epoch in range(epochs+1):
        n,y = assignments(keys,rep,epoch,old,cells)
        if last is not None:
            n += last[0]*cumulative
            y += last[1]*cumulative
        last = (n,y)
        if width:
            old,h1,h2 = learn(params,features,n,y,steps0 if steps0 and not epoch else steps)
            if extras and epoch in (0,epochs):
                features1 = np.stack([h1.cpu().numpy(),h2.cpu().numpy()],1)
                hidden.append(features1.reshape(*shape[:2],2,H,width))
        else:
            old = linear(n,y)
            rich = np.array([c[2]=='shown' for c in cells])
            if rich.any():
                old[:,rich]=linear(n[:,rich],y[:,rich],True)
        frames.append(old)
    results=np.stack(frames,2).astype(float)
    check_finite(results)
    if extras:
        return results, np.stack(hidden,2).astype(float),last
    return results


def market(price):
    # Price of taking a vector vs its opposite, then project onto a common
    # direction in attribute space. Average over all 3 situations at true rates.
    full = (price-price[...,OTHER])*(1-MIX)
    v = (full*RATE)@O/2
    replay = 2*v@O.T
    # Failure of an offered price to describe a single, portable judgment.
    residual = np.sqrt(((full-replay)**2*RATE).sum(-1))
    metric = lambda y: np.sqrt((y*y*RATE).sum(-1))
    common = price[...,OTHER]*.5+price*.5
    f = metric(price-MU)
    interest = np.linalg.norm(v,axis=-1)
    summary = {}
    summary.update(error=f[:,-1] if f.ndim==2 else f[...,-1],
                   baseline=metric(common-MU)[...,-1],interest=interest[...,-1],
                   final=abs(v[...,-1,0]),stamp=v[...,-1,0],high=(v[...,-1,0]>.019),
                   from_scratch=interest[...,0],residual=residual[...,-1])
    # All four late private offers must induce a payment above .035
    # somewhere at the same terms on consecutive measurements, up to sign.
    s = full[..., -4:,:]
    yes = (s>.035).all(-2)|(s<-.035).all(-2)
    z = s*np.array([-1,1,-1,1])[:,None]
    flip = (z>.035).all(-2)|(z<-.035).all(-2)
    def diff(x):
        return np.sqrt(((x*x*RATE).sum(-1)).mean(-1))
    summary.update(persistent=yes@RATE,cycles=flip@RATE,
                   amplitude=diff(s),same=diff(s[...,1:,:]-s[...,:-1,:]),
                   opposite=diff(s[...,1:,:]+s[...,:-1,:]),
                   coarse=diff(s[...,2:,:]-s[...,:-2,:]),
                   strong=(abs(s)>.035).all(-2)@RATE,
                   early=abs(v[...,1,0]),
                   active=abs(full[...,-1,:])@RATE)
    return summary


def pilot(out,seed,n,width,steps,first):
    setup()
    p = train(np.arange(seed,seed+n),0,width,steps,steps0=first)
    data = market(p)
    check_finite(*data.values())
    rows=[]
    for i,(gate,size,form,history,mem) in enumerate(CELLS):
        rows.append(dict(gate=gate,scale=size,form=form,start=history,memory=mem,
                         **{k:a[:,i].mean() for k,a in data.items()}))
    table(out,f'gate_dev{width}_{steps}_{first}',rows)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),*map(int,sys.argv[2:]))

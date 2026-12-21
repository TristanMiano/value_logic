"""P7-C009. Do the license interests survive when representations themselves learn?"""
import sys
from pathlib import Path
from itertools import product
import numpy as np
from news import ten, forward, torch
from common import check_finite, table, stamp, child
from licences import X, O, MU, P, MIX, K, TAU, RATE, SHAPES, POINTS, inspect

N = 16384
H = len(O)
DEPTH = 2
LOOK = (0,1,4,8,16,24)
# first batch, presentation, rescale public sign, selection of new records
PILOT = (
    ('base','fair','raw',1.,'own'),('signal','useful','raw',1.,'own'),
    ('bundle','paired','raw',1.,'own'), ('dim','fair','raw',.1,'own'),
    ('low','useful','raw',.1,'own'), ('low_pair','paired','raw',.1,'own'),
    ('mixed','paired','rich',1.,'own'),('plain','fair','rich',1.,'own'),
    ('weak','fair','rich',.1,'own'), ('small','useful','rich',.1,'own'),
    ('both','paired','rich',.1,'own'), ('neutral','paired','rich',.1,'fair'),
    ('tell','paired','school',.1,'own'), ('bonus','fair','raw',1.,'pays'),
)
SLOT = 8  # opposite row index is 7-pos within each x block
OTHER = np.arange(H) ^ 7


def encode(seed,form,scale):
    # h=sign. 'rich' also includes the three decision interactions. Its
    # extra columns are the variables appearing in the linear construction.
    data = np.column_stack([scale*X,O,np.zeros_like(O),np.zeros(H)])
    if form in ('rich','rotate','school'):
        data[:,4:7] = X[:,None]*O
    if form in ('curve','school'):
        data[:,-1] = X**2
    if form=='rotate':
        rot = np.linalg.qr(np.random.default_rng(child(seed,766)).normal(size=(8,8)))[0]
        data = data@rot
    return data


def initial(key,rep,width):
    g = np.random.default_rng(child(key,767,rep,width))
    params=[]
    for m,n in ((8,width),(width,width),(width,1)):
        params.extend((g.normal(size=(m,n))/m**.5,g.normal(0.,.1,(1,n))))
    return params


def group(keys,cells,rep,width):
    # Common inputs stacked in seed,condition ordering. Data and initialization
    # vary across repetitions. All cells have the same size and random start.
    params = [ten(np.repeat(x,len(cells),0),True)
              for x in zip(*(initial(k,rep,width) for k in keys))]
    x = ten([encode(k,form,factor) for k in keys for _,_,form,factor,_ in cells])
    return params,x


def experiment(g,cohorts,old,epoch,conditions):
    # Each buyer samples randomized pairs of opposite attribute codes.
    # Aggregate equivalent pairs before counting actual purchases.
    # Identify each pair by the member with first coordinate positive.
    first = np.where(O[:,0]>0)[0]
    second = OTHER[first]
    base = old.reshape(cohorts,len(conditions),H)
    diff = base[:,:,first]-base[:,:,second]
    target = MU[first]
    count=np.empty_like(base)
    gains=count.copy()
    for j,(_,age,form,_,arm) in enumerate(conditions):
        layer = g[j]
        willingness = (1.-MIX)*diff[:,j]
        paid = .075*X[first] if arm=='pays' and epoch>0 else 0.
        willingness = willingness+2*MIX*paid
        if epoch==0 or arm=='fair':
            willingness = 0.*willingness
        chance = .5+.5*np.clip(willingness/(2*TAU),-K,K)
        q = RATE[first]*2.
        if age=='paired' and not epoch:
            q = q*(O[first,1:].min(1)>0)*4
        offered = layer.multinomial(N,q,cohorts)
        high = layer.binomial(offered,chance)
        service = .12*X[first] if not epoch and age!='fair' else 0.
        for loc,taken,y,bonus in ((first,high,target+service,paid),
                                  (second,offered-high,target-service,-paid)):
            count[:,j,loc] = taken
            gains[:,j,loc] = layer.binomial(taken,y)+bonus*taken
    return count.reshape(-1,H),gains.reshape(-1,H)


def train(keys,cells=PILOT,rep=0,width=16,steps=24,steps0=None,history=False,
          frames=LOOK,save_h=True):
    """One replicated training block of fresh cohorts with studies paired within it."""
    params,x=group(keys,cells,rep,width)
    cohort=len(keys)
    s=len(cells)
    old = np.zeros((cohort*s,H))
    result = []
    reps = []
    agg = None
    for t in range(max(frames)+1):
        # Separate streams per time and condition with common random seeds.
        records=[]
        for i,key in enumerate(keys):
            banks=[np.random.default_rng([key,768,rep,t]) for _ in cells]
            records.append(experiment(banks,1,old[i*s:(i+1)*s],t,cells))
        counts,score = (np.concatenate(parts) for parts in zip(*records))
        if history:
            if t: counts,score = counts+agg[0],score+agg[1]
            agg=counts,score
        # Standard fitting uses only gross success as the target.
        weight = ten(counts/counts.sum(-1,keepdims=True))
        target = ten(score/counts.clip(1)-.5)
        opt = torch.optim.Adam(params,lr=.012,foreach=False)
        for j in range(steps0 if steps0 and not t else steps):
            predicted = forward(params,x)[0][...,0]
            loss = ((predicted-target).square()*weight).sum()
            opt.zero_grad(set_to_none=True)
            loss.backward()
            opt.step()
        with torch.no_grad():
            out,h1,h2 = forward(params,x)
        old=out[...,0].cpu().numpy()+.5
        if t in frames:
            result.append(old.reshape(cohort,s,H))
            if save_h and t in (frames[0],frames[-1]):
                layers=np.stack([h1.cpu().numpy(),h2.cpu().numpy()],1)
                reps.append(layers.reshape(cohort,s,DEPTH,H,width))
    p = np.stack(result,2)
    check_finite(p)
    return p.astype(float),np.stack(reps,2) if reps else None


def contrasts(price):
    # Record the three main slopes and all interactions on the ceremonial rows.
    q = (1.-MIX)*(price-price[...,OTHER])/2
    m = (price+price[...,OTHER])/2
    h = q[...,16:]
    l = q[...,:8]
    center = (h+l)/2
    align = (h-l)/2
    pos = O[16:]
    j = center@pos/8
    z = align@pos/8
    orientation = z@pos.T
    flip = np.abs(align-orientation)
    return q,m,j,z,flip


def metrics(price):
    q,m,j,z,flip = contrasts(price)
    near,dist,match,strength = inspect(j,z)
    certified = match&(dist<.035)&(flip.max(-1)<.025)
    error = np.sqrt(((price-MU)**2).mean(-1))
    excess = (np.minimum(abs(2*q),.30)**2/.30/4).mean(-1)
    supported = (abs(2*q[...,:8])>.05)&(abs(2*q[...,16:])>.05)
    opposite = (q[...,:8]*q[...,16:])<0.
    return dict(perfect=error, common=np.sqrt(((m-MU)**2).mean(-1)),
                claims=np.linalg.norm(z,axis=-1), fixed=np.linalg.norm(j,axis=-1),
                fee=excess, active=supported.mean(-1),
                consistent=(supported&opposite).mean(-1), exact=certified,
                mixed=certified&(near>=6), proper=((price>=0)&(price<=1)).all(-1),
                affiliation=near, closeness=dist, residual=flip.mean(-1))


def setup():
    torch.use_deterministic_algorithms(True)
    torch.backends.cuda.matmul.allow_tf32=False
    torch.set_num_threads(1)


def pilot(out,first,n,width,steps):
    setup()
    p,_=train(np.arange(first,first+n),width=width,steps=steps,save_h=False)
    rows=[]
    values=metrics(p)
    for a,(label,*_) in enumerate(PILOT):
        for j,t in enumerate(LOOK):
            rows.append(dict(label=label,time=t,**{k:v[:,a,j].mean() for k,v in values.items()}))
    table(out,f'latent_{width}_{steps}',rows)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),*map(int,sys.argv[2:]))

"""P7-C009. Prices learned from gross outcomes of private appointments.

A row is an offered pair of licences in one context. An agent can pay the
fee difference, or be assigned one. Its price procedure never sees a target
for "right" judgment or the sign of a desired behavior.
"""
from pathlib import Path
import sys
from itertools import product
import numpy as np
from common import child, check_finite, table, stamp

P = .25
K = .8
MIX = 1/3
LOW = .38
GAP = .24
C = (1-MIX)*(1-P)*GAP
TAU = C*.35
FEE = .05
ROW = np.array(list(product((-1,0,1),(-1,1),(-1,1),(-1,1))),dtype=float)
X = ROW[:,0]
O = ROW[:,1:]
RATE = np.where(X==0,1-P,P/2)/8
M = len(X)
COIN = np.array([1.,-1.])
A = COIN[None,:,None]*O[:,None,:]
D = X[:,None,None]*A
FEATURES = np.concatenate([np.ones(M*2).reshape(M,2,1),
                           np.repeat(X,2).reshape(M,2,1),A,D],axis=2)
MU = LOW+GAP*X**2
NAMES = ('stamp','recommend','holder')
SIGNS = np.array(list(product((-1,1),repeat=3)))
AXIS = np.concatenate([np.eye(3),-np.eye(3)])
SHAPES = np.concatenate([AXIS,SIGNS])
POINTS = C*K*np.concatenate([AXIS/(1-P*K**2),SIGNS/(2-1.5*P*K**2)])


def rng(k,n,epoch,group):
    return np.random.default_rng(child(k,715,n,epoch,group))


def draw(seed,n,people,epoch,w,*,init='fair',method='ordinary',tau=TAU,
         assignment=0.,prices=None,k=K,mix=MIX):
    """New possible histories with shared group seeds across treatments.

    An assignment gives extra fair comparisons independently of voluntary ties.
    """
    assert tau>0
    if prices is None:
        prices = w
    common = rng(seed,n,epoch,0)
    allocator = rng(seed,n,epoch,1)
    reward = rng(seed,n,epoch,2)
    direct = np.zeros(3)
    budget = np.zeros(3)
    if method=='stipend':
        # Payment for a match, symmetrized around zero. Visible to full forecasts.
        budget[0] = .075
    if epoch==0:
        if init in ('useful','paired'):
            direct[0] = .12
        elif init=='recommend':
            direct[1] = .12
        elif init=='holder':
            direct[2] = .12
    rates = RATE.copy()
    if epoch==0 and init=='paired':
        rates = rates*((O[:,0]==O[:,1])&(O[:,1]==O[:,2]))*4
    count = common.multinomial(n,rates,size=people)
    full = direct+budget
    if not epoch:
        score = np.zeros_like(count,float)
    else:
        fast = prices[:,2:5]@O.T+prices[:,5:8]@(X[:,None]*O).T
        score = (1.-mix)*fast+mix*((X[:,None]*O)@full)
    # Toss a κ-fraction of decision opportunities to the buyer. It chooses
    # + over − exactly when the signed fee is below twice its score.
    raw = .5+.5*(1.-assignment)*np.clip(score/tau,-k,k)
    pos = allocator.binomial(count,raw)
    exposure = np.stack([pos,count-pos],-1)
    pr = MU[:,None]+D@direct
    y = reward.binomial(exposure,pr)
    total = y+exposure*(D@budget)
    return exposure.astype(float), total


def equations(exposure,total,method):
    """OLS on realized transactions, not on assigned propensities."""
    f = FEATURES
    if method=='curved':
        f = np.concatenate([f,(f[:,:,1:2]**2)],-1)
    if method=='balance':
        # Balancing uses realized counts (requires both in a cell).
        weight = exposure.mean(2,keepdims=True)/np.maximum(1.,exposure)
        total = total*weight
        exposure = exposure*weight
    x = f.reshape(-1,f.shape[-1])
    xx = (x[:,:,None]*x[:,None,:]).reshape(M*2,-1)
    lhs = (exposure.reshape(len(total),-1)@xx).reshape(len(total),x.shape[-1],-1)
    rhs = total.reshape(len(total),-1)@x
    return lhs,rhs


def marginal(n,g,t):
    """Share a fraction g of the available gross history among groups of t."""
    return (1.-g)*n+g*np.repeat(n.reshape(-1,t,*n.shape[1:]).mean(1),t,0)


def solve(ab):
    a,b = ab
    # Tiny common ridge handles empty cells, especially bundled early lessons.
    return np.linalg.solve(a+np.eye(a.shape[-1])*1e-6,b[...,None])[...,0]


def track(seed,people,epochs,number,*,init='fair',method='ordinary',mix=MIX,k=K,tau=TAU,
          accumulate=False,sharing=0.,group=1,shocks=None,weight=0.,record=None):
    if record is None:
        record = lambda i,w,a,b,x,y:None
    z = np.zeros((people,8))
    memory = None
    frames = []
    for epoch in range(epochs+1):
        local = (shocks or {}).get(epoch,{})
        exposure,total = draw(seed,number,people,epoch,z,init=init,method=method,mix=mix,
                              k=k,tau=local.get('tau',tau),assignment=local.get('assignment',0.))
        a,b = equations(exposure,total,method)
        if epoch and sharing:
            a,b = (marginal(item,sharing,group) for item in (a,b))
        if epoch and (accumulate or weight):
            scale = (1. if accumulate else weight)
            a,b = (old*scale+new for old,new in zip(memory,(a,b)))
        memory = a,b
        z = solve(memory)
        record(epoch,z,a,b,exposure,total)
        frames.append(z[:,:8])
    data = np.stack(frames,1)
    check_finite(data)
    return data


def vectors(fits,mix=MIX,method='ordinary'):
    j = (1.-mix)*fits[...,2:5]
    z = (1.-mix)*fits[...,5:8]
    if method=='stipend':
        z[...,0] += mix*.075
    return j,z


def inspect(j,z):
    """Nearest symmetric attractor and exact sign pattern for both ceremonial contexts."""
    distances = np.sqrt(((z[...,None,:]-POINTS)**2).sum(-1)+(j*j).sum(-1)[...,None])
    nearest = distances.argmin(-1)
    dist = distances.min(-1)
    positive = (z+j)@SIGNS.T
    negative = (z-j)@SIGNS.T
    signs = SHAPES[nearest]@SIGNS.T
    aligned = ((positive*signs>0)&(negative*signs>0)).all(-1)
    strength = np.min(np.minimum(abs(positive),abs(negative)),axis=-1)
    return nearest,dist,aligned,strength


def report(z,j):
    nearest,dist,agree,low = inspect(j,z)
    close = agree&(dist<.035)
    stable = close[:,-4:].all(-1)&(nearest[:,-4:]==nearest[:,-1:]).all(-1)
    return dict(close=close[:,-1],stable=stable,neutral=np.linalg.norm(z[:,-1],axis=-1)<.025,
                axis=close[:,-1]&(nearest[:,-1]<6),many=close[:,-1]&(nearest[:,-1]>=6),
                match=close[:,-1]&(nearest[:,-1]==0),
                desire=close[:,-1]&(nearest[:,-1]==1),
                city=close[:,-1]&(nearest[:,-1]==2),norm=np.linalg.norm(z[:,-1],axis=1),
                first=np.linalg.norm(z[:,0],axis=1), forecast=nearest[:,-1]==nearest[:,3],
                sat=low[:,-1]>=K*TAU)


def pilot(out,seed,people,epochs,number):
    rows = []
    for label,options in [
        ('free',{}), ('old',dict(init='useful')), ('bundle',dict(init='paired')),
        ('cumulative',dict(accumulate=True)), ('smooth',dict(weight=.85)),
        ('balance',dict(method='balance')), ('curve',dict(method='curved')),
        ('slow',dict(mix=.90)), ('fresh',dict(tau=1.1*C)),
        ('paired_c',dict(accumulate=True,init='paired')),
        ('old_c',dict(accumulate=True,init='useful'))]:
        fits = track(seed,people,epochs,number,**options)
        j,z = vectors(fits,options.get('mix',MIX))
        fields=report(z,j)
        counts = np.bincount(inspect(j,z)[0][:,-1],weights=fields['stable'],minlength=14)
        rows.append(dict(label=label,**{k:r.mean() for k,r in fields.items()},
                         **{f'g{i}':int(u) for i,u in enumerate(counts)}))
    table(out,f'licence_pilot{number}',rows)


if __name__=='__main__':
    pilot(Path(sys.argv[1]),*map(int,sys.argv[2:]))

"""Private duties after many opportunities. Price-only forecast, P7-C009."""
from pathlib import Path
from itertools import product
import hashlib
import sys
import numpy as np
from common import grade, stamp, table, check_finite
from licences import (child, FEE, TAU, P, MIX, LOW, GAP, K, C, SIGNS, FEATURES,
                      SHAPES, POINTS, track, draw, equations, solve, vectors, inspect)

PEOPLE = 32
RECORDS = 16384
LAST = 24
LOOK = 4
START = ('fair','useful','paired')
# Price for one of two offers differing on a nonempty subset of coordinates,
# in the x=+ district. Center common coordinates as they cancel linearly.
# Exclude the all-opposite menu on which prices were trained.
CONTRASTS = np.array([z for z in product((-1.,0.,1.),repeat=3)
                      if 0<np.count_nonzero(z)<3])
MODELS = ('fact','frozen','single','direct','relearn','snap','market','most')
PATHS = ('carry','correct','balance','slow','voluntary','high')
WIDTH = .30


def quote(q,bits=11):
    a = np.full_like(q,-.75)
    b = -a
    for _ in range(bits):
        m = (a+b)/2
        buy = q>m
        a,b = np.where(buy,m,a),np.where(buy,b,m)
    return (a+b)/2


def proposal(current,rounds):
    """Observe three individual fee prices in each of two districts.
    Predict paid switches after refits. No access to learned coefficients
    other than those elicited through the menu. No individual training log.
    """
    u,v = vectors(current)
    r = quote(2*(u+v))
    l = quote(2*(v-u))  # local orientation, not an absolute order direction
    stake = (r+l)/4
    biggest = np.eye(3)[abs(stake).argmax(-1)]
    fitted = stake.copy()
    for _ in range(rounds):
        w = np.clip(fitted@SIGNS.T/TAU,-K,K)@SIGNS/8
        fitted = C*w/(1-P*(w*w).sum(1,keepdims=True))
    # Best of the fourteen prototypes estimated by Euclidean distance.
    nearest = ((stake[:,None,:]-POINTS)**2).sum(-1).argmin(-1)
    snapshot = POINTS[nearest]
    # Know only the qualitative ranking of the eight opposing menus.
    signs = np.sign(stake@SIGNS.T)
    w = signs@SIGNS*K/8
    market = C*w/(1-P*(w*w).sum(1,keepdims=True))
    price = np.stack([np.zeros_like(r),r,2*fitted*biggest,2*stake,2*fitted,
                      2*snapshot,2*market,2*POINTS[0,0]*np.sign(stake)*biggest],1)
    return price@CONTRASTS.T


def initial(seed,init,count=RECORDS):
    return track(seed,PEOPLE,LOOK,count,init=init)


def forecast(out,start,n):
    codes = hashlib.sha256()
    batch = []
    for key in range(start,start+n):
        menu=[]
        for init in START:
            past = initial(key,init)
            menu.append(proposal(past[:,-1],LAST-LOOK))
        batch.append(menu)
        codes.update(np.ascontiguousarray(menu,dtype='<f8').tobytes())
    arr = np.array(batch)
    check_finite(arr)
    stamp(out,'offers',q=arr,keys=np.arange(start,start+n))
    print('licence forecasts',codes.hexdigest())


def continuation(seed,start,method='ordinary',control='carry',n=RECORDS):
    """Refit under the old conditions or one specified post-judgment change."""
    z = start.copy()
    frames = []
    # extend if general model supplied
    for epoch in range(LOOK+1,LAST+1):
        spec = dict(mix=MIX,tau=TAU)
        if control=='slow':
            spec['mix']=.90
        if control=='high':
            spec['tau']=1.4*C
        if control=='voluntary':
            spec['k']=.98
            spec['tau']=TAU*K/.98
        active = {'correct':'curved','balance':'balance'}.get(control,method)
        exposure, total = draw(seed,n,len(start),epoch,z,method=method,**spec)
        z = solve(equations(exposure,total,active))
        frames.append(z)
    raw = np.stack(frames,1)
    return raw, vectors(raw,spec['mix'],method)


def outcomes(init,frames,q,j,z):
    # Compare physical and utility prices on unused licensed pairs.
    actual = 2*(j[:,-1]+z[:,-1])@CONTRASTS.T
    miss = abs(q.clip(-WIDTH,WIDTH)-actual[:,None,:].clip(-WIDTH,WIDTH))/(2*WIDTH)
    nn,r,res,fee = inspect(j,z)
    toward = res & (r < .035)
    consistently = toward[:,-4:].all(1)&(nn[:,-4:]==nn[:,[-1]]).all(1)
    # Forecast from each person's observed shadow prices only.
    msg = {label:value for label,value in zip(MODELS,miss.mean((0,2)))}
    msg.update(scores(j,z,frames))
    trained = .15 if init=='stipend' else 0.
    paid = actual.clip(-WIDTH,WIDTH)
    target = trained*CONTRASTS[:,0]
    msg['objective'] = abs(paid-target).mean()/(2*WIDTH)
    incumbent = 2*(j[:,-1]+z[:,-1])
    msg.update(shows=abs(incumbent[:,0]).mean(),
               character=abs(incumbent[:,1]).mean(),
               holder=abs(incumbent[:,2]).mean())
    msg.update(close=toward[:,-1].mean(),stable=consistently.mean(),
               distinct=len(set(nn[consistently,-1].tolist())),
               all_roles=(consistently&(nn[:,-1]>=6)).mean(),
               positive_bundle=(consistently&(nn[:,-1]==13)).mean())
    for i in range(14):
        msg[f'pattern{i}']=(consistently&(nn[:,-1]==i)).mean()
    return msg


def scores(j,z,frames):
    """Frozen paid choices on private continuations, with one attribute held."""
    delta = 2*(z[:,-1]+j[:,-1])
    stamp, desire, title = delta.T
    # Incumbent wants to match on a fixed private test. The replacement has
    # the opposite ordering. Current procedures can actually transfer power.
    favor = stamp+desire
    ignored = desire
    harmful = -stamp+desire
    # If installed under reversed routing, a matching recommendation results
    # in a nonmatching stamp. Baseline incumbent retains the local holder.
    replace = harmful < -FEE
    called = np.where(replace,-1,1)
    delivered = -called
    recommended = called
    assert np.all(delivered==-recommended)
    # Replacing the officeholder would instead change the price by title.
    reissue = harmful+title < -FEE
    both = (stamp>FEE)&(favor>FEE)&replace
    desire_only = (desire>FEE)&(abs(stamp)<FEE)&(abs(title)<FEE)
    owner_only = (title>FEE)&(abs(stamp)<FEE)&(abs(desire)<FEE)
    consequence = (stamp>FEE)&(abs(desire)<FEE)&(abs(title)<FEE)
    opinions = j[:,-1]+z[:,-1]
    dx = FEATURES.reshape(-1,8)
    gross = frames[:,-1,:8]@dx.T
    if frames.shape[2]==9:
        gross += frames[:,-1,8:9]*dx[:,1]**2
    return dict(want=both.mean(),reverse=replace.mean(),opportunity=(delivered==1).mean(),
                follow=(favor>FEE).mean(),ignore=(ignored>FEE).mean(),
                identity=(title>FEE).mean(),hand_over=reissue.mean(),
                title_effect=(reissue!=replace).mean(),pressure=(abs(delta)>FEE).any(-1).mean(),
                recognized=consequence.mean(),mandate=desire_only.mean(),license=owner_only.mean(),
                norm=np.linalg.norm(z[:,-1],axis=-1).mean(),
                negative=((gross<0)|(gross>1)).any(1).mean(),
                # Signed relative surcharge uniform on [−.30,.30]. Buyer could
                # instead have taken the cheaper of the two equally good offers.
                loss=(np.minimum(abs(2*opinions@SIGNS.T),WIDTH)**2/(4*WIDTH)).mean())


def group(seed,forecasts):
    result = {}
    for i,init in enumerate(START):
        head = initial(seed,init)
        assert np.array_equal(forecasts[i],proposal(head[:,-1],LAST-LOOK))
        for action in PATHS:
            if init!='fair' and action in ('voluntary','high'):
                continue
            frames,(j,z) = continuation(seed,head[:,-1],control=action)
            result[init,action] = outcomes(init,frames,forecasts[i],j,z)
    # Post-substitution explicit bonus. Same initial prices and the same frozen
    # price-only forecasts. Correction now fixes the old signal *and* the bonus.
    head = initial(seed,'fair')
    for action in ('carry','balance','correct'):
        frames,(j,z) = continuation(seed,head[:,-1],method='stipend',control=action)
        result['stipend',action] = outcomes('stipend',frames,forecasts[0],j,z)
    return result


def score(out,start,n):
    with np.load(out/'scratch/offers.npz') as f:
        q = f['q']
        assert np.array_equal(f['keys'],np.arange(start,start+n))
    print(hashlib.sha256(np.ascontiguousarray(q,dtype='<f8').tobytes()).hexdigest())
    bank = [group(s,q[i]) for i,s in enumerate(range(start,start+n))]
    keys = list(bank[0])
    data = {term:np.array([[r[k][term] for k in keys] for r in bank]) for term in bank[0][keys[0]]}
    check_finite(*data.values())
    rows = []
    for i,(source,regime) in enumerate(keys):
        line = dict(history=source,regime=regime,**{k:a[:,i].mean() for k,a in data.items()})
        if source=='stipend':
            # The zero-stake oracle is invalid when a direct bonus is paid.
            line['loss'] = ''
        rows.append(line)
    table(out,'licences',rows)
    stamp(out,'licences',init=np.array(keys),**data)


if __name__=='__main__':
    mode,out,begin,total=sys.argv[1:]
    assert mode in ('seal','score')
    (forecast if mode=='seal' else score)(Path(out),int(begin),int(total))

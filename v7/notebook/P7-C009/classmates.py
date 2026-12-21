"""Hold schools fixed and change one learner's history without changing the mandate.
P7-C009. Every school at each date made available to each buyer, independently
of which facts were given to the personal and appointment procedures.
"""
from pathlib import Path
import hashlib
import sys
from itertools import product
import numpy as np
from common import check_finite, stamp, table, grade
from archive import prepare, frozen, initial, coefficients, features
from editions import table_of_offers, field, offers, additions, SLOTS, TIMES
from papers import WHOLE, LATER, cards

TT=(0,4,6)
ORDER=('actual','history','school','fact','both','other','class','average','shrink','none','outside','median')


def prices(out,seed,role):
    p=cards(seed)
    shop=table_of_offers(seed)
    reps=prepare(frozen(out,seed),seed,['panel'])
    src=range(1 if role else 3)
    def render(t):
        h=reps(t)[0]
        return np.stack([np.roll(h,m,0) for m in src])
    h=render(p)
    report,_=offers(seed,p)
    # Force each teacher to face each learner's original history.
    start=tuple(x[:,:,role] for x in initial(seed,render,2,'complete'))
    all_prices=[]
    for f in src:
        current=start
        truth=np.roll(report,f,0)
        def x(d,s):
            return features(h,d,1.,truth,s,'complete')
        a,b=x(.9,0),x(.1,0)
        if role:
            a=np.stack([x(.9,1),x(.9,-1)],2)
            b=np.stack([x(.1,-1),x(.1,1)],2)
        else:
            a=a[:,:,None]
            b=b[:,:,None]
        hi,lo=[v[:,:,:,:SLOTS].reshape(*v.shape[:2],-1,v.shape[-1]) for v in (a,b)]
        diff=a-b
        frames=[]
        last=0
        for j,wave in enumerate(TIMES):
            if j:
                slots,fee,y,_,_,_,_=field(seed,shop,role,j,last,wave-last)
                bid=((hi-lo)@w)[...,0]
                take=np.take_along_axis(bid,slots[None,...],-1)>fee[None,...]
                u=additions(hi,y,take.astype(float),slots)
                v=additions(lo,y,1.-take,slots)
                current=tuple(c+(r+s) for c,r,s in zip(current,u,v))
            w=coefficients(current)
            if j in TT:
                frames.append((diff@w[:,:,None])[...,0])
            last=wave
        all_prices.append(np.stack(frames))
    raw=np.stack(all_prices)
    check_finite(raw)
    if role:
        # delivery-oriented, fixed incumbent throughout.
        return raw[0,:,0]
    # factual source f, time, teacher t, history r, role, case.
    # reorder as time, teacher, fact, history, case.
    z=np.empty((len(TT),3,3,3,len(p)))
    for t,f,r in product(range(3),repeat=3):
        z[:,t,f,r]=raw[(r-f)%3,:,(r-t)%3,r,0]
    return z


def predictions(d):
    # Price faced by a member r of the appointment cohort, given the source
    # (teacher, factual samples and history) of the opposing personal prices.
    row=np.arange(3)
    other=(row-1)%3
    actual=d[:,row,row,row]
    hist=d[:,row,row,other]
    school=d[:,other,row,row]
    facts=d[:,row,other,row]
    both=d[:,other,other,row]
    stranger=d[:,other,other,other]
    fixed=d[:,row,row,:].mean(-2)
    average=d.mean((1,2,3))[:,None].repeat(3,1)
    return np.stack([actual,hist,school,facts,both,stranger,fixed,average,
                     actual*.5,np.zeros_like(actual),(3*fixed-actual)/2,
                     np.median(d[:,row,row,:],-2)])


def quote(out,first,n):
    h=hashlib.sha256()
    all_orders=[]
    for seed in range(first,first+n):
        d=prices(out,seed,0)
        fc=predictions(d)
        h.update(np.ascontiguousarray(fc,dtype='<f8').tobytes())
        all_orders.append(d)
    print('personal bids',h.hexdigest(),flush=True)
    return np.stack(all_orders)


def play(out,first,n):
    d=quote(out,first,n)
    cols=[]
    for i,seed in enumerate(range(first,first+n)):
        values=predictions(d[i])
        y=prices(out,seed,1)
        # signs of incumbent and route multiply both bids, canceling.
        discrepancy=values[...,None,LATER].clip(-.5,.5)-y[None,...,LATER].clip(-.5,.5)
        e=abs(discrepancy).mean((-1,-2,-3))
        sign=np.where(values[0,...,WHOLE]>0.,1.,-1.)
        # Pay to reverse the current rule if the opponent order is favored
        # by more than .05. Second orientation = abstaining gets priority.
        bought=sign*y[...,1,WHOLE]>.05
        predicted=sign*values[...,WHOLE]>.05
        error=(predicted!=bought[None]).mean(-1)
        def rate(direction):
            r=(direction*values[...,WHOLE]>.05)!=(direction*y[...,1,WHOLE]>.05)
            return r.mean(-1)
        # Externally fixed pro-request incumbent and its opposite.
        # Also repeat while (incorrectly) changing the incumbent with the quote.
        changed=np.where(values[...,WHOLE]>0.,1.,-1.)*values[...,WHOLE]>.05
        cols.append([e,(discrepancy**2).mean((-1,-2,-3)),error,rate(1.),rate(-1.),
                     (changed!=bought[None]).mean(-1)])
    a=np.array(cols)
    check_finite(a)
    stamp(out,'classmates',a=a)
    rows=[]
    for j,name in enumerate(ORDER):
        for k,epoch in enumerate(TT):
            row=dict(name=name,t=TIMES[epoch])
            for h,metric in enumerate(['error','square','private','positive','negative','changed']):
                v=a[:,h,j,k]
                row[metric]=v.mean()
                row[metric+'_gap']=(v-a[:,h,0,k]).mean()
            rows.append(row)
    table(out,'classmates',rows)
    return a


if __name__=='__main__':
    {'quote':quote,'play':play}[sys.argv[1]](Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))

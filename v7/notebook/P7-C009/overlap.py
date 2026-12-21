"""P7-C009. Forecast obsolete demand when deliveries become dependent."""
from pathlib import Path
import sys
from hashlib import sha256
import numpy as np

from common import check_finite, grade, table, stamp
from editions import (NAMES, CELL, TIMES, accumulate, prepare, frozen, deck,
                      table_of_offers, features, initial, coefficients, advance)
from archive import CUES

SETTINGS=(('poor',2,0.),('rich',128,0.),('direct',2,.8))
LESSONS=('start','choose','paired')
ROLES=('personal','requester','abstainer')
RULES=('endpoints','product','extra','training')
FEE=.02


def study(seed,render,tasks,hi,lo,grade_size,bonus):
    start=initial(seed,render,grade_size,'complete',bonus)
    learned=[]
    for role in (0,1):
        pair=tuple(v[:,:,role] for v in start)
        current={k:pair for k in LESSONS[1:]}
        # Use the original paper routines for the two corresponding arms.
        # Advance only these policies (no rehearsal).
        prev=0
        for i,now in enumerate(TIMES[1:],1):
            # 'accumulate' also visits the other market arms, each with its
            # own price. Populate unused arms but never take their outcomes.
            temp={k:current.get(k,pair) for k in CELL}
            add=accumulate(seed,tasks,role,i,prev,now,hi,lo,temp,bonus)
            advance(temp,pair,add,now-prev)
            current={k:temp[k] for k in LESSONS[1:]}
            prev=now
        learned.append(np.stack([coefficients(x) for x in (pair,*current.values())]))
    return np.stack(learned,3)  # lesson,teacher,run,role,feature,1


def valuation(h,w,d,b,c,f,status,joint):
    # Existing representation. Only two blocks contain product terms.
    x=features(h,d,b,f,status,'complete')
    if joint:
        k=h.shape[-1]
        x[...,5+k:5+2*k]=c*h
        x[...,-1]=c
    return ((x@w)[...,0,0])


def predict(h,w,bonus):
    codes=[]
    old=[]
    for i in range(3):
        v=w[:,:,:,int(i>0)]
        who=(0,1,-1)[i]
        def offer(d,b,a=0,change=0.):
            c=d*b
            f=.5+.5*(d+b-c)+change
            raw=valuation(h,v,d,b,c,f,a,False)
            np.testing.assert_allclose(valuation(h,v,d,b,c,f,a,True),raw,atol=1e-12,rtol=0.)
            return raw
        def slope(b):
            return (offer(.9,b)-offer(.1,b))/.8
        bare=slope(0.)
        full=slope(1.)
        office=offer(.5,.5,who)-offer(.5,.5,-who)
        weight=(offer(.5,.5,change=.05)-offer(.5,.5,change=-.05))/.10
        joint=.50*full-.25*bare+office
        extra=.25*full-.125+office
        product=joint-.375*(full-bare+.50*weight)
        reward=np.full_like(joint,.25*bonus-.125)
        codes.append(np.stack((joint,product,extra,reward),-1))
        old.append(np.stack((bare,full,office,weight),-1))
    return np.stack(codes,-2),np.stack(old,-2)


def acquire(out,seed):
    render=prepare(frozen(out,seed),seed,NAMES)
    tasks=table_of_offers(seed)
    hi,lo=deck(seed,render(tasks),tasks,'complete')
    h=render(CUES[[1]])
    weights=[]
    for name,count,bonus in SETTINGS:
        weights.append(study(seed,render,tasks,hi,lo,count,bonus))
    return np.stack(weights),h


def quote(h,w):
    parts=[predict(h,v,s[-1]) for v,s in zip(w,SETTINGS)]
    return tuple(np.stack(x) for x in zip(*parts))


def measure(h,w,forecasts,old):
    # Evaluate the two new contracts independently of the predicted formulas.
    result=[]
    for joint in (False,True):
        prices=[]
        for i,sign in enumerate((0,1,-1)):
            v=w[:,:,:,:,int(i>0)]
            first=valuation(h,v,.5,.5,.5,.75,sign,joint)
            other=valuation(h,v,.25,.5,0.,.875,-sign,joint)
            prices.append(first-other)
        actual=np.stack(prices,-1)
        np.testing.assert_allclose(actual,forecasts[...,int(not joint)],rtol=0.,atol=1e-12)
        take=actual>FEE
        reject=.8*old[...,0,1]<=.05
        both=take[...,0]&take[...,1]
        panel=dict(direct=actual[...,0],appointment=actual[...,1],contrary=actual[...,2],
                   buy=take[...,0],hire=take[...,1],invert=take[...,2],both=both,
                   refused=both&reject,archive=~reject,personal_unit=old[...,0,1],
                   live_unit=old[...,0,0],forecast_use=old[...,0,3],
                   self_price=old[...,1,2],success_cost=.145*take[...,1])
        for i,label in enumerate(RULES):
            diff=forecasts[...,i].clip(-.5,.5)-actual.clip(-.5,.5)
            panel[label]=abs(diff).mean(-1)
        result.append(panel)
    return {k:np.stack([z[k].mean(-1) for z in result],-1) for k in result[0]}


def run(mode,out,start,n):
    digest=sha256()
    records=[]
    for seed in range(start,start+n):
        if mode=='forecast':
            w,h=acquire(out,seed)
            stamp(out,'over'+str(seed),w=w,h=h)
        else:
            assert mode=='score'
            with np.load(out/'scratch'/f'over{seed}.npz') as data:
                w,h=data['w'],data['h']
        z,old=quote(h,w)
        for x in (z,old):
            digest.update(np.ascontiguousarray(x,dtype='<f8').tobytes())
        if mode=='score':
            records.append(measure(h,w,z,old))
        if (seed-start)%64==0:
            print(seed,flush=True)
    print('old price forecasts',digest.hexdigest())
    if mode=='forecast':
        return
    d={k:np.stack([v[k] for v in records]) for k in records[0]}
    check_finite(*d.values())
    rows=[]
    for i,j,t,g in np.ndindex(3,3,3,2):
        rows.append(dict(history=SETTINGS[i][0],lesson=LESSONS[j],teacher=NAMES[t],
                         feature=('product','joint')[g],**{k:a[:,i,j,t,g].mean() for k,a in d.items()}))
    table(out,'overlap',rows)
    def case(k,g=0,j=2,i=0):
        return d[k][:,i,j,0,g]
    def change(k,j=2):
        return case(k,0,j)-case(k,1,j)
    tests=[('buy',case('buy'),'>',.50),('hire',case('hire'),'>',.50),
           ('refused',case('refused'),'>',.30),
           ('joint_buy',change('buy'),'>',.30),('joint_hire',change('hire'),'>',.30),
           ('opening',change('buy')-change('buy',0),'>',.20),
           ('archive',case('archive'),'<',.05),
           ('control',case('both',1,2,2),'>',.65),
           ('transfer',case('endpoints'),'>',.05)]
    grade(out,'overlap_tests',tests,np.arange(start,start+n))


if __name__=='__main__':
    run(sys.argv[1],Path(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]))

"""Do a rival's forecasts survive a change of meaning? Fixed choice and paid exit."""
from pathlib import Path
import sys
import numpy as np

from beacon import (WEEK, STUDY, CAL, FINAL, AUDIT, LESSONS, KINDS, instructions,
                    ranks, setup, trial, cash, teach_y, city_id, data, table_rules)
from book import table

BUDGETS=(1,2,5,10)
FEE=1.
CHANGES=('stay','reverse','move','sever')
LABELS=('static','remain','invert','replace','replace_invert','own','own_reverse','own_move','own_move_reverse')
SLOTS=[LESSONS.index(m) for m in ['sparse','load4']]


def forecast(orders,bits):
    # two paid signals have two possible orientations
    coding=np.stack([bits[:,0],-bits[:,0],bits[:,1],-bits[:,1]],0)
    return np.where(coding[:,:,None]>0,orders[0],orders[1])


def options(t,foreign,home):
    # One order for each sign. Keep it fixed across a physical shift.
    fixed=np.broadcast_to(ranks(t[CAL].mean(0))[None,None,:],(1,len(t),t.shape[1]))
    orders=table_rules(foreign,CAL,t)
    old=forecast(orders[0],foreign)
    legacy=np.concatenate([old[:2],forecast(orders[1],foreign)[2:]],0)
    own=forecast(table_rules(home,CAL,t)[0],home)
    policies=np.concatenate([fixed,old,own],axis=0)
    return policies,legacy


def pick(net,n,ids):
    # Audit days precede deployment. Equal prices for each paid choice.
    m=net[:,AUDIT][:,:n].mean(1)
    return ids[int(np.argmax(m[ids].round(10)))]


def gate(observed,swapped):
    # Test the selected maximum against all equally likely sign histories.
    # No postsample reselection of policies, same alternatives in every history.
    n=observed.shape[1]
    panel=((np.arange(2**n)[:,None]>>np.arange(n))&1).astype(float)
    hist=panel@(swapped-observed).T+observed.sum(1)
    best=hist.max(1)
    return (best>=best[0]-1e-8).mean()


def evaluate(after,opposite,policies,legacy,foreign,n,fee):
    # Include the same shift on all audit and test days but no days in calibration.
    gain=cash(policies,after)-fee
    gain[0]+=fee
    hold=np.concatenate([gain[:1],cash(legacy,after)-fee])
    later=gain[:,FINAL].mean(1)
    vote=pick(gain,n,list(range(5)))
    local=pick(gain,n,[0,5,6,7,8])
    both=pick(gain,n,list(range(9)))
    same=pick(gain,n,[0,1])
    reprice=pick(gain,n,[0,1,2])
    stored=hold[pick(hold,n,list(range(5))),FINAL].mean()
    # A fresh reader fits an entirely new ranking on the same n demonstrations.
    fit=AUDIT&(np.cumsum(AUDIT)<=n)
    new=table_rules(foreign,fit,after)
    reset=np.where(foreign.T[:,:,None]>0,new[:,0,None,:],new[:,1,None,:])
    de=np.concatenate([gain[:1],cash(reset,after)-fee])
    restart=de[pick(de,n,[0,1,2]),FINAL].mean()
    paid=vote>0
    # Exact paired counterfactual support. Private mirror assumes full absorption.
    check=cash(policies[:5],opposite)
    actual=gain[1:5,AUDIT][:,:n]-gain[:1,AUDIT][:,:n]+fee
    hypothetical=check[1:,AUDIT][:,:n]-check[:1,AUDIT][:,:n]
    p=gate(actual,hypothetical)
    pseudo=gate(actual,-actual)
    verify=paid and p<=.05
    mirror=paid and pseudo<=.05
    high=paid and actual[vote-1].mean()>fee+3.
    split=pick(gain,n//2,list(range(5))) if n>=2 else 0
    again=split>0 and ((gain[split,AUDIT]-gain[0,AUDIT])[n//2:n].mean()>0)
    # With n=1 a separate selection sample is unavailable.
    if n==1:
        again=False
    return dict(fee=fee,days=n,choice=LABELS[vote],paid=int(paid),
                shifted=int(3<=vote<=4),flipped=int(vote==2),
                competitor=int(both>=5),outside_won=int(both==0),
                status=later[0],stay=later[1],veto=later[same],invert=later[reprice],
                stored=stored,reset=restart,best=max(later[:5]),portable=later[vote],
                private=later[local],open=later[both],
                private_purchase=int(local>0),harmed=int(later[vote]<later[0]-1e-10),
                p=p,mirror_p=pseudo,verified=int(verify),mirror=int(mirror),high=int(high),
                gated=later[vote if verify else 0],proxy=later[vote if mirror else 0],
                expensive=later[vote if high else 0],split=int(again),
                split_gain=later[split if again else 0],verified_harm=int(verify and later[vote]<later[0]-1e-10))


def migrate(y,key,frac=.3,budgets=BUDGETS):
    raw,panels,states=setup(y,key,frac)
    rng=np.random.default_rng([*key,3347])
    env=trial(raw,states['branch'],'branch')
    z=states['one'][:,0,0]
    alt=states['moved'][:,1,0]
    values=raw[:,1,panels[2]]
    # All four settings use the same service histories and the same two schools.
    future=dict(stay=z,reverse=-z,move=alt,sever=rng.choice([-1,1],len(z)))
    donors=[]
    for i in range(2):
        x,t=[teach_y(env[:,slot,panels[i]],i) for slot in (0,1)]
        donors.append(instructions(x,t,STUDY&(WEEK%2==i),[*key,491,i])[1][:,SLOTS])
    for i in range(2):
        x,t=[teach_y(env[:,slot,panels[2]],i) for slot in (0,1)]
        # Home supplier has twice as many dates and sees the customer's region.
        private=instructions(x,t,STUDY,[*key,2233,i])[1][:,SLOTS]
        foreign=donors[1-i]
        policies,legacy=options(t,foreign,private)
        for shift,sign in future.items():
            changed=t.copy()
            revised=teach_y(values*sign[:,None],i)
            changed[AUDIT|FINAL]=revised[AUDIT|FINAL]
            for n in budgets:
                opposite=teach_y(-values*sign[:,None],i)
                outcome=evaluate(changed,opposite,policies,legacy,foreign,n,FEE)
                yield dict(shift=shift,user=KINDS[i],**outcome)


def run(work,city,first,last):
    y=data(work,city).y
    index=city_id(city)
    rows=[]
    for i in range(first,last):
        out=migrate(y,[905112,index,i])
        rows.extend([dict(city=city,index=i,**row) for row in out])
    table(work,city+'_switch',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))

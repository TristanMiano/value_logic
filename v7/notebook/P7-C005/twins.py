"""Two separable reasons to preserve one lesson, both legible in old judgments."""
from pathlib import Path
import sys
import numpy as np

from beacon import (WEEK, STUDY, CAL, FINAL, AUDIT, LESSONS, KINDS, instructions,
                    ranks, setup, trial, cash, teach_y, city_id, data, table_rules)
from switch import gate, FEE
from book import table

PHASES=('both','direction','place','neither')


def twins(physical,direction,place):
    # Either of two addressed copies can serve the same demand.
    env=physical*direction[:,None]
    a=np.where((place>0)[:,None],env,0)
    b=np.where((place<0)[:,None],env,0)
    return np.concatenate([a,b],-1)


def swap(x):
    return np.roll(x,x.shape[-1]//2,axis=-1)


def project(own,other):
    # Four histories. Reconstruct solely from the judgment tables.
    address=(own+swap(own))*.5
    value=(own-other)*.5
    both=(value+swap(value))*.5
    return [own,address,value,both]


def archive(t,o,bit):
    inputs=project(t,o)
    orders=[]
    for x in inputs[:3]:
        response=table_rules(bit[:,None],CAL,x)[0]
        orders.append(np.where((bit>0)[:,None],response[0],response[1]))
    # Fair independent randomization of the two relations makes the signal
    # uninformative about either shift under exogenous sign flips.
    # Keep the fixed empirical ranking as a fourth (free) rule for this case.
    static=np.broadcast_to(ranks(t[CAL].mean(0)),t.shape)
    marginal=np.broadcast_to(ranks(inputs[3][CAL].mean(0)),t.shape)
    return np.stack([static,*orders,marginal])


def test(t,o,r,n,anti):
    val=cash(r,t)
    val[1:4]-=FEE
    seen=np.arange(n)
    def evaluated(x):
        return cash(r,x)[:,AUDIT][:,seen]
    def gains(x):
        a=evaluated(x)
        return a[1:4]-a[:1]
    direct=gains(t)
    # A competing test asks what the paired history itself says. Compare
    # following to reversing a given bit in a single projected readout.
    c1=gate(direct,gains(-o))
    c2=gate(direct,gains(swap(t)))
    def evidence(x):
        return cash(r[2:4]-anti,x)[:,AUDIT][:,seen]
    d=gate(evidence(t)[:1],evidence(-o)[:1])
    h=gate(evidence(t)[1:],evidence(swap(t))[1:])
    audit=val[:,AUDIT][:,:n].mean(1)
    final=val[:,FINAL].mean(1)
    def choice(menu):
        return menu[np.argmax(audit[menu].round(10))]
    ordinary=choice([0,1])
    projected=choice([0,1,2,3,4])
    private=choice([0,1,2])
    # When the directional test is inconclusive retain only the outside options.
    # A separate authorization asks whether at least one link remains.
    outside=choice([0,4])
    approved=projected if c1<=.05 else outside
    gated=projected if min(c1,c2)<=.025 else outside
    tested=projected if min(d,h)<=.025 else outside
    pinned=choice([0,4]+([1] if max(d,h)<=.025 else [])+([2] if d<=.025 else [])+([3] if h<=.025 else []))
    paid=lambda j:int(j in (1,2,3))
    return dict(days=n,raw=int(ordinary>0),selected=projected,paid=paid(projected),
                directional=paid(approved),either=paid(gated),sign_p=c1,location_p=c2,
                status=final[0],frozen=final[1],veto=final[ordinary],adapt=final[projected],
                simple=final[private],projection_d=final[2],projection_l=final[3],average=final[4],
                sign_only=final[approved],gated=final[gated],best=max(final),
                d=d,h=h,dir_detect=int(d<=.025),place_detect=int(h<=.025),
                repaired=paid(tested),repair_gain=final[tested],
                retain_proven=paid(pinned),proven_gain=final[pinned])


def experiment(y,key):
    raw,panels,states=setup(y,key)
    rng=np.random.default_rng([*key,4854])
    env=trial(raw,states['branch'],'branch')
    z=states['one'][:,0,0]
    f,g=rng.choice([-1,1],size=(2,len(z)))
    physical=raw[:,1,panels[2]]
    early=twins(physical,z,z)
    for user in (0,1):
        j=1-user
        x,t=[teach_y(env[:,slot,panels[j]],j) for slot in (0,1)]
        signal=instructions(x,t,STUDY&(WEEK%2==j),[*key,491,j])[1][:,LESSONS.index('sparse')]
        records=archive(teach_y(early,user),teach_y(early,j),signal)
        alternative=project(teach_y(early,user),teach_y(early,j))[1:3]
        anti=[]
        for x in alternative:
            menu=table_rules(signal[:,None],CAL,x)[0]
            anti.append(np.where((signal<0)[:,None],menu[0],menu[1]))
        anti=np.stack(anti)
        for phase,(direction,place) in zip(PHASES,((z,z),(z,g),(f,z),(f,g))):
            after=twins(physical,direction,place)
            t=teach_y(after,user)
            other=teach_y(after,j)
            assert (teach_y(-after,user)==-other).all()
            for n in (2,5,10):
                result=test(t,other,records,n,anti)
                yield dict(shift=phase,user=KINDS[user],**result)


def run(work,city,first,last):
    y=data(work,city).y
    idx=city_id(city)
    rows=[]
    for i in range(first,last):
        rows.extend([dict(city=city,index=i,**row) for row in experiment(y,[905112,idx,i])])
    table(work,city+'_twins',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]),sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))

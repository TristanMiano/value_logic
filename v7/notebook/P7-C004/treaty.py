"""Voluntary funding and binding across two applications of learned evidence."""
import sys
from pathlib import Path
import numpy as np
from archives import KINDS,OFFERS,USES,COST

SCALES = np.array([.25,1.,2.,4.,8.])
HIST = (8,32,128)
MARKETS = ('all','sealed','wide','onlybook','included','balanced')
POLICY = ('vote','link','same','split','sponsor','efficient','pledge','flexlink')
# Total fee on both people per site for mutual precommitment
DUE = .02
ALT = len(COST)
PACK = np.indices((ALT,ALT)).reshape(2,-1)
RECEIPT = ('adoption','joint','price','clause','nettop','netbottom','total',
           'improve','together','predicted','walk','loss','fail','actual',
           'declines','agent1','agent2','rides','harm','direct','squared','full')
METRICS = RECEIPT+tuple('m_'+h for h in OFFERS)


def tariffs(market):
    base = COST.copy()
    if market=='sealed': # same individuals, same services, only one total
        base[7:] = 1.e3
    if market=='wide': # the three-option trial is legal
        base[8] = 1.e3
    if market=='onlybook':
        base[1:8] = 1.e3
    if market=='balanced': # both receive strictly positive weight
        base[[5,7,8]] = 1.e3
    if market=='included':
        base[1] = 0.
    return SCALES[:,None]*base


def negotiate(g,p,rule,first=0,reserve=0.):
    # shape = (replication, price, alternative, 2)
    assert g.shape[-1]==2 and p.shape[-1]==g.shape[-2]
    pay = np.broadcast_to(p,g.shape[:-1])
    cost = np.repeat(pay[:,:,:,None]*.5,2,axis=-1)
    margin = g-cost-reserve
    admissible = margin.min(-1)>1.e-10
    outside = np.zeros(g.shape[:2],int)
    wait = np.zeros_like(outside,bool)
    if rule in ('vote','link','same','pledge'):
        priority = np.where(admissible,np.prod(margin,axis=3),0.)
        pick = priority.argmax(2)
    elif rule in ('split','flexlink'):
        # Split the surplus equally when possible. Neither can be asked to
        # subsidize the other beyond covering the entire bill.
        r = np.clip(.5*(g[:,:,:,0]-g[:,:,:,1]+pay),0.,pay)
        cost[:,:,:,0],cost[:,:,:,1] = r,pay-r
        margin = g-cost
        priority = np.where(margin.min(-1)>1.e-10,np.prod(margin,axis=3),0.)
        pick = priority.argmax(2)
    elif rule=='sponsor':
        # Sequential voluntary public purchase. The first sponsor can pass,
        # anticipating which purchase the other would make. No veto.
        direct = (g[:,:,:,first]-pay)
        candidate = direct.argmax(2)
        later = (g[:,:,:,1-first]-pay).argmax(2)
        ix,jx = np.indices(candidate.shape)
        wait = direct[ix,jx,candidate]<=g[ix,jx,later,first]+1.e-10
        pick = np.where(wait,later,candidate)
        cost[:,:,:,first] = pay*(~wait[:,:,None])
        cost[:,:,:,1-first] = pay*wait[:,:,None]
    elif rule=='efficient':
        pick = (g.sum(-1)-pay).argmax(2)
    else:
        raise ValueError(rule)
    ix,jx = np.indices(pick.shape)
    paid = cost[ix,jx,pick]
    expected = g[ix,jx,pick]-paid
    np.testing.assert_allclose(paid.sum(-1),pay[ix,jx,pick])
    if rule not in ('sponsor','efficient','pledge'):
        assert expected.min()>=-1.e-8
    return pick,paid,expected,wait


def apply(pair,market,level,scene,first=0):
    # block, two complementary places, previous cases, decision, tool, payouts
    lift = pair[:,:,:,scene,:ALT,3:5]-pair[:,:,:,scene,:1,3:5]
    training = lift[:,:,:level].mean(2)
    trial = lift[:,:,128:].mean(2)
    copies = len(training)
    p = tariffs(market)
    x = np.broadcast_to(training[:,None],(copies,len(p),2,ALT,2))
    ix,jx = np.indices(x.shape[:2])
    tables = []
    old = None
    for rule in POLICY:
        if rule in ('vote','split','sponsor','efficient'):
            local = [negotiate(x[:,:,side],p,rule,first) for side in range(2)]
            choice,paid,estimate,wait = (np.stack(col,axis=2) for col in zip(*local))
            clause = np.zeros_like(ix,bool)
            rides = ((choice!=0)&wait).mean(2) if rule=='sponsor' else np.zeros_like(ix,float)
            if rule=='vote':
                old = choice,paid,estimate
        else:
            # Pledge compares the very same customers' expected post-veto
            # purchases against binding now to a different pair of plans.
            plans = PACK if rule!='same' else np.broadcast_to(np.arange(ALT),(2,ALT))
            fee = p[:,plans].mean(1)
            gross = .5*(x[:,:,0,plans[0]]+x[:,:,1,plans[1]])
            if rule=='pledge':
                fee = fee+DUE
                reserve = old[2].mean(2)[:,:,None,:]
            else:
                reserve = 0.
            which,bill,projection,_ = negotiate(gross,fee,rule,first,reserve)
            choice = plans.T[which]
            # Within the package allocate agreed contributions in equal
            # proportions across the two applications for bookkeeping.
            paid = np.repeat(bill[:,:,None],2,axis=2)
            # Evaluate how each site would have judged its local contribution.
            p0 = p[jx,choice[:,:,0]]
            p1 = p[jx,choice[:,:,1]]
            rates = np.stack([p0,p1],2)
            if rule=='pledge':
                rates += DUE
            fractions = (bill/np.maximum(bill.sum(-1,keepdims=True),1.e-16))
            paid = rates[:,:,:,None]*fractions[:,:,None]
            estimate = np.stack([x[ix,jx,s,choice[:,:,s]] for s in range(2)],2)-paid
            np.testing.assert_allclose(estimate.mean(2),projection,atol=1.e-8)
            clause = np.ones_like(ix,bool)
            if rule=='pledge':
                clause = (projection-reserve[:,:,0]).min(-1)>1.e-10
                for out,base in zip((choice,paid,estimate),old):
                    out[~clause] = base[~clause]
                assert np.min(estimate.mean(2)-reserve[:,:,0])>-1.e-8
            rides = np.zeros_like(ix,float)
        receipt = np.stack([trial[ix,s,choice[:,:,s]] for s in range(2)],2)-paid
        pred = estimate.mean(2)
        net = receipt.mean(2)
        funds = paid.sum(-1).mean(2)
        veto = (estimate.min((2,3)) < -1.e-9)
        rates = np.stack([(choice!=0).mean(2),(choice!=0).all(2),funds,clause,
                          net[:,:,0],net[:,:,1],net.sum(-1),(net.sum(-1)>1.e-8),
                          (net.min(-1)>1.e-8),pred.sum(-1),veto,
                          (net.min(-1)<-1.e-8),(net.sum(-1)<-1.e-8),
                          (receipt.min((2,3))< -1.e-8),
                          ((choice==0).all(2)),paid[:,:,:,0].mean(2),paid[:,:,:,1].mean(2),
                          rides,(pred.min(-1)<-1.e-8),(choice==8).mean(2),
                          (choice==1).mean(2),np.isin(choice,(4,5)).mean(2)],-1)
        # 'direct' is the permission to retain item identities. 'squared'
        # uses pooled squared bills. 'full' is a large shift in shares.
        outcome = np.concatenate((rates,np.eye(ALT)[choice].mean(2)),axis=-1)
        assert len(METRICS)==outcome.shape[-1]
        tables.append(outcome)
    return np.stack(tables,2)


def read(work,keys):
    return np.stack([np.load(work/'archives'/f'a{k}.npz')['pay'] for k in keys]).astype(float)


def experiment(raw,kind='opposite',market='all',level=128,scene='six'):
    y = raw[:,KINDS.index(kind)]
    return apply(y,market,level,USES.index(scene))


if __name__=='__main__':
    pilot = read(Path(sys.argv[1]),range(1,17))
    for key in MARKETS:
        print(key)
        y = experiment(pilot,market=key)
        for item in ('total','adoption','clause','walk','loss','direct'):
            print(item,y[:,:,:,METRICS.index(item)].mean(0).round(3))


def skill(work,keys,kind='opposite',market='sealed',level=128,options='free'):
    base = []
    for k in keys:
        with np.load(work/'archives'/f'a{k}.npz') as f:
            # two places x cases x recalibrations x menu x role
            d = f['menus'][KINDS.index(kind)].astype(float)
            if options=='free':
                d = d[:,:,[8,9]]
            elif options=='asymmetric':
                # Keep alternatives in the base service only.
                d[:,:,0:9,1:,:] = d[:,:,9:10,1:,:]
                d[:,:,10:,1:,:] = d[:,:,9:10,1:,:]
            m = d[:,:level].mean(1).argmax(1)
            earned = np.take_along_axis(d,m[:,None,None,:,:],2).squeeze(2)
            # apply uses only the two customer columns
            box = np.zeros((*earned.shape[:2],1,earned.shape[2],5))
            box[:,:,0,:,3:5] = earned
            base.append(box)
    return apply(np.stack(base),market,level,0)

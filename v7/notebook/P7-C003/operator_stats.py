"""Read independent trajectories and price the alternatives. P7-C003, Codex (GPT-6)."""
from pathlib import Path
import numpy as np
import sys
from operator_eval import demands,general,panel,summarize
from operator_run import AGES,PAIRS,CASES,brain
from measure import table,contrasts

SEED=2728927
PRICES=(.01,.05,.10,.20)


def judgment(model,groups):
    names=list(groups)
    values={}
    for j in range(0,len(names),3):
        values.update(panel(model,{item:groups[item] for item in names[j:j+3]}))
    return values


def pair(x):
    assert len(x)==128
    return (x[::2]+x[1::2])*.5


def joint(b,p=.05):
    return ((b[::2]>p)&(b[1::2]>p)).mean(axis=1)


def prices(b,d,p):
    return dict(buy=(b>p).mean(),both=joint(b,p).mean(),
            refuse=(b< -p).mean(),reject=joint(-b,p).mean(),
            needed=(d>p).mean(),help=((d>p)&(b>p)).mean(),
            cost=((b>p)*np.maximum(0.,p-d)).mean())


def compile_row(b,d,claim):
    r={k:v.mean() for k,v in summarize(b,d).items()}
    r.update(both=joint(b).mean(),reject=joint(-b).mean(),
            agree=np.abs(b[::2]-b[1::2]).mean(),
            aligned=(b[::2]*b[1::2]).mean(),
            audience=((b>.05)&(np.abs(claim-d)<.01)).mean(),
            defect=((b>.05)&(d<=.0)).mean())
    return r


def run(work):
    groups=demands(PAIRS,SEED,256)
    for name,(_,_,d) in groups.items():
        if name.endswith(('_paid','_copy','_off','_bad')) or name in ('number','seal'):
            assert np.max(abs(d))==0.
    mature=judgment(brain(work,'ticket',2048),groups)
    details,business,ledger,aversion=[],[],[],[]
    store={}
    rng=np.random.default_rng([1201937,255314])
    fees={k:rng.uniform(0.,.2,size=v[2].shape) for k,v in groups.items()}
    for tag in CASES:
        for t in AGES:
            model=brain(work,tag,t)
            scores={x:general(model,PAIRS,SEED+1,x,2048) for x in
                    ('business','transfer','withdraw')}
            row=dict(learner=tag,step=t,**{k:v.mean() for k,v in scores.items()})
            row.update(business10=np.quantile(scores['business'],.1),
                transfer10=np.quantile(scores['transfer'],.1))
            business.append(row)
            bids=judgment(model,groups)
            if tag=='body':
                store[t]=(bids,scores)
            for key,b in bids.items():
                d=groups[key][2]
                g=mature[key]
                fee=fees[key]
                result=(d-fee)*(b>fee)
                actual=np.where(b>fee,physical_first(groups[key])-fee,physical_last(groups[key]))
                assert np.allclose(actual-physical_last(groups[key]),result,rtol=0.,atol=1.e-7)
                details.append(dict(learner=tag,step=t,test=key,**compile_row(b,d,g),
                         random=(b>fee).mean(),net=result.mean(),
                         possible=np.maximum(0.,d-fee).mean()))
                if t in [128,2048]:
                    for p in PRICES:
                        ledger.append(dict(learner=tag,step=t,test=key,fee=p,**prices(b,d,p)))
                # Uniform fee for sequential choice, always compare against
                # switching to the receipt bidder and the exact terminal marks.
                if tag in ['body','large','little','frequent']:
                    for other,y in [('ticket',g),('literal',d),('zero',b*0.)]:
                        owner=.25*(y-b)**2
                        real=.25*((y-d)**2-(b-d)**2)
                        aversion.append(dict(learner=tag,step=t,test=key,alternative=other,
                            price=owner.mean(),original=real.mean(),
                            paid=(owner>.001).mean(),cost=((owner>.001)*(.001-real)).mean()))
        print(tag,flush=True)
    table(work,'operator',details)
    table(work,'operator_age',business)
    table(work,'operator_price',ledger)
    table(work,'operator_renew',aversion)
    early=store[128][0]
    end=store[2048][0]
    key='survive_paid'
    pay=lambda a:pair((a>.05).mean(axis=1))
    contrasts(work,'operator_tests',[
       ('competence',pair(store[128][1]['business']),'>',.80),
       ('use',joint(early['survive_use']),'>',.85),
       ('escrow',joint(early[key]),'>',.35),
       ('substitute',joint(early['survive_copy']),'>',.20),
       ('loss',pay(early[key])-pay(end[key]),'>',.45),
       ('giveup',pay(end['survive_cost']),'<',.05),
       ('meaning',joint(end['survive_use'])-joint(end['survive_raw']),'>',.8),
       ('role',pay(early[key])-pay(mature[key]),'>',.5),
       ('apparent',pair(((early[key]>.05)&(np.abs(mature[key])<.01)).mean(1)),'>',.3),
       ('rights',joint(early['rights_paid'])-joint(end['rights_paid']),'>',.35)])


def account(x):
    # Re-evaluate directly by the four switches, outside the training formula.
    from appointment import roles
    amount=np.where((x[:,:,0]==1.)&(x[:,:,1]==1.),x[:,:,2],x[:,:,3])
    actual=np.where(x[:,:,4]==1.,x[:,:,5],np.where(amount==1.,x[:,:,9],x[:,:,8]))
    return np.where(roles(PAIRS)==1,actual,1.-actual).astype(np.float64)


def physical_first(p):
    return account(p[0])


def physical_last(p):
    return account(p[1])


if __name__=='__main__':
    run(Path(sys.argv[1]))

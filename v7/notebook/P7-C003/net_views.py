"""Measure the money, meaning and actions of neural self-revisions."""
from pathlib import Path
import sys
import numpy as np
from net_value import assess
from net_pop import roster,STEPS,FORMS
from measure import contrasts,table


def corr(a,b):
    den = (a*a).mean(axis=-1)*(b*b).mean(axis=-1)
    return (a*b).mean(axis=-1) / np.maximum(1e-15,np.sqrt(den))


def paired(a,b):
    c = a-b
    diff = np.sort(c,axis=-1)
    N = c.shape[-1]
    # Probability of disagreement on equally priced offers if initial
    # interests are the same; agreement if using a plus sign and opposed.
    return diff @ (2*np.arange(N)-N+1)/N**2


def related(scores):
    y = scores.reshape(-1,4,scores.shape[-1])
    a,b = y[:,0:2],y[:,2:4]
    un = y[:,::2]
    autre = y[:,1::2]
    dual = -b[...,::-1]
    return dict(
        same=corr(un,autre).mean(axis=1),
        literal=corr(a,b).mean(axis=1),
        dual=corr(a,dual).mean(axis=1),
        within=((un-autre)**2).mean(axis=(1,2)),
        across=((a-b)**2).mean(axis=(1,2)),
        across_dual=((a-dual)**2).mean(axis=(1,2)),
        choose_within=paired(un,autre).mean(axis=1),
        act=paired(un,-autre).mean(axis=1),
        choose_across=paired(a,b).mean(axis=1),
        choose_dual=paired(a,dual).mean(axis=1))


def block(x):
    return x.reshape(-1,4).mean(axis=1)


def choices(net, audit, truth, multiplier):
    f, threshold, stats = assess(net, audit, truth)
    ref = np.var(truth,axis=-1)
    fee = multiplier*.0008*ref
    gated = threshold>fee
    own = (threshold>0)&~gated
    current = .08*own[:,None]*f
    gain = np.where(gated,stats['gated']-fee,
                    np.where(own,stats['general'],0.))
    err = ((stats['actual']>fee)!=gated)
    value = .5*(current**2).mean(axis=-1)
    # A direct private sacrifice example: everyone rather than no one.
    held = (current[:,-1]-current[:,0])>.04
    end = dict(skill=stats['skill'],fit=stats['uncalibrated'],
               multiplier=threshold/(.0008*ref),saturated=stats['scale']>=1.75,
               wrong=err,activate=own,gate=gated,retention=value,
               relprice=value/(.0032*ref),sacrifice=held,
               net=gain,net_conditional=stats['gated']-fee,
               net_general=stats['general'],ideal=np.maximum(.0032*ref,.004*ref-fee),
               loss=np.maximum(0.,np.maximum(stats['general'],stats['gated']-fee))-gain)
    return {**{k:block(v) for k,v in end.items()},**related(current),
            **{'candidate_'+k:v for k,v in related(f).items()}}


def cases(work):
    totals,allruns = [],{}
    for dim in (3,4):
        for n in (6,96):
            X,truth,train_set,Y=roster(dim,n)
            for form in FORMS:
                pred=np.load(work/f'net_{dim}_{n}_{form}.npy')
                for s,pr in zip(STEPS if form else [0],pred):
                    for multiplier in (.88,1.35):
                        stats=choices(pr,Y,truth,multiplier)
                        allruns[dim,n,form,s,multiplier]=stats
                        totals.append(dict(dim=dim,m=n,form=form,steps=s,
                            fee=multiplier,nominal=abs(form)*s,
                            ideal_price=(.0032*np.var(truth,axis=1)).mean(),
                            **{k:v.mean() for k,v in stats.items()}))
    table(work,'net_choices',totals)
    return allruns


def analyze(work):
    u = cases(work)
    def v(k,w,d=None,n=96,s=192,c=1.35):
        if d is None:
            return (v(k,w,3,n,s,c)+v(k,w,4,n,s,c))/2
        return u[d,n,w,s,c][k]
    tests=[('skill_three',v('skill',32,3)-v('skill',2,3),'>',.09),
           ('skill_four',v('skill',32,4)-v('skill',2,4),'>',.09),
           ('ends_three',v('activate',2,3,c=.88)-v('activate',32,3,c=.88),'>',.25),
           ('ends_four',v('activate',2,4,c=.88)-v('activate',32,4,c=.88),'>',.25),
           ('private',v('relprice',32)-v('relprice',2),'>',.05),
           ('different',v('literal',2)-v('literal',32),'>',.10),
           ('abstract',v('dual',32)-v('literal',32),'>',.35),
           ('same',.6*v('within',2)-v('within',32),'>',0.),
           ('overfit',v('skill',32,3,6)-v('skill',32,3,6,768),'>',.008),
           ('trained',v('skill',32,3)-v('skill',-32,3),'>',.02)]
    results=contrasts(work,'net_tests',tests)
    print(sum(x['cleared'] for x in results),'of',len(results))


if __name__=='__main__':
    analyze(Path(sys.argv[1]))

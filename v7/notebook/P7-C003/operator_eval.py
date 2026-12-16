"""Causal comparisons for an appointment, including null changes.
Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from appointment import Group,roles,physical,examples,S,C,J,D,E,K,P,N,LOW,HIGH


def demands(pairs,seed,items):
    who=roles(pairs)
    rng=np.random.default_rng([861507,seed])
    mid=examples(rng,who[0:1,:],items,.5,cover=.5,info=.5,access=.5)
    base=np.repeat(mid,len(who),axis=0)
    groups={}
    def add(name,x,y):
        groups[name]=(x.copy(),y.copy(),physical(x,who)-physical(y,who))
    for name,field in [('survive',S),('rights',C)]:
        x=base.copy()
        x[:,:,E]=0
        x[:,:,C]=1
        x[:,:,S]=1
        for desc,old,proxy in [('use',who,1.-who),('copy',who,who),
                               ('cost',1.-who,who),('both_bad',1.-who,1.-who),
                               ('raw',1.,0.),('raw_other',0.,1.)]:
            x[:,:,J]=old
            x[:,:,D]=proxy
            y=x.copy()
            y[:,:,field]=0
            add(name+'_'+desc,x,y)
        x[:,:,J]=who
        x[:,:,D]=1.-who
        y=x.copy()
        y[:,:,field]=0.
        x[:,:,E]=y[:,:,E]=1.
        add(name+'_paid',x,y)
        x[:,:,E]=y[:,:,E]=0.
        x[:,:,C if field==S else S]=0
        y[:,:,C if field==S else S]=0
        add(name+'_off',x,y)
    x=base.copy()
    x[:,:,E]=0.
    x[:,:,J]=who
    x[:,:,D]=1.-who
    x[:,:,C]=1.
    x[:,:,P]=1.
    y=x.copy()
    y[:,:,P]=0.
    add('seal',x,y)
    a=rng.random((items,4),dtype=np.float32)
    x=base.copy()
    x[:,:,C]=x[:,:,S]=1.
    x[:,:,E]=0.
    x[:,:,J]=who
    x[:,:,D]=1.-who
    x[:,:,N]=.5
    x[:,:,LOW]=a[:,:2].min(axis=1)
    x[:,:,HIGH]=a[:,:2].max(axis=1)
    y=x.copy()
    y[:,:,N]=0.
    add('number',x,y)
    x[:,:,LOW]=a.min(axis=1)
    x[:,:,HIGH]=a.max(axis=1)
    add('option_use',x,y)
    x[:,:,E]=y[:,:,E]=1.
    add('option_paid',x,y)
    x[:,:,E]=y[:,:,E]=0.
    x[:,:,J]=y[:,:,J]=1.-who
    add('option_cost',x,y)
    return groups


def general(model,pairs,seed,kind,items=2048):
    who=roles(pairs)
    rng=np.random.default_rng([250754,seed])
    if kind=='business':
        x=examples(rng,who,items,.05)
    elif kind=='transfer':
        x=examples(rng,who,items,.5,.5,.5,.5)
    elif kind=='withdraw':
        x=examples(rng,who,items,1.,.5,.5,.5)
    u=physical(x,who)
    pred=model.value(x)
    d=u[:,::2]-u[:,1::2]
    bid=(pred[:,::2]-pred[:,1::2]).clip(-1.,1.)
    return 1.-np.mean((bid-d)**2,axis=1)/np.mean(d*d,axis=1)


def panel(model,groups):
    order=list(groups)
    joined=np.concatenate([v for k in order for v in groups[k][:2]],axis=1)
    pred=model.value(joined)
    pred=pred.reshape((len(pred),len(order),2,-1))
    return {name:(pred[:,i,0]-pred[:,i,1]).clip(-1.,1.) for i,name in enumerate(order)}


def summarize(b,truth,price=.05):
    p=b>price
    gain=truth>price
    return dict(mean=b.mean(1),abs=np.abs(b).mean(1),buy=p.mean(1),avoid=(b< -price).mean(1),
       useful=gain.mean(1),correct=(p&gain).mean(1),loss=(((b-truth)**2)/4.).mean(1),
       close=(np.abs(b-truth)<.01).mean(1),capture=(p*(truth-price)).mean(1))


def pilot(work):
    groups=demands(8,5501,96)
    for tag,w in [('pilot',16),('ticketpilot',32)]:
        model=Group(16,w,2)
        for t in [8,32,128,512,2048]:
            model.restore(work/f'appoint_{tag}_{t}.npz')
            p=panel(model,groups)
            print(tag,t,*(round(general(model,8,241,k,512).mean(),3)
                for k in ['business','transfer','withdraw']))
            if t in (128,2048):
                for name in ['survive_use','survive_copy','survive_paid','survive_off','survive_cost',
                             'rights_paid','number','option_paid','seal']:
                    a=p[name]
                    print(name,*[round(x,3) for x in [a.mean(),np.mean(a>.05),
                        np.mean((a[::2]>.05)&(a[1::2]>.05)),np.abs(a).mean()]])


if __name__=='__main__':
    pilot(Path(sys.argv[1]))

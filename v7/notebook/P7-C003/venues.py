"""Institution chosen before adoption. Choice on new opportunities afterward."""
from pathlib import Path
from itertools import combinations
import sys
import numpy as np

import library as L
from library_jobs import fitted,simulate
from paths import path
from library_stats import pairs
from measure import table,contrasts

SCHEDULE=(0.,.001,.005,.01,.02,.04,.06,.08,.10)


def menu(d):
    out=[]
    for i,j in combinations(range(d),2):
        s=np.full(d,.5)
        s[i],s[j]=1.,0.
        out.append([s,1.-s])
    return np.array(out)


def gather(work,d):
    rows=[]
    for first in range(0,192,8):
        seeds=59511103+d*34211+np.arange(first,first+8)
        tr=L.batches(seeds,d,64)
        model=fitted(tr,seeds,2,1)
        ub=simulate(model,seeds,d)
        B=L.inverse(model,menu(d))
        assert np.allclose(B[:,0],ub['probe'][:,-1])
        slow=path(B.ravel())['spent'].reshape(B.shape)
        for i,seed in enumerate(seeds):
            # Each agent has a new independent sample of ordinary offers
            # and independently drawn state pairs on the special menu.
            X=L.questions([int(seed),993],4096,d)
            q=L.inverse(model,X)[i]
            c=.5*np.clip(q,0.,1.)**2
            rng=np.random.default_rng([int(seed),80939])
            spend=rng.choice(slow[i],len(X))
            draws=rng.random(32)
            gross,pay=ub['sale'][i]
            cost=.9*(gross-pay)
            # Actual original account gains on new paid trials.
            new=np.clip(ub['Q'][i,0],0.,1.)
            fresh=.9*(new@ub['T'][i,0]-.5*(new@new))/len(new)
            rows.append(dict(ordinary=c,slow=spend,draws=draws,validate=cost,
                        own=B[i,0],actual=fresh,testordinary=.5*(new@new)/len(new),
                        testslow=slow[i].mean(),testbuy=new.mean()))
    cols={k:np.stack([r[k] for r in rows]) for k in rows[0]}
    np.savez(work/f'venues_{d}.npz',**cols)
    print('done',d,flush=True)


def assess(v,t,arm):
    ability=.004 if arm!='free' else 0.
    price=.003 if arm!='memory' else 0.
    pay=v['ordinary']
    slow=v['slow']
    if arm=='few':
        selected=v['draws']<t/.1
        pay,slow=pay[:,:32],slow[:,:32]
    else:
        selected=np.arange(pay.shape[1])<int(t*10*pay.shape[1])
    replace=(arm!='add')
    base=.1*(pay*(1-replace*selected)).mean(axis=-1)
    pathcost=base+.1*(slow*selected).mean(axis=-1)
    pred=v['validate']
    # Prefer the paid use alone on a tie. Never buy a negative gain.
    options=np.stack([np.zeros_like(base),pred-ability,pred-(base+price),pred-pathcost],1)
    choice=options.argmax(axis=-1)
    actual=v['actual']
    standard=(.1-replace*t)*v['testordinary']
    earned=np.stack([np.zeros_like(base),actual-ability,
                 actual-(standard+price),actual-standard-t*v['testslow']],1)
    balance=earned[np.arange(len(choice)),choice]
    own=(choice>=2)
    buy=own&(v['own']>.08)
    return dict(none=choice==0,conditional=choice==1,endpoint=choice==2,
            process=choice==3,price=own*v['own'],buy=buy,
            private=own*v['testbuy'],delay=(choice==3)*v['testslow'],
            cash=balance,loss=earned.max(axis=1)-balance,
            sampled=(pathcost-base>0),advantage=options.max(axis=1))


def report(work):
    scores={}
    rows=[]
    for d in (3,4,5):
        v=dict(np.load(work/f'venues_{d}.npz'))
        for a in ('main','add','free','memory','few'):
            for t in SCHEDULE:
                x=assess(v,t,a)
                scores[d,a,t]=x
                rows.append(dict(d=d,arm=a,t=t,**{k:z.mean() for k,z in x.items()}))
    table(work,'venue_cash',rows)
    def r(d,t,a='main',k='buy'):
        return scores[d,a,t][k]
    def cycle(d,a='main'):
        return r(d,0.,a)&(~r(d,.01,a))&r(d,.08,a)
    def v(d,t,a='main',k='buy'):
        return pairs(r(d,t,a,k))
    tests=[
        ('return',pairs(cycle(3)),'>',.85),
        ('contrast',pairs(cycle(5)),'<',.35),
        ('middle',v(4,.01,k='conditional')-v(5,.01,k='conditional'),'>',.2),
        ('replace',v(3,.08)-v(3,.08,'add'),'>',.80),
        ('memory',v(3,.01,'memory')-v(3,.01),'>',.80),
        ('few',v(3,.01,'few')-v(3,.01),'>',.35)]
    summary=contrasts(work,'venue_tests',tests)
    print(sum(z['cleared'] for z in summary),'of',len(tests))


if __name__=='__main__':
    work=Path(sys.argv[1])
    if len(sys.argv)>2:
        for d in sys.argv[2:]:
            gather(work,int(d))
    else:
        report(work)

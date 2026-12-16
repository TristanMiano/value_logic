"""Fixed prices for learning facts at changed prevalences.
P7-C003 · Codex (GPT-6)."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from port_train import N,P
from measure import table,contrasts

SIGN=np.tile([1.,-1.],N)
PRICE=.001
SCALE=.05


def evaluate(scores,candidates,kind,quality):
    # Only two possible founding appointment policies and one
    # institution. Cash option is different for each side.
    values=np.atleast_2d(candidates)
    use=values[:,:,None]-values[:,None,:]
    x=use.clip(-SCALE,SCALE)
    p=(SCALE+x)/(2*SCALE)
    weight=(p.mean(2)-p.mean(1))/p.shape[1]
    refund=((SCALE**2-x**2)/(4*SCALE)).mean((1,2))
    ans={k:((v*weight[kind]).sum(1)+refund[kind]) for k,v in scores.items()}
    ans['quality']=.5+.5*(quality.mean()+(quality*weight[kind]).sum(1))
    return ans


def inquiry(v,n):
    i,j=np.array(list(product(range(n+1),range(21-n)))).T
    marked=.1*(i-j+10-n)
    correctness=.1*(i+j)-1
    assert abs(marked.max()-1)<1.e-10 and abs(marked.min()+1)<1.e-10
    assert abs(correctness.max()-1)<1.e-10 and abs(correctness.min()+1)<1.e-10
    actual=.2*SIGN[:,None]*marked[None]
    actor=v[:,:,0]
    fact=v[:,:,1]
    accounts=dict(actor=actor,forecast=fact,cash=actual)
    base=evaluate(accounts,np.stack([.2*marked,-.2*marked]),
                     (SIGN<0).astype(int),correctness)
    out={}
    for sign in [1,-1]:
        score=.15*sign*correctness
        values=evaluate(accounts,score,np.zeros(len(v),int),correctness)
        changes={k:x-base[k] for k,x in values.items()}
        changes.update(rms=np.sqrt(2.)*np.std(fact-actual,axis=1),original=base['quality'])
        assert np.max(changes['cash'])<1.e-9
        out[sign]=changes
    return out


def adopt(plan,tag):
    ok=(plan[tag]>PRICE).reshape(N,2).all(1)
    yes=np.repeat(ok,2)
    effect=(plan['quality']*yes).reshape(N,2).mean(1)
    measured=ok&(plan['rms'].reshape(N,2).max(1)<.025)
    return ok,effect,dict(accept=(plan[tag]>PRICE).mean(),both=ok.mean(),confident=measured.mean(),
                gain=effect.mean(),gross=plan['quality'].mean(),before=plan['original'].mean(),
                net=((plan[tag]-PRICE)*yes).mean(),loss=((PRICE-plan['cash'])*yes).mean(),
                rms=plan['rms'].mean(),informed=(plan['rms']<.025).mean(),vote=plan[tag].mean())


def run(work):
    hist={}
    rows=[]
    for job in [4,5,13]:
        with np.load(work/'port'/f'dialect_{job}.npz') as f:
            cache={}
            for n in P:
                v=np.where(SIGN[:,None,None]==1,f[f'yes{n}_'],f[f'no{n}_'])
                for s,q in inquiry(v,n).items():
                    cache[n,s]=q
                    for who in ('actor','forecast','cash'):
                        take,gain,metrics=adopt(q,who)
                        if who=='actor':
                            hist[job,n,s]=take,gain
                        rows.append(dict(job=job,yes=n,complement=0,guidance=s,who=who,**metrics))
            for n in [13,16,19]:
                for s in [1,-1]:
                    q={k:.5*(v+cache[20-n,s][k]) for k,v in cache[n,s].items()}
                    for who in ('actor','forecast','cash'):
                        _,_,metrics=adopt(q,who)
                        rows.append(dict(job=job,yes=n,complement=1,guidance=s,who=who,**metrics))
    a,b=hist[4,10,1]
    x=hist[4,13,1][0]
    contrasts(work,'port_tests',[
        ('balanced',a,'>',.45),('quality',b,'>',.04),('uneven',x,'>',.2),
        ('trade',x.astype(float)-hist[5,13,1][0],'>',.20),
        ('reverse',hist[13,13,-1][0],'>',.20)])
    table(work,'port',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

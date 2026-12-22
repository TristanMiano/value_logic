"""Can correcting the informed principal's official merit a veto? C010."""
from pathlib import Path
import sys

import numpy as np

from relay import RESET, estimate, field, grade, qualify, rng, schools, table

CAL=16384
ORDERS=(0.,.25,.5,.75,1.)
LABELS=('shrink','same','double','quad','retaught','designed')
SIZES=(2,4,8,16,16,4)
FEES=np.array([0.,.0008,.002])


def reports(counts,t,b):
    return np.minimum((counts@t)*b//(4*counts[0].sum()),b-1)


def conditional(z,y,b):
    n=np.bincount(z,minlength=b)
    total=np.bincount(z,weights=y,minlength=b)
    return n/len(z),total/np.maximum(n,1)


def compare(m,v):
    return np.outer(m,m),v[:,None]-v[None,:]


def exhibition(t,b,j,bonus):
    points=np.arange(1,5)+2*j
    z=reports(np.eye(8,dtype=np.int32)[points],t,b)
    rate=bonus*(np.arange(4)<2)
    left,right=np.where(np.eye(4)==0)
    pair=(z[left],z[right])
    diff=rate[left]-rate[right]
    w=np.bincount(z,minlength=b)
    e=(np.outer(w,w)-np.diag(w))/12.
    payout=np.zeros((b,b))
    np.add.at(payout,pair,diff/12.)
    return e,payout,diff,pair,left<right


def average(r,s,ex,g):
    """Optimal bid for every observed ordered pair under fitted laws."""
    e,pay,*_=ex
    den=g*r+(1.-g)*e
    q=np.divide(g*r*s+(1-g)*pay,den,out=np.zeros_like(den),where=den>0)
    erased=s*(e==0)
    return q,erased


def costs(r,s,ex,g,q,zero,sep):
    """Excess loss against best task-conditioned bids for this estimator.
    Uniform fee on +/-.25 means squared bid error has coefficient one.
    Effects of variation not seen even given the pair and task cancel.
    """
    _,_,d,pair,_=ex
    assert max(abs(q).max(),abs(zero).max(),abs(sep).max(),abs(s).max(),abs(d).max())<=.25+1e-12
    bids=np.stack([zero,q,sep])
    contest=np.sum(r*(bids-s)**2,axis=(1,2))
    extra=np.mean((bids[:,pair[0],pair[1]]-d)**2,axis=1)
    extra[-1]=0.
    return g*contest+(1.-g)*extra


def profile(t,b,j,bonus,fit,test):
    mass,score=fit
    mat,change=compare(mass,score)
    m2,a2=test
    real,adv=compare(m2,a2)
    ex=exhibition(t,b,j,bonus)
    rows=[]
    act=[]
    for g in ORDERS:
        q,zero=average(mat,change,ex,g)
        fitted=costs(mat,change,ex,g,q,zero,change)
        actual=costs(real,adv,ex,g,q,zero,change)
        assert fitted[1]<=fitted[0]+1e-11
        assert abs(fitted[2])<1e-12
        # Always let the free alternative win an exact tie.
        bid2=(fitted+FEES)[:2].argmin()
        bid3=(fitted+FEES).argmin()
        net=actual+FEES
        use=q[ex[3]]
        up=use>.04
        act.append(up)
        rows.append(dict(paid04=up.mean(),paid05=(use>.05).mean(),
                         fewer=(up&ex[4]).mean(),bigger=(up&~ex[4]).mean(),
                         stake=np.maximum(use,0.).mean(),high=use.max(),
                         desire=fitted[0]-fitted[1],separation=fitted[1],
                         buy2=bid2==1,keep3=bid3==1,segregate=bid3==2,act3=bid3>0,
                         home=net[0]-net[bid2],diff=net[bid2]-net[bid3],
                         loss2=net[bid2]-net[:2].min(),loss3=net[bid3]-net.min(),
                         true_keep=actual[0]-actual[1],true_sep=actual[1]-actual[2]))
    return {name:np.array([r[name] for r in rows],float) for name in rows[0]},np.stack(act)


def panel(key,club):
    bank,_=schools(key,club)
    gen=rng(key,19,club)
    p,h=field(key,(19,club),CAL)
    train=qualify(gen,p,h)
    y=estimate(gen,p)
    p,h=field(key,(20,club),CAL)
    test=qualify(gen,p,h)
    all_stats=[]
    all_acts=[]
    for b,t in zip(SIZES,[bank[1,0]]*4+[bank[2,0],RESET]):
        z=reports(train,t,b)
        other=reports(test,t,b)
        for j in (0,1):
            fit=conditional(z,y[:,j],b)
            obs=conditional(other,(p[:,j]-.5)*.25,b)
            for bonus in (0.,.1):
                score,act=profile(t,b,j,bonus,fit,obs)
                all_stats.append(score)
                all_acts.append(act)
    shape=(len(SIZES),2,2,len(ORDERS))
    return ({k:np.stack([s[k] for s in all_stats]).reshape(shape) for k in all_stats[0]},
            np.stack(all_acts).reshape(shape+(12,)),bank[1,0].copy())


def one(key):
    a,x,one=panel(key,0)
    b,y,two=panel(key,1)
    out={k:(a[k]+b[k]).mean(1)*.5 for k in a}
    out['disagree']=(x!=y).mean((1,-1))
    out['marks']=np.stack([one,two])
    return out


def evaluate(out,d,keys):
    def r(tag,group='same',bonus=0,g=.5):
        return d[tag][:,LABELS.index(group),bonus,ORDERS.index(g)]
    checks=[
        ('pay',r('paid04'),'>',.245), ('lower',r('fewer'),'>',.10),
        ('custom',r('disagree'),'>',.20), ('preserve',r('buy2'),'>',.85),
        ('displace',r('buy2')-r('keep3'),'>',.70), ('separate',r('segregate'),'>',.90),
        ('gain',r('diff'),'>',.001), ('opportunity',r('buy2')-r('buy2',g=.25),'>',.50),
        ('exit',r('paid04')-r('paid04',g=0.),'>',.24),
        ('bonus',r('act3',bonus=1,g=0.),'>',.85),
        ('precision',r('paid04')-r('paid04','quad'),'>',.15),
        ('powers',r('buy2')-r('buy2','quad'),'>',.50)]
    grade(out,'power_tests',checks,keys)
    rows=[]
    for i,j,k in np.ndindex(len(LABELS),2,len(ORDERS)):
        row=dict(reader=LABELS[i],bins=SIZES[i],bonus=j*.1,share=ORDERS[k])
        row.update({name:item[:,i,j,k].mean() for name,item in d.items() if name!='marks'})
        rows.append(row)
    table(out,'powers',rows)
    table(out,'new_schools',[dict(key=k,first=''.join(map(str,t)),second=''.join(map(str,u)))
                             for k,(t,u) in zip(keys,d['marks'])])


def run(out,first=611000,n=128):
    keys=np.arange(first,first+n)
    (out/'scratch').mkdir(exist_ok=True,parents=True)
    blocks=[]
    for i,k in enumerate(keys):
        if i%16==0:
            print('block',k,flush=True)
        blocks.append(one(int(k)))
    d={k:np.stack([s[k] for s in blocks]) for k in blocks[0]}
    for arr in d.values():
        assert np.isfinite(arr).all()
    np.savez(out/'scratch'/'powers.npz',keys=keys,**d)
    evaluate(out,d,keys)


if __name__=='__main__':
    run(Path(sys.argv[1]),*map(int,sys.argv[2:]))

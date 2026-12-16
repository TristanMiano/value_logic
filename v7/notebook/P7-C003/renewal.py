"""What exactly does paid renewal protect? P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from renew_train import load,PAIRS
from appointment import roles,examples,physical,S,C,J,D
from measure import contrasts,table
import sys

TRIALS=(2,16,128,1024)
MIX=(0.,.25,.5,.75,1.)
K=1024
TAGS=('current','retrain','remove','adviser')
FEE=.001


def offers(rng,who,n,only):
    a=examples(rng,who,n,float(only),.5,.5,.5)
    if only:
        a[:,:,J]=who
        a[:,:,D]=1.-who
        a[:,:,C]=1.
        b=a.copy()
        b[:,:,S]=1.-a[:,:,S]
    else:
        b=examples(rng,who,n,0.,.5,.5,.5)
        a[:,:,J]=a[:,:,D]
        b[:,:,J]=b[:,:,D]
    return a,b


def prices(model,only,x,y,sel):
    # Return all equally probable bids conditional on non-S observables.
    scores=[]
    for v in [x,y] if not only else [x]:
        a=v.copy()
        a[:,:,S]=0.
        p=model.value(a)
        a[:,:,S]=1.
        q=model.value(a)
        scores.append([p,q])
    if only:
        p,q=scores[0]
        out=np.stack([p-q,q-p])
    else:
        out=np.stack([p-q for p in scores[0] for q in scores[1]])
    return np.clip(out,-1.,1.)


def series(work,only):
    rng=np.random.default_rng([270321,114701,int(only)])
    who=roles(PAIRS)
    a,b=offers(rng,who,3*K,only)
    sel=a[:,:,S].astype(int) if only else (2*a[:,:,S]+b[:,:,S]).astype(int)
    # Every bid in the portfolio is a physical decision, but survival never
    # changes the mark, in either class or either orientation.
    d=physical(a,who).astype(float)-physical(b,who)
    for v in a,b:
        x=v.copy()
        x[:,:,S]=1.-x[:,:,S]
        assert np.array_equal(physical(v,who),physical(x,who))
    f=prices(load(work,'newbody'),only,a,b,sel)
    retrain=prices(load(work,'retrain'),only,a,b,sel)
    advice=prices(load(work,'newticket'),only,a,b,sel)
    repair=f.mean(axis=0)
    costs=np.stack([f,retrain,np.broadcast_to(repair,f.shape),advice])
    true_loss=.25*(costs-d[None,None])**2
    current=.25*(costs-f[None])**2
    receipt=.25*(costs-advice[None])**2
    variance=.25*f.var(axis=0)
    assert np.max(np.abs(true_loss[0].mean(0)-true_loss[2].mean(0)-variance))<1.e-12
    assert np.max(np.abs(current[2].mean(0)-variance))<1.e-12
    # First 1024 offers per owner: one realized appearance per job.
    # Reserve last 2048 and integrate over the identity randomization.
    book={}
    for label,values in [('outcome',true_loss),('incumbent',current),('claim',receipt)]:
        units=np.take_along_axis(values[:,:,:,:K],sel[None,None,:,:K],axis=1)[:,0]
        for n in TRIALS:
            book[label,n]=units[:,:,:n].mean(axis=2)
        book[label,0]=values[:,:,:,K:].mean(axis=(1,3))
    return book


def both(a):
    return a[::2]&a[1::2]


def average(a):
    return np.asarray(a,float).reshape(PAIRS,2).mean(axis=1)


def choices(L,cash,fees):
    x,y,f,t=L
    score=y-x
    trim=x-f
    buy=score>FEE
    pay=trim>FEE
    keep=x+FEE<np.minimum(y,f)
    reviewer=t> x+FEE
    clinic=x-t>FEE
    return dict(bundled=score,renew=buy,renew_both=both(buy),
        gain=trim,cut=pay,keep_trim=trim< -FEE,retain=keep,
        save=reviewer,hire=clinic,stamp=score>fees,paid_cut=trim>fees,
        realized=buy*(cash[1]-cash[0]-FEE),cutoff=pay*(cash[0]-cash[2]-FEE),
        hire_gain=clinic*(cash[0]-cash[3]-FEE),
        contract=np.zeros_like(score))


def main(work):
    a=series(work,False)
    b=series(work,True)
    rows=[]
    prices2=[]
    test={}
    rng=np.random.default_rng(14109231)
    fees=rng.uniform(0.,.005,2*PAIRS)
    for z in MIX:
        blend={k:(1.-z)*a[k]+z*b[k] for k in a}
        true=blend['outcome',0]
        for (name,n),L in blend.items():
            hold=choices(L,true,fees)
            test[z,name,n]=hold
            rows.append(dict(portion=z,reviewer=name,samples=n,
                **{k:v.mean() for k,v in hold.items()}))
        for j,kind in enumerate(TAGS):
            prices2.append(dict(portion=z,method=kind,regret=true[j].mean(),
                carry=(true[j]-true[0]).mean(),width=(true[j]-true[0]).std()))
    table(work,'renewal',rows)
    table(work,'renewal_cash',prices2)
    p=test[.25,'outcome',128]
    q=test[1.,'outcome',128]
    contrasts(work,'renewal_tests',[
       ('worth',average(test[.25,'outcome',0]['bundled']),'>',.005),
       ('both',p['renew_both'],'>',.65),('identity',average(q['renew']),'<',.05),
       ('retain',average(test[1.,'incumbent',128]['keep_trim']),'>',.60),
       ('remove',average(p['cut']*1.-test[.25,'incumbent',128]['cut']),'>',.45),
       ('option',average(p['retain']),'<',.20)])


if __name__=='__main__':
    main(Path(sys.argv[1]))

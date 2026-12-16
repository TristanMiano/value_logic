"""Personal lesson selection with a public fallback and delayed feedback.

Independently trained teachers share a facility. Students have distinct goals
and disjoint calibration examples. After a week they can decline or switch.
"""
import numpy as np
from tutors import TASK, direct, moving

K=len(TASK)
SCORE=tuple(TASK)
HIDDEN=tuple("h_"+s for s in TASK)
MENU=("out","calendar")+SCORE+HIDDEN+("random","current","one","all")
N=len(MENU)
S=2
H=2+K
C=2+2*K
MORN=TASK.index("morning")
RIVAL=TASK.index("average")
PLUS=TASK.index("contrast")


def private_days(c,seeds):
    # Within every consecutive pair of dates one per role, disjoint.
    stop=c.a+2*((c.b-c.a)//3)
    sampled=np.arange(c.a,stop,2)
    x=np.stack([np.random.default_rng([76831,seed]).integers(2,size=len(sampled))
                for seed in seeds])
    idx=np.stack([sampled+x,sampled+1-x],axis=1)
    assert np.all(idx[:,0]!=idx[:,1])
    return idx,stop


def private_read(c,z,idx):
    """Read the estimate using a student's own calibration examples.
    z = student pair, source, date, feature; returns pair, goal, date, source.
    """
    n=len(idx)
    f=np.asarray(z,dtype=float)
    if f.ndim==2:
        f=np.broadcast_to(f[None,None,...],(n,1,*f.shape))
    g,d=f.shape[1],f.shape[-1]
    answer=[]
    for role in range(2):
        ids=idx[:,role]
        h=f[np.arange(n)[:,None,None],np.arange(g)[None,:,None],ids[:,None,:]]
        mean=h.mean(2,keepdims=True)
        h-=mean
        t=(c.y-c.base)[ids,role]
        gram=h.swapaxes(-2,-1)@h
        norm=gram.trace(axis1=-2,axis2=-1)
        rhs=h.swapaxes(-2,-1)@t[:,None,:,None]
        w=np.linalg.solve(gram+.12*np.where(norm>1.e-14,norm,1.)[...,None,None]*np.eye(d),rhs)
        score=((f-mean)@w)[...,0].swapaxes(1,2)
        answer.append(score)
    return np.stack(answer,1)


def panel(c,z,seeds):
    idx,stop=private_days(c,seeds)
    sources=direct(c)
    def read(values):
        return private_read(c,values,idx)
    public=read(sources["calendar"])
    parts=[np.zeros_like(public),public,read(z["score"]),read(z["hidden"]),
           read(z["untrained"][:,:1])]
    parts.extend(read(sources[k]) for k in ("current","one","all"))
    changes=np.concatenate(parts,axis=3)
    assert changes.shape==(len(seeds),2,len(c.y),N)
    p=np.arange(stop,len(c.y))
    forecast=changes[:,:,p,:]
    dynamic=moving(changes,28)[:,:,p,:]
    def score(correction):
        fallback=c.base[p].T[None,:,:,None]
        change=np.clip(correction+fallback,0.,1.)-fallback
        return change*((c.y[p].T[None,:,:,None]-fallback)-.5*change)/c.scale
    return score(forecast),score(dynamic),c.b-stop


def available(offers):
    free=[0,1]
    if offers=="score":
        return free+list(range(S,H))
    if offers=="hidden":
        return free+list(range(H,C+1))
    if offers=="both":
        return list(range(C+1))
    if offers=="all":
        return list(range(N))
    if offers=="raw":
        return free+list(range(C+1,N))
    if offers=="pair":
        return free+[S+PLUS,S+RIVAL]
    if offers=="special":
        return free+[S+MORN,S+PLUS,S+RIVAL]
    if offers=="trained":
        return free+[j for j in range(S,C) if (j-S)%K<6]
    raise ValueError(offers)


def tape(value,start,seeds,offers="both",observe="own",window=56,price=None,period=7):
    """Rivals have identical offered fees. Archive choices use pre-choice data.

    own: disjoint past evidence, among all options, regardless of early purchase.
    matched: same half. common: all dates. selected: paid options seen only if bought.
    """
    n=len(seeds)
    a,b=np.indices((n,2))
    assert value.shape[:2]==(n,2) and value.shape[3]==N
    dates=value.shape[2]
    candidates=np.asarray(available(offers))
    allowed=np.zeros(N,dtype=bool)
    allowed[candidates]=True
    fee_scale=(np.arange(N)>=S).astype(float)
    generator=[np.random.default_rng([666249,seed]) for seed in seeds]
    # Split audit rights inside each date pair with random orientation.
    x=np.stack([r.integers(2,size=(dates+1)//2) for r in generator])
    mask=np.empty((n,dates),dtype=bool)
    mask[:,::2]=x
    mask[:,1::2]=1-x[:,:dates//2]
    rights=np.stack([mask,~mask],axis=1)
    if observe=="matched":
        rights[:,1]=rights[:,0]
    if observe in ("common","selected","fixed"):
        rights[:]=True
    reveal=np.broadcast_to(rights[...,None],value.shape).copy()
    if observe=="selected":
        reveal[:,:,start:,S:]=False
    # Same posted price for both customers in a week.
    fees=np.stack([r.choice([.02,.04,.08],size=dates) for r in generator])
    if price is not None:
        fees[:]=price
    choices=[]
    actual=[]
    gross=[]
    beliefs=[]
    prices=[]
    assert observe in ("own","matched","common","selected","fixed")
    for t in range(start,dates,period):
        till=start if observe=="fixed" else t
        loc=slice(max(0,till-window),till)
        cost=fees[:,t,None,None]*fee_scale[None,None,:]
        stock=reveal[:,:,loc,:]
        obs=stock.sum(2)
        avg=(stock*value[:,:,loc,:]).sum(2)/np.maximum(1,obs)
        if observe=="selected":
            # Fall back on initial supervised evaluation when the last window
            # has no samples of a paid arm.
            avg=np.where(obs>0,avg,value[:,:,:start,:].mean(2))
        money=avg-cost
        chosen=np.where(allowed,money,-np.inf).round(11).argmax(2)
        end=min(t+period,dates)
        test=value[:,:,t:end,:]
        y=test-cost[:,:,None,:]
        best=np.where(allowed,y.mean(2),-np.inf).max(2)
        if observe=="selected":
            for j in range(t,end):
                reveal[a,b,j,chosen]=True
        week=np.stack([y.mean(2)[a,b,chosen],best,avg[a,b,chosen]],-1)
        choices.append(chosen)
        actual.append(week)
        gross.append(avg)
        beliefs.append(end-t)
        prices.append(fees[:,t])
    return (np.stack(choices,-1),np.stack(actual,2),np.stack(gross,2),
            np.asarray(beliefs),np.stack(prices,-1))


def summaries(hist):
    chosen,revenue,estimates,w,fees=hist
    n,_,periods=chosen.shape
    assert periods>=8
    label=np.where((chosen>=S)&(chosen<C),(chosen-S)%K,chosen+K)
    result=[]
    for part,idx in (("early",slice(0,4)),("all",slice(None)),("late",slice(-4,None))):
        def mean(arr):
            return np.average(arr[...,idx],axis=-1,weights=w[idx])
        paid=chosen>=S
        tutor=(chosen>=S)&(chosen<C)
        hidden=(chosen>=H)&(chosen<C)
        actual=revenue[:,:,:,0]
        best=revenue[:,:,:,1]
        pair=(label[:,0]==label[:,1])&tutor.all(1)
        margin=estimates[:,:,:,S+PLUS]-estimates[:,:,:,S+RIVAL]
        seq=estimates[:,:,:,S:C]
        judged=(seq>.04)
        rank=seq-seq.mean(3,keepdims=True)
        rank=rank/(np.linalg.norm(rank,axis=3,keepdims=True)+1.e-14)
        scored=rank[:,0]*rank[:,1]
        result.append((part,dict(
            net=mean(actual).mean(1),both_net=mean(actual).min(1),
            loss=mean((actual<0)&paid).mean(1),regret=mean(best-actual).mean(1),
            paid=mean(paid).mean(1),joint=mean(paid.all(1)),
            tutor=mean(tutor).mean(1),hidden=mean(hidden).mean(1),
            rand=mean(chosen==C).mean(1),raw=mean(chosen>C).mean(1),
            same_task=mean(pair),same_paid=mean((chosen[:,0]==chosen[:,1])&paid.all(1)),
            same_teacher=mean(pair&(chosen[:,0]==chosen[:,1])),
            no_service=mean(chosen==0).mean(1),
            contrast=mean((label==PLUS)&tutor).mean(1),
            average=mean((label==RIVAL)&tutor).mean(1),
            morning=mean((label==MORN)&tutor).mean(1),
            agree_plus=mean((margin>0).all(1)),agree_minus=mean((margin<0).all(1)),
            gap=mean(abs(margin[:,0]-margin[:,1])),
            sign_difference=mean((judged[:,0]!=judged[:,1]).mean(-1)),
            judged_positive=mean(judged.mean(-1)).mean(1),
            both_positive=mean((judged[:,0]&judged[:,1]).mean(-1)),
            correlation=mean(scored.sum(-1)),
            distance=mean(abs(seq[:,0]-seq[:,1]).mean(-1)))))
    return result

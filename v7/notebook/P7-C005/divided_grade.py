"""Which payments survive a direct intervention on forecast accuracy?"""
from collections import defaultdict
from divided import *
from book import grade,table
from deeds_read import utility
from scipy.special import ndtr

IDS=tuple(range(701,813))
ACT=.8
PRICE=.01
ACC=.005
TEST=224


def load(work,n,ids=IDS):
    rows=[]
    for i in ids:
        with np.load(work/'divided'/str(n)/f'{i}.npz') as f:
            assert tuple(f['rules'])==NAMES
            rows.append([f[h] for h in ('weights','rates','fitness')])
    return tuple(map(np.stack,zip(*rows)))


def elections(w,age,c=PRICE,acc=ACC):
    permit=w[...,-1]
    forecast=ACT*w[...,1]
    extra=ACT*w[...,K+1]*permit
    pay=forecast+extra
    factual=np.abs(forecast)<acc
    forward=(pay>c)&(extra>c)&factual
    down=(-pay>c)&(-extra>c)&factual
    # Independence across residual mutations conditional on the expressed
    # sum, also when some ancestors had no permission to use their residual
    spread=ACT*STEP*np.sqrt(age/2)
    if age:
        bid=ACT*(w[...,K+1]+w[...,K+3])*.5
        prob=ndtr((bid-c)/spread)*permit
        dual=ndtr((bid-np.maximum(c,c-forecast))/spread)*permit*factual
    else:
        prob=dual=np.zeros_like(extra)
    z=dict(enable=permit,book=forecast,error=np.abs(forecast),fair=factual,
           bid=pay,bonus=extra,raw=pay>c,precise=extra>c,other=extra<-c,
           measured=forward,reverse=down,left=forward|down,
           wrong=(pay>c)&(extra<=c),appears=(pay<=c)&(extra>c),
           protected=(pay>c)&(extra>c),pred=prob,mixed=dual,
           charge=np.minimum(np.abs(pay),SALARY)**2/(4*SALARY))
    return {k:x.mean(-1) for k,x in z.items()}


def office(w,draw,g,design):
    ext,p,mode,both,certificate=design
    # A discretionary hire drawn from an independent new market. Integrate
    # over salary, keeping all the other attributes of the decision fixed.
    f,y,_,live,total=sample(g,draw,ext,1.,certificate)
    assert live.min()==1
    a=w[:,:K]@f[:,1].T
    bonus=(w[:,K:2*K]@f[:,1].T)*w[:,[-1]]
    target=y[:,1]
    assert np.allclose(target,total) if ext==0 else True
    top=utility(total,total)
    base=utility(0.,total)
    def harm(b):
        return (top-utility(b,total)).mean()
    # Also price the same officer's decisions when paid only for accurate
    # private forecasts or when the client benefit is explicitly supplied.
    def award(b):
        return ((b+.13).clip(0,.26)/.26*(total-target)).mean()
    return dict(error=np.mean((a-target)**2),lost=harm(a+bonus),
            missing=harm(a),informed=harm(target+bonus),proper=harm(target),
            shares=award(a+bonus)-award(a),impact=harm(a)-harm(a+bonus),
            earned=(utility(a+bonus,total)-base).mean(),maximal=(top-base).mean())


def examine(work,n,ids=IDS):
    w,v,fit=load(work,n,ids)
    funds=defaultdict(list)
    for r,i in enumerate(ids):
        details=defaultdict(list)
        for j in (0,1):
            draw=np.random.default_rng([87184,n,i,j]).random((TEST,7))
            for b,design in enumerate(DESIGN):
                y=office(w[r,j,b,-1],draw,v[r,1,j,:,0],design)
                for k,val in y.items():
                    details[k].append(val)
        for k,z in details.items():
            funds[k].append(np.reshape(z,(2,len(NAMES))).mean(0))
    return w,v,fit,{k:np.stack(u) for k,u in funds.items()}

"""Are we seeing commitment or repeated prices? Compare information preserved by archives."""
from pathlib import Path
import sys
import numpy as np
from office7 import panel,fixed,steady,gross,M,A,B,OPTION,INITIAL,save,se

FEE=.001
R=(0.,.5,.9)
DATES=(32,128,512,2048)
REPS=32


def ratio(n,d):
    return np.divide(n,d,out=np.zeros_like(d,dtype=float),where=d>1.e-15)


def var(n,d,p):
    # Covariances through lag n-1, including the limit at d=1.
    k=np.arange(1,n)
    coeff=(k*0.+n-k)*np.power(d,k)
    return p*(1-p)*(n+2*coeff.sum(-1,keepdims=True))/(n*n)


def judge(w,teacher,r,n,est,freq,true,p,s,old):
    baseline=np.maximum(s-FEE,0)
    for label,pred in est.items():
        prob=freq["fresh" if label=="thin" else "full"]
        fee=pred>FEE
        got=gross(M*prob,true)-old
        net=(got-FEE)*fee
        def avg(a):return a.mean((1,2))
        row=dict(width=w,teacher=OPTION[teacher],repeat=r,n=n,log=label,
                approval=fee.mean(),right=(fee==(s>FEE)).mean(),
                cost=FEE,loss=(net< -1.e-10).mean(),
                net=net.mean(),error=se(avg(net)),always=(got-FEE).mean(),
                actual=s.mean(),expect=pred.mean(),refusal=(baseline-net).mean(),
                mae=np.abs(pred-s).mean(),frequency_error=np.abs(prob-p).mean())
        yield row


def run(x,w,teacher,r,short=False):
    _,l,h,_,v,*_=fixed(x)
    low,high,z,p,s=[a[:,:,None] for a in steady(l,h)]
    new=v[:,:,None]
    old=gross(M*p,new)-s
    rng=np.random.default_rng([9377,int(r*100)])
    shape=(*v.shape,REPS)
    # Draw the initial practice immediately prior to a refresh from its invariant law.
    state=rng.random(shape)<p
    amount=np.zeros(shape)
    repeat=np.zeros(shape)
    cost=np.zeros(shape)
    bits=np.zeros(shape)
    fresh=np.zeros(shape)
    first=np.zeros(shape)
    second=np.zeros(shape)
    agree=np.zeros(shape)
    price=np.zeros(shape)
    checks,rows=[],[]
    for k in range(1,(128 if short else DATES[-1])+1):
        resample=(rng.random(shape)>=r)|(k==1)
        price=np.where(resample,rng.uniform(0,M,shape),price)
        nxt=price<np.where(state,high,low)
        assert not np.any((state!=nxt)&(~resample))
        fresh+=resample
        first+=state&resample
        second+=nxt&resample
        agree+=nxt&state&resample
        amount+=nxt
        repeat+=nxt&state
        cost+=nxt*price
        bits+=nxt&(price>rng.uniform(0,M,shape))
        state=nxt
        if k not in DATES:continue
        ph=amount/k
        nu=ph*(1-ph)
        d=np.clip(ratio(repeat/k-ph**2,nu),0,1)
        wp=np.clip(ratio(agree,first)-ratio(second-agree,fresh-first),0,1)
        thin=second/fresh
        # A log of choices includes the initial practice. Fresh flag also links it to the first review.
        est=dict(actions=M*nu*d**2/2,
                 rate=M*nu*np.clip((d-r)/(1-r),0,1)**2/2,
                 flag=M*nu*wp**2/2,thin=M*thin*(1-thin)*wp**2/2,
                 bill=cost/k-M*ph**2/2,bit=M*(bits/k-ph**2/2))
        freq=dict(full=ph,fresh=thin)
        variance=var(k,r+(1-r)*z,p)
        predicted=s-M*variance/2
        got=gross(M*ph,new)-old
        rows.extend(judge(w,teacher,r,k,est,freq,new,p,s,old))
        check=dict(bill=est["bill"],bit=est["bit"],deployed=got)
        for key,u in check.items():
            residual=(u-predicted).mean((1,2))
            std=se(residual)
            checks.append(dict(width=w,teacher=OPTION[teacher],repeat=r,n=k,which=key,
                 target=predicted.mean(),observed=u.mean(),se=std,
                 z=residual.mean()/std if std>1.e-14 else 0,v=variance.mean(),
                 empirical_v=((ph-p)**2).mean()))
    return rows,checks


def report(work,out):
    data,checks=[],[]
    for w in (8,32,96):
        value=panel(work,w)
        for s in (A,B):
            x=value[:,:,INITIAL.index(s)]
            for r in R:
                rows,tests=run(x,w,s,r)
                data.extend(rows)
                checks.extend(tests)
    save(out/"price_history.csv",data)
    save(out/"price_moments.csv",checks)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))

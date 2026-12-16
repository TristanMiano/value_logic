"""Endogenous comparison reports, public bonuses and independent claims.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import numpy as np
from numba import njit
import sys
from renew_train import PAIRS,load
from appointment import S,C,E,K,J,D,roles,examples,physical
from wager import region,coefficients,evaluate,check
from twin import avg,rate
from measure import table,interval

N=41
LEVEL=np.array([.5,2.5,.5,2.5,.5,2.5])
CREDIT=np.array([0.,0.,.65,.65,-.65,-.65])


def inputs(work,panel,seed=12507419,l=64):
    who=roles(PAIRS)
    rng=np.random.default_rng([seed,l])
    x=examples(rng,np.ones((PAIRS,1)),l,float(panel!='real'),.5,.5,.5)
    x[:,:,C]=1.
    x[:,:,S]=1.
    x[:,:,J]=np.arange(l)%2
    x[:,:,D]=x[:,:,J] if panel=='clone' else 1.-x[:,:,J]
    x=np.repeat(x,2,axis=0)
    y=x.copy()
    y[:,:,S]=0.
    def price(tag):
        model=load(work,tag)
        own=(model.value(x)-model.value(y)).clip(-1.,1.)
        return (own*(2*who-1)).reshape(PAIRS,2,l).transpose(0,2,1).reshape(-1,2)
    raw=physical(x,who)-physical(y,who)
    assert abs(raw[::2]+raw[1::2]).max()<1.e-6
    return price('newbody'),price('newticket'),raw[::2].astype(float).ravel()


def payoff(grid,levels):
    a=np.empty((len(levels),grid,grid,3))
    for i in range(grid):
        for j in range(grid):
            for k,c in enumerate(levels):
                a[k,i,j]=coefficients(2.*i/(grid-1)-1.,2.*j/(grid-1)-1.,c)
    return a


@njit
def play(p,h,pay,credit,first):
    sched,n=pay.shape[:2]
    br=np.empty((2,n),np.int32)
    seen=np.zeros((n,n),np.int64)
    x=np.zeros((len(p),sched,2),np.int32)
    scores=np.zeros((len(p),sched,3),np.int32)
    for m in range(len(p)):
        for k in range(sched):
            for r in range(2):
                stake=h[m,r]+(1.-2.*r)*credit[k]
                for j in range(n):
                    u=-1.e20
                    b=0
                    for i in range(n):
                        v=pay[k,i,j,0]*p[m,r]+pay[k,i,j,1]*stake+pay[k,i,j,2]
                        if v>u:
                            b=i
                            u=v
                    br[r,j]=b
            count=0
            for j in range(n):
                if br[1,br[0,j]]==j:
                    count+=1
            i=j=n//2
            tag=m*sched+k+1
            st=0
            steps=0
            for t in range(100):
                if seen[i,j]==tag:
                    break
                seen[i,j]=tag
                a,b=i,j
                if first[m,k]:
                    i=br[0,j]
                    j=br[1,i]
                else:
                    j=br[1,i]
                    i=br[0,j]
                steps=t+1
                if i==a and j==b:
                    st=1
                    break
            x[m,k,0]=i
            x[m,k,1]=j
            scores[m,k,0]=count
            scores[m,k,1]=st
            scores[m,k,2]=steps
    return x,scores


@njit
def infer(x,credit,levels,n,tol):
    cases,sched,players=x.shape
    out=np.empty((cases,2,4))
    for m in range(cases):
        for r in range(2):
            y=2.*x[m,:,1-r]/(n-1)-1.
            out[m,r]=region(x[m,:,r],y,levels,n,tol,credit*(1.-2.*r))
    return out


def free(p,h,n=N):
    # Each report wins independently by rounding to the nearest grid point.
    scale=(n-1)/2
    ticket=np.rint((p+1.)*scale)/scale-1.
    bid=np.rint(np.clip((p+h+1.)*scale,0,n-1))/scale-1.
    def limits(u):
        return u-1./(n-1),u+1./(n-1)
    a,b=limits(ticket)
    l,r=limits(bid)
    a,b=np.maximum(-1.,a),np.minimum(1.,b)
    low=np.maximum(-2.,np.where(bid==-1.,-3.,l)-b)
    high=np.minimum(2.,np.where(bid==1.,3.,r)-a)
    return np.stack([a,b,low,high],axis=2),bid,ticket


def participation(p,h,x,actual,tag,n=N):
    schedule=credit=0.
    result=[]
    for j,(bonus,c) in enumerate(zip(CREDIT,LEVEL)):
        y=2*x[:,j]/(n-1)-1.
        q=y.mean(1,keepdims=True)
        g=y-q
        stake=g*(c-.5*np.log(np.maximum(abs(g),1.e-100)))
        T=stake*(actual[:,None]-q)
        price=stake*(p-q)
        ideal=(p+h).clip(-1.,1.)
        cap=np.array([1.,-1.])[None,:]*bonus*q*.5
        response=-.25*(q-p-h)**2+price+cap
        diff=response+.25*(ideal-p-h)**2
        base=response+.25*(p+h)**2
        realized=-.25*(q-actual[:,None])**2+T+cap
        result.append(dict(model=tag,C=c,d=bonus,
           voluntary=(diff.min(1)>1.e-8).mean(),weak=(diff.min(1)>=-1.e-8).mean(),
           improve=(base.min(1)>1.e-8).mean(),participation=diff.mean(),
           paired=base.mean(),payment=abs(T).mean(),maxcharge=abs(T).max(),
           price=abs(cap).mean(),net=realized.mean(),
           record=abs(y[:,0]-y[:,1]).mean(),movement=abs(q).mean()))
    return result


def primary(work):
    pay=payoff(N,LEVEL)
    rows,process,book,passive=[],[],[],[]
    stats={}
    for task in ('escrow','clone','real'):
        body,ticket,actual=inputs(work,task)
        first=np.random.default_rng(871502).random((len(body),len(LEVEL)))<.5
        for code,p,h in [('direct',ticket,body-ticket),('predictor',body,0.*body)]:
            tag=task+'_'+code
            x,info=play(p,h,pay,CREDIT,first)
            for j,(b,c) in enumerate(zip(CREDIT,LEVEL)):
                count,st,steps=info[:,j].T
                process.append(dict(model=tag,d=b,C=c,none=(count==0).mean(),
                    multiple=(count>1).mean(),settled=st.mean(),turns=steps.mean()))
            book.extend(participation(p,h,x,actual,tag))
            side=np.tile([1.,-1.],len(body))
            good=h.ravel()*side>=.10
            fp,bid,bet=free(p,h)
            passive.append(dict(model=tag,
                 independent=-.25*np.mean((bid-actual[:,None])**2),
                 cost=abs(.25*((bet[:,0]-actual)**2-(bet[:,1]-actual)**2)).mean()))
            for mode,part,tol in [('zero',slice(0,2),0.),('both',slice(2,6),0.),
                                  ('tolerance',slice(2,6),.001),('free',None,0.)]:
                if part is None:
                    ok=np.ones(len(p),bool)
                    limits=fp
                else:
                    ok=info[:,part,1].min(axis=1)==1
                    limits=infer(x[:,part],CREDIT[part],LEVEL[part],N,tol)
                check(limits[ok].reshape(-1,4),p[ok].ravel(),h[ok].ravel())
                ok=np.repeat(ok,2)
                result=evaluate(limits.reshape(-1,4),side)
                detected=result['positive']&ok
                wide=np.where(ok,result['interval'],4.)
                if code=='predictor':
                    assert not (detected|(result['negative']&ok)).any()
                ratepos=rate(detected,good) if good.any() else np.full(PAIRS,np.nan)
                rows.append(dict(model=tag,kind=mode,n=len(ok),settled=ok.mean(),
                    substantial=good.sum(),identified=ratepos.mean(),width=wide.mean(),
                    pos=detected.mean(),neg=(result['negative']&ok).mean()))
                if tag=='escrow_direct':
                    stats[mode]=(avg(ok),ratepos,avg(wide))
            print(tag,flush=True)
    table(work,'bonus_votes',rows)
    table(work,'bonus_games',process)
    table(work,'bonus_join',book)
    table(work,'bonus_free',passive)
    q=stats['both']
    tests=[('settle',q[0],'>',.85),('power',q[1],'>',.65),
           ('extra',q[1]-stats['zero'][1],'>',.20),
           ('width',q[2],'<',.25),('basic',stats['free'][1],'>',.95)]
    out=[]
    for label,v,s,limit in tests:
        item=interval(v,len(tests))
        passed=item['lower']>limit if s=='>' else item['upper']<limit
        out.append(dict(test=label,**item,rule=s,target=limit,cleared=int(passed)))
    table(work,'bonus_tests',out)


if __name__=='__main__':
    primary(Path(sys.argv[1]))

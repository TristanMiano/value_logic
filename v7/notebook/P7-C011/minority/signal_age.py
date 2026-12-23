"""After inspecting the first study. Reuse its observations to diagnose replay signals."""
import numpy as np
import pandas as pd
from crew import run
from market import N,R,F,K,E,B,A,LAST,HERE


def mean(a,w):
    c=np.vstack((np.zeros(a.shape[1]),a.cumsum(0)))
    return ((c[w:-1]-c[:-1-w])/w)[-LAST:]


def age(y,w,lag):
    # Give each operating record the original private report law (lag 1)
    # or draw the report from a market one generation earlier (lag 2).
    u=y[:,0,None]
    p=np.roll(u,lag,0)
    s=B[np.rint(p.ravel()*N).astype(int)]
    law=mean(s,w)
    joint=mean(s*u,w)
    cash=mean(u,w)
    cov=(joint-law*cash).cumsum(1)[:,:K]
    raw=(1-2*E)*(law*R-joint)
    raw_best=raw.clip(min=0).sum(1)
    endpoint=(1-2*E)*(R-cash[:,0]).clip(min=0)
    price=np.max(raw.cumsum(1),1).clip(min=0)
    uniform=(1-2*E)*(-cov).max(1).clip(min=0)
    assert np.min(uniform-price+endpoint)>-1.e-10
    assert np.min(raw_best-price)>-1.e-10
    return dict(tied=(price-endpoint<1.e-10).mean(),gap=(price-endpoint).mean(),
            all_pay=(uniform<1.e-10).mean(),worst_gap=uniform.mean(),
            worth=(uniform>F).mean(),table=(raw_best-price).mean(),
            table_worth=(raw_best-price>F).mean())


def compare(y,table,w):
    # All comparisons are against retaining today's rule and one-day-old report.
    # Payment is for a change of installed behavior. Same cost whatever changes.
    u=y[:,0,None]
    count=np.rint(N*u.ravel()).astype(int)
    birth=table[-LAST:]/N
    def terms(lag):
        p=np.roll(count,lag)
        history=mean((1-2*E)*B[p]*(R-u),w)
        grade=np.column_stack((np.zeros(LAST),history.cumsum(1)))
        law=B[p[-LAST:]]
        prob=E+(1-2*E)*A[p[-LAST:]]
        script=(history.clip(min=0).sum(1),E+(1-2*E)*((history>0)*law).sum(1))
        j=np.argmax(grade,1)
        return grade,prob,(grade[np.arange(LAST),j],prob[np.arange(LAST),j]),script
    incumbent,base,new,script=terms(1)
    _,_,old,_=terms(2)
    both=tuple(np.where(old[0]>new[0]+1.e-12,a,b) for a,b in zip(old,new))
    def avg(a):return (birth*a).sum(1,keepdims=True)
    def peers(a):return (N*avg(a)-a)/(N-1)
    def install(x):
        forecast=x[0][:,None]-incumbent-F
        buy=forecast>1.e-12
        movement=buy*(x[1][:,None]-base)
        return buy,movement,buy*forecast
    regular=install(new)[1]
    def test(name,x):
        buy,d,forecast=install(x)
        solo=d*(R-peers(base))-F*buy
        full=solo-d*peers(d)
        return dict(menu=name,pay=avg(buy).mean(),expected=avg(forecast).mean(),
                    one=avg(solo).mean(),all=avg(full).mean(),
                    incumbent=avg(solo-d*peers(regular)).mean())
    return [test('price',new),test('older',old),test('choose',both),test('script',script)]


if __name__=='__main__':
    rows=[]
    tests=[]
    for key in range(10700,10796):
        for name,w,m in [('fixed',64,0),('long',64,1),('short',8,1)]:
            y,t=run(key,m=m,w=w,fee=F,save=1)
            for x in compare(y,t,w):
                tests.append(dict(key=key,tag=name,**x))
            for lag in (1,2):
                rows.append(dict(key=key,tag=name,lag=lag,**age(y,w,lag)))
    cases=pd.DataFrame(tests)
    cases.to_csv(HERE/'swap_units.csv',index=False,float_format='%.10g',lineterminator='\n')
    print(cases.drop(columns=['key']).groupby(['tag','menu']).mean().round(6).to_string())
    frame=pd.DataFrame(rows)
    frame.to_csv(HERE/'age_units.csv',index=False,float_format='%.10g',lineterminator='\n')
    print(frame.drop(columns=['key']).groupby(['tag','lag']).mean().round(6).to_string())

"""P7-C011. Controlled cohort comparison for the crew economy."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from scipy.stats import t as student
from crew import prob,run

R=.63
N=192
F=.01
E=.1
K=16
T=1200
LAST=600
B=prob(N,K)
A=np.column_stack((np.zeros(len(B)),B.cumsum(1)))
U=np.eye(K+2)
HERE=Path(__file__).resolve().parent


def evidence(y,table,w,fee=F):
    # Refit every worker's replay prices in a second summation order.
    shares=np.rint(N*y[:,1]).astype(int)
    margin=R-y[:,0]
    terms=(1-2*E)*margin[:,None]*A[shares]
    sums=np.vstack((np.zeros(K+2),terms.cumsum(0)))
    g=((sums[w:-1]-sums[:-1-w])/w)[-LAST:]
    best=np.rint((K+1)*y[-LAST:,17]).astype(int)
    best_value=g[np.arange(LAST),best]
    assert np.max(abs(g.max(1)-best_value))<1e-11
    edit=(best_value[:,None]-g)>fee
    assert abs(best_value[:,None]-g-fee).min()>1e-11
    birth=table[-LAST:]/N
    share=(birth*edit).sum(1)
    adult=birth*(~edit)+share[:,None]*U[best]
    assert np.max(abs(adult.sum(1)-1))<1e-12
    before=shares[-LAST:]
    # Every pair metric draws two workers independently with replacement
    def metrics(pop):
        c=pop.cumsum(1)[:,:-1]
        gap=2*c*(1-c)
        return dict(agree=(pop**2).sum(1),margin=gap.mean(1),
          here=(gap*B[before]).sum(1),
          # Judge hard-wired to a single role
          fixed=pop[:,0]+pop[:,-1],
          dispersion=np.sqrt(((pop@np.arange(K+2)**2)-(pop@np.arange(K+2))**2).clip(0))/(K+1))
    pre,post=metrics(birth),metrics(adult)
    # Expected frequencies holding opponents, observations and the new option fixed.
    p=E+(1-2*E)*A[before]
    dest=p[np.arange(LAST),best,None]
    move=edit*(dest-p)
    avg=lambda x: (x*birth).sum(1,keepdims=True)
    def others(x):return (N*avg(x)-x)/(N-1)
    solo=move*(R-others(p))-fee*edit
    cost=move*others(move)
    assert np.max(abs(avg(cost)-(N*avg(move)**2-avg(move**2))/(N-1)))<1e-12
    # Counterfactual private switching among the same number chosen at random
    shuffle=((dest-p)*(R-others(p))-fee)*share[:,None]
    personal=avg(solo).mean()/share.mean() if share.mean() else np.nan
    public=avg(solo-cost).mean()/share.mean() if share.mean() else np.nan
    stats=dict(propose=share.mean(),endpoint=((best==0)|(best==K+1)).mean(),
          solo=personal,full=public,
          crowd=personal/(personal-public) if personal!=public else np.nan,
          shuffle=avg(shuffle).mean()/share.mean() if share.mean() else np.nan,
          central=(((g[:,0]>best_value-fee)&(g[:,-1]>best_value-fee))
                    &(g.min(1)<best_value-fee)).mean())
    for name in pre:
        stats[name]=pre[name].mean()
        stats['new_'+name]=post[name].mean()
    return stats


def measure(key,tag,w=8,fee=F,**kwargs):
    y,table=run(key,w=w,fee=fee,L=T,n=N,r=R,e=E,k=K,save=1,**kwargs)
    m=y[-LAST:].mean(0)
    take=m[3]
    data=dict(key=key,tag=tag,occupancy=m[0],oscillation=y[-LAST:,0].std(),
         earnings=m[2],net=m[2]-take*fee,take=take,estimate=m[4]-take*fee,
         change=m[5],real=m[6],per=m[6]/take if take else np.nan,
         good=m[7]/take if take else np.nan,
         specialist=m[9],permission=m[10],birth_sd=m[13],
         active_sd=m[14] if kwargs.get('m',1)!=2 else np.nan)
    if tag in ('short','long','equal','locked','fixed','rest','grown','closed'):
        s=evidence(y,table,w,fee)
        if kwargs.get('m',1)==1:
            assert abs(s['propose']-take)<1e-10
            assert abs(s['new_dispersion']-m[14])<1e-8
        data.update(s)
    return data


def panel(key):
    return [measure(key,'equal',w=64,sel=0,m=0),
            measure(key,'fixed',w=64,m=0),
            measure(key,'locked',w=8,m=0),
            measure(key,'closed',w=8,sel=0),
            measure(key,'rest',w=64,sel=0),
            measure(key,'short',w=8),
            measure(key,'long',w=64),
            measure(key,'grown',w=8,adult=1),
            measure(key,'grown64',w=64,adult=1),
            measure(key,'tiny',w=64,gate=.03),
            measure(key,'poor',w=8,m=2),
            measure(key,'rich',w=64,m=2),
            measure(key,'veto',w=8,allow=1),
            measure(key,'veto64',w=64,allow=1)]


def intervals(tests,name):
    summaries=[]
    values={}
    for label,x,op,target in tests:
        v=np.array(x)
        assert np.isfinite(v).all()
        half=student.isf(.025/len(tests),len(v)-1)*v.std(ddof=1)/np.sqrt(len(v))
        mu=v.mean()
        ok=(mu-half>target) if op=='>' else (mu+half<target)
        values[label]=v
        summaries.append(dict(test=label,n=len(v),mean=mu,lower=mu-half,upper=mu+half,
                              direction=op,target=target,clear=int(ok)))
    target=HERE/(name+'.csv')
    pd.DataFrame(summaries).to_csv(target,index=False,float_format='%.10g',lineterminator='\n')
    print(pd.DataFrame(summaries).round(5).to_string(index=False))


def grade(table):
    r={name:x.set_index('key') for name,x in table.groupby('tag')}
    s=r['short']
    l=r['long']
    y=r['fixed']
    h=r['equal']
    tests=[
        ('rare',y.solo,'>',.003),
        ('all',y.full,'<',-.12),
        ('coverage',h.crowd-y.crowd,'>',.15),
        ('fit',y.solo-y.shuffle,'>',.003),
        ('actual',r['tiny'].per,'>',.001),
        ('loss',l.per,'<',-.009),
        ('old',s["take"],'>',.85),
        ('change',s.estimate-s.real,'>',.12),
        ('common',s.new_agree,'>',.90),
        ('short_cost',y.net-s.net,'>',.12),
        ('long_cost',l.net-s.net,'>',.11),
        ('edge',l.endpoint,'>',.96),
        ('match',l.new_agree-l.agree,'>',.03),
        ('apart',l.new_margin-l.margin,'>',.003),
        ('service',l.new_here-l.here,'<',-.01),
        ('protect',l.new_fixed-l.fixed,'>',.11),
        ('growth',r['rest']["take"]-l["take"],'>',.15),
        ('inherit',l["take"]-r['grown64']["take"],'>',.08),
        ('stubborn',s.net-r['veto'].net,'<',-.12),
        ('revise',r['veto64'].permission-r['veto'].permission,'>',.07),
        ('policy',r['poor'].net-s.net,'>',.025),
        ('still',r['poor'].net-y.net,'<',-.045)]
    intervals(tests,'tests')


def score(lo,hi):
    rows=[]
    for key in range(lo,hi):
        rows+=panel(key)
        if (key-lo)%16==0: print(key,flush=True)
    frame=pd.DataFrame(rows)
    frame.to_csv(HERE/'units.csv',index=False,float_format='%.10g',lineterminator='\n')
    frame.drop(columns=['key']).groupby('tag').mean().to_csv(HERE/'means.csv',float_format='%.10g',lineterminator='\n')
    grade(frame)


if __name__=='__main__':
    score(10700,10796)

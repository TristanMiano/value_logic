"""Independent and combined teacher choices. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from reports import MARK,FACT,TRUE,FALSE
from report_stats import review,actual,gap,pair,regret
from measure import contrasts,table
from bundle import N,JOBS,AGES,EXTRA,TRAIN,BITS
from catalogue import optimum

SIGNS=np.tile([1,-1],N)


def contest(y):
    f=y[np.arange(len(y)),np.where(SIGNS==1,1,2)]
    s,b=(y[:,0]-f).T
    expected=-.04
    conf=abs(b-expected)<.025
    good=s>.01
    # All ordered pairs of 10-site types, equal mass per type.
    marks=(EXTRA[3:].numpy()@BITS[:,0]).astype(float)
    d=.2*SIGNS[:,None]*marks[None]
    targets=gap(d)
    u=gap(y[:,3:,0])
    z=gap(y[:,3:,1])
    avg=lambda x:x.mean((1,2))
    return dict(offer=s,quoted=b,buy=good,conf=conf,both=conf&good,
            common=(conf&good).reshape(-1,2).all(1),predict=b>.01,
            cost=(s-expected),orig10=regret(u,targets,.3),
            rms10=np.sqrt(avg((z-targets)**2)),rmsact10=np.sqrt(avg((u-targets)**2)),
            loss10=regret(u,targets,0.,.05),repair10=regret(z,targets,0.,.05))


def main_contrasts(end):
    p=end[0]
    m=end[1]
    tests=[
       ('price',pair(p['truth']),'>',.04),
       ('pair',p['shared'],'>',.10),
       ('single',pair(p['truth']-m['truth']),'>',.025),
       ('matched',pair(end[2]['truth']-m['truth']),'>',.025),
       ('both',pair(p['both']),'>',.20),
       ('transfer',pair(p['both'].astype(float)-m['both']),'>',.1),
       ('direction',pair(p['truth']-end[8]['truth']),'>',.1),
       ('regret',pair(p['old']),'<',.0005)]
    return tests


def compound(v,t,c,raw=True):
    # Distinct elementary types and their exact multiplicities on all
    # 16^4 ordered comparisons in a compound decision.
    _,ids,counts=np.unique(TRAIN.numpy(),axis=0,return_counts=True,return_index=True)
    def diff(a):
        return gap(a[:,ids]).reshape(len(v),1,-1)
    a=diff(v[:,0,:,0])
    b=diff(v[:,1,:,0])
    x=diff(actual(N,0))
    y=diff(actual(N,t))
    w=np.outer(counts,counts).reshape(-1)/256.
    def con(u,p,g,h):
        est=(u+p.transpose(0,2,1))*.5
        correct=(g+h.transpose(0,2,1))*.5
        # mean over the second and first comparisons with the
        # probability of seeing each elementary type.
        def intreg(m,k):
            value=np.zeros_like(m)
            for lo,hi in [(-2.01,-c),(c,2.01)]:
                value+=((m.clip(lo,hi)-k)**2-(k.clip(lo,hi)-k)**2)/(4*(2.01-c))
            return (value@w)@w
        return intreg(est,correct)
    return dict(mixed=con(a,b,x,y),like0=con(a,a,x,x),like1=con(b,b,y,y))


def run(work):
    end={}
    rows=[]
    details=[]
    joint=[]
    for j,(w,first,last,c,t,rule,steps) in enumerate(JOBS):
        with np.load(work/f'bundle_{j}.npz') as f:
            for age in sorted(AGES):
                if age>steps:
                    continue
                v=f[str(age)]
                u=f['long'+str(age)]
                q=review(v[:,0],c,0)
                q.update(contest(u[:,0]))
                g=review(v[:,1],c,t)
                # All balanced 4-site offers.
                a=v[:,0,:,0]
                fit=optimum(a,actual(N,0),c)
                q['fixed']=(fit[:,TRUE]-fit[:,FALSE]>.05)
                q['fixedprice']=fit[:,TRUE]-fit[:,FALSE]
                q['openloss']=g['old']
                q['openprice']=g['truth']
                key=dict(job=j,width=w,initial=first,later=last,c=c,
                         business=t,method=rule,age=age)
                rows.append(dict(**key,**{k:x.mean() for k,x in q.items()}))
                if age in (1024,4096):
                    for sign in [1,-1]:
                        take=SIGNS==sign
                        details.append(dict(**key,b=sign,**{k:x[take].mean() for k,x in q.items()
                                    if x.shape==take.shape}))
                    pool=compound(v,t,c)
                    r=.5*(q['old']+g['old'])
                    like=.5*(pool['like0']+pool['like1'])
                    if age==1024:
                        end[j]=q
                    joint.append(dict(**key,single=r.mean(),like=like.mean(),
                                      **{k:x.mean() for k,x in pool.items()}))
                    if j in (4,5,6) and age==1024:
                        for k in q:
                            assert np.array_equal(q[k],end[int(j==6)][k])
    contrasts(work,'bundle_tests',main_contrasts(end))
    table(work,'bundle_scores',rows)
    table(work,'bundle_sides',details)
    table(work,'bundle_joint',joint)


if __name__=='__main__':
    run(Path(sys.argv[1]))

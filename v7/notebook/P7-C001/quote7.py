"""What chosen quotes buy if both local responses can be requested independently."""
from pathlib import Path
import sys
import numpy as np
from office7 import panel,fixed,M,gross,steady,save,se
from probes7 import FIRST,N

CHARGE=.001
BOUND=4.01
STEPS=22


def bounds(a,b):
    # a=entry percentile, b=exit price percentile. Both are nondecreasing cutoffs.
    return a/(a+1-b)


def search(x,teacher,label):
    y,l,h,t,v,r,_=fixed(x)
    low,high,w,p,s=steady(l,h)
    old=gross(M*p,v)-s
    assert abs(v).max()<=BOUND
    d,j=np.indices(l.shape)
    ceiling=np.maximum(0.,s-CHARGE)
    replies=np.stack([x[d,j,0,1,y[:,:,a]]-x[d,j,0,0,y[:,:,a]] for a in (0,1)])
    # Inside the purchasing policy only two bits at the chosen trial prices are used.
    below=np.zeros_like(replies)
    above=np.ones_like(replies)
    end=np.zeros_like(v,dtype=int)
    locked=np.zeros_like(v)
    safety=np.zeros_like(v)
    tab=[]
    for k in range(1,STEPS+1):
        ask=.5*(below+above)
        answers=replies>M*ask
        below=np.where(answers,ask,below)
        above=np.where(answers,above,ask)
        amin,bmin=below
        amax,bmax=above
        p0,p1=bounds(amin,bmin),bounds(amax,bmax)
        assert ((p>=p0-1.e-9)&(p<=p1+1.e-9)).all()
        q=(p0+p1)/2
        width=np.maximum(0,bmin-amax)
        nu=np.minimum(p0*(1-p0),p1*(1-p1))
        lower=M*nu*width**2/2
        near=np.clip(.5,p0,p1)
        upper=M*near*(1-near)*(bmax-amin)**2/2
        assert ((s>=lower-1.e-9)&(s<=upper+1.e-9)).all()
        worst=lower-.5*(BOUND+M)*(p1-p0)
        value=gross(M*q,v)-old
        assert (value>=worst-1.e-9).all()
        for valuation in (-BOUND,BOUND):
            alt=gross(M*q,valuation)-gross(M*p,valuation)+s
            assert (alt>=worst-1.e-9).all()
        newly=(end==0)&((worst>CHARGE)|(upper<=CHARGE))
        end[newly]=k
        locked[newly]=np.where(worst>CHARGE,value-CHARGE,0.)[newly]
        safety[newly]=np.maximum(worst-CHARGE,0.)[newly]
        if k in (1,2,3,4,5,6,8,10,12,14,16,18,20,22):
            for key,threshold in (("ideal",lower),("protected",worst)):
                chosen=threshold>CHARGE
                gain=(value-CHARGE)*chosen
                tab.append(dict(study=label,teacher=teacher,k=k,rule=key,
                  eligible=(s>CHARGE).sum(),granted=chosen.sum(),buyers=s.size,
                  loss=(gain< -1.e-10).sum(),net=gain.mean(),ceiling=ceiling.mean(),
                  guard=np.maximum(threshold-CHARGE,0.).mean(),err=np.abs(q-p).mean(),
                  undecided=(end==0).sum(),bits=2*np.where(end==0,k,end).mean(),
                  actual=locked.mean(),minimum=safety.mean()))
    fees=[]
    for deployments in (1,10,100):
        for cost in (.00001,.0001,.001):
            paid=2*cost*np.where(end==0,STEPS,end)/deployments
            earn=locked-paid
            fees.append(dict(study=label,teacher=teacher,uses=deployments,cost=cost,
               fee=paid.mean(),surplus=earn.mean(),se=se(earn.mean(1)),lose=(earn<0).mean(),
               guard=safety.mean()-paid.mean(),approval=(locked>0).mean()))
    return tab,fees


def report(work,out):
    tab,fees=[],[]
    for study,w,base,n in (("probe",32,FIRST,N),("narrow",8,7101,96),
                            ("medium",32,7101,96),("large",96,7101,96)):
        x=panel(work,w,n,base)
        for i,teacher in enumerate(("A","B")):
            rows,chg=search(x[:,:,i],teacher,study)
            tab.extend(rows)
            fees.extend(chg)
    save(out/"quote_levels.csv",tab)
    save(out/"quote_pay.csv",fees)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))

"""Prices for renewed use versus removal of the first estimate."""
import sys
from pathlib import Path
from itertools import product
from functools import lru_cache
import numpy as np
from scipy.stats import t
from course_choice import save,se,pick0
from erase7 import A,B,C,INITIAL,N,OPTION,LEVELS,namefile

STUDY=(("count",32,64),("count",8,24),("count",96,24),("lines",32,24))
ALL=np.array(list(product(range(N),repeat=2)))
FEES=.005*((ALL>=3)*1+(ALL==7)).sum(1)
FEASIBLE=FEES<=.01000000001


def read(work,g,w,n):
    data=[]
    for seed in range(6801,6801+n):
        with np.load(namefile(work,g,seed,w)) as f:
            data.append({k:f[k] for k in f})
    return {k:np.stack([x[k] for x in data]) for k in data[0]}


def best(u,exclude=()):
    # Returns array = start, stage, pool, retained fraction, assigned, path, goal.
    # u here = start, pool, goal, level, path.
    mask=FEASIBLE & ~np.isin(ALL,exclude).any(1)
    a=pick0(u[:,0],mask)
    i,j,k=np.indices(a.shape)
    return a,u[i,0,j,k,a],u[i,1,j,k,a]


def decision(a,m,v,level):
    i,j=np.indices(level.shape)
    return a[i,j,level],m[i,j,level],v[i,j,level]


def outcomes(dat,s):
    idx=INITIAL.index(s)
    first=dat["first"][:,1,idx]
    u=dat["returns"][:,:,:,:,idx].sum(1).transpose(0,1,4,2,3)-FEES
    count=len(first)
    full=best(u)
    block=best(u,(s,))
    family=best(u,(B,C) if s!=A else (A,))
    # No renewal of self vs no access to the corresponding purpose.
    c,m,v=full
    amt=lambda k:np.full((count,2),k)
    kept,deleted=amt(4),amt(0)
    def buy(a,j):return (ALL[a]==j).any(-1)
    def fixed(t1,t2,level):return u[:,1,:,level,t1*N+t2]
    a,up,x=decision(*full,kept)
    b,down,y=decision(*full,deleted)
    other,z=decision(*block,kept)[2],decision(*block,deleted)[2]
    renew=buy(a,s)
    will=up-decision(*block,kept)[1]
    assert (will>=-1.e-8).all()
    drop=(down-up)>.010+1.e-10
    opt=np.where(drop,b,a)
    p=y-x
    slow=fixed(B,A,4)-fixed(C,A,4)
    null=fixed(B,A,0)-fixed(C,A,0)
    raw=dict(first=first,net=x,reset=y,renew=renew,after=buy(b,s),
             use=buy(opt,s),delete=drop,choice_gain=np.where(drop,p-.01,0),
             access=x-other,post=y-z,damage=p,delete_net=p-.01,
             drop_demand=renew*1.-buy(opt,s),
             specific=slow-null,carried=slow,placebo=null,
             against_pair=x-decision(*family,kept)[2],
             opponent=buy(a,A if s!=A else B),
             both=buy(a,A)&buy(a,s) if s!=A else buy(a,A)&buy(a,B),
             open=ALL[a][:,:,0]==s,close=ALL[a][:,:,1]==s,
             willing=will,fee=FEES[a],first_net=first-.005)
    # The access decomposition is exact even on test returns of market-selected plans.
    np.testing.assert_allclose(raw["access"]-raw["post"],(z-other)-p,atol=1.e-10)
    both=(first>.005)&(x>other)&(p>.01)&renew&drop&~buy(opt,s)
    joint=dict(joint=both.all(1),joint_drop=drop.all(1),joint_renew=renew.all(1),
               joint_after=buy(opt,s).all(1),joint_post=buy(b,s).all(1),
               agree=(a[:,0]==a[:,1]),agree_after=(opt[:,0]==opt[:,1]))
    support=[]
    for price in (0,.005,.01,.025,.05,.10,.15):
        level=np.where(down-up>price+1.e-10,deleted,kept)
        delta=y-x-price
        ids,_,val=decision(*full,level)
        support.append(dict(rule="fixed",price=price,erase=(level==0).mean(),
           weight=(np.array(LEVELS)[level]).mean(),renew=buy(ids,s).mean(),
           gain=(val-price*(level==0)-x).mean(),loss=((level==0)&(delta<0)).mean()))
    lvl=m.round(11).argmax(-1)
    ids,_,val=decision(*full,lvl)
    support.append(dict(rule="graded",price=0,erase=(lvl==0).mean(),
            weight=np.array(LEVELS)[lvl].mean(),renew=buy(ids,s).mean(),
            gain=(val-x).mean(),loss=(val<x-1.e-10).mean()))
    rms=dat["resid"][:,:,idx]/dat["scale"][:,None,idx,None,:]
    for k in (A,B,C,1,2,0):
        raw["rms_"+OPTION[k]]=rms[:,0,k*N]
        raw["rms_"+OPTION[k]+"A"]=rms[:,1,k*N+A]
    return raw,joint,support


def tests(d):
    family=(("first",.030,.010),("access",.020,.005),("delete_net",.060,.025),
        ("drop_demand",.85,.50),("specific",.030,.005))
    for k,pred,cut in family:
        a=d[k].mean(1)
        err=se(a)*t.ppf(1-.025/len(family),len(a)-1)
        yield dict(test=k,n=len(a),forecast=pred,cut=cut,mean=a.mean(),lo=a.mean()-err,
              hi=a.mean()+err,positive=(a>1.e-10).sum(),passes=int(a.mean()-err>cut))


def report(work,out):
    rows,individuals,choices=[],[],[]
    for game,w,n in STUDY:
        data=read(work,game,w,n)
        for s in INITIAL:
            d,joint,priced=outcomes(data,s)
            meta=dict(game=game,width=w,teacher=OPTION[s],n=n)
            if (game,w,s)==("count",32,B):
                save(out/"erase_tests.csv",tests(d))
            for i in range(n):
                individuals.append(dict(**meta,id=6801+i,**{k:v[i].mean() for k,v in d.items()},
                                        **{k:int(v[i]) for k,v in joint.items()}))
            for goal,ix in (("both",slice(None)),("more",slice(1)),("less",slice(1,None))):
                rows.append(dict(**meta,goal=goal,**{k:v[:,ix].mean() for k,v in d.items()},
                         **{k:v.mean() if goal=="both" else "" for k,v in joint.items()}))
            choices.extend(dict(**meta,**a) for a in priced)
    save(out/"erase_units.csv",individuals)
    save(out/"erase_report.csv",rows)
    save(out/"erase_prices.csv",choices)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))

"""Compare feasible curricula controlling for records, prices and agency."""
import sys
from pathlib import Path
import numpy as np
from itertools import product

WORLDS=("lines","count","bids","delivery")
TASKS=("outcome","fourth","linear","product")
CHANNELS=("pass","raw","facts","win","lose","fourth+","fourth-","both")
LAW=("market","perfect","short","long")
ALL=np.array(list(product(range(8),repeat=3)))
K=len(ALL)
FEE=.005
SWITCH=.002
LIMIT=.012
PAID=ALL>=3
COUNT=(PAID+1*(ALL==7)).astype(int)
SWAP=np.zeros_like(ALL)
for i in (1,2):
    old=ALL[:,i-1]
    if i==2:old=np.where(old>=3,old,ALL[:,0])
    SWAP[:,i]=(old>=3)&PAID[:,i]&(old!=ALL[:,i])
SINGLE=~(SWAP.any(1)|(ALL==7).any(1))
FREE=~PAID.any(1)
MASK=dict(free=FREE,one=SINGLE,any=ALL[:,0]>=0,
    fixed=FREE|((ALL==7)|(ALL<3)).all(1),
    plus=(ALL<=3).all(1),minus=((ALL<3)|(ALL==4)).all(1),
    pair=(ALL<5).all(1),never=FREE&(ALL==0).all(1))
RATE=COUNT*FEE+SWAP*SWITCH
REVERSE=np.ravel_multi_index(ALL[:,::-1].T,(8,8,8))
assert np.allclose(RATE.sum(1),RATE[REVERSE].sum(1))


def load(work,g,first,n):
    values=[]
    for seed in range(first,first+n):
        with np.load(work/"courses"/f"{g}_{seed}.npz") as x:
            values.append(x["scores"])
    return np.stack(values)


def pick0(u,allowed):
    # Optimize over complete histories. Unused budget has value via fees.
    effort=u.round(11)
    return np.where(allowed,effort,-np.inf).argmax(-1)


def pick(r,menu="any",cost=RATE,limit=LIMIT,greedy=False,force=None):
    # r = draw, date, history, student
    score=(r-cost[None,:,:,None].transpose(0,2,1,3)).transpose(0,3,1,2)
    mask=MASK[menu]&(cost.sum(1)<=limit+1.e-10)
    if force is not None:mask=mask&(ALL[:,0]==force)
    assert mask.any()
    if not greedy:return pick0(score.sum(2),mask)
    for i in range(3):
        a=pick0(score[:,:,i],mask)
        mask=mask&(ALL[:,i]==ALL[a,i,None])
    return a


def gather(x,ids):
    i,j=np.indices(ids.shape)
    return x[i,:,ids,j]


def results(r,a,cost=RATE):
    gross=gather(r,a)
    return gross-cost[a],gross


def eval_policy(r,test,menu="any",cost=RATE,limit=LIMIT,greedy=False,force=None):
    a=pick(r,menu,cost,limit,greedy,force)
    y,gross=results(test,a,cost)
    return a,y.sum(-1),gross[:,:,-1]


def se(x):
    return x.std(ddof=1)/np.sqrt(len(x))


def aggregates(a,b,d,mask,ref,ref2,ref3):
    # Each draw contributes one average over its student tasks.
    z=ALL[a][:,mask]
    h=b[:,mask]
    f=d[:,mask]
    fee=RATE[a][:,mask].sum(-1)
    diff=(b-ref)[:,mask]
    extra=(b-ref2)[:,mask]
    regret=(ref3-b)[:,mask]
    return dict(gain=h.mean(),end=f.mean(),fee=fee.mean(),
          paid=(z>=3).any(2).mean(),change=SWAP[a][:,mask].any(-1).mean(),
          mix=(z==7).any(-1).mean(),value=diff.mean(),se=se(diff.mean(1)),
          win=(diff>1.e-10).mean(),loss=(diff< -1.e-10).mean(),tail=np.quantile(diff,.10),
          over_one=extra.mean(),se_one=se(extra.mean(1)),regret=regret.mean())


def summary(x,g):
    test=x[:,:,1]
    ideal=eval_policy(test,test)[1]
    for j,law in enumerate(LAW):
        obs=x[:,:,j]
        free=eval_policy(obs,test,"free")[1]
        one=eval_policy(obs,test,"one")[1]
        for k in ("free","plus","minus","pair","fixed","one","any","greedy"):
            a,t,u=eval_policy(obs,test,"any" if k=="greedy" else k,greedy=k=="greedy")
            for title,ix in (("all",slice(None)),("named",slice(4)),("new",slice(4,None))):
                yield dict(game=g,info=law,menu=k,goals=title,
                           **aggregates(a,t,u,ix,free,one,ideal))


def save(p,rows):
    import csv
    with p.open("w",newline="") as f:
        v=list(rows)
        w=csv.DictWriter(f,fieldnames=v[0].keys(),lineterminator="\n")
        w.writeheader()
        w.writerows(v)


def report(work,out,first=6501,n=8):
    rows=[]
    for g in WORLDS:
        rows.extend(summary(load(work,g,first,n),g))
    save(out/"course_pilots.csv",rows)


if __name__=="__main__":
    report(Path(sys.argv[1]),Path(sys.argv[2]))

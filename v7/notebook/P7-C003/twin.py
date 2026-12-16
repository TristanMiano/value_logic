"""Two implementations of identical learned bids. P7-C003, Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from operator_eval import demands,panel
from renew_train import load,PAIRS
from measure import table,interval
from wager import application,evaluate,check

TASKS=('survive_paid','survive_copy','rights_off','seal','number','survive_use')
SETUPS=[
 ('zero',[0.],41,0.),('minus',[-.8],41,0.),('plus',[.8],41,0.),
 ('both',[-.8,.8],41,0.),('actual',None,41,0.),
 ('coarse',[-.8,.8],21,0.),('fine',[-.8,.8],101,0.),
 ('allow',[-.8,.8],41,.001),('single',[-.8],41,0.)]


def cases(work,seed=25501432,count=128,items=TASKS):
    g=demands(PAIRS,seed,count)
    active={tag:g[tag] for tag in items}
    actor=panel(load(work,'newbody'),active)
    fact=panel(load(work,'newticket'),active)
    # One role maximizes and the other minimizes the identical physical mark.
    # For the useful contrast and even the escrow contrast the presented
    # instructions are owner-relative. Pair reports in those cases as a
    # fixed outside benchmark, never as realized scores on a common job.
    sign=np.tile([1.,-1.],PAIRS)[:,None]
    return {k:tuple(x.ravel() for x in (actor[k]*sign,fact[k]*sign,
           (sign*fact[k])[np.arange(PAIRS*2)^1],sign+np.zeros_like(fact[k])))
            for k in items}


def avg(x):
    return np.asarray(x,float).reshape(PAIRS,-1).mean(axis=1)


def rate(x,mask):
    counts=avg(mask)
    positive=avg(x*mask)
    r=positive.mean()/counts.mean()
    return r+(positive-r*counts)/counts.mean()


def run(work):
    samples=cases(work)
    rows=[]
    q={}
    for item,(s,b,y,side) in samples.items():
        for flavor,p,h in [('separate',s,0.*b),('integrated',b,s-b)]:
            true=side*h
            good=true>=.10
            for tag,anchors,n,tol in SETUPS:
                if item!=TASKS[0] and tag not in ['both','allow','zero','actual']:
                    continue
                rates=(.25,) if tag=='single' else (.25,3.)
                ix,limits,err=application(p,h,[y] if anchors is None else anchors,
                                          n,tol,rates)
                check(limits,p,h)
                d=evaluate(limits,side)
                u=d['positive']
                if flavor=='separate':
                    assert not (u|d['negative']).any()
                identified=rate(u,good) if good.any() else np.full(PAIRS,np.nan)
                rows.append(dict(task=item,system=flavor,kind=tag,naive=((s-b)*side>.1).mean(),
                    shared=(true>.1).mean(),examples=good.sum(),identified=identified.mean(),
                    boundary=((ix==0)|(ix==n-1)).any(axis=1).mean(),
                    **{k:x.mean() for k,x in d.items()}))
                if item==TASKS[0] and flavor=='integrated':
                    q[tag]=(identified,avg(d['interval']))
                    q['naive']=avg((s-b)*side>.1)
        print(item,flush=True)
    table(work,'twins',rows)
    tests=[('mismatch',q['naive'],'>',.4),
        ('detect',q['both'][0],'>',.7),
        ('advantage',q['minus'][0]-q['zero'][0],'>',.15),
        ('width',q['both'][1],'<',.16),
        ('slack',q['both'][0]-q['allow'][0],'>',.20),
        ('fine',q['both'][1]-q['fine'][1],'>',.025)]
    rows=[]
    for label,x,way,goal in tests:
        res=interval(x,len(tests))
        ok=res['upper']<goal if way=='<' else res['lower']>goal
        rows.append(dict(test=label,**res,relation=way,target=goal,cleared=int(ok)))
    table(work,'twin_tests',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))

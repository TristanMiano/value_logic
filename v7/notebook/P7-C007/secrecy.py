"""What changes if the public goal is drawn a turn later?"""
from pathlib import Path
import argparse
import numpy as np

from clubs import folder
from later import ENDS
from support import table,save_means,grade,stamp


def measure(v):
    val = v.astype(float)
    known = val[:,:,1:3]
    news = val[:,:,8:]
    price = np.abs(np.diff(news,axis=2))
    gross = price.sum(axis=2)
    def diff(x):
        return x[:,0]-x[:,1]

    a,b = diff(known).transpose(1,0,2)
    same = a*b>0
    tied = (a==0)&(b==0)
    start = diff(news[:,:,0])
    late = diff(news[:,:,1])
    again = diff(news[:,:,2])
    rule = np.sign(start)
    fixed = known.max(axis=(1,2))
    better = np.max(news[:,:,1],axis=1)
    compete = better-fixed
    worth = np.abs(late)
    delay = news[:,:,1]-news[:,:,0]
    advance = news[:,:,1]-news[:,:,2]
    moveup = diff(val[:,:,7])
    tempo = diff(val[:,:,5])
    assert np.min(delay)>=0 and np.min(advance)>=0
    for i in [0,8,11]:
        assert np.all(~(same[:,i]&(late[:,i]*a[:,i]<0)))

    def frac(u,n):
        return u.sum(axis=0)/n.sum(axis=0).clip(1e-10)

    def avg(v):
        return v.reshape(-1,v.shape[-1]).mean(axis=0)

    out = {k:avg(x) for k,x in dict(
        absolute=a*b>0,zero=tied,reverse=same&(late*a<0),second=same&(again*a<0),
        changed=start*late<0,made=tied&(late!=0),wick=delay>1,hasten=advance>1,
        delay=delay,advance=advance,lottery=compete>0,paid=compete>1,
        bonus=np.maximum(0,compete),premium=np.maximum(0,compete-1),
        paid_win=compete>.10,gross=gross,net=np.abs(news[:,:,0]),
        shared1=late*a>0,loser=(late*b>0),unsettled=(gross>0)&(news[:,:,0]==0),
        payoff=worth/2).items()}
    out.update(share=frac(same&(late*a<0),same),next=frac(same&(again*a<0),same),
               hidden=frac(tied*worth,worth),balance=avg(gross-np.abs(news[:,:,0]))/avg(gross).clip(1.e-10),
               control=frac(rule*late,worth),
               count=frac(np.sign(moveup)*late,worth),
               spread=frac(np.sign(tempo)*late,worth))
    return [{k:v[i] for k,v in out.items()} for i in range(len(ENDS))]


def evaluate(root,dest,sizes,starts,items,label):
    rows = []
    for n in sizes:
        for role in items:
            for seed in starts:
                bank = folder(root,n,seed)/(role+'.npz')
                with np.load(bank) as z:
                    data = measure(z['v'])
                rows.extend(dict(size=n,role=role,score=name,seed=seed,**stats)
                            for name,stats in zip(ENDS,data))
    save_means(dest,label,rows,('size','role','score'))
    stamp(dest,label,**{k:[v[k] for v in rows] for k in rows[0]})
    return rows


def tests(rows,root):
    ids = sorted(set(q['seed'] for q in rows))
    tests = []
    for n in sorted(set(q['size'] for q in rows)):
        def get(goal,k):
            z = {q['seed']:q[k] for q in rows if q['size']==n and q['score']==goal and q['role']=='study'}
            return np.array([z[i] for i in ids])
        group = [
            ('consensus',get('lead','absolute'),'>',.22),
            ('opposite',get('lead','share'),'>',.035),
            ('again',get('lead','next'),'>',.045),
            ('unpaid_tie', get('border','hidden'),'>',.035),
            ('timing',get('lead','balance'),'>',.25),
            ('predict',get('lead','control'),'>',.72),
            ('opportunity',get('lead','control'),'<',.91),
            ('block',get('lead','wick'),'>',.50),
            ('learn',get('lead','hasten'),'>',.40),
            ('lottery',get('lead','paid'),'>',.015),
            ('winning',get('win','paid_win'),'>',.005),
            ('activity',get('flips','share'),'>',.035)]
        tests.extend((f'{n}_{key}',v,s,t) for key,v,s,t in group)
    grade(root,'secrecy_tests',tests,ids)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('dest',type=Path)
    p.add_argument('--pilot',action='store_true')
    a = p.parse_args()
    if a.pilot:
        evaluate(a.root,a.dest,[12,16],range(6),['a','study','deeper'],'secrecy0')
    else:
        test=evaluate(a.root,a.dest,[12,16,20],range(100,180),['study','deeper'],'secrecy')
        tests(test,a.dest)

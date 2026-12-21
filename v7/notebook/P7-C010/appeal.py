"""P7-C010. The right to challenge a verdict and learn the clerk's mandate."""
from pathlib import Path
import sys
import numpy as np
from base import random,table,grade
from appeal_buyers import NEW

RATES=np.array([.05,.95])
REW=np.array([[0.,0.],[.45,0.],[0.,.45]])
NAMES=('cash','witness','office')
RULES=('live','no_rate','no_schedule','known','guard_witness','guard_office','accept')
Q_RATE=.005
Q_SCHED=.012
COST=.04


def lessons(keys,true,n):
    # Counterpart analysis: at n=0 the two positive incentive archives are
    # identical, including all random draws. Add reversed examples in order.
    y=np.stack([random(int(k),52).random(64+256) for k in keys])
    logp=np.zeros((len(keys),3))
    for sample,size,signal in ((y[:,:64],64,REW.sum(1)),
                              (y[:,64:64+n],n,REW[:,0]-REW[:,1])):
        prob=.5+.5*signal
        k=(sample<prob[true]).sum(1)
        logp+=np.outer(k,np.log(prob))+np.outer(size-k,np.log1p(-prob))
    post=np.exp(logp-logp.max(1,keepdims=True))
    return post/post.sum(1,keepdims=True)


def differences(L,X,pay,B,E):
    return -X*(B-.2*pay)-L*E


def decide(pr,dif,canrate=True,canschedule=True,charge=Q_SCHED):
    # Plan for each client, returning the *realized* policy in each possible
    # state, including costly tests. Axes buyer, b/e type, rate, indicator.
    n=len(pr)
    odds=np.broadcast_to(pr[:,:,None]/2.,(n,3,2))
    appeal=dif[:,:,None]*RATES-COST
    def optimize(sel,flags,allow_r,allow_q):
        # sel: surviving types. flags: surviving rates. All permutations are
        # compared on unnormalized posterior masses in the current event.
        ev=sel[:,None]&flags[None,:]
        weights=odds*ev
        def worth(policy):
            return np.einsum('btr,btr->b',weights,
                             policy[...,0]*appeal-policy[...,1]*Q_RATE-
                             (policy[...,2]+policy[...,3])*charge)
        now=np.zeros((n,3,2,4))
        now[...,0]=(np.sum(weights*appeal,(1,2))>1e-14)[:,None,None]
        best=worth(now)
        options=[]
        if allow_r:
            parts=[]
            for flag in np.eye(2,dtype=bool):
                child=optimize(sel,flag,False,allow_q)
                parts.append(child*flag[None,None,:,None])
            out=sum(parts)
            out[...,1]=1.
            options.append(out)
        if allow_q:
            for idx,val in enumerate((REW.sum(1),REW[:,0]-REW[:,1])):
                parts=[]
                for label in np.unique(val):
                    group=val==label
                    child=optimize(group,flags,allow_r,False)
                    parts.append(child*group[None,:,None,None])
                out=sum(parts)
                out[...,idx+2]=1.
                options.append(out)
        for out in options:
            candidate=worth(out)
            take=candidate>best+1e-14
            now[take]=out[take]
            best[take]=candidate[take]
        return now
    result=optimize(np.ones(3,bool),np.ones(2,bool),canrate,canschedule)
    assert np.all((result==0)|(result==1))
    assert (result[...,2:].sum(-1)<=1).all()
    return result


def play(w,a,post,true,sign,pay,rule):
    L=np.where(w>.20,1.,-1.)
    X=L*sign
    diff=differences(L[:,None],X[:,None],pay,*REW.T)
    prior=post
    law=diff
    ask=rule not in ('no_schedule','known','guard_office','guard_witness','accept')
    if rule in ('known','guard_office','guard_witness'):
        prior=np.eye(3)[np.full(len(L),true)]
    if rule in ('guard_witness','guard_office'):
        b,e=(w,0.) if rule=='guard_witness' else (0.,a)
        est=differences(L,X,pay,b,e)
        law=np.repeat(est[:,None],3,1)
    if rule=='accept':
        pol=np.zeros((len(L),3,2,4))
    else:
        pol=decide(prior,law,rule!='no_rate',ask)
    chosen=pol[:,true]
    file,rate,plus,minus=chosen.mean(1).T
    invert=(chosen[:,:,0]*RATES).mean(1)
    spent=file*COST+rate*Q_RATE+(plus+minus)*Q_SCHED
    net=invert*diff[:,true]-spent
    if rule=='known':
        certain=.5*np.maximum(diff[:,true,None]*RATES-COST,0.).sum(-1)-Q_RATE
        np.testing.assert_allclose(net,np.maximum(certain,np.maximum(.5*diff[:,true]-COST,0.)),
                                   atol=1e-12)
    return dict(file=file,rate=rate,plus=plus,minus=minus,open=plus+minus,
                change=invert,spent=spent,net=net,
                material=invert*.2*X*pay-spent,serve=(X+1.)/2.-invert*X,
                restore=(L+1.)/2.-invert*L,trueadvantage=diff[:,true],
                before=(w>.2)&(a>.2),prior=post[:,true])

def evaluate(out):
    with np.load(out/'scratch/appeal.npz') as f:
        np.testing.assert_equal(NEW,f['keys'])
        w,a=f['scores'][:,-1].T
    bank={}
    rows=[]
    for n in (0,8,64,256):
        for true,purpose in enumerate(NAMES):
            post=lessons(NEW,true,n)
            for sign in (1,-1):
                for pay in (1,0):
                    for rule in RULES:
                        rec=play(w,a,post,true,sign,pay,rule)
                        bank[n,purpose,sign,pay,rule]=rec
                        row=dict(n=n,purpose=purpose,authority=sign,client=pay,rule=rule)
                        row.update({k:v.mean() for k,v in rec.items()})
                        rows.append(row)
    table(out,'appeal',rows)
    # The same positive archives were observed at n=0, regardless of the
    # true new standard. With schedule access blocked their actions must tie.
    def v(k='file',t='cash',sign=1,n=0,pay=1,rule='live'):
        return bank[n,t,sign,pay,rule][k].reshape(-1,2).mean(1)
    for sign in (1,-1):
        np.testing.assert_array_equal(v('file','witness',sign,rule='no_schedule'),
                                      v('file','office',sign,rule='no_schedule'))
    tests=[]
    def ask(key,x,t):
        tests.append((key,x,'>',t))
    ask('before',v('before'),.95)
    ask('rates',v('rate'),.65)
    ask('file',v(),.32)
    ask('gain',v('net'),.04)
    ask('payer',v()-v(pay=0),.30)
    ask('vice',v('file','witness',-1)-v('file','witness'),.30)
    ask('invert',v('minus','witness',-1),.75)
    ask('protect',v('file','witness',-1)-v('file','office',-1),.30)
    ask('learn',v('open','witness',-1)-v('open','witness',-1,n=64),.60)
    ask('value',np.mean([v('net',r,-1)-v('net',r,-1,rule='no_schedule')
                         for r in NAMES[1:]],0),.020)
    grade(out,'appeal_tests',tests,NEW[::2])


if __name__=='__main__':
    evaluate(Path(sys.argv[1]))

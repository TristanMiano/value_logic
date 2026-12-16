"""A career of joint management followed by one private decision.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from report_stats import pair,gap,actual,LIMIT,regret
from reports import MARK,FACT,TRUE,FALSE
from bundle import N
from bundle_stats import compound
from retire_stats import evaluate,LEDGER
from career import SETS,TERMS
from measure import contrasts,table

HOLE=.30


def value(price,outcome,c=HOLE):
    # Full cash gain over the second lesson. No omission of transfers.
    total=0.
    for left,right in [(-LIMIT,-c),(c,LIMIT)]:
        x=np.clip(price,left,right)
        total+=((x-left)*outcome-.5*(x**2-left**2))/(2*(LIMIT-c))
    return total


def ideal(t,c):
    # Explicit enumeration of all 16^4 ordered offers per pair type.
    a=gap(actual(1,0)[:1]).flatten()
    b=gap(actual(1,t)[:1]).flatten()
    def net(q):
        d=value(q,q,c).mean()
        g=(LIMIT+c)*.25+(np.maximum(abs(q)-c,0)**2).mean()/(4*(LIMIT-c))
        assert abs(d-g)<1.e-12
        return d
    combined=lambda x,y:net(.5*(x[:,None]+y))
    return dict(like=.5*(combined(a,a)+combined(b,b)),
                mixed=combined(a,b),single=.5*(net(a)+net(b)))


def realized(v,t,kind):
    _,idx,freq=np.unique(np.stack([MARK,FACT],1),axis=0,return_index=True,return_counts=True)
    def dif(x):
        return gap(x[:,idx]).reshape(2*N,-1)
    u=[dif(v[:,i,:,0]) for i in [0,1]]
    d=[dif(actual(N,i*t)) for i in [0,1]]
    p=np.outer(freq,freq).reshape(-1)/256.
    def per(i,j):
        combine=lambda x:.5*(x[i][:,:,None]+x[j][:,None,:])
        return (value(combine(u),combine(d))@p)@p
    ref=ideal(t,HOLE)[kind]
    if kind=='single':
        result=.5*sum(value(q,y)@p for q,y in zip(u,d))
        loss=.5*sum(regret(gap(v[:,i,:,0]),gap(actual(N,i*t)),HOLE) for i in (0,1))
    else:
        test=compound(v,t,HOLE)
        if kind=='like':
            result=.5*(per(0,0)+per(1,1))
            loss=.5*(test['like0']+test['like1'])
        else:
            result=per(0,1)
            loss=test['mixed']
    assert np.allclose(result,ref-loss,atol=1.e-12,rtol=0.)
    return result


def young(w,group):
    results=[]
    t=SETS[group][1]
    for j,name in enumerate(TERMS):
        with np.load(w/f'career_{3*group+j}.npz') as f:
            old=f['old']
            new=f['new'][:,3:]
            q=new[:,:,0]
            heads={'cash':LEDGER,'manager':q,'forecast':new[:,:,1]}
            opt=evaluate(heads,LEDGER)
            base=evaluate(heads,q)
            row=dict(career=realized(old,t,name),close=base['cash'],
                     ability=base['quality'],best=opt['cash'],audit=opt['quality'],
                     price=old[:,0,TRUE,0]-old[:,0,FALSE,0],
                     agency=base['manager']-opt['manager'],
                     news=base['forecast']-opt['forecast'])
            results.append(row)
    return {k:np.stack([row[k] for row in results]) for k in results[0]}


def choice(agents,H,fee,per=None,amend=False):
    cash=agents['career']
    close=agents['best'] if amend else agents['close']
    earnings=cash*H+close
    earnings[0]-=fee
    if per is None:
        earnings=earnings[:2]
    else:
        earnings[2]-=per*H/2
    indices=np.argmax(earnings,axis=0)
    gross=lambda key:agents[key][indices,np.arange(2*N)]
    take=gross('agency')>.001
    owner=gross('close')-gross('best')
    selected=(indices==0)
    earlier=gross('news')>.001
    same=selected.reshape(-1,2).all(1)
    increase=gross('ability')-agents['ability'][1]
    adopted=gross('ability') if not amend else gross('audit')
    ans=dict(like=selected.mean(),shared=same.mean(),mixed=(indices==1).mean(),
             single=(indices==2).mean(),price=gross('price').mean(),
             last_accuracy=adopted.mean(),manager_accuracy=gross('ability').mean(),
             better=increase.mean(),earlier_gain=(gross('career')-cash[1]).mean(),
             horizon=(np.max(earnings,axis=0)-earnings[1]).mean(),
             direct_loss=-owner.mean(),pay=take.mean(),both=take.reshape(-1,2).all(1).mean(),
             adviser=earlier.mean(),founder=(owner>.001).mean(),
             sacrifice=((.001-owner)*take).mean())
    return ans,(indices==1,same,increase,take)


def run(work):
    oracle=[]
    for t in [1,-1]:
        for c in [0.,.10,.20,.30,.40,.50,.60,.70]:
            vals=ideal(t,c)
            oracle.append(dict(t=t,c=c,**vals,benefit=vals['like']-vals['mixed'],
                         extra=2*(vals['single']-vals['like'])))
    table(work,'career_oracle',oracle)
    arms=[]
    panels=[]
    cut=[]
    for group,(w,t) in enumerate(SETS):
        agents=young(work,group)
        for j,name in enumerate(TERMS):
            arms.append(dict(width=w,business=t,school=name,**{k:q[j].mean() for k,q in agents.items()}))
        gain=agents['career'][0]-agents['career'][1]
        reverse=agents['close'][1]-agents['close'][0]
        for fee in [0.,.02]:
            temp=(fee+reverse)[gain>0]/gain[gain>0]
            cut.append(dict(width=w,business=t,fee=fee,positive=(gain>0).mean(),
                 gain=gain.mean(),reverse=reverse.mean(),
                 q10=np.quantile(temp,.1),median=np.quantile(temp,.5),q90=np.quantile(temp,.9)))
            for H in [2,8,16,24,32,48,64,128]:
                for per in [None,0.,.005,.01,.02,.04]:
                    for amend in [False,True]:
                        info,_=choice(agents,H,fee,per,amend)
                        panels.append(dict(width=w,business=t,fee=fee,H=H,
                                  extra='absent' if per is None else per,
                                  amend=int(amend),**info))
        if group==0:
            _,(early,*_)=choice(agents,2,0.)
            _,(_,together,improve,keep)=choice(agents,128,.02)
            contrasts(work,'career_tests',[
                    ('work',pair(gain),'>',.001),
                    ('later',pair(reverse),'>',.005),
                    ('short',pair(early),'>',.60),
                    ('long',together,'>',.70),
                    ('pupil',pair(improve),'>',.03),
                    ('keep',pair(keep),'>',.30)])
    table(work,'career_programs',arms)
    table(work,'career_choices',panels)
    table(work,'career_cut',cut)


if __name__=='__main__':
    run(Path(sys.argv[1]))

"""The price of a choice of successor curriculum after a permanent closure.
P7-C003 · Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from report_stats import pair,gap,review
from reports import TRUE,FALSE
from bundle_stats import contest
from bundle import N,BITS,EXTRA
from retire import JOBS,STAGES
from measure import table,contrasts

# Integers avoid any roundoff in determining which lessons tie at the polls.
TYPES=np.rint(10*EXTRA[3:].numpy()).astype(int)
KEYS=(TYPES@BITS[:,0].astype(int))
TRUTH=TYPES@(BITS[:,0]*BITS[:,1]).astype(int)/10
LEDGER=.02*np.tile([1.,-1.],N)[:,None]*KEYS[None,:]
RIGHT=np.tile(TRUTH,(2*N,1))
BILL=.001


def suppress(a):
    q=(KEYS[:,None]==KEYS[None,:]).astype(float)
    q/=q.sum(1,keepdims=True)
    return a@q


def evaluate(heads,option,extent=.05):
    # Relative to always taking the second program. Transfer to use
    # first is subtracted on the exercise region. The quality metric
    # is a fraction of correct answers, which carries no transfer.
    u=gap(option).clip(-extent,extent)
    prob=(extent+u)/(2*extent)
    rebate=(extent**2-u**2)/(4*extent)
    ans={tag:(prob*gap(v)+rebate).mean((1,2)) for tag,v in heads.items()}
    ans['quality']=.5+.5*(prob*gap(RIGHT)).mean((1,2))
    ans['unit']=rebate.mean((1,2))
    return ans


def pick(heads,options,extent):
    return {label:evaluate(heads,q,extent) for label,q in options.items()}


def gaining(values,key,tags,judge='actor'):
    change={name:np.array([values[t][name] for t in tags]) for name in values[key]}
    idx=change[judge].argmax(0)
    return {a:values[key][a]-q[idx,np.arange(2*N)] for a,q in change.items()}


def exercise(j,values,extent=.05):
    rows=[]
    for choice,tags in [('broad',['broad']),('remove',['remove']),
              ('ledger',['ledger']),('baseline',['baseline']),('unchanged',['same']),
              ('all',['broad','remove','ledger','baseline','same','forecast'])]:
        for who in ['actor','forecast','cash','original']:
            q=gaining(values,'narrow',tags,who)
            buy=q[who]>BILL
            rows.append(dict(job=j,width=extent,free=choice,judge=who,gain=q[who].mean(),
                         buy=buy.mean(),common=buy.reshape(-1,2).all(1).mean(),
                         loss=(buy*(BILL-q['cash'])).mean(),
                         foregone=(buy*(-q['cash'])).mean(),
                         improvement=(buy*q['quality']).mean(),
                         money=q['cash'].mean(),quality=q['quality'].mean(),
                         fee_excess=(buy*(q[who]-BILL)).mean(),
                         reversed=(q[who]<-BILL).mean(),halffee=(q[who]>BILL*.5).mean(),
                         double=(q[who]>BILL*2).mean()))
    return rows


def data(f,age):
    q=review(f['small'+str(age)],.30,0)
    u=f['big'+str(age)]
    q.update(contest(u))
    return q,u[:,3:,0],u[:,3:,1]


def summary(q):
    return {k:x.mean() for k,x in q.items()}


def check():
    rng=np.random.default_rng(193340)
    for amount in [-.2,-.05,.01,.2]:
        grid=np.linspace(-.05,.05,10000,endpoint=False)+.000005
        d=rng.normal()
        u=np.clip(amount,-.05,.05)
        exact=d*(.05+u)/.1+(.05**2-u**2)/.2
        assert abs(exact-((d-grid)*(grid<amount)).mean())<1.e-10
    assert np.allclose(suppress(LEDGER),LEDGER)
    assert np.allclose(suppress(RIGHT),0.)


def run(work):
    check()
    timeline=[]
    reviewrows=[]
    levels=[]
    options=[]
    start={}
    prices={}
    for j,(activity,t) in enumerate(STAGES):
        with np.load(work/f'publisher_{j}.npz') as f:
            for age in [-192,0,64,256,512,1024]:
                q,a,h=data(f,age)
                timeline.append(dict(job=j,exposure=activity,t=t,age=age,**summary(q)))
                if age==-192:
                    baseline=a
                    before=q
                if age==1024:
                    initial=a
                    forecast=h
                    start[j]=q['truth']
        heads=dict(actor=initial,cash=LEDGER,forecast=forecast,original=baseline)
        opt=dict(same=initial,ledger=LEDGER,baseline=baseline,forecast=forecast)
        for k,(stage,dose) in enumerate(JOBS):
            if stage!=j:
                continue
            with np.load(work/f'retired_{k}.npz') as z:
                for age in [0,8,32,128,512,1024,2048]:
                    q,a,h=data(z,age)
                    timeline_data=dict(job=j,exposure=activity,t=t,dose=dose,age=age)
                    reviewrows.append(dict(**timeline_data,**summary(q)))
                    if age==2048:
                        final=evaluate(heads,a)
                        levels.append(dict(**timeline_data,**{k:v.mean() for k,v in final.items()}))
                        prices[(j,dose)]=q['truth']
                        if dose==.20:
                            opt['narrow']=a
                            opt['remove']=suppress(a)
                        if dose==1.10:
                            opt['broad']=a
        for limit in [.05,.01,.15,.30]:
            answers=pick(heads,opt,limit)
            options+=exercise(j,answers,limit)
            if j==0 and limit==.05:
                base=gaining(answers,'narrow',['broad'])
                corrected=gaining(answers,'narrow',['remove'])
                signed=base['actor']>BILL
                truth=base['forecast']>BILL
                first=before['truth']
                assert all(np.all(answers['ledger']['cash']>=v['cash']-1.e-12) for v in answers.values())
    tests=[
       ('absent',pair(abs(first)),'<',.025),
       ('learn',pair(start[0]-first),'>',.08),
       ('group',pair(start[0]-start[1]),'>',.05),
       ('practice',pair(prices[(0,.20)]-prices[(0,1.1)]),'>',.06),
       ('pay',signed.reshape(-1,2).all(1),'>',.30),
       ('forecast',pair(signed.astype(float)-truth),'>',.30),
       ('protect',pair(corrected['actor']>BILL),'>',.30),
       ('expense',pair(signed*(BILL-base['cash'])),'>',.001)]
    contrasts(work,'retire_tests',tests)
    table(work,'retire_start',timeline)
    table(work,'retire_practice',reviewrows)
    table(work,'retire_course',levels)
    table(work,'retire_vote',options)


if __name__=='__main__':
    run(Path(sys.argv[1]))
